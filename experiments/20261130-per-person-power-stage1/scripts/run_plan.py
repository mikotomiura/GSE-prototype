"""複製の表・時間の規則・本計算（conditions.md D6・D7）と、E1 だけの帰無の門（P-PNULL・P-RNULL）。

使い方:
  python3 -I run_plan.py cal <土台 R|P> <out_dir> <jobs> [--bag PATH]
  python3 -I run_plan.py null-gate <土台> <out_dir> <jobs> [--bag PATH]
  python3 -I run_plan.py run <土台> <out_dir> <jobs> [--bag PATH] [--run-id ID]
  python3 -I run_plan.py report <out_dir_P> <out_dir_R> <summary_out> [--partial]
予算（240 時間）はコマンドラインで変えない（R3-8）。report は kept の複製が全部そろわなければ止める（--partial は逸脱）。
複製の値は run では要約も表示もしない（D7: 時間だけを見て削りを決める）。
R の out_dir は repo の外に置く（D0）。report は集計だけを repo に書く。
"""
import glob
import hashlib
import json
import math
import os
import pickle
import sys
import time
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oracle as OR  # noqa: E402
import pinned7 as W  # noqa: E402
import rep as RP  # noqa: E402
import summarize as SM  # noqa: E402
import writers as WR  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = WR.SEED
CORE = ("anchor.py", "base_p.py", "oracle.py", "pinned7.py", "rep.py", "run_plan.py", "summarize.py", "transform.py", "writers.py")
BASE = dict(R=WR.B_R, P=WR.B_P)
GATE_SEEDS = list(range(1000, 1100))
BUDGET_H = 240.0
ROBUST_FACTOR = 1.5


def code_hash():
    h = hashlib.sha256()
    for f in CORE:
        h.update(f.encode() + open(os.path.join(HERE, f), "rb").read())
    for p, v in sorted(W.hashes().items()):
        h.update((p + v).encode())
    return h.hexdigest()


# ---------------------------------------------------------------- 複製の表（D6）
def plan():
    rows = []

    def add(group, base, face, struct, shape, levels, seeds):
        for g in levels:
            for s in seeds:
                rows.append(dict(group=group, base=base, face=face, struct=struct, shape=shape, level=g, seed=s))
    LV = WR.LEVELS[1:]
    for b in (WR.B_R, WR.B_P):
        add("null", b, WR.F_NONE, WR.S_STABLE, 0, [0.0], range(25))
        add("map", b, WR.F_MIX, WR.S_STABLE, 0, LV, range(20))
    for f in (WR.F_SPEED, WR.F_CORR, WR.F_PAUSE):
        add("face", WR.B_R, f, WR.S_STABLE, 0, [3e-3, 1e-2, 3e-2], range(6))
    for s in (WR.S_FEW, WR.S_WOBBLE, WR.S_DRIFT05, WR.S_DRIFT09):
        add("time", WR.B_R, WR.F_MIX, s, 0, [1e-2, 3e-2], range(6))
    for b in (WR.B_R, WR.B_P):
        add("volume", b, WR.F_NONE, WR.S_VOLUME, 0, [0.0], range(15))
    add("robust_null", WR.B_P, WR.F_NONE, WR.S_STABLE, 1, [0.0], range(15))
    add("robust", WR.B_P, WR.F_MIX, WR.S_STABLE, 1, [1e-2, 3e-2], range(6))
    for i, r in enumerate(rows):
        r["no"] = i
    return rows


def cuts(rows):
    """D7 の削る順: (1) 漂い 0.5・(2) 面の 3e-3・(3) 頑健性（形 1）・(4) 主の地図の種 10〜19 と主の陰性対照の種 15〜24。"""
    c1 = {r["no"] for r in rows if r["struct"] == WR.S_DRIFT05}
    c2 = {r["no"] for r in rows if r["group"] == "face" and r["level"] == 3e-3}
    c3 = {r["no"] for r in rows if r["shape"] == 1}
    c4 = {r["no"] for r in rows if (r["group"] == "map" and r["seed"] >= 10) or (r["group"] == "null" and r["seed"] >= 15)}
    return [c1, c2, c3, c4]


