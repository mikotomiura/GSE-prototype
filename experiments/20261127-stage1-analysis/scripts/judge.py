"""段 1 の判定の関数（事前登録 docs/preregistration-stage1.md の H1〜H3・S1-A3・S1-A7・S1-D3）。

解析（analyze.py）と被覆の模擬（experiments/20261128-stage1-interval-coverage/）はここだけを使う。値は事前登録の本文の値で、引数で替えない
（替えるのは格子・感度の記述のときだけで、その呼び方は analyze.py に固定する）。
記録を読まない。入力は日ごとの件数と、申告ごとの (日, 類, 手がかり) の配列だけ。
"""
import math
import os

import numpy as np

# 変異（check_mutations.py だけが設定する）
MUTATE = os.environ.get("S1_ANALYSIS_MUTATE") or None

Z = 1.959963984540054
R = 500                 # 再標本の回数（S1-E5）
MIN_OK = 100            # 収束した（使える）再標本がこれ未満なら区間を出さない（S1-E5）
P_STAR = 0.5            # S1-C1
H2_REFUTE = 0.10        # S1-C2
H3_LO, H3_HI = 0.30, 0.70   # S1-C3（δ = 0.20）
H2_FLOOR_TOTAL = 10     # S1-C2（判断 64）
H2_FLOOR_EACH = 5       # S1-C2（判断 65）
H3_FLOOR = 10           # S1-C3（判断 64）
H1_FLOOR = 30           # S1-C1（判断 69）: C0 の中の使える回答が 30 件未満なら判定不能（S1-E4 の 30 と同じ数）
# S1-E5 の被覆の注記（判断 69・experiments/20261128-stage1-interval-coverage/ の結果・帯 [0.90, 0.98] の外）
COVERAGE_NOTE = {"H1": (0.877, 0.956), "H2": (0.900, 0.993), "H3": (0.877, 0.973)}
H1_SUPPORT_NOTE = "詰まりの申告が少なく出る計器では、低い申告の率と区別できない"   # S1-C1（判断 69）: 支持に必ず添える
MIN_POOL = 2            # 前期を終えた人が 2 名未満なら H2・H3 は判定不能（判断 65）
A7_MIN_N = 20           # S1-A7: 20 件以上ある層の間の差
A7_GAP = 0.20
Q2_THR, Q1_THR = 2, 4   # S1-A3 の主（判断 62）
GRID = [(q2, q1) for q2 in (1, 2, 3) for q1 in (4, 5)]   # S1-A3 の閾値の格子（判断 63）
H4B_HALF = 0.5          # S1-D3

SUPPORT, REFUTE, UNDET = "support", "refute", "undecidable"

# 回答の類（ADR-055・S1-A3）。知らない類は止める
CATEGORIES = ("stuck", "deliberating", "external_material", "conversation", "away", "working", "cannot_answer")
NONSTUCK_ALWAYS = ("external_material", "conversation", "away")
MISSING = "missing"


# ---------------------------------------------------------------- S1-A3 の詰まりの定義
def stuck_class(cat, q1, q2, q2_thr=Q2_THR, q1_thr=Q1_THR):
    """1 = 詰まり・0 = 詰まりでない・None = 回答不能（どちらにも数えない）・MISSING = 欠測（分母に入れない）。

    (i) Q3 が stuck、(ii) working かつ Q2 ≤ q2_thr、(iii) deliberating かつ Q1 ≥ q1_thr（判断 62）。
    作業で Q2 が無い・熟考で Q1 が無いものは欠測。作業は Q2 があれば Q1 が無くても決まり、
    熟考は Q1 があれば Q2 が無くても決まる（ADR-057 補訂 2 の順）。
    """
    if cat not in CATEGORIES:
        raise ValueError("知らない回答の類")
    if cat == "stuck":
        return 1
    if cat == "cannot_answer":
        return None
    if cat in NONSTUCK_ALWAYS:
        return 0
    if cat == "working":
        if q2 is None:
            return MISSING
        thr = q2_thr + 1 if MUTATE == "q2thr" else q2_thr
        return 1 if q2 <= thr else 0
    # deliberating
    if q1 is None:
        return 0 if MUTATE == "delibmissing" else MISSING
    return 1 if q1 >= q1_thr else 0


