"""Exploratory analyses 11 and 12 (notes.md, "Exploratory analyses, part 7"; decisions 9-11 of the strengthening
task): release forms matched to the threat (someone who holds the texts). Decided after the results of analyses 9 and
10; the procedure was committed before this script was written (commit a2292510). The two forms are not combined: each
is a separate release for a separate use of the data.

--analysis 11: per prompt, Kendall's tau-a of each measure with the score, released with writer-level central eps-DP
(two-sided geometric noise on the pair sum S, sensitivity 2(n - 1), eps / k per released tau). Main form A_10 (the 10
measures), secondary A_1 (one measure). Secondary: the 11 x 11 tau matrix with rho-zCDP and the standardised regression
coefficients of the score on the 10 measures. Output results/exploratory_defense_tau.json.

--analysis 12: per writer, the conditional rank u_m = F(x_m | text features) of the 10 measures (no score, no noise;
no guarantee), cross-fitted within the evaluated pair of prompts, attacked by text-only attackers M1, M2, M4 and M4+
trained on the other pair. Output results/exploratory_defense_pit.json.

Only aggregates are written: no writer ID, no per-writer value, no text, no feature of a text.

    python -I scripts/defense_v2.py --analysis 11 --source klicke --root raw/klicke/extracted/WritingTask \
        --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
        --compare-all results/main_all.json --workers 12 --out results/exploratory_defense_tau.json

The self-test (scripts/selftest_defense_v2.py) runs it on the synthetic corpus without the cache controls.
defense.py (analyses 9 and 10) is reused and not changed. The cache folder is trusted (pickle).
"""
import argparse
import hashlib
import json
import math
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import solve_triangular
from scipy.spatial.distance import cdist
from scipy.stats import norm, rankdata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import aggregate  # noqa: E402
import defense as D  # noqa: E402
import matching  # noqa: E402
import run_main  # noqa: E402
import seeds  # noqa: E402
import utility  # noqa: E402

MUTATE = os.environ.get("DEF2_MUTATE", "")
if D.MUTATE:
    raise SystemExit("DEF_MUTATE is set: defense_v2 reuses defense.py unmutated (use DEF2_MUTATE)")

EPS = list(D.EPS)  # 0.25 .. 8 (decision 11, 1)
NS = list(D.NS)
M10 = len(utility.METRICS)
NAMES = list(utility.METRICS) + ["score"]
TAU_FORMS = (10, 1)  # A_10 (main), A_1 (secondary)
PAIRS = [(a, b) for a in range(M10 + 1) for b in range(a + 1, M10 + 1)]  # the 55 pairs of the 11 x 11 tau matrix
MS = [PAIRS.index((m, M10)) for m in range(M10)]  # (measure, score) pairs
RHOS = [0.1, 0.5]
DELTA = 1e-6
QS = [round(0.05 * i, 2) for i in range(1, 20)]  # 19 quantiles
# the publisher's quantile boosting: the defaults over-disperse u under independence (end deciles 0.16 at 2,400
# writers per pair, synthetic); decided before any value of analysis 12 (researcher, 2026-12-12; notes.md)
QUANTILE_KW = {"learning_rate": 0.05, "min_samples_leaf": 100}
CF = 5  # cross-fitting folds of the publisher (and the out-of-fold residuals of M4)
U_CLIP = (0.001, 0.999)
DCOR_PERMS = 200
ATTACKERS = ("M1", "M2", "M4", "M4+")
EXPECTED = {"A_10": "pass for eps >= 1", "A_1": "pass for eps >= 0.25",
            "P": "prevented against M1 and M2; with M4 and M4+ N = 1000 undetermined (guess)"}


def rng2(seed, use, prompt="", writer="", N="", k="", draw=""):
    """As seeds.rng (same formula) for the uses of this script (seeds.py is in the main cache's fingerprint)."""
    if use not in ("defense_tau", "defense_tau_zcdp", "defense_pit"):
        raise ValueError(use)
    s = f"{seed}:{use}:{prompt}:{writer}:{N}:{k}:{draw}"
    return np.random.default_rng(int.from_bytes(hashlib.sha256(s.encode()).digest()[:8], "big"))


def rs_int(seed, tag):
    """random_state of a gradient boosting fit."""
    return int(rng2(seed, "defense_pit", draw="hgb:" + tag).integers(0, 2 ** 31 - 1))


# ================================================================ analysis 11: tau-a with central DP

def sens_S(n):
    """|S(x) - S(x')| for neighbouring samples (one writer replaced): n - 1 pairs, each moves at most 2."""
    return (n - 1) if MUTATE == "half_sens" else 2 * (n - 1)


def tau_rate(eps, k, n):
    """-log(alpha) of the noise on one S when k taus share eps."""
    e = eps if MUTATE == "no_split" else eps / k
    return e / sens_S(n)


def tau_cells():
    """Bonferroni cells of the utility of analysis 11: 6 eps x 2 forms."""
    return len(EPS) * len(TAU_FORMS)


def zcdp_eps(rho, delta=DELTA):
    return rho + 2 * math.sqrt(rho * math.log(1 / delta))


def sign_matrices(V):
    """(d, n, n) int8: sgn(v_i - v_j) for each column of V; 0 where either value is missing (not filled)."""
    V = np.array(V, dtype=float)
    if MUTATE == "fill_missing":
        V = np.where(np.isnan(V), np.nanmedian(V, axis=0), V)
    out = np.empty((V.shape[1], len(V), len(V)), dtype=np.int8)
    with np.errstate(invalid="ignore"):
        for a in range(V.shape[1]):
            s = np.sign(V[:, a][:, None] - V[:, a][None, :])
            out[a] = np.where(np.isnan(s), 0, s)
    return out


def pair_sums(A, C, pairs=PAIRS):
    """(len(C), len(pairs)): S = 1/2 c' (A_a * A_b) c for each row c of the count matrix C (a resample counts each
    writer c_i times; copies of one writer form pairs with sgn 0). Exact integers (|S| < 2^24 in float32 products)."""
    C32 = np.asarray(C, dtype=np.float32)
    C64 = C32.astype(np.float64)
    out = np.empty((len(C32), len(pairs)))
    for j, (a, b) in enumerate(pairs):
        CK = (C32 @ (A[a] * A[b]).astype(np.float32)).astype(np.float64)
        out[:, j] = 0.5 * np.einsum("bi,bi->b", CK, C64)
    return np.rint(out)


def r_tilde(T):
    """sin(pi T / 2) after clipping T to [-1, 1] and the number clipped."""
    T = np.asarray(T, dtype=float)
    return np.sin(np.pi * np.clip(T, -1, 1) / 2), int(np.sum(np.abs(T) > 1))