def lam_of(row, cal):
    """段 0 は 0。面は自分の較正、時間の構造と頑健性は混ぜの較正（D2）。届かない段は None。"""
    if row["level"] == 0:
        return 0.0
    face = row["face"] if row["group"] == "face" else WR.F_MIX
    c = cal["cal"]["%d_%r" % (face, row["level"])]
    if not c["reach"]:
        return None
    return OR.lam_for(cal, face, row["level"])


# ---------------------------------------------------------------- 袋
def load_bag(path):
    """base_r.py が作った袋（repo の外）。返り値: (押下の列のリスト, 変換の前の記号の数のリスト, 袋の SHA-256)。"""
    if path is None:
        return None, None, None
    with open(path, "rb") as f:
        d = pickle.load(f)
    return d["presses"], d["rows"], d["sha256"]


# ---------------------------------------------------------------- 1 複製
def run_one(row, lam, bag, jobs, keep_values):
    t0 = time.time()
    sh = WR.SHAPES[row["shape"]]
    with ProcessPoolExecutor(jobs) as ex:
        writers, P, info, _ = WR.build(row, lam, bag=bag, ex=ex)
    t1 = time.time()
    eye = RP.run_eye(writers, P, WR.H_EVAL, sh["ks"], row, SEED)
    t2 = time.time()
    res, diag, sec = RP.run_pred(writers, P, WR.H_EVAL, sh["ks"], SEED, row["no"], jobs)
    planted = [bool(x > 0) for x in info["lams"][:P]]
    pred, values = {}, {}
    for k in sh["ks"]:
        pred[str(k)], values[str(k)] = RP.pred_cell(res, k, row["level"], planted)
    out = dict(rep=row, lam=lam, eye=eye, pred=pred, pool_full_diag=diag,
               info=dict(overlap=info["overlap"], planted_n=sum(planted),
                         train_symbols_median={str(k): pred[str(k)]["n_train_median"] for k in sh["ks"]},
                         len_delta_corr=WR.len_delta_corr(writers, info["delta"]),
                         writer_nonconv={str(k): int(sum(w.get("nonconv", {}).get(str(k), 0) for w in res)) for k in sh["ks"]}),
               seconds=dict(build=t1 - t0, eye=t2 - t1, pred=sec, total=time.time() - t0))
    if keep_values:  # 土台 P だけ（合成の書き手ごとの値・実データではない）
        out["values"] = values
        out["mw"] = info["mw"]
    return out


def write_json(obj, path):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f)
    os.replace(tmp, path)


def gate_ok(out, base):
    p = os.path.join(out, "null_gate.json")
    if not os.path.exists(p):
        sys.exit("帰無の門（P-%sNULL）の結果が無い（先に null-gate を回す）" % ("R" if base == WR.B_R else "P"))
    d = json.load(open(p, encoding="utf-8"))
    if d.get("code_hash") != code_hash() or not d.get("ok"):
        sys.exit("帰無の門が通っていないか、コードのハッシュが違う（D8: R なら止めて研究者に聞く）")


def apply_cuts(keep, done, cut_sets, applied, elapsed_h, est, budget):
    """D7: 見積もり（回した時間 ＋ まだ回していない kept の見積もり）が予算を超えるあいだ、削る順の次の段を、
    まだ回していない複製だけに当てる。返り値: (keep, applied)。純粋な関数（P-RULE で確かめる）。"""
    keep = set(keep)
    while applied < len(cut_sets) and elapsed_h + est(keep - done) > budget:
        keep -= (cut_sets[applied] - done)
        applied += 1
    return keep, applied


