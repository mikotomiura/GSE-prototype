"""土台 P（隠れた書きのモードのパラメトリック・conditions.md D1）。合成だけで決めた値。実データの値は使わない。

押下ごとに: 間隔（休止か否か → 長さ）→ カテゴリ → 次のモード の順に、同じ乱数の流れから引く。
"""
import bisect
import math

import numpy as np

CATS = ("alphabetic", "space", "punctuation", "sentence_punctuation", "enter", "backspace")
PI = ((0.81, 0.15, 0.01, 0.03, 0.00, 0.00),
      (0.74, 0.15, 0.02, 0.05, 0.02, 0.02),
      (0.15, 0.03, 0.00, 0.00, 0.00, 0.82))
MED_MS = (240.0, 450.0, 200.0)
SIG = (0.25, 0.50, 0.30)
P_PAUSE = (0.015, 0.12, 0.12)
PAUSE_MED_MS, PAUSE_SIG = 2500.0, 1.0
Q = ((0.960, 0.025, 0.015),
     (0.120, 0.840, 0.040),
     (0.120, 0.050, 0.830))
L_RANGE = (600, 700)

_CPI = [np.cumsum(r).tolist() for r in PI]
_CQ = [np.cumsum(r).tolist() for r in Q]
_MU = [math.log(m) for m in MED_MS]
_PMU = math.log(PAUSE_MED_MS)


def _pick(c, u):
    i = bisect.bisect_right(c, u)
    return i if i < len(c) else len(c) - 1


def session(rng, L_s):
    """1 セッション（L_s 秒）の押下の列。t0 = 0。時刻が 1000 · L_s を超えた押下で止める（入れない）。"""
    end = 1000 * int(L_s)
    t, m, out = 0, 0, []
    while True:
        if rng.random() < P_PAUSE[m]:
            d = 2000 + int(round(math.exp(_PMU + PAUSE_SIG * rng.standard_normal())))
        else:
            d = int(round(math.exp(_MU[m] + SIG[m] * rng.standard_normal())))
            d = max(1, min(d, 1999))
        t += d
        if t > end:
            return out
        out.append((t, CATS[_pick(_CPI[m], rng.random())]))
        m = _pick(_CQ[m], rng.random())


def draw_L(rng):
    return int(rng.integers(L_RANGE[0], L_RANGE[1] + 1))


# ---------------------------------------------------------------- 記号の門（P-CENTER）
def typing_features(pr, W):
    """打鍵の tick（直前の押下から 2 秒未満・f1 > 0）の 5 つの特徴量。tick は同じ時刻の押下より先に処理する。
    W はキットの symbolizer（window_features と定数）。"""
    c = W.CONST
    feat_cats = set(c["key_categories"]["feature"])
    dels = set(c["key_categories"]["deletion"])
    evs = W.SZ.with_releases(pr, c["synthetic_release_ms"])
    buf, out = [], []
    last_press = None
    T = c["tick_ms"]
    i = 0
    end = evs[-1][0] if evs else 0
    while T <= end:
        while i < len(evs) and evs[i][0] < T:
            t, isp, cat = evs[i]
            if cat in feat_cats:
                if len(buf) >= c["buffer_capacity_events"]:
                    buf.pop(0)
                buf.append((t, isp, cat in dels))
                if isp:
                    last_press = t
            i += 1
        if last_press is not None and T - last_press < c["pause_threshold_ms"]:
            f = W.SZ.window_features(buf, c)
            if f.f1 > 0:
                out.append((f.f1, f.f3, f.f4, f.f5, f.f6))
        T += c["tick_ms"]
    return out


def center_stats(rng, W, n=200):
    """P-CENTER の量: f1・f4・f5 の中央値、f3・f6 の平均、記号の割合。"""
    feats, syms = [], []
    for _ in range(n):
        pr = session(rng, draw_L(rng))
        feats += typing_features(pr, W)
        syms += [r[3] for r in W.SZ.symbolize(0, pr, W.CONST)]
    F = np.array(feats, dtype=float)
    cnt = np.bincount(np.array(syms, dtype=np.int64), minlength=26)
    share = cnt / cnt.sum()
    return dict(f1_median=float(np.median(F[:, 0])), f3_mean=float(F[:, 1].mean()), f4_median=float(np.median(F[:, 2])),
                f5_median=float(np.median(F[:, 3])), f6_mean=float(F[:, 4].mean()), n_ticks=len(F),
                n_symbols_ge_0001=int((share >= 0.001).sum()), max_share=float(share.max()),
                share=share.round(6).tolist())


def center_ok(st, beta):
    pairs = [("f1_median", "f1"), ("f3_mean", "f3"), ("f4_median", "f4"), ("f5_median", "f5"), ("f6_mean", "f6")]
    feat_ok = {k: bool(0.5 * beta[b] <= st[k] <= 2.0 * beta[b]) for k, b in pairs}
    return dict(feat_ok=feat_ok, symbols_ok=st["n_symbols_ge_0001"] >= 8, max_ok=st["max_share"] <= 0.6,
                ok=all(feat_ok.values()) and st["n_symbols_ge_0001"] >= 8 and st["max_share"] <= 0.6)