def tau_noise(seed, p, k, j, eps, n, tags):
    """Noise of tau j (one of k released) of prompt p at eps, one value per tag (r0: the release; b<b>: resample b)."""
    rate = tau_rate(eps, k, n)
    return np.array([D.dlap(rng2(seed, "defense_tau", p, "", "", "", "k%d:m%d:eps:%s:%s" % (k, j, eps, t)), rate, 1)[0]
                     for t in tags], dtype=float)


def counts(R, cols, pos, n):
    """(1 + B, n): row 0 is the sample (all ones), row b + 1 counts the writers of the prompt in resample b; pos maps a
    sample row to its place within the prompt (-1 outside)."""
    C = np.zeros((len(R) + 1, n), dtype=np.float32)
    C[0] = 1
    for b in range(len(R)):
        loc = pos[R[b, cols]]
        if (loc < 0).any():
            raise SystemExit("a resample crosses prompts")
        C[b + 1] = np.bincount(loc, minlength=n)
    return C


def psd_corr(Rm):
    """Nearest correlation-like matrix: eigenvalues at least 1e-6, then unit diagonal (batched over the first axis)."""
    w, Vv = np.linalg.eigh((Rm + np.swapaxes(Rm, -1, -2)) / 2)
    P = (Vv * np.maximum(w, 1e-6)[..., None, :]) @ np.swapaxes(Vv, -1, -2)
    d = np.sqrt(np.diagonal(P, axis1=-2, axis2=-1))
    return P / d[..., :, None] / d[..., None, :]


def tau_matrix(T55):
    """(B, 55) taus -> (B, 11, 11) r-tilde matrices with unit diagonal."""
    rt, _ = r_tilde(T55)
    Rm = np.repeat(np.eye(M10 + 1)[None], len(T55), axis=0)
    for j, (a, b) in enumerate(PAIRS):
        Rm[:, a, b] = Rm[:, b, a] = rt[:, j]
    return Rm


def betas(Rm):
    """Standardised coefficients of the score on the 10 measures from (B, 11, 11) matrices (PSD-projected)."""
    P = psd_corr(Rm)
    return np.linalg.solve(P[:, :M10, :M10], P[:, :M10, M10][..., None])[..., 0]


def tau_sample(seed, V, pr, prompts, R, cols):
    """Analysis 11 on one sample: V (n, 11) values (10 measures, score; nan missing), pr the prompt of each row."""
    B = len(R)
    tags = ["r0"] + ["b%d" % b for b in range(B)]
    S, n_of, missing = {}, {}, {}
    for p in prompts:
        rows = np.where(pr == p)[0]
        pos = np.full(len(pr), -1)
        pos[rows] = np.arange(len(rows))
        S[p] = pair_sums(sign_matrices(V[rows]), counts(R, cols[p], pos, len(rows)))  # (1 + B, 55)
        n_of[p] = len(rows)
        missing[p] = {NAMES[j]: int(np.isnan(V[rows, j]).sum()) for j in range(M10 + 1)}

    def M(p):
        return n_of[p] * (n_of[p] - 1) / 2

    tau_star = {p: S[p][:, MS] / M(p) for p in prompts}  # (1 + B, 10)
    rstar_p = {p: r_tilde(tau_star[p])[0] for p in prompts}
    rstar = np.mean([rstar_p[p] for p in prompts], axis=0)  # (1 + B, 10)

    # cost of the choice of quantity: raw Pearson of the R0 measures (analysis 9) against r-tilde without noise
    raw = D.prompt_mean([[D.pearson(V[(pr == p) & ~np.isnan(V[:, j]), j], V[(pr == p) & ~np.isnan(V[:, j]), M10])
                          for j in range(M10)] for p in prompts])
    cost = np.abs(rstar[0] - raw)
    out = {"writers": int(len(V)), "prompt_sizes": {p: n_of[p] for p in prompts}, "missing_values": missing,
           "tau_no_noise": {p: dict(zip(utility.METRICS, map(float, tau_star[p][0]))) for p in prompts},
           "r_tilde_no_noise": dict(zip(utility.METRICS, map(float, rstar[0]))),
           "raw_pearson": dict(zip(utility.METRICS, map(float, raw))),
           "cost_of_quantity": {"per_measure": dict(zip(utility.METRICS, map(float, cost))),
                                "median": float(np.median(cost)) if np.isfinite(cost).all() else None},
           "forms": {}}
    cells = tau_cells()
    for k in TAU_FORMS:
        for eps in EPS:
            rt_p, n_clip, n_clip_all = {}, 0, 0
            for p in prompts:
                Z = np.column_stack([tau_noise(seed, p, k, j, eps, n_of[p], tags) for j in range(M10)])
                T = (S[p][:, MS] + Z) / M(p)
                rt_p[p], _ = r_tilde(T)
                n_clip += r_tilde(T[0])[1]
                n_clip_all += r_tilde(T)[1]
            rt = np.mean([rt_p[p] for p in prompts], axis=0)  # (1 + B, 10)
            d = np.abs(rt - rstar)
            Dm = np.median(d, axis=1)
            sim = D.ci_level(Dm[1:], cells)
            out["forms"]["A_%d(%g)" % (k, eps)] = {
                "k": k, "eps": eps, "D": float(Dm[0]), "D_simultaneous_ci": sim, "verdict": D.util_verdict(sim),
                "r_tilde": dict(zip(utility.METRICS, map(float, rt[0]))),
                "d": {m: {"d": float(d[0, j]), "ci": aggregate.ci(d[1:, j])} for j, m in enumerate(utility.METRICS)},
                "per_prompt_error": {p: dict(zip(utility.METRICS, map(float, np.abs(rt_p[p][0] - rstar_p[p][0]))))
                                     for p in prompts},
                "clipped_release": n_clip, "clipped_release_and_resamples": n_clip_all}

    # secondary: regression coefficients with rho-zCDP on the 55 pair sums (no verdict)
    bstar = np.mean([betas(tau_matrix(S[p] / M(p))) for p in prompts], axis=0)  # (1 + B, 10)
    out["regression_zcdp"] = {"beta_no_noise": dict(zip(utility.METRICS, map(float, bstar[0]))), "rho": {}}
    for rho in RHOS:
        bs = []
        for p in prompts:
            sigma = math.sqrt(len(PAIRS)) * sens_S(n_of[p]) / math.sqrt(2 * rho)
            Z = np.array([rng2(seed, "defense_tau_zcdp", p, "", "", "", "rho:%s:%s" % (rho, t)).normal(0, sigma, len(PAIRS))
                          for t in tags])
            bs.append(betas(tau_matrix((S[p] + Z) / M(p))))
        b = np.mean(bs, axis=0)
        d = np.abs(b - bstar)
        med = np.median(d, axis=1)
        out["regression_zcdp"]["rho"]["%g" % rho] = {
            "eps_at_delta": zcdp_eps(rho), "delta": DELTA, "beta": dict(zip(utility.METRICS, map(float, b[0]))),
            "abs_diff": dict(zip(utility.METRICS, map(float, d[0]))), "median_abs_diff": float(med[0]),
            "median_abs_diff_ci": aggregate.ci(med[1:])}
    out["passing_eps"] = {"A_%d" % k: [e for e in EPS if out["forms"]["A_%d(%g)" % (k, e)]["verdict"] == "pass"]
                          for k in TAU_FORMS}
    return out