def run(base, out, jobs, bag_path, run_id, budget=BUDGET_H):
    """複製を回す（D7）。再開は plan.json を引き継ぐ（retried・failed・seconds・kept・cuts_applied）。
    予算で止まった plan（stopped = budget）は再開しない（主の解析として報告しない・変えるなら別の版）。"""
    b = BASE[base]
    bag, _, bag_sha = load_bag(bag_path) if b == WR.B_R else (None, None, None)
    if b == WR.B_R and bag is None:
        sys.exit("土台 R には --bag が要る")
    W.clean_muts()
    ch = code_hash()
    cal = json.load(open(os.path.join(out, "calibration.json"), encoding="utf-8"))
    if cal.get("code_hash") != ch:
        sys.exit("較正のコードのハッシュが今回と違う")
    gate_ok(out, b)
    os.makedirs(os.path.join(out, "replicates"), exist_ok=True)
    plan_p = os.path.join(out, "plan.json")
    old = json.load(open(plan_p, encoding="utf-8")) if os.path.exists(plan_p) else None
    if old is not None:
        if old.get("code_hash") != ch or old.get("seed") != SEED:
            sys.exit("plan.json のコードのハッシュか seed が今回と違う（消してからやり直す）")
        if old.get("stopped") == "budget":
            sys.exit("前の run は予算で止まった。この plan は再開しない（主の解析として報告しない）")
    rows = [r for r in plan() if r["base"] == b]
    rows_by = {r["no"]: r for r in rows}
    P = dict(run_id=run_id, base=base, seed=SEED, code_hash=ch, bag_sha256=bag_sha, budget_hours=budget, reused=[],
             unreachable=[], seconds={}, retried=[], failed=[], stopped=None, runs=[])
    if old is not None:
        for k in ("seconds", "retried", "failed", "runs", "kept", "cuts_applied", "estimate_hours_full", "first_seconds"):
            if k in old:
                P[k] = old[k]
    P["runs"] = P["runs"] + [run_id]
    lams = {}
    for r in rows:
        lams[r["no"]] = lam_of(r, cal)
        if r["level"] > 0 and lams[r["no"]] is None:
            P["unreachable"].append(r["no"])
    failed = {f["no"] for f in P["failed"]}

    def save():
        write_json(P, plan_p)

    def do(r):
        p = os.path.join(out, "replicates", "%03d.json" % r["no"])
        if r["no"] in failed:  # 2 回落ちた複製は欠けのまま（再開でも回し直さない）
            return 0.0
        if os.path.exists(p):
            o = json.load(open(p, encoding="utf-8"))
            if o.get("seed") != SEED or o.get("code_hash") != ch or o["rep"] != r:
                sys.exit("複製 %03d の seed・コードのハッシュ・行が今回と違う（消してからやり直す）" % r["no"])
            P["reused"].append(r["no"])
            P["seconds"][str(r["no"])] = o["seconds"]["total"]  # 既にある複製の時間も予算に数える
            return o["seconds"]["total"]
        try:
            R = run_one(r, lams[r["no"]], bag, jobs, keep_values=(b == WR.B_P))
        except Exception as e:  # 同じ鍵で 1 回だけ回し直す（D7）
            P["retried"].append(dict(no=r["no"], error=type(e).__name__))
            save()
            try:
                R = run_one(r, lams[r["no"]], bag, jobs, keep_values=(b == WR.B_P))
            except Exception as e2:  # 2 回落ちたら欠けとして記録して続ける
                P["failed"].append(dict(no=r["no"], error=type(e2).__name__))
                failed.add(r["no"])
                save()
                print("複製 %03d が 2 回落ちた（%s）。欠けとして続ける" % (r["no"], type(e2).__name__), flush=True)
                return 0.0
        R.update(run_id=run_id, seed=SEED, code_hash=ch)
        write_json(R, p)
        print("複製 %03d（%s）%.0f 秒" % (r["no"], r["group"], R["seconds"]["total"]), flush=True)
        P["seconds"][str(r["no"])] = R["seconds"]["total"]
        return R["seconds"]["total"]

    first = next(r for r in rows if r["group"] == "null" and r["seed"] == 0)
    t1 = do(first)
    if first["no"] in failed:
        sys.exit("見積もりの 1 本目が 2 回落ちた。止めて研究者に聞く")
    if "first_seconds" not in P or not P.get("first_seconds"):
        P["first_seconds"] = t1
    t1 = P["first_seconds"]
    est = lambda ks: sum(t1 * (ROBUST_FACTOR if rows_by[n]["shape"] == 1 else 1.0) for n in ks) / 3600  # noqa: E731
    cut_sets = cuts(rows)
    done = lambda: {int(n) for n in P["seconds"]} | failed  # noqa: E731
    elapsed = lambda: sum(P["seconds"].values()) / 3600  # noqa: E731
    if "kept" not in P:
        keep = {r["no"] for r in rows if r["no"] not in P["unreachable"]}
        P["estimate_hours_full"] = est(keep)
        keep, applied = apply_cuts(keep, done(), cut_sets, 0, elapsed(), est, budget)
        P.update(cuts_applied=applied, kept=sorted(keep))
    keep, applied = set(P["kept"]), P["cuts_applied"]
    P["estimate_hours"] = elapsed() + est(keep - done())
    save()
    print("見積もり %.1f 時間（削り %d 段）" % (P["estimate_hours"], applied), flush=True)
    if P["estimate_hours"] > budget:
        P["stopped"] = "budget"
        save()
        sys.exit("削りを全部当てても見積もりが %.1f 時間（予算 %.0f）。止める（研究者に聞く）" % (P["estimate_hours"], budget))
    for r in rows:
        if r["no"] not in keep:
            continue
        do(r)
        keep, applied = apply_cuts(keep, done(), cut_sets, applied, elapsed(), est, budget)
        P.update(kept=sorted(keep), cuts_applied=applied, estimate_hours=elapsed() + est(keep - done()))
        save()
        if elapsed() > budget:  # 削りを全部当てても回した時間が予算を超えた
            P["stopped"] = "budget"
            save()
            sys.exit("回した時間が予算 %.0f 時間を超えた。止める（この plan は主の解析として報告しない）" % budget)