def stuck_class_d38(cat, q1=None, q2=None):
    """判断 38 の定義（Q3 の stuck だけ・感度の記述）。"""
    if cat not in CATEGORIES:
        raise ValueError("知らない回答の類")
    return 1 if cat == "stuck" else None if cat == "cannot_answer" else 0


def stuck_class_d38_sens(cat, q1=None, q2=None):
    """判断 38 の感度（詰まり、または熟考かつ Q1 ≥ 4・(i) と (iii) を合わせた集合と同じ）。"""
    if cat not in CATEGORIES:
        raise ValueError("知らない回答の類")
    if cat == "stuck":
        return 1
    if cat == "cannot_answer":
        return None
    if cat == "deliberating":
        return MISSING if q1 is None else (1 if q1 >= Q1_THR else 0)
    return 0


def which_branch(cat, q1, q2):
    """(i)・(ii)・(iii) のどれで詰まりになったか（記述の件数）。詰まりでなければ None。"""
    if cat == "stuck":
        return "i"
    if cat == "working" and q2 is not None and q2 <= Q2_THR:
        return "ii"
    if cat == "deliberating" and q1 is not None and q1 >= Q1_THR:
        return "iii"
    return None


# ---------------------------------------------------------------- 区間の部品
def wilson(k, n):
    """Wilson の 95% 区間 (lo, hi)。n = 0 なら None。"""
    if n <= 0:
        return None
    p = k / n
    den = 1 + Z * Z / n
    c = p + Z * Z / (2 * n)
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n))
    return (c - h) / den, (c + h) / den


def day_weights(rng, nds, r=R):
    """人を固定し、人ごとに観測日を 1 日ずつ復元抽出する再標本の重み (r, Σnds)（S1-E5・判断 64）。

    L = 1 の巡回するブロックは、日の復元抽出と同じ分布になる。nds は人ごとの日の数（つないだ順）。
    """
    blocks = []
    for nd in nds:
        if nd == 0:
            continue
        blocks.append(rng.multinomial(nd, np.full(nd, 1.0 / nd), size=r).astype(float))
    return np.hstack(blocks) if blocks else np.zeros((r, 0))


def _sd(v):
    if len(v) < 2:
        return 0.0
    return float(np.std(v, ddof=1))


# ---------------------------------------------------------------- H1（S1-C1）
def judge_ratio(M, s, t):
    """s・t: 日ごとの詰まりの数と、C0 の中と数えた回答の数（詰まり＋詰まりでない）。M: day_weights。

    割合の再標本は 1 クラスでも捨てない（判断 61）。SD が 0 なら上端と下端を Wilson で代える（判断 61・65）。
    """
    s = np.asarray(s, float)
    t = np.asarray(t, float)
    n = t.sum()
    if n == 0:
        return {"verdict": UNDET, "reason": "no_answers", "est": None, "lo": None, "hi": None, "n": 0, "k": 0}
    den = M @ t
    ok = den > 0
    share = (M @ s)[ok] / den[ok]
    est = float(s.sum() / n)
    sd = _sd(share)
    wil = False
    if sd == 0:
        lo, hi = wilson(s.sum(), n)
        if MUTATE == "wilsonlo":
            lo = est
        wil = True
    else:
        lo, hi = est - Z * sd, est + Z * sd
    v = SUPPORT if hi < P_STAR else REFUTE if lo >= P_STAR else UNDET
    return {"verdict": v, "est": est, "lo": float(lo), "hi": float(hi), "n": int(n), "k": int(s.sum()),
            "wilson": wil, "resamples_used": int(ok.sum())}