def run11(args, t0, seed, c):
    V = np.column_stack([c["X"], c["S"]])
    report = {}
    for sname, mask in (("all", np.ones(c["W"], bool)), ("main500", c["in_sample"])):
        idx = np.where(mask)[0]
        pr = np.array([c["prompts_of"][i] for i in idx])
        R, cols = aggregate.resamples(seed, list(pr), sname)
        report[sname] = tau_sample(seed, V[idx], pr, c["prompts"], R, cols)
        print("analysis 11 %s done (%.0f s)" % (sname, time.time() - t0), flush=True)
    params = {"eps": EPS, "forms": ["A_%d" % k for k in TAU_FORMS], "utility_margin": D.MARGIN, "alpha": D.ALPHA,
              "bootstrap": aggregate.B, "bonferroni_cells": {"utility": tau_cells()}, "rho": RHOS, "delta": DELTA,
              "sensitivity_S": "2(n - 1)",
              "form_A_1": "10 separate one-measure releases, each eps-DP on its own (evaluated as alternatives; "
                          "not a joint release of the 10)",
              "reference_values": "tau_no_noise, r_tilde_no_noise, raw_pearson, missing_values and beta_no_noise "
                                  "are evaluation references without noise, not part of any release",
              "expected": {k: v for k, v in EXPECTED.items() if k.startswith("A")}}
    return finish(args, t0, c, params, report,
                  "exploratory analysis 11 (decided after the results of analyses 9 and 10); per-prompt Kendall tau-a "
                  "with writer-level central eps-DP; aggregates only; the noise is a simulation for evaluation, not a "
                  "deployable implementation")


# ================================================================ analysis 12: conditional ranks