# ---------------------------------------------------------------- 較正
def cal(base, out, jobs, bag_path):
    b = BASE[base]
    bag, bag_rows, bag_sha = load_bag(bag_path) if b == WR.B_R else (None, None, None)
    if b == WR.B_R and bag is None:
        sys.exit("土台 R には --bag が要る")
    W.clean_muts()
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    res = OR.run_cal(b, os.path.join(out, "calibration.json"), jobs, bag=bag, bag_rows=bag_rows, code_hash=code_hash())
    print("較正 %.0f 秒" % (time.time() - t0), flush=True)
    return res


# ---------------------------------------------------------------- E1 だけの帰無の門
def ks_pvalue(xs):
    """一様 [0, 1] への Kolmogorov–Smirnov の p（漸近・Stephens の補正）。scipy に依らない。"""
    x = sorted(xs)
    n = len(x)
    d = max(max((i + 1) / n - v, v - i / n) for i, v in enumerate(x))
    lam = (math.sqrt(n) + 0.12 + 0.11 / math.sqrt(n)) * d
    s = sum(2 * (-1) ** (j - 1) * math.exp(-2 * j * j * lam * lam) for j in range(1, 101))
    return min(1.0, max(0.0, s)), d


def null_gate(base, out, jobs, bag_path, seeds=GATE_SEEDS):
    b = BASE[base]
    bag, _, bag_sha = load_bag(bag_path) if b == WR.B_R else (None, None, None)
    if b == WR.B_R and bag is None:
        sys.exit("土台 R には --bag が要る")
    W.clean_muts()
    os.makedirs(out, exist_ok=True)
    sh = WR.SHAPES[0]
    ps = {str(k): [] for k in sh["ks"]}
    t0 = time.time()
    with ProcessPoolExecutor(jobs) as ex:
        for s in seeds:
            row = dict(group="gate", base=b, face=WR.F_NONE, struct=WR.S_STABLE, shape=0, level=0.0, seed=s)
            writers, P, _, _ = WR.build(row, 0.0, bag=bag, ex=ex)
            e = RP.run_eye(writers, P, WR.H_EVAL, sh["ks"], row, SEED)
            for k in ps:
                ps[k].append(e[k]["p"])
    res = dict(code_hash=code_hash(), seed=SEED, base=b, bag_sha256=bag_sha, seeds=[seeds[0], seeds[-1]], k={},
               seconds=time.time() - t0)
    ok = True
    for k, v in ps.items():
        frac = sum(p <= SM.P_EYE for p in v) / len(v)
        ksp, d = ks_pvalue(v)
        good = frac <= 0.10 and ksp >= 0.01
        ok = ok and good
        res["k"][k] = dict(frac_le_005=frac, ks_p=ksp, ks_d=d, ok=good)
    res["ok"] = ok
    write_json(res, os.path.join(out, "null_gate.json"))
    print("帰無の門: %s" % ("通った" if ok else "落ちた"), flush=True)
    return res


