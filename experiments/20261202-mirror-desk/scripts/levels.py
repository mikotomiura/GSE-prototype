"""M1: 段の境（conditions.md M1・判断 10）。

公開データの、打鍵のある窓の打鍵の数の分布を、窓の長さごとに等しい割合で切る。
書き手を等しく、2 つのデータを等しく重みづける。結果は results/levels.json と、
src-tauri/src/analysis/handmark/mirror/levels.rs（生成・凍結）。

使い方: python levels.py <klicke_work> <cs1_work> <results_dir> <levels_rs>
"""
import glob
import json
import math
import os
import sys
from collections import defaultdict

WINDOWS = (500, 2000)
MAX_BITS = 4
R_MAX_MILLI = 14_000  # 等幅の仮の値（比べ用）


def window_counts(keys, intervals, w):
    """観測の区間に全部が入る、W の倍数の格子の窓の打鍵の数（c >= 1 だけ）。"""
    ts = sorted(k[0] for k in keys)
    out = []
    import bisect
    for a, b in intervals:
        s = -(-a // w) * w
        while s + w <= b:
            i = bisect.bisect_left(ts, s)
            j = bisect.bisect_left(ts, s + w)
            c = j - i
            if c >= 1:
                out.append(c)
            s += w
    return out


def writer_hists(dataset, work):
    """{w: [ {c: 割合} for 書き手 ]}。"""
    per_writer = defaultdict(lambda: defaultdict(list))  # writer -> w -> counts
    if dataset == "klicke":
        for p in sorted(glob.glob(os.path.join(work, "w*.json"))):
            d = json.load(open(p))
            wid = os.path.basename(p)
            for w in WINDOWS:
                per_writer[wid][w] += window_counts(d["keys"], d["observed_intervals"], w)
    else:
        units = json.load(open(os.path.join(work, "units.json")))
        for p in sorted(glob.glob(os.path.join(work, "u*.json"))):
            uid = os.path.basename(p)[1:-5]
            if uid not in units:
                continue
            d = json.load(open(p))
            for w in WINDOWS:
                per_writer[units[uid]][w] += window_counts(d["keys"], d["blocks"], w)
    out = {}
    for w in WINDOWS:
        hs = []
        for wid, byw in per_writer.items():
            cs = byw[w]
            if not cs:
                continue
            h = defaultdict(float)
            for c in cs:
                h[c] += 1.0 / len(cs)
            hs.append(h)
        out[w] = hs
    return out, len(per_writer)


def mix(hs):
    m = defaultdict(float)
    for h in hs:
        for c, p in h.items():
            m[c] += p / len(hs)
    return m


def thresholds(pmf, levels):
    cs = sorted(pmf)
    cum, F = 0.0, []
    for c in cs:
        cum += pmf[c]
        F.append((c, cum))
    taus = []
    for j in range(1, levels - 1):
        q = j / (levels - 1)
        taus.append(next(c for c, f in F if f >= q - 1e-12))
    return taus


def max_entropy_thresholds(pmf, levels):
    """逸脱 1（notes.md）: 打鍵のある窓の数の分布を、連続する L−1 個までの組に切り、記号の分布の
    エントロピーを最大にする境（離散の分布で分位の境が重なる問題への対処）。同点は小さい境を採る。"""
    cs = sorted(pmf)
    ps = [pmf[c] for c in cs]
    n, g = len(cs), levels - 1
    pre = [0.0]
    for x in ps:
        pre.append(pre[-1] + x)

    def h(i, j):  # 組 cs[i:j]
        q = pre[j] - pre[i]
        return -q * math.log2(q) if q > 0 else 0.0

    NEG = -1e18
    best = [[NEG] * (n + 1) for _ in range(g + 1)]
    arg = [[-1] * (n + 1) for _ in range(g + 1)]
    best[0][0] = 0.0
    for k in range(1, g + 1):
        for j in range(1, n + 1):
            for i in range(k - 1, j):
                if best[k - 1][i] == NEG:
                    continue
                v = best[k - 1][i] + h(i, j)
                if v > best[k][j] + 1e-15:
                    best[k][j], arg[k][j] = v, i
    k = max(range(1, min(g, n) + 1), key=lambda kk: (best[kk][n], -kk))
    cuts, j = [], n
    while k > 0:
        i = arg[k][j]
        cuts.append(j)
        j, k = i, k - 1
    cuts = sorted(cuts)[:-1]  # 最後の組の終わりは境ではない
    taus = [cs[c - 1] for c in cuts]
    # L−2 個にそろえる（足りない分は最大の数で埋める: その上の段には届かない）
    while len(taus) < levels - 2:
        taus.append(cs[-1])
    return taus


def symbol(c, taus):
    return 0 if c == 0 else 1 + sum(1 for t in taus if c > t)


def equal_width_symbol(c, bits, w):
    levels = 1 << bits
    if levels == 1 or c == 0:
        return 0
    r = c * 1_000_000 // w
    return 1 + min(levels - 2, r * (levels - 1) // R_MAX_MILLI)


def entropy(p):
    return -sum(v * math.log2(v) for v in p if v > 0)


def main():
    kl, cs, res_dir, rs_path = sys.argv[1:5]
    hk, nk = writer_hists("klicke", kl)
    hc, nc = writer_hists("cs1", cs)
    result = {"writers": {"klicke": nk, "cs1": nc}, "levels": {}}
    rs_thr, rs_rate = {}, {}
    for w in WINDOWS:
        pmf = defaultdict(float)
        for part in (mix(hk[w]), mix(hc[w])):
            for c, p in part.items():
                pmf[c] += 0.5 * p
        result["levels"][str(w)] = {"windows_writers": {"klicke": len(hk[w]), "cs1": len(hc[w])},
                                    "count_quantiles": {}}
        cs_sorted = sorted(pmf)
        cum = 0.0
        for c in cs_sorted:
            cum += pmf[c]
            for q in (0.5, 0.9, 0.99):
                key = f"q{int(q*100)}"
                if key not in result["levels"][str(w)]["count_quantiles"] and cum >= q:
                    result["levels"][str(w)]["count_quantiles"][key] = c
        for b in range(0, MAX_BITS + 1):
            L = 1 << b
            taus_q = thresholds(pmf, L) if L >= 3 else []
            taus = max_entropy_thresholds(pmf, L) if L >= 3 else []
            share_q = [0.0] * L
            for c, p in pmf.items():
                if b > 0:
                    share_q[symbol(c, taus_q)] += p
            share = [0.0] * L
            share_eq = [0.0] * L
            num = [0.0] * L
            for c, p in pmf.items():
                if b == 0:
                    continue
                v = symbol(c, taus)
                share[v] += p
                num[v] += p * c * 1000.0 / w
                share_eq[equal_width_symbol(c, b, w)] += p
            rates = [0.0] * L
            for v in range(1, L):
                rates[v] = num[v] / share[v] if share[v] > 0 else rates[v - 1]
            result["levels"][str(w)][f"b{b}"] = {
                "taus": taus,
                "taus_quantile_rule": taus_q,
                "entropy_bits_quantile_rule": round(entropy(share_q), 4),
                "share_nonempty": [round(x, 6) for x in share],
                "rate_per_s": [round(x, 6) for x in rates],
                "entropy_bits_nonempty": round(entropy(share), 4),
                "entropy_bits_equal_width": round(entropy(share_eq), 4),
                "levels_used": sum(1 for x in share[1:] if x > 0) + (1 if b > 0 else 0),
            }
            rs_thr[(w, b)] = taus
            rs_rate[(w, b)] = rates
    os.makedirs(res_dir, exist_ok=True)
    with open(os.path.join(res_dir, "levels.json"), "w") as f:
        json.dump(result, f, ensure_ascii=False, indent=1, sort_keys=True)
    write_rs(rs_path, rs_thr, rs_rate, result["writers"])


def write_rs(path, thr, rate, writers):
    """境だけを生成する（描画の速さは段の順位から・逸脱 2）。代表の速さは results/levels.json に残す。"""
    lines = [
        "//! 鏡の段の境（生成・手で直さない）。",
        "//!",
        "//! 生成: `experiments/20261202-mirror-desk/scripts/levels.py`（conditions.md M1・判断 10・notes.md の逸脱 1）。",
        "//! 公開データ（KLiCKe・CS1 2019 年版）の、打鍵のある窓の打鍵の数の分布を、窓の長さごとに",
        "//! 記号の分布のエントロピーが最大になるよう切った（連続する組・離散の分布で分位の境が重なるため）。",
        f"//! 書き手: KLiCKe {writers['klicke']}・CS1 {writers['cs1']}（書き手を等しく、2 つのデータを等しく重みづけ）。",
        "//! 上限の証明は値域（2^b 未満）しか使わないので、この表に依らない。",
        "",
        "/// 境 τ（窓の打鍵の数）。記号は c = 0 なら 0、c ≥ 1 なら 1 + #{j : c > τ_j}。",
        "/// 添字は [窓（0 = 0.5 秒・1 = 2 秒）][b]。b ごとに 2^b − 2 個（b ≤ 1 は空）。",
        "pub const THRESHOLDS: [[&[u32]; 5]; 2] = [",
    ]
    for w in WINDOWS:
        row = ", ".join("&[" + ", ".join(str(t) for t in thr[(w, b)]) + "]" for b in range(MAX_BITS + 1))
        lines.append(f"    [{row}],")
    lines += ["];", ""]
    with open(path, "w") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    main()