def text_features_extra(text):
    """12 more summaries of a text: word length at 10/25/50/75/90 %, mean and SD of sentence length (words), share of
    words of 7+ characters, log distinct words, distinct share of the first 200 words, share of capitalised words,
    log1p digits (words and sentences as in analysis 9; distinct words case-folded)."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    lens = np.array([len(x) for x in words], dtype=float)
    sl = np.array([n for n in (len(re.findall(r"[A-Za-z0-9]+", s)) for s in re.split(r"[.!?]+", text)) if n > 0],
                  dtype=float)
    lw = [x.lower() for x in words]
    return ([float(v) for v in np.quantile(lens, [0.1, 0.25, 0.5, 0.75, 0.9])] if len(lens) else [0.0] * 5) + [
        float(sl.mean()) if len(sl) else 0.0, float(sl.std()) if len(sl) else 0.0,
        float(np.mean(lens >= 7)) if len(lens) else 0.0, math.log(max(len(set(lw)), 1)),
        len(set(lw[:200])) / len(lw[:200]) if lw else 0.0,
        float(np.mean([x[0].isupper() for x in words])) if words else 0.0,
        math.log1p(sum(ch.isdigit() for ch in text))]


def phi_matrix(F7, Fx, prompts_of, prompts):
    """The 23 text features: the 7 of M2, the 12 extra, the prompt one-hot (4)."""
    oh = np.array([[1.0 if p == q else 0.0 for q in prompts] for p in prompts_of])
    return np.column_stack([F7, Fx, oh])


_FEATS = {}


def _init(feats, single_thread):
    global _FEATS
    _FEATS = feats
    if single_thread:
        from threadpoolctl import threadpool_limits
        threadpool_limits(1)


def _fit_predict(t):
    """(features name, training rows, targets, [rows to predict], loss, quantile, random_state) -> predictions."""
    from sklearn.ensemble import HistGradientBoostingRegressor
    fname, tr, y, evs, loss, q, rs = t
    F = _FEATS[fname]
    kw = dict(QUANTILE_KW, loss="quantile", quantile=q) if loss == "quantile" else {"loss": "squared_error"}
    mdl = HistGradientBoostingRegressor(random_state=rs, **kw).fit(F[tr], y)
    return [mdl.predict(F[e]) if len(e) else np.zeros(0) for e in evs]


def fitpred(feats, tasks, workers):
    if not tasks:
        return []
    if workers > 1:
        with ProcessPoolExecutor(workers, initializer=_init, initargs=(feats, True)) as ex:
            return list(ex.map(_fit_predict, tasks, chunksize=2))
    _init(feats, False)
    return [_fit_predict(t) for t in tasks]


def cf_folds(seed, prompts_of_rows):
    """Cross-fitting fold (0..CF-1) of each row, stratified by prompt."""
    pr = np.asarray(prompts_of_rows)
    fold = np.empty(len(pr), dtype=int)
    for p in sorted(set(pr)):
        ix = np.where(pr == p)[0]
        fold[ix[rng2(seed, "defense_pit", p, "", "", "", "cf").permutation(len(ix))]] = np.arange(len(ix)) % CF
    return fold


def pit(x, qhat, lo, hi):
    """u = F(x): linear between the 19 sorted predicted quantiles, from the training minimum (u = 0) below the 5 %
    point and to the training maximum (u = 1) above the 95 % point; clipped to [0, 1]; 3 decimals; nan stays nan."""
    if np.isnan(x):
        return np.nan
    xp = np.concatenate([[min(lo, qhat[0])], np.sort(qhat), [max(hi, qhat[-1])]])
    xp = np.maximum.accumulate(xp)
    xp = xp + np.arange(len(xp)) * 1e-9 * (np.abs(xp).max() + 1.0)  # break ties so that xp increases
    fp = np.concatenate([[0.0], QS, [1.0]])
    return round(float(np.clip(np.interp(x, xp, fp), 0, 1)), 3)


def publisher(Phi, X, pair_rows, fold, seed, tag, workers):
    """The publisher's transform on one pair: cross-fitted quantiles Qhat (n, d, 19) and u (n, d); the in-pair fit
    without cross-fitting u* (n, d); 1 - R^2 of a cross-fitted squared-error fit per measure."""
    n, d = len(pair_rows), X.shape[1]
    tasks, keys = [], []
    for m in range(d):
        obs = ~np.isnan(X[pair_rows, m])
        for k in range(CF):
            ev = pair_rows[fold == k]
            trm = obs if MUTATE == "in_sample" else (obs & (fold != k))
            tr = pair_rows[trm]
            for qi, q in enumerate(QS):
                tasks.append(("phi", tr, X[tr, m], [ev], "quantile", q, rs_int(seed, "%s:pub:m%d:f%d:q%d" % (tag, m, k, qi))))
                keys.append(("cf", m, k, qi))
            tasks.append(("phi", tr, X[tr, m], [ev], "l2", None, rs_int(seed, "%s:r2:m%d:f%d" % (tag, m, k))))
            keys.append(("r2", m, k, None))
        tr = pair_rows[obs]
        for qi, q in enumerate(QS):
            tasks.append(("phi", tr, X[tr, m], [pair_rows], "quantile", q, rs_int(seed, "%s:full:m%d:q%d" % (tag, m, qi))))
            keys.append(("full", m, None, qi))
    res = fitpred({"phi": Phi}, tasks, workers)
    Qhat, Qfull = np.zeros((n, d, len(QS))), np.zeros((n, d, len(QS)))
    lo, hi = np.zeros((n, d)), np.zeros((n, d))
    pred2 = np.full((n, d), np.nan)
    for (kind, m, k, qi), (pr_,) in zip(keys, res):
        if kind == "cf":
            Qhat[fold == k, m, qi] = pr_
        elif kind == "r2":
            pred2[fold == k, m] = pr_
        else:
            Qfull[:, m, qi] = pr_
    U, Us = np.full((n, d), np.nan), np.full((n, d), np.nan)
    one_minus_r2 = []
    for m in range(d):
        x = X[pair_rows, m]
        obs = ~np.isnan(x)
        for k in range(CF):
            trm = obs if MUTATE == "in_sample" else (obs & (fold != k))
            lo[fold == k, m], hi[fold == k, m] = x[trm].min(), x[trm].max()
        for i in range(n):
            U[i, m] = pit(x[i], np.sort(Qhat[i, m]), lo[i, m], hi[i, m])
            Us[i, m] = pit(x[i], np.sort(Qfull[i, m]), x[obs].min(), x[obs].max())
        sst = float(np.sum((x[obs] - x[obs].mean()) ** 2))
        one_minus_r2.append(float(np.sum((x[obs] - pred2[obs, m]) ** 2) / sst) if sst > 0 else None)
    return np.sort(Qhat, axis=2), U, Us, one_minus_r2


def to_z(U):
    return norm.ppf(np.clip(U, *U_CLIP))


def marginal_z(X, tr):
    """Gauss-rank transform of the raw measures with the empirical (mid-rank) distribution of the rows tr."""
    Z = np.full(X.shape, np.nan)
    for m in range(X.shape[1]):
        t = np.sort(X[tr, m][~np.isnan(X[tr, m])])
        ok = ~np.isnan(X[:, m])
        lo_ = np.searchsorted(t, X[ok, m], side="left")
        hi_ = np.searchsorted(t, X[ok, m], side="right")
        Z[ok, m] = norm.ppf(np.clip((lo_ + hi_) / 2 / len(t), *U_CLIP))
    return Z


def attacker_rows(fold_idx, f):
    """The attacker for the evaluated pair f learns on the other pair."""
    return fold_idx[f] if MUTATE == "train_on_eval" else fold_idx[1 - f]


def pairwise_cov(E):
    d = E.shape[1]
    C = np.zeros((d, d))
    for a in range(d):
        for b in range(a, d):
            ok = ~(np.isnan(E[:, a]) | np.isnan(E[:, b]))
            C[a, b] = C[b, a] = float(np.mean(E[ok, a] * E[ok, b])) if ok.sum() > 1 else (1.0 if a == b else 0.0)
    return C


def psd(C):
    w, Vv = np.linalg.eigh((C + C.T) / 2)
    floor = 1e-6 * max(float(np.trace(C)) / len(C), 1e-12)
    return (Vv * np.maximum(w, floor)) @ Vv.T


def linear_attacker(Ftr, Ztr, Fev, diag):
    """M1 (diag) / M2: per measure least squares on the observed rows; Gaussian residuals (pairwise covariance)."""
    A, Aev = np.column_stack([np.ones(len(Ftr)), Ftr]), np.column_stack([np.ones(len(Fev)), Fev])
    mu, res = np.zeros((len(Fev), Ztr.shape[1])), np.full(Ztr.shape, np.nan)
    for m in range(Ztr.shape[1]):
        ok = ~np.isnan(Ztr[:, m])
        beta, *_ = np.linalg.lstsq(A[ok], Ztr[ok, m], rcond=None)
        mu[:, m] = Aev @ beta
        res[ok, m] = Ztr[ok, m] - A[ok] @ beta
    C = pairwise_cov(res)
    if diag:
        C = np.diag(np.diag(C))
    return mu, np.ones_like(mu), psd(C)


def m4_attackers(jobs, feats, seed, workers):
    """M4 / M4+ for each job (name, features name, training rows, targets (n_tr, d), evaluated rows): squared-error
    boosting for the mean; out-of-fold residuals; a second boosting fit of log residual^2 (heteroscedastic SD,
    calibrated so that the mean standardised square is 1); Gaussian copula of the standardised residuals."""
    r1, k1 = [], []
    for jn, (name, fname, tr, Z, ev) in enumerate(jobs):
        for m in range(Z.shape[1]):
            ok = np.where(~np.isnan(Z[:, m]))[0]
            of = rng2(seed, "defense_pit", "", "", "", "", "oof:%s:m%d" % (name, m)).permutation(len(ok)) % CF
            for k in range(CF):
                r1.append((fname, tr[ok[of != k]], Z[ok[of != k], m], [tr[ok[of == k]]], "l2", None,
                           rs_int(seed, "%s:oof:m%d:f%d" % (name, m, k))))
                k1.append((jn, m, "oof", k, ok, of))
            r1.append((fname, tr[ok], Z[ok, m], [ev], "l2", None, rs_int(seed, "%s:mean:m%d" % (name, m))))
            k1.append((jn, m, "mean", None, ok, of))
    out1 = fitpred(feats, r1, workers)
    res = {}  # (jn, m) -> (ok, oof residuals, mean on ev)
    for (jn, m, kind, k, ok, of), (pr_,) in zip(k1, out1):
        Z = jobs[jn][3]
        cur = res.setdefault((jn, m), {"ok": ok, "of": of, "r": np.zeros(len(ok)), "mu": None})
        if kind == "oof":
            cur["r"][of == k] = Z[ok[of == k], m] - pr_
        else:
            cur["mu"] = pr_
    # the variance head: fitted on all training writers for the evaluated rows, and out of fold (the folds of the
    # residuals) for the training writers, so that the calibration and the copula do not use in-sample predictions
    r2, k2 = [], []
    for (jn, m), cur in res.items():
        name, fname, tr = jobs[jn][0], jobs[jn][1], jobs[jn][2]
        ok, of, lr2 = cur["ok"], cur["of"], np.log(cur["r"] ** 2 + 1e-12)
        r2.append((fname, tr[ok], lr2, [jobs[jn][4]], "l2", None, rs_int(seed, "%s:var:m%d" % (name, m))))
        k2.append((jn, m, "ev", None))
        for k in range(CF):
            r2.append((fname, tr[ok[of != k]], lr2[of != k], [tr[ok[of == k]]], "l2", None,
                       rs_int(seed, "%s:varoof:m%d:f%d" % (name, m, k))))
            k2.append((jn, m, "oof", k))
    out2 = fitpred(feats, r2, workers) if MUTATE != "no_hetero" else [None] * len(k2)
    pvs = {}
    for (jn, m, kind, k), pv in zip(k2, out2):
        cur = pvs.setdefault((jn, m), {"ev": None, "tr": np.zeros(len(res[(jn, m)]["ok"]))})
        if pv is None:
            cur["ev"] = None
        elif kind == "ev":
            cur["ev"] = pv[0]
        else:
            cur["tr"][res[(jn, m)]["of"] == k] = pv[0]
    models = {}
    for (jn, m), cur in res.items():
        r = cur["r"]
        sd = float(np.sqrt(np.mean(r ** 2)))
        pv = pvs[(jn, m)]
        if pv["ev"] is None:
            s_ev, s_tr = np.full(len(jobs[jn][4]), sd), np.full(len(r), sd)
        else:
            v_ev, v_tr = np.exp(pv["ev"]), np.exp(pv["tr"])
            cal = float(np.mean(r ** 2 / v_tr))
            s_ev, s_tr = np.sqrt(cal * v_ev), np.sqrt(cal * v_tr)
        floor = 1e-3 * max(sd, 1e-12)
        mdl = models.setdefault(jn, {"mu": [], "sig": [], "E": np.full(jobs[jn][3].shape, np.nan)})
        mdl["mu"].append(cur["mu"])
        mdl["sig"].append(np.maximum(s_ev, floor))
        mdl["E"][cur["ok"], m] = r / np.maximum(s_tr, floor)
    out = {}
    for jn, mdl in models.items():
        C = pairwise_cov(mdl["E"])
        dd = np.sqrt(np.diag(C))
        dd = np.where(dd > 0, dd, 1.0)  # a constant (perfectly predicted) measure: no division by zero
        Cn = C / dd[:, None] / dd[None, :]
        np.fill_diagonal(Cn, 1.0)  # and its row of the copula is independent of the others
        P = psd(Cn)
        sd_ = np.sqrt(np.diag(P))
        out[jn] = (np.column_stack(mdl["mu"]), np.column_stack(mdl["sig"]), P / sd_[:, None] / sd_[None, :])
    return out


def loglik(z, mu, sig, C, cache):
    """Gaussian log-likelihood of the release z (nan dims marginalised) under each row (mu, sig) with copula C."""
    o = ~np.isnan(z)
    if not o.any():
        return np.zeros(len(mu))
    key = o.tobytes()
    if key not in cache:
        cache[key] = np.linalg.cholesky(C[np.ix_(o, o)])
    e = (z[o] - mu[:, o]) / sig[:, o]
    w = solve_triangular(cache[key], e.T, lower=True)
    return -0.5 * (w ** 2).sum(0) - np.log(sig[:, o]).sum(1)


def attack(seed, F7, Phi, Qhat, Zrel, Ztrain_of, fold_idx, prompts_of, cand_of, nc, workers, W):
    """Per-writer credits {(attacker, N): (W,)} of the release Zrel (W, d) and of the negative control. Ztrain_of(f)
    gives the targets (W, d) the attacker of evaluated pair f learns from (and the released values of pair f)."""
    feats = {"phi": Phi, "phiq": np.column_stack([Phi, Qhat.reshape(len(Phi), -1)])}
    jobs, jkey = [], []
    models = {}
    for f in (0, 1):
        tr, ev = attacker_rows(fold_idx, f), fold_idx[f]
        Zt = Ztrain_of(f)
        models[("M1", f)] = linear_attacker(F7[tr, :2], Zt[tr], F7[ev, :2], diag=True)
        models[("M2", f)] = linear_attacker(F7[tr], Zt[tr], F7[ev], diag=False)
        for name, fname in (("M4", "phi"), ("M4+", "phiq")):
            jobs.append(("%s:f%d" % (name, f), fname, tr, Zt[tr], ev))
            jkey.append((name, f))
    m4 = m4_attackers(jobs, feats, seed, workers)
    for jn, key in enumerate(jkey):
        models[key] = m4[jn]
    acc, acc_nc = {}, {}
    pos = np.full(W, -1)
    fold_of = np.full(W, -1)
    for f in (0, 1):
        pos[fold_idx[f]] = np.arange(len(fold_idx[f]))
        fold_of[fold_idx[f]] = f
    Zrel_of = {f: Ztrain_of(f) for f in (0, 1)} if Zrel is None else {0: Zrel, 1: Zrel}

    caches = {k: {} for k in models}

    def lls(i, z):
        """log-likelihood of the release z under every evaluated writer of i's pair, per attacker"""
        f = fold_of[i]
        return {att: loglik(z, *models[(att, f)], caches[(att, f)]) for att in ATTACKERS}

    Ns_ = sorted({N for (_, N) in cand_of})
    for i in range(W):
        if not any((i, N) in cand_of for N in Ns_):
            continue
        ll = lls(i, Zrel_of[fold_of[i]][i])
        for N in Ns_:
            cand = cand_of.get((i, N))
            if cand is None:
                continue
            for att in ATTACKERS:
                acc.setdefault((att, N), np.full(W, np.nan))[i] = float(D.credit_max(ll[att][pos[cand]]).mean())
    for (i, N), (b, cand) in nc.items():
        ll = lls(i, Zrel_of[fold_of[i]][b])  # B's release against A's candidate set
        for att in ATTACKERS:
            acc_nc.setdefault((att, N), np.full(W, np.nan))[i] = float(D.credit_max(ll[att][pos[cand]]).mean())
    return acc, acc_nc


