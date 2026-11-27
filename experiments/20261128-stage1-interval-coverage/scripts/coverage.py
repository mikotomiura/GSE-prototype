"""H1〜H3（判断 69 の形）の区間の被覆と判定の割合を合成で出す（conditions.md 第 1 版）。

使い方:
  python3 -I coverage.py --selftest
  python3 -I coverage.py <seed> <out_dir> [n_sim] [workers]
判定は解析の judge.py、生成は pooled.py の gen_person を読み込む。記録を読まない。
"""
import json
import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.join(HERE, "..", "..")
sys.path.insert(0, os.path.join(EXP, "20261127-stage1-analysis", "scripts"))
sys.path.insert(0, os.path.join(EXP, "20261127-stage1-required-stuck-rate", "scripts"))
sys.path.insert(0, os.path.join(EXP, "20261103-mhd-dryrun-v2", "scripts"))
import judge as jg  # noqa: E402
import pooled as pl  # noqa: E402
import required_rate as v1  # noqa: E402

CONFIGS = {"all_full": [1.0, 1.0, 1.0], "mixed": [1.0, 0.5, 0.5], "all_half": [0.5, 0.5, 0.5]}
HETS = {"common": 0.0, "varies": 0.5}
PIS = [0.05, 0.10, 0.20, 0.30]
AUCS = [0.5, 0.7, 0.8]
MIN_POINT = 100
GH_X, GH_W = np.polynomial.hermite_e.hermegauss(60)   # 標準正規の数値積分


def e_sig(logit_p):
    """E_u[sigmoid(logit_p + u)]、u ~ N(0, σ_d²)。"""
    return float(np.sum(GH_W * v1.sigmoid(logit_p + pl.SD_DAY * GH_X)) / np.sum(GH_W))


def truths(pi, b, scales):
    h1 = [e_sig(pl.logit(pi) + bi) for bi in b]
    p2 = min(2 * pi, 0.5)
    d = [e_sig(pl.logit(p2) + bi) - e_sig(pl.logit(pi) + bi) for bi in b]
    l1, l2 = v1.PER_DAY["c1"], v1.PER_DAY["c2"]
    w = [sc * l1 * l2 / (l1 + l2) for sc in scales]
    return h1, float(np.dot(w, d) / np.sum(w))


def one_set(rng, pi, scales, het):
    b = rng.normal(0, het, len(scales)) if het > 0 else np.zeros(len(scales))
    people = [pl.gen_person(rng, pi, sc, bi) for sc, bi in zip(scales, b)]
    h1_true, h2_true_double = truths(pi, b, scales)
    out = {}
    # H1: 人ごと
    h1 = []
    for p, tv in zip(people, h1_true):
        M = jg.day_weights(rng, [p["nd"]])
        r = jg.judge_h1(M, p["c0_s"], p["c0_n"])
        h1.append((r, tv))
    out["h1"] = h1
    out["h1_read"] = jg.read_h1([r["verdict"] for r, _ in h1])
    nds = [p["nd"] for p in people]
    cat = lambda k: np.concatenate([p[k] for p in people])  # noqa: E731
    M = jg.day_weights(rng, nds)
    out["h2_null"] = (jg.judge_diff(M, cat("c1_s"), cat("c1_n"), cat("c2_s"), cat("c2_n"), nds), 0.0)
    out["h2_double"] = (jg.judge_diff(M, cat("c1_s"), cat("c1_n"), cat("c2_sd"), cat("c2_n"), nds), h2_true_double)
    off, days, ys, zs, who = 0, [], [], [], []
    for i, p in enumerate(people):
        days.append(p["h3_day"] + off)
        ys.append(p["h3_y"])
        zs.append(p["h3_z"])
        who.append(np.full(len(p["h3_y"]), i, int))
        off += p["nd"]
    day, y, z, who = (np.concatenate(x) for x in (days, ys, zs, who))
    for a in AUCS:
        sc = z + pl.dlt(a) * y
        # 人の効果を詰まりの率と同じ向きに足す（率の高い人ほど手がかりも高い）と、まとめた AUC が動く
        sc = sc + np.repeat(b, [len(p["h3_y"]) for p in people]) * (het > 0)
        out[f"h3_{a}"] = (jg.judge_auc(M, day, y.astype(int), sc, who), a)
    return out