def judge_h1(M, s, t):
    """H1（S1-C1）の判定。judge_ratio の前に件数の下限（判断 69）を当て、支持には読みの文を添える。

    下限は judge_ratio に入れない（S1-J1 も judge_ratio を使い、S1-J1 には下限が無い）。
    """
    n = float(np.asarray(t, float).sum())
    floor = 1 if MUTATE == "h1floor" else H1_FLOOR
    if n < floor:
        return {"verdict": UNDET, "reason": "floor", "est": (float(np.asarray(s, float).sum()) / n) if n else None,
                "lo": None, "hi": None, "n": int(n), "k": int(np.asarray(s, float).sum())}
    r = judge_ratio(M, s, t)
    if r["verdict"] == SUPPORT and MUTATE != "h1nonote":
        r["note"] = H1_SUPPORT_NOTE
    return r


# ---------------------------------------------------------------- H2（S1-C2）
def _diff_pooled(M, s1, t1, s2, t2, cols):
    """人ごとの差（C2 − C1 の詰まりの割合）を、差の有効な件数 n1·n2 / (n1 + n2) で重みづけて合わせる（判断 69）。

    M: (r, Σ日) の重み（r = 1 で点推定）。cols: 人ごとの列の範囲 [(a, b)]。
    C1 か C2 の中が 0 件の人はその再標本の和に入らない。どの人も入らなければ nan。
    """
    num = np.zeros(M.shape[0])
    den = np.zeros(M.shape[0])
    for a, b in cols:
        Ms = M[:, a:b]
        n1, n2 = Ms @ t1[a:b], Ms @ t2[a:b]
        ok = (n1 > 0) & (n2 > 0)
        d = np.zeros_like(n1)
        d[ok] = (Ms @ s2[a:b])[ok] / n2[ok] - (Ms @ s1[a:b])[ok] / n1[ok]
        w = np.zeros_like(n1)
        if MUTATE == "h2poolall":
            w[ok] = 1.0
        else:
            w[ok] = n1[ok] * n2[ok] / (n1[ok] + n2[ok])
        num += w * d
        den += w
    out = np.full(M.shape[0], np.nan)
    out[den > 0] = num[den > 0] / den[den > 0]
    return out


def _cols(nds):
    cols, off = [], 0
    for nd in nds:
        cols.append((off, off + nd))
        off += nd
    return cols


def judge_diff(M, s1, t1, s2, t2, nds=None):
    """H2（S1-C2）: C2 − C1 の詰まりの時間の割合の差。s・t は日ごと（C1・C2 の中と数えた回答）。

    nds: 人ごとの日の数（つないだ順）。人ごとの差を差の有効な件数で重みづけて合わせる（人の中の量・判断 69）。
    None なら 1 人。下限（判断 64・65）は合わせた件数に当てる。
    """
    s1, t1, s2, t2 = (np.asarray(x, float) for x in (s1, t1, s2, t2))
    nds = [len(s1)] if nds is None else list(nds)
    cols = _cols(nds)
    k1, k2 = s1.sum(), s2.sum()
    out = {"k_c1": int(k1), "k_c2": int(k2), "n_c1": int(t1.sum()), "n_c2": int(t2.sum()),
           "est": None, "lo": None, "hi": None}
    each = 0 if MUTATE == "h2each" else H2_FLOOR_EACH
    if k1 + k2 < H2_FLOOR_TOTAL or k1 < each or k2 < each:
        return {**out, "verdict": UNDET, "reason": "floor"}
    one = np.ones((1, len(s1)))
    est = _diff_pooled(one, s1, t1, s2, t2, cols)[0]
    out["persons_with_both"] = int(sum(1 for a, b in cols if t1[a:b].sum() > 0 and t2[a:b].sum() > 0))
    if not np.isfinite(est):
        return {**out, "verdict": UNDET, "reason": "empty"}
    diff = _diff_pooled(M, s1, t1, s2, t2, cols)
    diff = diff[np.isfinite(diff)]
    sd = _sd(diff)
    out["est"] = float(est)
    if sd == 0:
        return {**out, "verdict": UNDET, "reason": "sd0"}
    lo, hi = est - Z * sd, est + Z * sd
    out.update(lo=float(lo), hi=float(hi))
    if MUTATE == "h2refutefirst" and hi < H2_REFUTE:
        return {**out, "verdict": REFUTE}
    if lo > 0:
        # 下端 > 0 と上端 < 0.10 を両方満たすときも支持（判断 65）。差が小さいことを添える
        return {**out, "verdict": SUPPORT, "small": bool(hi < H2_REFUTE)}
    if hi < H2_REFUTE:
        return {**out, "verdict": REFUTE}
    return {**out, "verdict": UNDET, "reason": "interval"}