def spearman_pairs(U):
    """(45,) Spearman of the column pairs of U (n, 10), pairwise complete."""
    d = U.shape[1]
    pairs = [(a, b) for a in range(d) for b in range(a + 1, d)]
    miss = np.isnan(U).any(axis=0)
    full = np.where(~miss)[0]
    Cc = np.full((d, d), np.nan)
    if len(full) >= 2 and len(U) >= 3:  # the columns without a missing value together (same as pairwise there)
        with np.errstate(invalid="ignore", divide="ignore"):
            Cc[np.ix_(full, full)] = np.corrcoef(rankdata(U[:, full], axis=0), rowvar=False)
    return np.array([aggregate.spearman(U[:, a], U[:, b]) if (miss[a] or miss[b]) else Cc[a, b] for a, b in pairs])


def linear_partial(X, Phi):
    """Ranks of each measure, linearly regressed on the text features; residuals (nan where missing)."""
    out = np.full(X.shape, np.nan)
    A = np.column_stack([np.ones(len(Phi)), Phi])
    for m in range(X.shape[1]):
        ok = ~np.isnan(X[:, m])
        r = rankdata(X[ok, m])
        beta, *_ = np.linalg.lstsq(A[ok], r, rcond=None)
        out[ok, m] = r - A[ok] @ beta
    return out


