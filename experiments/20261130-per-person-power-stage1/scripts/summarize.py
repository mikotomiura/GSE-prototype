"""読みの形（conditions.md D8）。複製の要約（物差しごとの値）から DR・FA・FA_vol・L80・分かれる領域を出す。

入力の 1 複製の要約: dict(base, face, struct, shape, level, seed, eye={k: dict(p)}, pred={k: dict(median, share)})。
予測の検出は D の ten.detected（中央値 > U・良い側 ≥ 0.8）、U は同じ土台・同じ形・同じ k の陰性対照の種 0〜4 の中央値の最大。
変異: x9 U を陰性対照 15 種すべてから作る。
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinned7 as W  # noqa: E402

MUT = set()
U_SEEDS = list(range(5))
FA_SEEDS = list(range(5, 15))
P_EYE = 0.05
DR_MIN = 0.8
FA_MAX = 0.1
LEVELS = [1e-3, 3e-3, 1e-2, 3e-2]
F_NONE, F_MIX = 0, 4
S_STABLE, S_VOLUME = 0, 5


# ---------------------------------------------------------------- 区間
def _binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def clopper_pearson(k, n, a=0.05):
    if n == 0:
        return (None, None)

    def solve(f, lo=0.0, hi=1.0):
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if f(mid):
                hi = mid
            else:
                lo = mid
        return 0.5 * (lo + hi)
    lo = 0.0 if k == 0 else solve(lambda p: 1 - _binom_cdf(k - 1, n, p) >= a / 2)
    hi = 1.0 if k == n else solve(lambda p: _binom_cdf(k, n, p) <= a / 2)
    return (lo, hi)


def rate(flags):
    k, n = sum(bool(x) for x in flags), len(flags)
    lo, hi = clopper_pearson(k, n)
    return dict(k=k, n=n, rate=(k / n) if n else None, ci95=[lo, hi])


# ---------------------------------------------------------------- 検出
def eye_det(c):
    return c["p"] <= P_EYE


def pred_det(c, U):
    return W.TEN.detected(dict(median=c["median"], share=c["share"]), U)


def null_of(reps, base, shape):
    return [r for r in reps if r["base"] == base and r["shape"] == shape and r["face"] == F_NONE
            and r["struct"] == S_STABLE and r["level"] == 0.0]


def U_of(nulls, k):
    use = nulls if "x9" in MUT else [r for r in nulls if r["seed"] in U_SEEDS]
    if not use:
        return None
    return max(r["pred"][k]["median"] for r in use)


def l80(dr_by_level):
    """dr_by_level: {段: DR}（回した段だけ）。ten.rule の L80 と同じ作り。"""
    ran = [g for g in LEVELS if g in dr_by_level]
    return next((g for i, g in enumerate(ran) if all(dr_by_level[h] >= DR_MIN for h in ran[i:])), None)


def groups(reps):
    """(土台, 面, 構造, 形) ごとの段 > 0 の複製。"""
    out = {}
    for r in reps:
        if r["level"] > 0:
            out.setdefault((r["base"], r["face"], r["struct"], r["shape"]), []).append(r)
    return out


def summarize(reps):
    ks = sorted({k for r in reps for k in r["eye"]}, key=int)
    res = dict(null={}, volume={}, groups={}, divergence={})
    Us = {}
    for base in sorted({r["base"] for r in reps}):
        for shape in sorted({r["shape"] for r in reps if r["base"] == base}):
            nl = null_of(reps, base, shape)
            if not nl:
                continue
            for k in ks:
                if not all(k in r["eye"] for r in nl):
                    continue
                U = U_of(nl, k)
                Us[(base, shape, k)] = U
                fa_set = [r for r in nl if r["seed"] in FA_SEEDS]
                res["null"]["%d_%d_%s" % (base, shape, k)] = dict(
                    U=U, eye_FA=rate([eye_det(r["eye"][k]) for r in fa_set]),
                    pred_FA=rate([pred_det(r["pred"][k], U) for r in fa_set]),
                    eye_FA_all15=rate([eye_det(r["eye"][k]) for r in nl]),
                    eye_p=sorted(r["eye"][k]["p"] for r in nl), pred_median=sorted(r["pred"][k]["median"] for r in nl))
                vol = [r for r in reps if r["base"] == base and r["shape"] == shape and r["struct"] == S_VOLUME]
                if vol:
                    res["volume"]["%d_%d_%s" % (base, shape, k)] = dict(
                        eye_FA_vol=rate([eye_det(r["eye"][k]) for r in vol]),
                        pred_FA_vol=rate([pred_det(r["pred"][k], U) for r in vol]))
    for (base, face, struct, shape), rs in sorted(groups(reps).items()):
        for k in ks:
            if (base, shape, k) not in Us or not all(k in r["eye"] for r in rs):
                continue
            U = Us[(base, shape, k)]
            lv = {}
            for g in LEVELS:
                cs = [r for r in rs if r["level"] == g]
                if not cs:
                    continue
                lv[g] = dict(eye=rate([eye_det(r["eye"][k]) for r in cs]), pred=rate([pred_det(r["pred"][k], U) for r in cs]),
                             eye_p_median=sorted(r["eye"][k]["p"] for r in cs)[len(cs) // 2],
                             pred_median_mean=sum(r["pred"][k]["median"] for r in cs) / len(cs))
            key = "%d_%d_%d_%d_%s" % (base, face, struct, shape, k)
            res["groups"][key] = dict(levels={repr(g): v for g, v in lv.items()},
                                      L80_eye=l80({g: v["eye"]["rate"] for g, v in lv.items()}),
                                      L80_pred=l80({g: v["pred"]["rate"] for g, v in lv.items()}))
            if face == F_MIX and struct == S_STABLE and shape == 0:  # 分かれる領域は主の地図だけ（D8）
                res["divergence"][key] = divergence(lv, res["null"]["%d_%d_%s" % (base, shape, k)],
                                                    res["volume"].get("%d_%d_%s" % (base, shape, k)))
    return res


def divergence(lv, null, vol):
    """主の地図の 1 つの（土台・形・k）の段ごとの分かれ（D8）。検出した側の FA と FA_vol が 0.1 以下のときだけ数える。"""
    out = {}
    for g, v in lv.items():
        e, p = v["eye"]["rate"] >= DR_MIN, v["pred"]["rate"] >= DR_MIN
        kind = "both" if e and p else "eye_only" if e else "pred_only" if p else "neither"
        side = "eye" if kind == "eye_only" else "pred" if kind == "pred_only" else None
        counted = True
        why = None
        if side is not None:
            fa = null[side + "_FA"]["rate"]
            fv = vol[side + "_FA_vol"]["rate"] if vol else None
            if fa is None or fv is None:
                counted, why = False, "%s の偽陽性率か量の帰無が無い" % side
            elif fa > FA_MAX or fv > FA_MAX:
                counted, why = False, "%s の偽陽性率が 0.1 を超える" % side
        out[repr(g)] = dict(kind=kind, counted=counted, why=why)
    return out