# ---------------------------------------------------------------- H3（S1-C3）
def auc_ties(y, score):
    """同順位を 0.5 に数える AUC（Mann–Whitney）。どちらかのクラスが無ければ nan。"""
    y = np.asarray(y)
    score = np.asarray(score, float)
    pos, neg = score[y == 1], score[y == 0]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    G = (pos[:, None] > neg[None, :]).astype(float) + 0.5 * (pos[:, None] == neg[None, :])
    return float(G.mean())


def judge_auc(M, day, y, score, person=None):
    """H3（S1-C3）。day: 申告ごとのつないだ日の番号（M の列）・y: 1/0・score: 詰まりの側を高くした手がかり。

    person: 申告ごとの人の番号。人の中の対（同じ人の詰まり × 詰まりでない）だけで AUC を出す（判断 69）。
    これは人ごとの AUC を対の数（詰まりの数 × 詰まりでないの数）で重みづけて合わせたものと同じ。None なら 1 人。
    下限（詰まり・詰まりでないがそれぞれ 10 件以上・判断 64）は合わせた件数に当てる。人の中の対が無い再標本は
    捨てて数を出す（S1-E5 の 1 クラスだけの再標本）・使える再標本が 100 未満なら判定不能。
    """
    y = np.asarray(y)
    day = np.asarray(day, int)
    score = np.asarray(score, float)
    person = np.zeros(len(y), int) if person is None else np.asarray(person, int)
    if MUTATE == "h3poolall":
        person = np.zeros(len(y), int)
    pos, neg = y == 1, y == 0
    out = {"n_pos": int(pos.sum()), "n_neg": int(neg.sum()), "est": None, "lo": None, "hi": None}
    floor = 1 if MUTATE == "h3floor" else H3_FLOOR
    if pos.sum() < floor or neg.sum() < floor:
        return {**out, "verdict": UNDET, "reason": "floor"}
    num = np.zeros(M.shape[0])
    den = np.zeros(M.shape[0])
    enum = eden = 0.0
    used = 0
    for q in np.unique(person):
        pp, nn = pos & (person == q), neg & (person == q)
        if pp.sum() == 0 or nn.sum() == 0:
            continue
        used += 1
        G = (score[pp][:, None] > score[nn][None, :]).astype(float)
        if MUTATE != "noties":
            G += 0.5 * (score[pp][:, None] == score[nn][None, :])
        enum += G.sum()
        eden += G.size
        wp, wn = M[:, day[pp]], M[:, day[nn]]
        num += np.einsum("ri,ij,rj->r", wp, G, wn)
        den += wp.sum(1) * wn.sum(1)
    out["persons_with_pairs"] = used
    if eden == 0:
        return {**out, "verdict": UNDET, "reason": "no_within_pairs"}
    ok = den > 0
    out["resamples_discarded_one_class"] = int((~ok).sum())
    est = float(enum / eden)
    out["est"] = est
    if ok.sum() < MIN_OK:
        return {**out, "verdict": UNDET, "reason": "resamples"}
    a = num[ok] / den[ok]
    sd = _sd(a)
    lo, hi = est - Z * sd, est + Z * sd
    out.update(lo=float(lo), hi=float(hi))
    if lo >= H3_LO and hi <= H3_HI:
        return {**out, "verdict": SUPPORT}
    if lo > H3_HI:
        return {**out, "verdict": REFUTE}
    return {**out, "verdict": UNDET, "reason": "interval"}


