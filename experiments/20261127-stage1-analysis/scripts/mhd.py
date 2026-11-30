"""MhD の criterion 直結の段（S1-E2・E3・E5・E8）。当てはめと較正の量と昇格の判定。

当てはめは S1-E8 の形（重みつき対数尤度の和 − (λ/2)‖β‖²・λ = 1/τ² = 16・切片は罰しない・
学習の側で標準化〔ddof 0・SD 0 は 1〕・疑似の観測 2 件〔重み 0.5〕・Newton 法 1e-8・最大 100 回）。
較正の区間は S1-E5 の採った作り方（日〔H4b が通らなければ 7 日のブロック〕を 1 つずつ巡回して引く・
正規近似・500 回・使える再標本 100 未満は区間なし・ddof 0 は被覆の模擬〔daysim〕と同じ）。
"""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../20261103-mhd-dryrun-v2/scripts"))
import daysim as ds  # noqa: E402  wfit・calib_w・sigmoid・logit（変えずに使う）
import judge as jg  # noqa: E402

MUTATE = os.environ.get("S1_ANALYSIS_MUTATE") or None

TAU = 0.25
LAM = 1.0 / TAU ** 2
TRAIN_FRAC = ds.TRAIN_FRAC     # 0.6（S1-E2）
SLOPE_RANGE = (0.5, 2.0)       # S1-E3
INTER_RANGE = (-0.5, 0.5)
SEP = ds.SEP                   # 50（分離）
E4_DAYS, E4_POS_DAYS = 50, 30  # S1-E4
PERM_N = 200                   # S1-E8 の並べ替え
PERM_RANK = 190                # nearest rank の 190 番目


def split_days(obs_days, block_starts=None):
    """S1-E2: 観測日を昇順に並べ、前の ceil(0.6 n) 日を学習。block_starts（H4b が通らないとき）があれば、
    境目を、元の最初の評価の日を含むブロックの始まりに置く（その日がブロックの始まりでなければ次のブロックの始まり）。
    戻り値: (学習の日の集合, 評価の日の集合)。"""
    d = sorted(obs_days)
    if not d:
        return set(), set()
    k = math.ceil(TRAIN_FRAC * len(d))
    if k >= len(d):
        return set(d), set()
    cut = d[k]
    if block_starts:
        bs = sorted(block_starts)
        nxt = [b for b in bs if b >= cut]
        cut = nxt[0] if nxt else d[-1] + 1
    return {x for x in d if x < cut}, {x for x in d if x >= cut}


class Std:
    def __init__(self, X):
        self.m = X.mean(0)
        sd = X.std(0)
        self.s = np.where(sd == 0, 1.0, sd)

    def __call__(self, X):
        return (X - self.m) / self.s


def fit_logistic(X, y, lam=LAM, pseudo=True):
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    w = np.ones(len(y))
    if pseudo:
        X = np.vstack([X, np.zeros((2, X.shape[1]))])
        y = np.concatenate([y, [1.0, 0.0]])
        w = np.concatenate([w, [0.5, 0.5]])
    Xd = np.hstack([np.ones((len(y), 1)), X])
    beta = np.zeros(Xd.shape[1])
    Rm = np.eye(Xd.shape[1]) * lam
    Rm[0, 0] = 0.0
    if MUTATE == "meanloss":
        Rm = Rm * len(y)
    conv = False
    for _ in range(100):
        p = ds.sigmoid(Xd @ beta)
        g = Xd.T @ (w * (y - p)) - Rm @ beta
        H = (Xd * (w * p * (1 - p))[:, None]).T @ Xd + Rm
        step = np.linalg.solve(H + 1e-12 * np.eye(len(beta)), g)
        beta = beta + step
        if np.max(np.abs(step)) < 1e-8:
            conv = True
            break
    return beta, conv


def predict(beta, X):
    return ds.sigmoid(np.hstack([np.ones((len(X), 1)), X]) @ beta)