KEYS = ["h1", "h2_null", "h2_double"] + [f"h3_{a}" for a in AUCS]


def tally(acc, key, r, tv):
    a = acc.setdefault(key, {"n": 0, "support": 0, "refute": 0, "undecidable": 0, "with_ci": 0, "covered": 0,
                             "wrong": 0})
    a["n"] += 1
    a[r["verdict"]] += 1
    if r.get("lo") is not None and r.get("hi") is not None:
        a["with_ci"] += 1
        a["covered"] += int(r["lo"] <= tv <= r["hi"])
    if key == "h1" and tv < jg.P_STAR and r["verdict"] == jg.REFUTE:
        a["wrong"] += 1
    if key == "h2_null" and r["verdict"] == jg.SUPPORT:
        a["wrong"] += 1
    if key == "h2_double" and tv >= jg.H2_REFUTE and r["verdict"] == jg.REFUTE:
        a["wrong"] += 1
    if key == "h3_0.5" and r["verdict"] == jg.REFUTE:
        a["wrong"] += 1
    if key == "h3_0.8" and r["verdict"] == jg.SUPPORT:
        a["wrong"] += 1


def run_point(args):
    seed, idx, cfg, het, pi, n_sim = args
    rng = np.random.default_rng([seed, idx])
    acc, reads = {}, {}
    for _ in range(n_sim):
        r = one_set(rng, pi, CONFIGS[cfg], HETS[het])
        for res, tv in r["h1"]:
            tally(acc, "h1", res, tv)
        for k in KEYS[1:]:
            tally(acc, k, *r[k])
        reads[r["h1_read"]] = reads.get(r["h1_read"], 0) + 1
    return {"config": cfg, "het": het, "pi": pi, "acc": acc, "h1_read": reads}


def summarize(rows):
    summ = {}
    for k in KEYS:
        cov = [(r["acc"][k]["covered"] / r["acc"][k]["with_ci"], r) for r in rows
               if r["acc"][k]["with_ci"] >= MIN_POINT]
        few = sum(1 for r in rows if r["acc"][k]["with_ci"] < MIN_POINT)
        summ[k] = {"min": min(c for c, _ in cov) if cov else None, "max": max(c for c, _ in cov) if cov else None,
                   "points_used": len(cov), "points_few": few}
        if cov:
            summ[k]["outside_band"] = bool(summ[k]["min"] < 0.90 or summ[k]["max"] > 0.98)
    return summ


LAB = {"h1": "H1（人ごと）", "h2_null": "H2 差なし", "h2_double": "H2 C2 が 2 倍",
       **{f"h3_{a}": f"H3 人の中の AUC {a}" for a in AUCS}}