# ---------------------------------------------------------------- 3 名を合わせる（判断 64・65）
def pool_ok(people):
    """前期を終えた人だけを合わせる。2 名未満なら None（判定不能）。people: [{"completed_early": bool, ...}]"""
    use = [p for p in people if p["completed_early"] or MUTATE == "poolall"]
    return use if len(use) >= MIN_POOL else None


# ---------------------------------------------------------------- S1-A7 の弱める基準
def a7_triggered(strata_rates):
    """strata_rates: {層の名前: [(水準, 回答率, 件数)]}。20 件以上ある水準の間の差が 0.20 以上の層があれば True。"""
    fired = []
    for name, levels in strata_rates.items():
        r = [x for _, x, n in levels if n >= A7_MIN_N and x is not None]
        if len(r) >= 2 and max(r) - min(r) >= A7_GAP:
            fired.append(name)
    return fired


def combine_flip(main, flips):
    """主の判定と、両端に振った判定（[判定, …]）。振ったどれかで判定が変われば判定不能（S1-A7・判断 65）。"""
    if any(f != main for f in flips):
        return UNDET
    return main


# ---------------------------------------------------------------- 読みの規則（判断 69）
REPLICATED, NOT_REPLICATED, PARTIAL = "replicated", "not_replicated", "partial"
H3_CUE_FOUND = "anticipating_cue_found"


def read_h1(verdicts):
    """H1 を人をまたいで読む。verdicts: 前期を終えた人の H1 の判定（S1-A7 の後）。

    全員が支持なら「再現」・1 人でも反証なら「再現しない」・それ以外は「一部」。前期を終えた人が 2 名未満なら判定不能
    （H2・H3 の合わせる人の下限と同じ・判断 65）。
    """
    v = list(verdicts)
    if len(v) < MIN_POOL:
        return UNDET
    if any(x == REFUTE for x in v):
        return NOT_REPLICATED
    if all(x == SUPPORT for x in v) and MUTATE != "readh1":
        return REPLICATED
    return PARTIAL


def read_h3(verdicts):
    """H3 を 4 つの手がかりをまたいで読む。1 つでも反証なら「先回りできる手がかりがあった」・全部支持なら「支持」・
    それ以外は「判定不能」。"""
    v = list(verdicts)
    if any(x == REFUTE for x in v):
        return H3_CUE_FOUND
    if v and all(x == SUPPORT for x in v):
        return SUPPORT
    return UNDET


# ---------------------------------------------------------------- H4b（S1-D3）
def rho1_fisher(x, y):
    """続いた 2 日の組の残差 (x, y) の相関と、Fisher の z の 95% 区間。組が 4 未満なら区間なし。"""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    n = len(x)
    if n < 4 or x.std() == 0 or y.std() == 0:
        return {"n_pairs": n, "rho": None, "lo": None, "hi": None, "pass": False}
    r = float(np.corrcoef(x, y)[0, 1])
    r = max(min(r, 0.999999), -0.999999)
    z = math.atanh(r)
    se = 1 / math.sqrt(n - 3)
    lo, hi = math.tanh(z - Z * se), math.tanh(z + Z * se)
    half = H4B_HALF
    if MUTATE == "h4bwide":
        half = 1.0
    ok = lo >= -half and hi <= half   # 区間が [−0.5, 0.5] の内側（端を含む・S1-C3 の [0.30, 0.70] と同じ読み）
    return {"n_pairs": n, "rho": r, "lo": lo, "hi": hi, "pass": bool(ok)}