def prep_features(train_rows, eval_rows, keys, impute_keys=()):
    """欠けは学習の側の中央値で埋めてから標準化し、学習の側に欠けのある量ごとに欠けの印の列を足す（S1-E8・判断 60）。"""
    def col(rows, k):
        return np.array([np.nan if r[k] is None else float(r[k]) for r in rows])
    Xtr, Xev, names = [], [], []
    for k in keys:
        a, b = col(train_rows, k), col(eval_rows, k)
        if k in impute_keys:
            med = float(np.nanmedian(a)) if np.isfinite(a).any() else 0.0
            miss_tr, miss_ev = np.isnan(a), np.isnan(b)
            a = np.where(miss_tr, med, a)
            b = np.where(miss_ev, med, b)
            Xtr.append(a)
            Xev.append(b)
            names.append(k)
            if miss_tr.any():
                Xtr.append(miss_tr.astype(float))
                Xev.append(miss_ev.astype(float))
                names.append(k + "_missing")
        else:
            Xtr.append(a)
            Xev.append(b)
            names.append(k)
    Xtr = np.column_stack(Xtr) if Xtr else np.zeros((len(train_rows), 0))
    Xev = np.column_stack(Xev) if Xev else np.zeros((len(eval_rows), 0))
    sc = Std(Xtr)
    return sc(Xtr), sc(Xev), names


def calibration(y, phat, unit, rng, units_n):
    """評価の側の較正の切片と傾きと区間（S1-E3・S1-E5）。unit: 申告ごとの再標本の単位（日かブロック）の番号。"""
    y = np.asarray(y, float)
    n = len(y)
    out = {"n": n, "pos": int(y.sum()), "units": units_n}
    if n == 0 or y.min() == y.max():
        return {**out, "point": None, "ci": None, "reason": "one_class"}
    pi_, ps_, ci0, cs0 = ds.calib_w(y, phat, np.ones((1, n)))
    point = (float(pi_[0]), float(ps_[0])) if (ci0[0] and cs0[0]) else None
    C = ds.circ_counts(rng, units_n, 1, jg.R)
    Wl = C[:, unit]
    w1, w0 = (Wl * y).sum(1), (Wl * (1 - y)).sum(1)
    okc = (w1 > 0) & (w0 > 0)
    bi, bs, ci_, cs = ds.calib_w(y, phat, Wl[okc])
    conv = ci_ & cs
    big = ~np.isfinite(bs) | (np.abs(np.nan_to_num(bs, nan=np.inf)) > SEP)
    out.update(point=point, discarded_one_class=int((~okc).sum()), nonconv=int((~conv).sum()), sep=int(big.sum()))
    if conv.sum() < jg.MIN_OK or point is None:
        return {**out, "ci": None, "reason": "resamples"}
    sd_i, sd_s = float(bi[conv].std()), float(bs[conv].std())
    out["ci"] = {"intercept": (point[0] - jg.Z * sd_i, point[0] + jg.Z * sd_i),
                 "slope": (point[1] - jg.Z * sd_s, point[1] + jg.Z * sd_s)}
    return out


