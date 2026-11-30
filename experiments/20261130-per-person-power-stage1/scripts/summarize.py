"""読みの形（conditions.md D8）。複製の要約（物差しごとの値）から DR・FA・FA_vol・L80・分かれる領域を出す。

入力の 1 複製の要約: dict(base, face, struct, shape, level, seed, eye={k: dict(p)}, pred={k: dict(median, share)})。
予測の検出は D の ten.detected（中央値 > U・良い側 ≥ 0.8）、U は同じ土台・同じ形・同じ k の陰性対照のうち番号の大きい 5 種の
中央値の最大（地図の種と土台を共有しない・D8）。FA は陰性対照の残りの種。
変異: x9 U を陰性対照 15 種すべてから作る。
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pinned7 as W  # noqa: E402

MUT = set()
N_U = 5  # U と副の閾値は陰性対照のうち番号の大きい 5 種（主は 20〜24・削った後と頑健性は 10〜14）。FA は残り
P_EYE = 0.05
DR_MIN = 0.8
DR_OTHER_MAX = 0.5  # 分かれる領域: 片方 ≥ 0.8 かつもう片方 ≤ 0.5（その間は「境い目」）
FA_MAX = 0.1
LEVELS = [1e-3, 3e-3, 1e-2, 3e-2]
F_NONE, F_MIX = 0, 4
B_R = 0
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
    r = (k / n) if n else None
    # MCSE は DR が 0 か 1 のときは出さない（区間だけ・D8）
    return dict(k=k, n=n, rate=r, ci95=[lo, hi], mcse=math.sqrt(r * (1 - r) / n) if n and 0 < k < n else None)


def median(xs):
    s = sorted(xs)
    n = len(s)
    if n == 0:
        return None
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


# ---------------------------------------------------------------- 検出
def eye_det(c):
    return c["p"] <= P_EYE


def eye_det_matched(c, Ue):
    """同じ順位の較正の副の読み: E1 を予測の中央値の条件と同じ作りで読む（U の種の p の最小より小さければ検出・
    交換可能なら上限 1/6。予測の良い側の条件は課さないので、偽陽性の水準をそろえたことにはならない）。"""
    return Ue is not None and c["p"] < Ue


def pred_det(c, U):
    return W.TEN.detected(dict(median=c["median"], share=c["share"]), U)


def null_of(reps, base, shape):
    return [r for r in reps if r["base"] == base and r["shape"] == shape and r["face"] == F_NONE
            and r["struct"] == S_STABLE and r["level"] == 0.0]


def u_seeds(nulls):
    return set(sorted({r["seed"] for r in nulls})[-N_U:])


def U_of(nulls, k):
    use = nulls if "x9" in MUT else [r for r in nulls if r["seed"] in u_seeds(nulls)]
    if not use:
        return None
    return max(r["pred"][k]["median"] for r in use)


def Ue_of(nulls, k):
    use = nulls if "x9" in MUT else [r for r in nulls if r["seed"] in u_seeds(nulls)]
    if not use:
        return None
    return min(r["eye"][k]["p"] for r in use)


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
    res = dict(null={}, volume={}, groups={}, divergence={}, divergence_matched={})
    Us = {}
    for base in sorted({r["base"] for r in reps}):
        for shape in sorted({r["shape"] for r in reps if r["base"] == base}):
            nl = null_of(reps, base, shape)
            if not nl:
                continue
            for k in ks:
                if not all(k in r["eye"] for r in nl):
                    continue
                U, Ue = U_of(nl, k), Ue_of(nl, k)
                Us[(base, shape, k)] = (U, Ue)
                us = u_seeds(nl)
                fa_set = [r for r in nl if r["seed"] not in us]
                res["null"]["%d_%d_%s" % (base, shape, k)] = dict(
                    U=U, Ue=Ue, U_seeds=sorted(us), eye_FA=rate([eye_det(r["eye"][k]) for r in fa_set]),
                    pred_FA=rate([pred_det(r["pred"][k], U) for r in fa_set]),
                    eye_m_FA=rate([eye_det_matched(r["eye"][k], Ue) for r in fa_set]),
                    eye_p=sorted(r["eye"][k]["p"] for r in nl), pred_median=sorted(r["pred"][k]["median"] for r in nl))
                vol = [r for r in reps if r["base"] == base and r["shape"] == shape and r["struct"] == S_VOLUME]
                if vol:
                    res["volume"]["%d_%d_%s" % (base, shape, k)] = dict(
                        eye_FA_vol=rate([eye_det(r["eye"][k]) for r in vol]),
                        pred_FA_vol=rate([pred_det(r["pred"][k], U) for r in vol]),
                        eye_m_FA_vol=rate([eye_det_matched(r["eye"][k], Ue) for r in vol]))
    for (base, face, struct, shape), rs in sorted(groups(reps).items()):
        for k in ks:
            if (base, shape, k) not in Us or not all(k in r["eye"] for r in rs):
                continue
            U, Ue = Us[(base, shape, k)]
            lv = {}
            for g in LEVELS:
                cs = [r for r in rs if r["level"] == g]
                if not cs:
                    continue
                pm = [r["pred"][k]["median"] for r in cs]
                lv[g] = dict(eye=rate([eye_det(r["eye"][k]) for r in cs]), pred=rate([pred_det(r["pred"][k], U) for r in cs]),
                             eye_m=rate([eye_det_matched(r["eye"][k], Ue) for r in cs]),
                             eye_p_median=median([r["eye"][k]["p"] for r in cs]),
                             pred_median_mean=mean(pm), pred_median_range=[min(pm), max(pm)],
                             planted_pred_median_mean=mean([r["pred"][k].get("planted_median") for r in cs]),
                             lam=mean([r.get("lam") for r in cs]),
                             train_symbols_median_mean=mean([(r.get("train_symbols") or {}).get(k) for r in cs]),
                             len_delta_corr_mean=[mean([(r.get("len_delta_corr") or [None] * 3)[c] for r in cs])
                                                  for c in range(3)],
                             overlap_pair_share_mean=mean([(r.get("overlap") or {}).get("pair_share") for r in cs]),
                             overlap_max_uses_max=max([(r.get("overlap") or {}).get("max_uses", 0) for r in cs]),
                             pool_nonconv_mean=mean([r.get("nonconv") for r in cs]),
                             writer_nonconv_mean=mean([(r.get("writer_nonconv") or {}).get(k) for r in cs]))
            key = "%d_%d_%d_%d_%s" % (base, face, struct, shape, k)
            res["groups"][key] = dict(levels={repr(g): v for g, v in lv.items()},
                                      L80_eye=l80({g: v["eye"]["rate"] for g, v in lv.items()}),
                                      L80_pred=l80({g: v["pred"]["rate"] for g, v in lv.items()}),
                                      L80_eye_m=l80({g: v["eye_m"]["rate"] for g, v in lv.items()}))
            if face == F_MIX and struct == S_STABLE and shape == 0:  # 分かれる領域は主の地図だけ（D8）
                nk = "%d_%d_%s" % (base, shape, k)
                vgate = res["volume"].get(nk) if base != B_R else None  # R の FA_vol は門に使わない（D8）
                res["divergence"][key] = divergence(lv, res["null"][nk], vgate, "eye", use_vol=(base != B_R))
                res["divergence_matched"][key] = divergence(lv, res["null"][nk], vgate, "eye_m", use_vol=(base != B_R))
    return res


def divergence(lv, null, vol, eye_key="eye", use_vol=True):
    """主の地図の 1 つの（土台・形・k）の段ごとの分かれ（D8）。
    見分けだけ: 見分けの DR ≥ 0.8 かつ予測の DR ≤ 0.5（予測だけはその逆）。片方 ≥ 0.8 でもう片方が 0.5 を超え 0.8 未満は
    「境い目」。検出した側の FA と FA_vol（土台 R は FA だけ）が 0.1 以下のときだけ数える。「両方」と「境い目」は数えを
    変えず、超えた側に印を付ける（flags）。eye_key = "eye_m" は同じ順位の較正の副の読み。"""
    out = {}
    for g, v in lv.items():
        er, pr_ = v[eye_key]["rate"], v["pred"]["rate"]
        e, p = er >= DR_MIN, pr_ >= DR_MIN
        if e and p:
            kind = "both"
        elif e:
            kind = "eye_only" if pr_ <= DR_OTHER_MAX else "border_eye"
        elif p:
            kind = "pred_only" if er <= DR_OTHER_MAX else "border_pred"
        else:
            kind = "neither"
        def over(sd):
            fa = null[sd + "_FA"]["rate"]
            fv = (vol[sd + "_FA_vol"]["rate"] if vol else None) if use_vol else 0.0
            if fa is None or fv is None:
                return "%s の偽陽性率か量の帰無が無い" % sd
            if fa > FA_MAX or fv > FA_MAX:
                return "%s の偽陽性率が 0.1 を超える" % sd
            return None
        side = eye_key if kind == "eye_only" else "pred" if kind == "pred_only" else None
        counted, why = True, None
        if side is not None:
            why = over(side)
            counted = why is None
        flags = {sd: over(sd) for sd in (eye_key, "pred")} if kind in ("both", "border_eye", "border_pred") else {}
        out[repr(g)] = dict(kind=kind, counted=counted, why=why, flags={k: v for k, v in flags.items() if v},
                            FA=dict(eye=null[eye_key + "_FA"], pred=null["pred_FA"]))
    return out