def run(seed, out, n_sim, workers):
    jobs, idx = [], 0
    for cfg in CONFIGS:
        for het in HETS:
            for pi in PIS:
                jobs.append((seed, idx, cfg, het, pi, n_sim))
                idx += 1
    with ProcessPoolExecutor(max_workers=workers) as ex:
        rows = list(ex.map(run_point, jobs))
    summ = summarize(rows)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "coverage.json"), "w") as fh:
        json.dump({"seed": seed, "n_sim": n_sim, "R": jg.R, "rows": rows, "summary": summ}, fh, indent=1)
    with open(os.path.join(out, "coverage.md"), "w") as fh:
        fh.write(f"# H1〜H3 の区間の被覆と判定の割合（第 1 版・各点 {n_sim} 組・seed {seed}）\n\n")
        fh.write(f"被覆は区間を出した組の中の割合。最小・最大は区間を出した組が {MIN_POINT} 以上の点だけで取る。\n\n")
        fh.write("| 判定 | 被覆の最小 | 最大 | 使った点 | 少ない点 | 帯の外 |\n|---|---|---|---|---|---|\n")
        for k in KEYS:
            s = summ[k]
            f = (lambda v: "—" if v is None else f"{v:.3f}")
            fh.write(f"| {LAB[k]} | {f(s['min'])} | {f(s['max'])} | {s['points_used']} | {s['points_few']} | "
                     f"{'はい' if s.get('outside_band') else 'いいえ' if s['min'] is not None else '—'} |\n")
        fh.write("\n## 点ごと（区間を出した組 / 被覆 / 支持・反証・判定不能 / 誤った判定）\n\n")
        for k in KEYS:
            fh.write(f"### {LAB[k]}\n\n| 回答の数 | 人の間 | π | 区間あり | 被覆 | 支持 | 反証 | 判定不能 | 誤り |\n")
            fh.write("|---|---|---|---|---|---|---|---|---|\n")
            for r in rows:
                a = r["acc"][k]
                cv = f"{a['covered'] / a['with_ci']:.3f}" if a["with_ci"] else "—"
                fh.write(f"| {pl.CLAB.get(r['config'], r['config'])} | {pl.HLAB.get(r['het'], r['het'])} | {r['pi']:g} | "
                         f"{a['with_ci']} | {cv} | {a['support'] / a['n']:.2f} | {a['refute'] / a['n']:.2f} | "
                         f"{a['undecidable'] / a['n']:.2f} | {a['wrong'] / a['n']:.3f} |\n")
            fh.write("\n")
        fh.write("## H1 の読み（3 名）\n\n| 回答の数 | 人の間 | π | 再現 | 一部 | 再現しない | 判定不能 |\n|---|---|---|---|---|---|---|\n")
        for r in rows:
            n = sum(r["h1_read"].values())
            g = lambda x: r["h1_read"].get(x, 0) / n  # noqa: E731
            fh.write(f"| {pl.CLAB.get(r['config'], r['config'])} | {pl.HLAB.get(r['het'], r['het'])} | {r['pi']:g} | "
                     f"{g(jg.REPLICATED):.2f} | {g(jg.PARTIAL):.2f} | {g(jg.NOT_REPLICATED):.2f} | {g(jg.UNDET):.2f} |\n")


def selftest():
    # 数値積分: σ_d 0 の極限ではなく、0.5 で sigmoid の平均は中央に寄る
    assert abs(e_sig(0.0) - 0.5) < 1e-12 and e_sig(pl.logit(0.1)) > 0.1
    h1, d = truths(0.1, np.zeros(3), [1.0, 1.0, 1.0])
    assert all(abs(x - h1[0]) < 1e-12 for x in h1) and d > 0
    r = one_set(np.random.default_rng(1), 0.2, CONFIGS["mixed"], 0.5)
    assert len(r["h1"]) == 3 and all(k in r for k in KEYS[1:])
    acc = {}
    tally(acc, "h2_null", {"verdict": jg.SUPPORT, "lo": 0.01, "hi": 0.2}, 0.0)
    assert acc["h2_null"]["wrong"] == 1 and acc["h2_null"]["covered"] == 0
    tally(acc, "h2_null", {"verdict": jg.UNDET, "lo": -0.1, "hi": 0.2}, 0.0)
    assert acc["h2_null"]["covered"] == 1 and acc["h2_null"]["with_ci"] == 2
    rows = [{"acc": {k: {"with_ci": 150, "covered": 140} for k in KEYS}},
            {"acc": {k: {"with_ci": 50, "covered": 10} for k in KEYS}}]
    s = summarize(rows)
    assert s["h1"]["points_used"] == 1 and s["h1"]["points_few"] == 1 and abs(s["h1"]["min"] - 140 / 150) < 1e-12
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    else:
        run(int(sys.argv[1]), sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 300,
            int(sys.argv[4]) if len(sys.argv) > 4 else 8)