def dcor_test(A_, B_, g, perms=DCOR_PERMS):
    """Distance correlation of the rows of A_ and B_ (complete rows) and its permutation p-value."""
    def centred(Y):
        Dm = cdist(Y, Y)
        return Dm - Dm.mean(0) - Dm.mean(1)[:, None] + Dm.mean()
    a, b = centred(A_), centred(B_)
    va, vb = (a * a).mean(), (b * b).mean()
    if va <= 0 or vb <= 0:
        return None, None
    stat = (a * b).mean()
    hits = sum((a * b[np.ix_(p, p)]).mean() >= stat for p in (g.permutation(len(a)) for _ in range(perms)))
    return float(math.sqrt(max(stat, 0) / math.sqrt(va * vb))), (hits + 1) / (perms + 1)


def pit_core(seed, X, F7, Phi, prompts_of, fold_idx, cand_of, nc, workers):
    """Everything of analysis 12 that is per writer: u, u*, the credits of P and X(inf) and the preprocessing report."""
    W = len(X)
    U, Us, Qhat = np.full(X.shape, np.nan), np.full(X.shape, np.nan), np.zeros(X.shape + (len(QS),))
    pre = {"one_minus_r2": {}, "distance_correlation": {}}
    for f in (0, 1):
        rows = fold_idx[f]
        fold = cf_folds(seed, [prompts_of[i] for i in rows])
        Qhat[rows], U[rows], Us[rows], omr = publisher(Phi, X, rows, fold, seed, "pair%d" % f, workers)
        pre["one_minus_r2"]["pair%d" % f] = dict(zip(utility.METRICS[:X.shape[1]], omr))
        uu = U[rows][~np.isnan(U[rows])]
        pre.setdefault("u_decile_shares", {})["pair%d" % f] = [float(v) for v in
                                                             np.histogram(uu, bins=10, range=(0, 1))[0] / max(len(uu), 1)]
    Zp = to_z(U)
    acc_P, nc_P = attack(seed, F7, Phi, Qhat, Zp, lambda f: Zp, fold_idx, prompts_of, cand_of, nc, workers, W)
    Zx = {f: marginal_z(X, attacker_rows(fold_idx, f)) for f in (0, 1)}
    acc_X, _ = attack(seed, F7, Phi, Qhat, None, lambda f: Zx[f], fold_idx, prompts_of, cand_of, {}, workers, W)
    for f in (0, 1):
        rows = fold_idx[f]
        Ph = Phi[rows]
        sd = Ph.std(0)
        Ph = (Ph[:, sd > 0] - Ph[:, sd > 0].mean(0)) / sd[sd > 0]
        out = {}
        for nm, Y in (("u", U[rows]), ("x_gauss_rank", marginal_z(X, rows)[rows])):
            ok = ~np.isnan(Y).any(axis=1)
            dc, pv = dcor_test(Y[ok], Ph[ok], rng2(seed, "defense_pit", "", "", "", "", "dcor:%s:%d" % (nm, f)))
            out[nm] = {"dcor": dc, "p_perm": pv, "rows": int(ok.sum())}
        pre["distance_correlation"]["pair%d" % f] = out
    return U, Us, acc_P, nc_P, acc_X, pre


def strongest(atts, idx, R):
    """Point (max over attackers of the mean) and per-resample maximum over attackers."""
    boots = {a: aggregate._boot_mean(v[idx], R) for a, v in atts.items()}
    pts = {a: float(np.nanmean(v[idx])) for a, v in atts.items()}
    bmax, _ = aggregate._nanmax_rows(np.vstack([boots[a] for a in atts]))
    pick = max(pts, key=pts.get)
    return pts, boots, pick, bmax


def pit_match_verdict(N, ci):
    crit = D.CRIT / N
    if ci is None:
        return "undetermined"
    if ci[1] <= crit:
        return "prevented (measured)"
    if ci[0] > crit:
        return "not prevented"
    return "undetermined"


def matching_overall(verdicts, Ns):
    """Overall matching verdict of P: pass only if every requested N is prevented (a missing N is undetermined)."""
    v = [verdicts.get(N, "undetermined") for N in Ns]
    return ("pass" if v and all(x.startswith("prevented") for x in v) else
            "fail" if any(x == "not prevented" for x in v) else "undetermined")


def pit_cells(n_N):
    """Bonferroni cells of the matching of analysis 12: forms P and X(inf) x N."""
    return 2 * n_N


def utility_b1(U, Us, pr, prompts, R, cols):
    """D_b = mean over prompts of the median over the 45 pairs of |Spearman(u) - Spearman(u*)| for the sample and each
    resample (rows of U / Us are the sample's rows; R indexes them)."""
    def one(rows_of):
        return np.mean([np.median(np.abs(spearman_pairs(U[rows_of(p)]) - spearman_pairs(Us[rows_of(p)])))
                        for p in prompts])
    point = one(lambda p: np.where(pr == p)[0])
    boots = np.array([one(lambda p, b=b: R[b, cols[p]]) for b in range(len(R))])
    return float(point), boots


