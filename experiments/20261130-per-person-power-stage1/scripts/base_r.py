"""土台 R の袋を作る（conditions.md D0・D1・V1 の P-RBAG）。Mac か HP Z2 だけで回す（実データ）。

使い方:
  python3 -I base_r.py <coauthor.zip> <holdout.json> <out_bag.pkl（repo の外）> <out_info.json> <metadata.csv>...
袋: キットのハッシュの表で in_analysis = 1 のセッション（取り置きの書き手は表に無い）。メタデータの worker_id で、
取り置きの書き手が 1 人も入っていないことを照らす。各セッションを t0 = 0 に移した押下の列にし、キットの記号が表の
sha256_symbols と全件一致することを照らす。標準出力と out_info.json には件数と SHA-256 と真偽だけを出す（ID は出さない）。
"""
import csv
import hashlib
import json
import os
import pickle
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinned7 as W  # noqa: E402


def outside_repo(p):
    rp = os.path.realpath(p)
    return not (rp + os.sep).startswith(W.REPO + os.sep)


def sym_sha(rows):
    return hashlib.sha256(",".join(str(r[3]) for r in rows).encode("utf-8")).hexdigest()


def main():
    czip, hold_p, out_bag, out_info = sys.argv[1:5]
    metas = sys.argv[5:]
    if not outside_repo(out_bag):
        sys.exit("袋は repo の外に置く（D0）")
    table = {r["session_id"]: r for r in csv.DictReader(open(W.CSV, encoding="utf-8")) if r["in_analysis"] == "1"}
    sid2w = {}
    for p in metas:
        for r in csv.DictReader(open(p, encoding="utf-8")):
            sid2w[r["session_id"]] = r["worker_id"]
    hold = set(json.load(open(hold_p, encoding="utf-8"))["coauthor"])
    sids = sorted(table)
    missing_meta = sum(1 for s in sids if s not in sid2w)
    n_hold = sum(1 for s in sids if sid2w.get(s) in hold)
    if missing_meta or n_hold:
        sys.exit("袋の照らしが外れた: メタデータに無いセッション %d 件・取り置きの書き手のセッション %d 件" % (missing_meta, n_hold))
    presses, rows_n, bad = [], [], 0
    h = hashlib.sha256()
    with zipfile.ZipFile(czip) as z:
        by_sid = {os.path.basename(m)[:-len(".jsonl")]: m for m in z.namelist() if m.endswith(".jsonl")}
        for s in sids:
            recs = [json.loads(line) for line in z.read(by_sid[s]).decode("utf-8").splitlines() if line.strip()]
            t0, pr = W.CA.presses_from_rows(recs)
            pr0 = [(int(t) - t0, c) for t, c in pr]
            rows = W.SZ.symbolize(0, pr0, W.CONST)
            if sym_sha(rows) != table[s]["sha256_symbols"] or len(rows) != int(table[s]["n_rows"]):
                bad += 1
            presses.append(pr0)
            rows_n.append(len(rows))
            h.update((json.dumps([0, pr0], separators=(",", ":")) + "\n").encode("utf-8"))
    info = dict(n_sessions=len(sids), mismatched=bad, holdout_writers_in_bag=n_hold, sha256=h.hexdigest(),
                sids_sha256=hashlib.sha256("\n".join(sids).encode("utf-8")).hexdigest(),
                rows_total=sum(rows_n), ok=(bad == 0 and n_hold == 0))
    if not info["ok"]:
        print(json.dumps(info))
        sys.exit("P-RBAG が落ちた（記号の不一致 %d 件）" % bad)
    with open(out_bag + ".tmp", "wb") as f:
        pickle.dump(dict(presses=presses, rows=rows_n, sha256=info["sha256"]), f)
    os.replace(out_bag + ".tmp", out_bag)
    with open(out_info, "w", encoding="utf-8", newline="\n") as f:
        json.dump(info, f, indent=1)
    print(json.dumps(info))


if __name__ == "__main__":
    main()