def promote(cal, e4_ok, dauc=None):
    """S1-E3 の判定。E4 に届かない人は判定不能（理由を書く・S1-E4）。

    判断 73: 傾き・切片の条件（今のまま）に加え、打鍵の量だけの床との ΔAUC の下端 > 0 がそろえば昇格。
    ΔAUC の上端 < 0 なら不昇格（床に届かない）。傾きか切片が丸ごと範囲の外なら不昇格（今のまま）。それ以外は判定不能。
    今の E4 の門を先に当てる。dauc は delta_auc の戻り値（区間なしなら判定不能）。
    """
    if not e4_ok:
        return jg.UNDET, "E4"
    dci = None if dauc is None else dauc.get("ci")
    if cal.get("ci") is None:
        # 判断 73: 床に届かない（ΔAUC の上端 < 0）なら、較正の区間が無くても不昇格（cross-review の指摘）
        if MUTATE != "nofloorgate" and dci is not None and dci[1] < 0:
            return "not_promote", "floor"
        return jg.UNDET, cal.get("reason", "no_ci")
    (il, ih), (sl, sh) = cal["ci"]["intercept"], cal["ci"]["slope"]
    inside = SLOPE_RANGE[0] <= sl and sh <= SLOPE_RANGE[1] and INTER_RANGE[0] <= il and ih <= INTER_RANGE[1]
    out_s = sh < SLOPE_RANGE[0] or sl > SLOPE_RANGE[1]
    out_i = ih < INTER_RANGE[0] or il > INTER_RANGE[1]
    if MUTATE == "nofloorgate":
        floor_ok, floor_bad = True, False
    else:
        ci = None if dauc is None else dauc.get("ci")
        floor_ok = ci is not None and ci[0] > 0
        floor_bad = ci is not None and ci[1] < 0
    if floor_bad or out_s or out_i:
        return "not_promote", ("floor" if floor_bad and not (out_s or out_i) else None)
    if inside and floor_ok:
        return "promote", None
    if inside and not floor_ok:
        return jg.UNDET, "floor"
    return jg.UNDET, "interval"


BASE5 = ("ewma_x", "log_press", "log_bs", "max_gap_s", "focus")
RHYTHM = ("rhythm_a", "rhythm_b")


def fit_main(train, evals):
    """主（基本 5）。ewma_x が無い申告は落として数える（基本 5 は欠けを埋めない）。"""
    tr = [r for r in train if r["feat"]["ewma_x"] is not None]
    ev = [r for r in evals if r["feat"]["ewma_x"] is not None]
    Xtr, Xev, names = prep_features([r["feat"] for r in tr], [r["feat"] for r in ev], BASE5)
    ytr = np.array([r["y"] for r in tr], float)
    beta, conv = fit_logistic(Xtr, ytr)
    return {"beta": beta, "conv": conv, "names": names, "tr": tr, "ev": ev, "p_ev": predict(beta, Xev),
            "dropped_no_feat": (len(train) - len(tr), len(evals) - len(ev))}


def fit_floor(train, evals):
    """打鍵の量だけの床（判断 73）: 基本 5 の (2) 押下の数 log(1 + x) だけを特徴にした正則化ロジスティック回帰。

    標本（ewma_x が無い申告を落とす）・罰・標準化・疑似の観測・解き方は基本 5（fit_main）と同じ。
    """
    tr = [r for r in train if r["feat"]["ewma_x"] is not None]
    ev = [r for r in evals if r["feat"]["ewma_x"] is not None]
    Xtr, Xev, names = prep_features([r["feat"] for r in tr], [r["feat"] for r in ev], ("log_press",))
    ytr = np.array([r["y"] for r in tr], float)
    beta, conv = fit_logistic(Xtr, ytr)
    return {"beta": beta, "conv": conv, "names": names, "tr": tr, "ev": ev, "p_ev": predict(beta, Xev)}


def _wauc(y, score, W):
    """重み W (r, n) の AUC（同順位は 0.5）。陽性か陰性の重みが 0 の再標本は nan。"""
    pos, neg = y == 1, y == 0
    G = (score[pos][:, None] > score[neg][None, :]).astype(float) + 0.5 * (score[pos][:, None] == score[neg][None, :])
    wp, wn = W[:, pos], W[:, neg]
    den = wp.sum(1) * wn.sum(1)
    num = np.einsum("ri,ij,rj->r", wp, G, wn)
    out = np.full(W.shape[0], np.nan)
    out[den > 0] = num[den > 0] / den[den > 0]
    return out


