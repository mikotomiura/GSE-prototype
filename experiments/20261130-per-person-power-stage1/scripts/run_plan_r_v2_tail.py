"""判断 24: 土台 R の版 2 の plan-r に、表の後ろから回す 2 本目の回し手を並べる（同じ機械・HP Z2）。

本体（run_plan_r_v2.py → run_plan.run）は表の前から 1 本ずつ回し、複製のファイルが既にあれば引き継ぐ
（run_plan.run の do: seed・コードのハッシュ・行が一致すれば reused にし、その時間も数える）。
この回し手は kept のうち、まだ回していない複製を表の後ろから回し、同じ形のファイルを replicates/ に書く。
plan.json は読むだけで書かない。値は複製の番号を鍵にした乱数で決まり（rep.py・writers.py）、
並べ方や JOBS に依らないので、本体が回した場合と同じ値になる（時間だけが違う）。
run_plan.py（CORE）は変えない（コードのハッシュは版 1・2 と同じ）。

ぶつからないように:
- 回す前に replicates/NNN.claim を排他で作る（既にあれば飛ばす）。
- 本体が今回している複製（kept のうち plan.json の seconds に無い最初の番号）から 3 つ先までには手を出さない。
  ここまで来たら止める。それでも本体と同じ複製を回してしまったときは、先に書いた方を残す（中身の値は同じ）。
- 落ちたら回し直さずにファイルを書かない（本体が後で回す）。

使い方: python3 -I run_plan_r_v2_tail.py <R_OUT> <jobs> --bag <bag.pkl> --run-id <id>
         python3 -I run_plan_r_v2_tail.py <R_OUT> <jobs> --bag <bag.pkl> --run-id <id> --verify <番号> <出力.json>
           （済んだ複製を 1 本だけ回し直して <出力.json> に書き、既にある複製と値を比べる。replicates/ には書かない）
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinned7 as W  # noqa: E402
import run_plan as RP  # noqa: E402

MARGIN = 3  # 本体の今の複製から、この数だけ先までは手を出さない（重い複製で追い越されないように）


def setup(out, bag_path):
    W.clean_muts()
    ch = RP.code_hash()
    cal = json.load(open(os.path.join(out, "calibration.json"), encoding="utf-8"))
    if cal.get("code_hash") != ch:
        sys.exit("較正のコードのハッシュが今回と違う")
    RP.gate_ok(out, RP.WR.B_R)
    bag, _, _ = RP.load_bag(bag_path)
    rows = [r for r in RP.plan() if r["base"] == RP.WR.B_R]
    return ch, cal, bag, {r["no"]: r for r in rows}, [r["no"] for r in rows]


def main_front(plan, order):
    """本体が今回している（か次に回す）複製の番号。"""
    keep, done = set(plan["kept"]), {int(n) for n in plan["seconds"]}
    done |= {f["no"] for f in plan.get("failed", [])}
    for n in order:
        if n in keep and n not in done:
            return n
    return None


def strip(R):
    return {k: v for k, v in R.items() if k not in ("seconds", "run_id")}


def main():
    a = sys.argv[1:]

    def opt(name, n=1):
        if name not in a:
            return None
        i = a.index(name)
        v = a[i + 1:i + 1 + n]
        del a[i:i + 1 + n]
        return v if n > 1 else v[0]
    bag_path, run_id = opt("--bag"), opt("--run-id")
    verify = opt("--verify", 2)
    out, jobs = a[0], int(a[1])
    ch, cal, bag, rows, order = setup(out, bag_path)
    rep_dir = os.path.join(out, "replicates")

    if verify:
        no, dst = int(verify[0]), verify[1]
        old = json.load(open(os.path.join(rep_dir, "%03d.json" % no), encoding="utf-8"))
        R = RP.run_one(rows[no], RP.lam_of(rows[no], cal), bag, jobs, keep_values=False)
        R.update(run_id=run_id, seed=RP.SEED, code_hash=ch)
        RP.write_json(R, dst)
        same = json.dumps(strip(R), sort_keys=True) == json.dumps(strip(old), sort_keys=True)
        print("verify %03d: %s（%.0f 秒）" % (no, "同じ値" if same else "値が違う", R["seconds"]["total"]), flush=True)
        sys.exit(0 if same else 3)

    pos = {n: i for i, n in enumerate(order)}
    while True:
        plan = json.load(open(os.path.join(out, "plan.json"), encoding="utf-8"))
        if plan.get("stopped") or plan.get("code_hash") != ch:
            sys.exit("plan.json が止まっているかコードのハッシュが違う。止める")
        front = main_front(plan, order)
        if front is None:
            print("本体が全部回した。止める", flush=True)
            return
        failed = {f["no"] for f in plan.get("failed", [])}
        cand = [n for n in sorted(plan["kept"], key=lambda n: -pos[n])
                if n not in failed and pos[n] > pos[front] + MARGIN
                and RP.lam_of(rows[n], cal) is not None
                and not os.path.exists(os.path.join(rep_dir, "%03d.json" % n))
                and not os.path.exists(os.path.join(rep_dir, "%03d.claim" % n))]
        if not cand:
            print("本体に追いついた（今の本体 %03d）。止める" % front, flush=True)
            return
        n = cand[0]
        try:
            fd = os.open(os.path.join(rep_dir, "%03d.claim" % n), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, run_id.encode())
            os.close(fd)
        except FileExistsError:
            continue
        r = rows[n]
        try:
            R = RP.run_one(r, RP.lam_of(r, cal), bag, jobs, keep_values=False)
        except Exception as e:  # 書かない（本体が後で回す）
            print("複製 %03d（%s）が落ちた（%s）。本体に任せる" % (n, r["group"], type(e).__name__), flush=True)
            continue
        R.update(run_id=run_id, seed=RP.SEED, code_hash=ch)
        p = os.path.join(rep_dir, "%03d.json" % n)
        if os.path.exists(p):
            print("複製 %03d は本体が先に書いた。こちらは捨てる" % n, flush=True)
            continue
        RP.write_json(R, p)
        print("複製 %03d（%s・後ろから）%.0f 秒" % (n, r["group"], R["seconds"]["total"]), flush=True)


if __name__ == "__main__":
    main()