def run12(args, t0, seed, c):
    W, X, prompts, prompts_of = c["W"], c["X"], c["prompts"], c["prompts_of"]
    F7 = c["F7"]
    Phi = phi_matrix(F7, c["Fx"], prompts_of, prompts)
    U, Us, acc_P, nc_P, acc_X, pre = pit_core(seed, X, F7, Phi, prompts_of, c["fold_idx"], c["cand_of"], c["nc"],
                                              args.workers)
    print("analysis 12 per-writer work done (%.0f s)" % (time.time() - t0), flush=True)
    Ns = c["Ns"]
    report = {}
    for sname, mask in (("all", np.ones(W, bool)), ("main500", c["in_sample"])):
        idx = np.where(mask)[0]
        pr = np.array([prompts_of[i] for i in idx])
        R, cols = aggregate.resamples(seed, list(pr), sname)
        out = {"writers": int(len(idx)), "matching": {}}
        cells = pit_cells(len(Ns))
        verdicts = {N: "undetermined" for N in Ns}  # a cell that cannot be evaluated is undetermined (as analysis 9)
        for form, acc in (("P", acc_P), ("X(inf)", acc_X)):
            for N in Ns:
                atts = {a: acc[(a, N)] for a in ATTACKERS if (a, N) in acc}
                if not atts or all(np.all(np.isnan(v[idx])) for v in atts.values()):
                    continue
                pts, boots, pick, bmax = strongest(atts, idx, R)
                sim = D.ci_level(bmax, cells)
                cell = {"chance": 1.0 / N,
                        "attackers": {a: {"acc": pts[a], "x_chance": pts[a] * N, "ci": aggregate.ci(boots[a])}
                                      for a in atts},
                        "strongest": {"attacker": pick, "acc": pts[pick], "x_chance": pts[pick] * N,
                                      "ci": aggregate.ci(bmax), "simultaneous_ci": sim},
                        "verdict": pit_match_verdict(N, sim),
                        "writers": int(np.sum(~np.isnan(atts[pick][idx])))}
                if form == "P" and any((a, N) in nc_P for a in ATTACKERS):
                    nat = {a: nc_P[(a, N)] for a in ATTACKERS if (a, N) in nc_P}
                    if not all(np.all(np.isnan(v[idx])) for v in nat.values()):
                        npt, _, npick, nmax = strongest(nat, idx, R)
                        cell["negative_control"] = {"attacker": npick, "acc": npt[npick], "x_chance": npt[npick] * N,
                                                    "ci": aggregate.ci(nmax)}
                out["matching"]["%s|%d" % (form, N)] = cell
                if form == "P":
                    verdicts[N] = cell["verdict"]
        Ui, Usi, Xi, Phii = U[idx], Us[idx], X[idx], Phi[idx]
        point, boots = utility_b1(Ui, Usi, pr, prompts, R, cols)
        ci = aggregate.ci(boots)
        pair_names = ["%s~%s" % (utility.METRICS[a], utility.METRICS[b]) for a in range(M10) for b in range(a + 1, M10)]
        rho = {nm: [] for nm in ("u", "u_star", "x", "linear_partial")}
        lin_diff = []
        for p in prompts:
            r_ = np.where(pr == p)[0]
            su = spearman_pairs(Ui[r_])
            sl = spearman_pairs(linear_partial(Xi[r_], Phii[r_]))
            for nm, v in (("u", su), ("u_star", spearman_pairs(Usi[r_])), ("x", spearman_pairs(Xi[r_])),
                          ("linear_partial", sl)):
                rho[nm].append(v)
            lin_diff.append(float(np.median(np.abs(su - sl))))
        uv = D.util_verdict(ci)
        out["utility"] = {"D_b": point, "D_b_ci": ci, "verdict": uv,
                          "linear_partial_median_abs_diff": float(np.mean(lin_diff)),
                          "spearman_mean_over_prompts": {nm: dict(zip(pair_names, map(float, np.mean(v, axis=0))))
                                                         for nm, v in rho.items()}}
        mv = matching_overall(verdicts, Ns)
        out["matching_verdict_P"] = mv
        out["matching_verdict_P_by_N"] = {str(N): v for N, v in verdicts.items()}
        out["P"] = ("compatible" if mv == "pass" and uv == "pass" else
                    "incompatible" if mv == "fail" or uv == "fail" else "undetermined")
        report[sname] = out
        print("analysis 12 %s done (%.0f s)" % (sname, time.time() - t0), flush=True)
    params = {"N": Ns, "quantiles": QS, "quantile_boosting": QUANTILE_KW, "cross_fitting_folds": CF, "u_clip": list(U_CLIP), "attackers": list(ATTACKERS),
              "criterion_x_chance": D.CRIT, "utility_margin": D.MARGIN, "alpha": D.ALPHA, "bootstrap": aggregate.B,
              "bonferroni_cells": {"matching": pit_cells(len(Ns)), "utility": 1}, "text_features": Phi.shape[1],
              "dcor_permutations": DCOR_PERMS, "expected": EXPECTED["P"]}
    extra = {"preprocessing": pre, "missing_values": {m: int(np.isnan(X[:, j]).sum()) for j, m in enumerate(utility.METRICS)}}
    return finish(args, t0, c, params, report,
                  "exploratory analysis 12 (decided after the results of analyses 9 and 10); per-writer conditional "
                  "ranks of the 10 measures, no score, no noise, no guarantee: measured against the attackers tried; "
                  "aggregates only", extra)


# ================================================================ shared: data, controls, candidates, output

def _writer_work2(task):
    """defense._writer_work and the 12 extra text summaries (computed in the worker; the text is not returned)."""
    w, _ = task
    r = D._writer_work(task)
    return r + ((None if r[2] else text_features_extra(w.text)),)