# ---------------------------------------------------------------- report（集計だけ）
def load_reps(out, partial=False):
    """kept の複製が全部そろわなければ止める（R3-3）。partial のときだけ、欠けた番号を返して続ける（逸脱）。"""
    pl = json.load(open(os.path.join(out, "plan.json"), encoding="utf-8"))
    if pl.get("stopped") == "budget" and not partial:
        sys.exit("この plan は予算で止まった（主の解析として報告しない）。--partial で逸脱として出す")
    failed = {f["no"] for f in pl.get("failed", [])}
    reps, missing = [], []
    for n in pl["kept"]:
        if n in failed:  # 2 回落ちた複製は欠けとして数える（分母は summary の n に出る・番号は plans に）
            continue
        p = os.path.join(out, "replicates", "%03d.json" % n)
        if not os.path.exists(p):
            missing.append(n)
            continue
        R = json.load(open(p, encoding="utf-8"))
        if R["code_hash"] != pl["code_hash"]:
            sys.exit("複製 %03d のコードのハッシュが plan と違う" % n)
        r = dict(R["rep"])
        r.update(eye=R["eye"], lam=R.get("lam"),
                 pred={k: dict(median=v["median"], share=v["share"], planted_median=(v.get("planted") or {}).get("median"))
                       for k, v in R["pred"].items()},
                 train_symbols=R["info"].get("train_symbols_median"), len_delta_corr=R["info"].get("len_delta_corr"),
                 overlap=R["info"].get("overlap"),
                 nonconv=sum(int(v.get("nonconv") or 0) for v in (R.get("pool_full_diag") or {}).values()),
                 writer_nonconv=R["info"].get("writer_nonconv"))
        reps.append(r)
    if missing and not partial:
        sys.exit("kept の複製が %d 本欠けている（%s）。そろえるか、--partial で逸脱として出す" % (len(missing), missing[:10]))
    return reps, pl, missing


def report(outs, dst, partial=False):
    reps, plans = [], {}
    for o in outs:
        if o and os.path.exists(os.path.join(o, "plan.json")):
            rs, pl, missing = load_reps(o, partial)
            reps += rs
            plans[pl["base"]] = dict(kept=len(pl["kept"]), unreachable=pl["unreachable"], cuts_applied=pl["cuts_applied"],
                                     estimate_hours=pl["estimate_hours"], bag_sha256=pl.get("bag_sha256"),
                                     missing=missing, retried=pl.get("retried", []), failed=pl.get("failed", []),
                                     stopped=pl.get("stopped"), runs=pl.get("runs", []))
            cp = os.path.join(o, "calibration.json")  # λ・g_cal・区間・符号ごとの g（集計だけ・書き手ごとの値は持たない）
            if os.path.exists(cp):
                plans[pl["base"]]["calibration"] = {k: v for k, v in json.load(open(cp, encoding="utf-8")).items()
                                                    if k in ("cal", "struct", "n_writers", "code_hash")}
    S = SM.summarize(reps)
    S["plans"] = plans
    ap = os.path.join(os.path.dirname(os.path.abspath(dst)), "anchor.json")  # λ の目安（書き手の間の標準偏差だけ・D3）
    S["anchor"] = json.load(open(ap, encoding="utf-8")) if os.path.exists(ap) else None
    write_json(S, dst)


def main():
    a = sys.argv[1:]

    def opt(name, default=None, conv=str):
        if name in a:
            i = a.index(name)
            v = conv(a[i + 1])
            del a[i:i + 2]
            return v
        return default
    bag = opt("--bag")
    run_id = opt("--run-id")
    partial = "--partial" in a
    if partial:
        a.remove("--partial")
    cmd = a[0]
    if cmd == "cal":
        cal(a[1], a[2], int(a[3]), bag)
    elif cmd == "null-gate":
        null_gate(a[1], a[2], int(a[3]), bag)
    elif cmd == "run":
        run(a[1], a[2], int(a[3]), bag, run_id)
    elif cmd == "report":
        report([a[1], a[2]], a[3], partial)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