def delta_auc(y, p_main, p_floor, unit, rng, units_n):
    """ΔAUC = AUC(基本 5) − AUC(床)（評価の側・判断 73）と、較正と同じ再標本の単位（日かブロック）の正規近似の 95% 区間。

    unit・rng・units_n は calibration と同じ引数（同じ種で作った rng を渡すと同じ引き方になる）。SD は ddof 0（較正と同じ）。
    1 クラスだけの再標本は捨てる・使える再標本が 100 未満なら区間なし。
    """
    y = np.asarray(y, float)
    out = {"n": len(y), "point": None, "ci": None}
    if len(y) == 0 or y.min() == y.max():
        return {**out, "reason": "one_class"}
    p_main, p_floor = np.asarray(p_main, float), np.asarray(p_floor, float)
    one = np.ones((1, len(y)))
    point = float(_wauc(y, p_main, one)[0] - _wauc(y, p_floor, one)[0])
    C = ds.circ_counts(rng, units_n, 1, jg.R)
    W = C[:, unit]
    d = _wauc(y, p_main, W) - _wauc(y, p_floor, W)
    d = d[np.isfinite(d)]
    out["point"] = point
    out["used"] = int(len(d))
    if len(d) < jg.MIN_OK:
        return {**out, "reason": "resamples"}
    sd = float(d.std())
    out["ci"] = (point - jg.Z * sd, point + jg.Z * sd)
    return out


def fit_baseline(train, evals):
    """固定 baseline の再較正（p_stuck の対数オッズに切片と傾きを学習の側で当てる・罰なし）。"""
    tr = [r for r in train if r.get("p_stuck_end") is not None]
    ev = [r for r in evals if r.get("p_stuck_end") is not None]
    ltr = ds.logit(np.array([r["p_stuck_end"] for r in tr], float))[:, None]
    lev = ds.logit(np.array([r["p_stuck_end"] for r in ev], float))[:, None]
    beta, conv = fit_logistic(ltr, np.array([r["y"] for r in tr], float), lam=0.0)
    return {"beta": beta, "conv": conv, "tr": tr, "ev": ev, "p_ev": predict(beta, lev)}


def rhythm_compare(train, evals, rng):
    """S1-E8 の副の比べ（判断 60）: ΔAUC = AUC(基本 5 ＋ リズム 2) − AUC(基本 5)・並べ替えの帰無 200 回。"""
    tr = [r for r in train if r["feat"]["ewma_x"] is not None]
    ev = [r for r in evals if r["feat"]["ewma_x"] is not None]
    yev = np.array([r["y"] for r in ev], float)
    if not ev or yev.sum() == 0 or yev.sum() == len(yev):
        return {"delta_auc": None, "reason": "no_stuck_in_eval" if ev else "no_eval"}
    ytr = np.array([r["y"] for r in tr], float)

    def run(tr_feats):
        Xtr, Xev, _ = prep_features(tr_feats, [r["feat"] for r in ev], BASE5 + RHYTHM, impute_keys=RHYTHM)
        b, _ = fit_logistic(Xtr, ytr)
        return jg.auc_ties(yev, predict(b, Xev))
    Xtr0, Xev0, _ = prep_features([r["feat"] for r in tr], [r["feat"] for r in ev], BASE5)
    b0, _ = fit_logistic(Xtr0, ytr)
    auc_main = jg.auc_ties(yev, predict(b0, Xev0))
    feats = [dict(r["feat"]) for r in tr]
    auc_sub = run(feats)
    null = []
    for _ in range(PERM_N):
        perm = rng.permutation(len(feats))
        pf = [dict(f) for f in feats]
        for i, j in enumerate(perm):
            for k in RHYTHM:
                pf[i][k] = feats[j][k]
        null.append(run(pf) - auc_main)
    null.sort()
    q95 = null[PERM_RANK - 1]
    d = auc_sub - auc_main
    return {"auc_main": auc_main, "auc_sub": auc_sub, "delta_auc": d, "null_q95": q95, "exceeds_null": bool(d > q95)}
