"""M3〜M6 の集計（conditions.md）。入力は segments.py と gse-mirror-desk の出力（repo の外）。

使い方: python analyze.py <work_dir> <results_dir> <seed>
出力: results/m3_ceiling.json・m4_model.json・m5_matching.json・m6_writer.json
"""
import json
import os
import sys
from collections import defaultdict

import numpy as np

FULL = 0.6
# 500 ms の遅れ: 2 枚の面と観測者の数える窓は同じ格子で、遅れは両方に同じなので相殺する（M4 の観測者は遅れを知っている）
CONDS = [(b, w) for b in range(5) for w in (500, 2000)]
SIGMA_T = (0, 150, 300)
SIGMA_V = (0.0, 0.5, 1.0, 2.0)
N_MATCH = (3, 100, 10000)
N_WRITER = (3, 30)
MATCH_TARGETS = 2000


def load_jsonl(p):
    with open(p) as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def load(work):
    seg = {d["id"]: d for d in load_jsonl(os.path.join(work, "seg10.jsonl"))}
    seg.update({d["id"]: d for d in load_jsonl(os.path.join(work, "seg62.jsonl"))})
    st = {}
    for name in ("states10.jsonl", "states62.jsonl"):
        for d in load_jsonl(os.path.join(work, name)):
            st[(d["id"], d["b"], d["w"])] = tuple(d["v"])
    return seg, st


def writer_mean(values_by_writer):
    ms = [float(np.mean(v)) for v in values_by_writer.values() if v]
    return float(np.mean(ms)) if ms else float("nan")