def prepare(args, seed):
    writers = run_main.load_writers(args.source, seed, args)
    order = sorted(writers, key=lambda w: (w.prompt, w.writer))
    tasks = [(w, seed) for w in order]
    if args.workers > 1:
        with ProcessPoolExecutor(args.workers) as ex:
            res = list(ex.map(_writer_work2, tasks, chunksize=8))
    else:
        res = [_writer_work2(t) for t in tasks]
    excluded, kept = {}, []
    for w, r in zip(order, res):
        if r[2]:
            excluded[r[2]] = excluded.get(r[2], 0) + 1
        else:
            kept.append((w, r))
    W = len(kept)
    prompts_of = [r[0] for _, r in kept]
    ids_of = [r[1] for _, r in kept]
    X = np.array([[np.nan if v is None else v for v in r[3]] for _, r in kept], dtype=float)
    S = np.array([r[5] for _, r in kept], dtype=float)
    F7 = np.array([r[6] for _, r in kept], dtype=float)
    Fx = np.array([r[7] for _, r in kept], dtype=float)
    prompts = sorted(set(prompts_of))
    by_prompt = {p: [i for i in range(W) if prompts_of[i] == p] for p in prompts}
    pool_ids = {p: [ids_of[i] for i in by_prompt[p]] for p in prompts}
    fold_a, fold_b = matching.split_folds(seed, prompts)
    fold_of = {p: (0 if p in fold_a else 1) for p in prompts}
    sample = matching.eval_sample(seed, pool_ids, args.per_prompt_sample)
    in_sample = np.array([ids_of[i] in set(sample[prompts_of[i]]) for i in range(W)])
    sizes_all = {p: len(by_prompt[p]) for p in prompts}
    sizes_500 = {p: len(sample[p]) for p in prompts}

    controls = {}  # as analysis 9
    if args.compare_main:
        with open(args.compare_main, encoding="utf-8") as f:
            want = json.load(f)
        controls["sample sizes as main.json"] = want["sample_sizes"] == sizes_500
        controls["folds as main.json"] = want["folds"] == [fold_a, fold_b]
    if args.compare_all:
        with open(args.compare_all, encoding="utf-8") as f:
            controls["writers as main_all.json"] = json.load(f)["writers_after_exclusion"] == sizes_all
    if args.main_cache:
        import dp_utility_r0
        task_max = {p: max(kept[i][1][4] for i in by_prompt[p]) for p in prompts}
        ctasks = [(kept[i][0], seed, task_max[prompts_of[i]]) for i in range(W) if in_sample[i]]
        if args.workers > 1:
            with ProcessPoolExecutor(args.workers) as ex:
                mine = list(ex.map(D._control_work, ctasks, chunksize=4))
        else:
            mine = [D._control_work(t) for t in ctasks]
        cache = dp_utility_r0.load_main_of(args.main_cache, [(p, w) for p, w, _ in mine])
        diff = sum(1 for p, w, v in mine
                   if run_main._clean([cache[(p, w)]["utility"]["R0"][k] for k in utility.METRICS]) != run_main._clean(v))
        controls["R0 measures of the sample identical to the main cache"] = diff == 0
    for name, ok in controls.items():
        print("positive control %s: %s" % (name, "ok" if ok else "FAILED"), flush=True)
    if not all(controls.values()):
        raise SystemExit(2)

    fold_idx = {f: np.array([i for i in range(W) if fold_of[prompts_of[i]] == f]) for f in (0, 1)}
    Ns = list(args.ns)
    cand_of, nc = {}, {}
    if args.analysis == 12:  # candidate sets and the negative-control writer B as analysis 9
        for i in range(W):
            p = prompts_of[i]
            base = by_prompt[p][0]
            for N in Ns:
                rows = []
                for d in range(matching.DRAWS[N]):
                    dec = matching.draw_decoys(seed, p, ids_of[i], N, pool_ids[p], {i - base}, d)
                    if dec is None:
                        break
                    rows.append([i] + [base + j for j in dec[0]])
                if rows:
                    cand_of[(i, N)] = np.array(rows)
        for i in np.where(in_sample)[0]:
            p = prompts_of[i]
            base = by_prompt[p][0]
            others = [x for x in pool_ids[p] if x != ids_of[i]]
            b = base + pool_ids[p].index(others[int(seeds.rng(seed, "negative_control", p, ids_of[i]).integers(0, len(others)))])
            for N in (10, 1000):
                if N not in Ns:
                    continue
                rows = []
                for d in range(matching.DRAWS[N]):
                    dec = matching.draw_decoys(seed, p, ids_of[i], N, pool_ids[p], {i - base, b - base}, d)
                    if dec is None:
                        break
                    rows.append([i] + [base + j for j in dec[0]])
                if rows:
                    nc[(i, N)] = (b, np.array(rows))
    return dict(W=W, X=X, S=S, F7=F7, Fx=Fx, prompts=prompts, prompts_of=prompts_of, in_sample=in_sample,
                fold_a=fold_a, fold_b=fold_b, fold_idx=fold_idx, sizes_all=sizes_all, sizes_500=sizes_500,
                controls=controls, excluded=excluded, Ns=Ns, cand_of=cand_of, nc=nc)


def finish(args, t0, c, params, report, note, extra=None):
    result = {"seed_file_sha256": run_main._sha(os.path.join(HERE, "..", "SEED")),
              "config_sha256": run_main._sha(os.path.join(HERE, "..", "config.json")),
              "code_sha256": run_main._sha(os.path.abspath(__file__)),
              "code_sha256_defense": run_main._sha(os.path.join(HERE, "defense.py")),
              "source": args.source, "analysis": args.analysis, "excluded": c["excluded"],
              "sample_sizes": {"all": c["sizes_all"], "main500": c["sizes_500"]},
              "folds": [c["fold_a"], c["fold_b"]],
              "positive_controls": {k: bool(v) for k, v in c["controls"].items()},
              "parameters": params, "note": note, "samples": report, "seconds": round(time.time() - t0)}
    result.update(extra or {})
    if MUTATE:
        result["mutate"] = MUTATE
    D.write_json(args.out, result)
    return result


def run(args):
    t0 = time.time()
    if MUTATE:
        parts = os.path.normpath(os.path.abspath(args.out)).split(os.sep)
        if "results" in parts and ".tmp" not in parts:
            raise SystemExit("DEF2_MUTATE is set: not writing into results/")
    seed = seeds.read_seed()
    c = prepare(args, seed)
    return (run11 if args.analysis == 11 else run12)(args, t0, seed, c)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--analysis", type=int, choices=[11, 12], required=True)
    ap.add_argument("--source", choices=["klicke", "synthetic"], default="klicke")
    ap.add_argument("--root")
    ap.add_argument("--per-prompt", type=int, default=None, help="with --source synthetic")
    ap.add_argument("--per-prompt-sample", type=int, default=125)
    ap.add_argument("--ns", type=int, nargs="+", default=NS)
    ap.add_argument("--main-cache")
    ap.add_argument("--compare-main")
    ap.add_argument("--compare-all")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    if args.source == "klicke" and not (args.main_cache and args.compare_main and args.compare_all):
        raise SystemExit("--source klicke needs --main-cache, --compare-main and --compare-all (positive controls)")
    run(args)


if __name__ == "__main__":
    main()
