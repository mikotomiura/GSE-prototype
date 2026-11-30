"""λ の目安（conditions.md D3 の「目安」・記述だけ・判定に使わない）。Mac か HP Z2 だけで回す（実データ）。

使い方: python3 -I anchor.py <bag.pkl（repo の外）> <out.json> <metadata.csv>...
袋の書き手（取り置きでない）ごとに、3 つの面に当たる量を出し、書き手の間の標準偏差だけを出力する:
  速さ: 2 秒未満の間隔の対数の中央値・直し: 削除の連なりの数 ÷ 押下の数 の対数・休止: 2 秒以上の間隔の対数の平均。
5 セッション以上の書き手だけを使う。書き手の ID・書き手ごとの値・セッションの数の分布は出さない。
"""
import csv
import hashlib
import json
import math
import os
import pickle
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinned7 as W  # noqa: E402
import transform as TR  # noqa: E402

MIN_SESSIONS = 5


def gaps(pr):
    """押下の間の間隔（頭の間隔は含めない。R の頭は課題を読む時間なので・変換の d とは頭の扱いが違う）。"""
    return [b[0] - a[0] for a, b in zip(pr, pr[1:])]


def writer_stats(prs):
    """書き手 1 人のセッションの列から 3 つの量（速さ・直し・休止）。量が無ければ None。oracle.py も使う。"""
    g = [x for pr in prs for x in gaps(pr)]
    short = [x for x in g if 0 < x < TR.PAUSE_MS]
    long_ = [x for x in g if x >= TR.PAUSE_MS]
    n_press = sum(len(pr) for pr in prs)
    n_runs = sum(len(TR.runs(pr)) for pr in prs)
    return (math.log(statistics.median(short)) if short else None,
            math.log(n_runs / n_press) if n_runs and n_press else None,
            statistics.fmean(math.log(x) for x in long_) if long_ else None)


def main():
    bag_p, out = sys.argv[1:3]
    metas = sys.argv[3:]
    d = pickle.load(open(bag_p, "rb"))
    table = {r["session_id"]: r for r in csv.DictReader(open(W.CSV, encoding="utf-8")) if r["in_analysis"] == "1"}
    sids = sorted(table)  # base_r.py と同じ並び（袋の押下の列の順）
    if len(sids) != len(d["presses"]):
        sys.exit("袋の件数がキットの表と合わない")
    sid2w = {}
    for p in metas:
        for r in csv.DictReader(open(p, encoding="utf-8")):
            sid2w[r["session_id"]] = r["worker_id"]
    by_w = {}
    for s, pr in zip(sids, d["presses"]):
        by_w.setdefault(sid2w[s], []).append(pr)
    sp, co, pa = [], [], []
    for prs in by_w.values():
        if len(prs) < MIN_SESSIONS:
            continue
        a, c, p = writer_stats(prs)
        for lst, v in ((sp, a), (co, c), (pa, p)):
            if v is not None:
                lst.append(v)
    sd = lambda xs: statistics.stdev(xs) if len(xs) >= 2 else None  # noqa: E731
    here = os.path.dirname(os.path.abspath(__file__))
    res = dict(bag_sha256=d["sha256"], min_sessions=MIN_SESSIONS,
               n_writers=dict(speed=len(sp), corr=len(co), pause=len(pa)),
               sd_between=dict(speed=sd(sp), corr=sd(co), pause=sd(pa)),
               code_sha256=hashlib.sha256(open(os.path.join(here, "anchor.py"), "rb").read()).hexdigest())
    with open(out + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(res, f, indent=1)
    os.replace(out + ".tmp", out)
    print(json.dumps(res))


if __name__ == "__main__":
    main()