def m3(pairs, st):
    out = {}
    for b, w in CONDS:
        eq = defaultdict(list)
        for a, r, wr in pairs:
            eq[wr].append(1.0 if st[(a, b, w)] == st[(r, b, w)] else 0.0)
        p = writer_mean(eq)
        out[f"b{b}_w{w}"] = {"p_identical": round(p, 6), "ceiling": round(1 - 0.5 * p, 6),
                             "windows": 10_000 // w}
    return {"pairs": len(pairs), "writers": len({x[2] for x in pairs}), "by_condition": out}


def counts(offsets, w, n, jitter, rng):
    t = np.asarray(offsets, dtype=float)
    if jitter > 0 and len(t):
        t = t + rng.normal(0, jitter, size=len(t))
    k = np.floor(t / w).astype(int)
    k = k[(k >= 0) & (k < n)]
    return np.bincount(k, minlength=n).astype(float)


def corr(x, y):
    sx, sy = x.std(), y.std()
    if sx == 0 or sy == 0:
        return 0.0
    return float(((x - x.mean()) * (y - y.mean())).mean() / (sx * sy))


def m4(pairs, seg, st, rng):
    out = {}
    for b, w in CONDS:
        L = 1 << b
        delta = FULL / (L - 1) if L >= 3 else FULL
        n = 10_000 // w
        for s_t in SIGMA_T:
            for s_v in SIGMA_V:
                acc = defaultdict(list)
                for a, r, wr in pairs:
                    c = counts(seg[a]["offsets"], w, n, s_t, rng)
                    spd = lambda v: np.asarray(v, dtype=float) * (FULL / max(1, L - 1))
                    ul = spd(st[(a, b, w)]) + rng.normal(0, s_v * delta, size=n)
                    ur = spd(st[(r, b, w)]) + rng.normal(0, s_v * delta, size=n)
                    cl, cr = corr(c, ul), corr(c, ur)
                    acc[wr].append(1.0 if cl > cr else 0.5 if cl == cr else 0.0)
                out[f"b{b}_w{w}_st{s_t}_sv{s_v}"] = round(writer_mean(acc), 6)
    return {"pairs": len(pairs), "accuracy": out,
            "note": "今の面を選んだ割合（書き手を等しく）。雑音は組と条件ごとに 1 回。"}


def match_success(codes, writers, n_cand, targets, rng):
    """的ごとに、候補（的 + 別の書き手の異なる区間 n_cand−1 個・非復元）で同じ符号の数を数え、
    1/一致の数の平均。別の書き手の区間が足りなければ止める。"""
    m = len(codes)
    per_writer = np.bincount(writers)
    succ = []
    for t in targets:
        avail = m - int(per_writer[writers[t]])
        if avail < n_cand - 1:
            raise SystemExit(f"候補が足りない: 別の書き手の区間 {avail} < {n_cand - 1}")
        extra = int(per_writer[writers[t]])
        draw = rng.choice(m, size=min(m, n_cand - 1 + extra), replace=False)
        others = draw[writers[draw] != writers[t]][: n_cand - 1]
        ties = int((codes[others] == codes[t]).sum())
        succ.append(1.0 / (1 + ties))
    return float(np.mean(succ))


def encode(seqs):
    """列そのものを辞書の鍵にして番号を振る（ハッシュの衝突を一致と取り違えない）。"""
    table = {}
    return np.array([table.setdefault(s, len(table)) for s in seqs], dtype=np.int64)


def m5(index, seg, st, rng):
    out = {}
    ids10 = [sid for w in sorted(index["klicke10"], key=int) for sid in index["klicke10"][w]]
    wr10 = np.array([int(sid[1:].split("_")[0]) for sid in ids10])
    if len(ids10) < MATCH_TARGETS:
        raise SystemExit(f"10 秒の区間が足りない: {len(ids10)} < {MATCH_TARGETS}")
    targets = rng.choice(len(ids10), size=MATCH_TARGETS, replace=False)
    qty = encode([len(seg[s]["offsets"]) for s in ids10])
    res = {}
    for b, w in CONDS:
        codes = encode([st[(s, b, w)] for s in ids10])
        d = 10_000 // w
        for n in N_MATCH:
            res[f"b{b}_w{w}_N{n}"] = {
                "success": round(match_success(codes, wr10, n, targets, rng), 6),
                "bound": min(1.0, 2.0 ** (b * d) / n),
            }
    for n in N_MATCH:
        res[f"quantity_N{n}"] = {"success": round(match_success(qty, wr10, n, targets, rng), 6),
                                 "chance": 1.0 / n}
    out["trial_10s"] = {"segments": len(ids10), "writers": int(len(set(wr10))), "targets": MATCH_TARGETS,
                        "by": res}
    ids62 = [sid for w in sorted(index["klicke62"], key=int) for sid in index["klicke62"][w]]
    wr62 = np.array([int(sid[4:].split("_")[0]) for sid in ids62])
    if len(ids62) < MATCH_TARGETS:
        raise SystemExit(f"60 秒の観測が足りない: {len(ids62)} < {MATCH_TARGETS}")
    t62 = rng.choice(len(ids62), size=MATCH_TARGETS, replace=False)
    codes = encode([st[(s, 2, 2000)] for s in ids62])
    qty62 = encode([len(seg[s]["offsets"]) for s in ids62])
    res62 = {}
    for n in N_MATCH:
        res62[f"N{n}"] = {"success": round(match_success(codes, wr62, n, t62, rng), 6),
                          "bound": min(1.0, 2.0 ** (2 * 31) / n),
                          "quantity_success": round(match_success(qty62, wr62, n, t62, rng), 6),
                          "chance": 1.0 / n}
    out["always_on_60s"] = {"segments": len(ids62), "targets": MATCH_TARGETS, "windows": 31, "by": res62}
    return out


def sym_features(v, L):
    v = np.asarray(v)
    h = np.bincount(v, minlength=L).astype(float)
    tr = np.zeros((L, L))
    for a, b in zip(v[:-1], v[1:]):
        tr[a, b] += 1
    f = np.concatenate([h / max(1, h.sum()), (tr / max(1, tr.sum())).ravel()])
    return f


def qty_features(offs, length):
    t = np.asarray(offs, dtype=float)
    if len(t) < 2:
        return np.array([len(t), 0.0, 0.0, 0.0, float(length)])
    iki = np.diff(t)
    q1, q3 = np.percentile(iki, [25, 75])
    return np.array([len(t), float(np.median(iki)), float(q3 - q1), float((iki > 2000).mean()), float(iki.max())])


def nearest(f, cents):
    """余弦が最大の候補の添字（同点は全部）。"""
    sims = []
    for c in cents:
        na, nb = np.linalg.norm(f), np.linalg.norm(c)
        sims.append(float(f @ c / (na * nb)) if na > 0 and nb > 0 else 0.0)
    m = max(sims)
    return [i for i, s in enumerate(sims) if s >= m - 1e-12]


def m6(index, seg, st, rng):
    eligible = {}
    for wr, byu in index["cs1_62"].items():
        us = {u: ids for u, ids in byu.items() if len(ids) >= 3}
        if len(us) >= 2:
            eligible[wr] = us
    writers = sorted(eligible, key=int)
    if len(writers) < max(N_WRITER):
        raise SystemExit(f"書き手が足りない: {len(writers)} < {max(N_WRITER)}")
    out = {"writers": len(writers), "by": {}}
    rawq = {sid: qty_features(seg[sid]["offsets"], seg[sid]["len_ms"])
            for wr in writers for u in eligible[wr] for sid in eligible[wr][u]}
    # 量の特徴の標準化は、試す課題の観測を除いた残り（学習の観測）だけで決める（conditions.md M6）
    Q = np.array([rawq[sid] for wr in writers for u in eligible[wr] for sid in eligible[wr][u]])
    q_sum, q_sq, q_n = Q.sum(axis=0), (Q ** 2).sum(axis=0), len(Q)

    def qty_transform(wr, u):
        ids = eligible[wr][u]
        U = np.array([rawq[s] for s in ids])
        n = q_n - len(ids)
        mu = (q_sum - U.sum(axis=0)) / n
        var = (q_sq - (U ** 2).sum(axis=0)) / n - mu ** 2
        sd = np.sqrt(np.maximum(var, 0.0))
        sd[sd == 0] = 1.0
        return lambda x: (x - mu) / sd

    def evaluate(feat, transform):
        unit_sum = {wr: {u: np.sum([feat[s] for s in ids], axis=0) for u, ids in eligible[wr].items()}
                    for wr in writers}
        unit_n = {wr: {u: len(ids) for u, ids in eligible[wr].items()} for wr in writers}
        full = {wr: sum(unit_sum[wr].values()) / sum(unit_n[wr].values()) for wr in writers}
        res = {}
        for n in N_WRITER:
            acc = defaultdict(list)
            for wi, wr in enumerate(writers):
                for u, ids in eligible[wr].items():
                    f = transform(wr, u)
                    rest_n = sum(unit_n[wr].values()) - unit_n[wr][u]
                    own = (sum(unit_sum[wr].values()) - unit_sum[wr][u]) / rest_n
                    for sid in ids:
                        others = [writers[i] for i in rng.choice(
                            [i for i in range(len(writers)) if i != wi], size=n - 1, replace=False)]
                        # 重心は生の特徴の平均。標準化は線形なので、重心を写せば標準化した観測の平均と同じ
                        cents = [f(own)] + [f(full[o]) for o in others]
                        top = nearest(f(feat[sid]), cents)
                        acc[wr].append((1.0 / len(top)) if 0 in top else 0.0)
            res[f"N{n}"] = round(writer_mean(acc), 6)
        return res

    ident = lambda wr, u: (lambda x: x)
    for b, w in CONDS:
        L = 1 << b
        feat = {sid: sym_features(st[(sid, b, w)], L)
                for wr in writers for u in eligible[wr] for sid in eligible[wr][u]}
        d = 62_000 // w  # 途中から 60 秒 = 前の窓を含む
        r = evaluate(feat, ident)
        out["by"][f"b{b}_w{w}"] = {f"accuracy_N{n}": r[f"N{n}"] for n in N_WRITER}
        out["by"][f"b{b}_w{w}"].update({f"bound_N{n}": min(1.0, 2.0 ** (b * d) / n) for n in N_WRITER})
    rq = evaluate(rawq, qty_transform)
    out["quantity"] = {f"accuracy_N{n}": rq[f"N{n}"] for n in N_WRITER}
    out["chance"] = {f"N{n}": 1.0 / n for n in N_WRITER}
    out["note"] = "60 秒の観測（途中から・31 窓）。1 つの課題を抜いて重心を作る。量の標準化は抜いた課題を除いて決める。書き手を等しく平均。"
    return out


def main():
    work, res_dir, seed = sys.argv[1], sys.argv[2], int(sys.argv[3])
    seg, st = load(work)
    pairs = json.load(open(os.path.join(work, "pairs.json")))
    index = json.load(open(os.path.join(work, "index.json")))
    os.makedirs(res_dir, exist_ok=True)
    steps = [("m3_ceiling", lambda r: m3(pairs, st)),
             ("m4_model", lambda r: m4(pairs, seg, st, r)),
             ("m5_matching", lambda r: m5(index, seg, st, r)),
             ("m6_writer", lambda r: m6(index, seg, st, r))]
    only = os.environ.get("ONLY")
    for k, (name, fn) in enumerate(steps):
        if only and name not in only.split(","):
            continue
        rng = np.random.default_rng([seed, k])
        res = fn(rng)
        with open(os.path.join(res_dir, f"{name}.json"), "w") as f:
            json.dump(res, f, ensure_ascii=False, indent=1, sort_keys=True)
        print(name, "done", flush=True)


if __name__ == "__main__":
    main()
