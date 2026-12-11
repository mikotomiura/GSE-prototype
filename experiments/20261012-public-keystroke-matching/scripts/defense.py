"""Exploratory analysis 9 (notes.md, "Exploratory analyses, part 5"): release forms that do not release the record.
M(inf): the 10 process measures and the score per writer, no noise (reference). L(eps): the same 11 values with
writer-level local eps-differential privacy. C(eps): per-prompt aggregates only, with writer-level central eps-DP.
Decided after the main computation and analyses 1-8 (decision 100 and decision 3 of the strengthening task); the
procedure and the criteria were committed before this script was written (commit 2c2a12eb).

Only aggregates are written: no writer ID, no per-writer value, no text, no feature of a text.

    python -I scripts/defense.py --source klicke --root raw/klicke/extracted/WritingTask \
        --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
        --compare-all results/main_all.json --workers 12 --out results/exploratory_defense.json

Exploratory analysis 10 (notes.md, "Exploratory analyses, part 6"; decisions 5 and 6, decided after the results of
analysis 9): with --single, one measure and the score per writer (2 values), for each of the 10 measures, writer-level
local eps-DP, attacker M3 and the negative control only; the output is results/exploratory_defense_single.json.

The self-test (scripts/selftest_defense.py) runs it on the synthetic corpus without the cache controls.
The cache folder is trusted (pickle): point it only at a folder run_main.py wrote.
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

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import aggregate  # noqa: E402
import corpus  # noqa: E402
import forms  # noqa: E402
import matching  # noqa: E402
import run_main  # noqa: E402
import seeds  # noqa: E402
import utility  # noqa: E402

MUTATE = os.environ.get("DEF_MUTATE", "")

EPS = [0.25, 0.5, 1.0, 2.0, 4.0, 8.0]
NS = [10, 100, 1000]
G = 1000  # quantisation grid: values 0..G
R_NOISE = 5  # noise redraws per writer and eps for the matching
Q_LO, Q_HI = 0.05, 0.95  # clipping quantiles on the training writers
CRIT = 2.0  # "prevented": at most CRIT / N
MARGIN = 0.1  # utility: |U2 - r| at most MARGIN
ALPHA = 0.05
N_VALUES = 11  # 10 measures + score
C_STATS = 3 * len(utility.METRICS) + 2  # sum, sum of squares, sum of products with the score per measure; score sums
NAMES = list(utility.METRICS) + ["score"]
PUNCT = set(".,;:!?'\"()-")


# ---------------------------------------------------------------- randomness and the mechanism

def rng(seed, use, prompt="", writer="", N="", k="", draw=""):
    """As seeds.rng (same formula) for the uses of this analysis, which seeds.USES does not list (seeds.py is in the
    fingerprint of the main cache and is not changed)."""
    if use not in ("defense", "defense_c", "defense_single"):
        raise ValueError(use)
    s = f"{seed}:{use}:{prompt}:{writer}:{N}:{k}:{draw}"
    return np.random.default_rng(int.from_bytes(hashlib.sha256(s.encode()).digest()[:8], "big"))


def rate_local(eps):
    """-log(alpha) of the two-sided geometric noise of one of the 11 values (eps / 11 each, sensitivity G)."""
    e = eps / N_VALUES
    if MUTATE == "half_noise":
        e = 2 * e
    return e / G


EPS_SINGLE = [0.5, 1.0, 2.0, 4.0, 6.0, 8.0, 12.0, 16.0]
N_SINGLE = 2  # one measure + the score


def rate_single(eps):
    """-log(alpha) of each of the 2 values of analysis 10 (eps / 2 each, sensitivity G)."""
    e = eps / N_SINGLE
    if MUTATE == "half_noise":
        e = 2 * e
    return e / G


def single_cells(n_eps, n_N):
    """Bonferroni cells of analysis 10: one family over the 10 measures (decision 6)."""
    k = 1 if MUTATE == "per_measure_family" else len(utility.METRICS)
    return k * n_eps * n_N, k * n_eps


def dlap(g, rate, size):
    """Two-sided geometric noise: P(Z = z) proportional to exp(-rate * |z|) (Z = G1 - G2, as analysis 2);
    1 - alpha is taken as -expm1(-rate), exact also when rate is near 0 (sensitivity G^2)."""
    p = -math.expm1(-rate)
    if MUTATE == "no_noise":
        return np.zeros(size, dtype=np.int64)
    return g.geometric(p, size) - g.geometric(p, size)


def dlap_var(rate):
    return 2 * math.exp(-rate) / math.expm1(-rate) ** 2


def c_rates(eps):
    """{statistic: -log(alpha)} of the central mechanism: eps / 32 each, sensitivity G for the sums of q and of the
    score, G^2 for the sums of squares and of products."""
    e = eps / C_STATS
    if MUTATE == "half_noise":
        e = 2 * e
    g2 = G if MUTATE == "c_sens_g" else G * G
    return {"sx": e / G, "sxx": e / g2, "sxs": e / g2, "ss": e / G, "sss": e / g2}


def prompt_mean(vals):
    """Mean over the prompts; nan when any prompt is undefined (the measure is then not usable: d = inf)."""
    a = np.array(vals, dtype=float)
    if MUTATE == "nanmean":
        with np.errstate(invalid="ignore"), np.testing.suppress_warnings() as sup:
            sup.filter(RuntimeWarning)
            return np.nanmean(a, axis=0)
    return a.mean(axis=0)


def training_q(X, S, consts, f, tr):
    """The training writers tr of the model for evaluation fold f, quantised with that fold's constants (the
    scale on which the model is evaluated)."""
    return quantize(X[tr], S[tr], consts[(1 - f) if MUTATE == "train_scale" else f])[0]


def bound(eps, N):
    """B(eps, N) = e^eps / (e^eps + N - 1): no attacker beats it when the candidates are equally likely."""
    return math.exp(eps) / (math.exp(eps) + N - 1)


# ---------------------------------------------------------------- per writer

def text_features(text):
    """log letters-and-digits, log words, mean and SD of word length, log1p punctuation, paragraphs, sentences."""
    words = re.findall(r"[A-Za-z0-9]+", text)
    lens = np.array([len(x) for x in words], dtype=float)
    chars = float(lens.sum())
    punct = sum(1 for c in text if c in PUNCT)
    paras = sum(1 for line in text.split("\n") if line.strip())
    sents = len(re.findall(r"[.!?]+", text))
    return [math.log(max(chars, 1.0)), math.log(max(len(words), 1)),
            float(lens.mean()) if len(lens) else 0.0, float(lens.std()) if len(lens) else 0.0,
            math.log1p(punct), math.log1p(paras), math.log1p(sents)]


def _writer_work(task):
    """(prompt, writer, exclusion, 10 measures with the own-maximum denominator, interval max, score, features)."""
    w, seed = task
    w.text = (w.text or "").replace("\r\n", "\n")
    rows = run_main._read_active(w)
    why = corpus.exclusion_reason(w)
    if why:
        run_main._drop_rows(w)
        return w.prompt, w.writer, why, None, None, None, None
    rel = forms.release(rows, "R0", seed, w.prompt, w.writer)
    im = utility.interval_max(rel)
    m = utility.metrics(rel, im)
    run_main._drop_rows(w)
    return (w.prompt, w.writer, None, [m[k] for k in utility.METRICS], im, float(w.score),
            text_features(w.text))


def _control_work(task):
    """The 10 measures with the main computation's denominator (positive control)."""
    w, seed, tm = task
    rows = run_main._read_active(w)
    m = utility.metrics(forms.release(rows, "R0", seed, w.prompt, w.writer), tm)
    run_main._drop_rows(w)
    return w.prompt, w.writer, [m[k] for k in utility.METRICS]


# ---------------------------------------------------------------- constants, quantisation

def constants(X, S, idx):
    """Clipping interval, fill value per measure and the score interval from the writers idx (the training fold)."""
    out = {"L": [], "U": [], "fill": []}
    for j in range(X.shape[1]):
        v = X[idx, j]
        v = v[~np.isnan(v)]
        lo, hi = np.quantile(v, [Q_LO, Q_HI])
        out["L"].append(float(lo))
        out["U"].append(float(hi))
        out["fill"].append(float(np.median(v)))
    s = S[idx]
    out["L"].append(float(s.min()))
    out["U"].append(float(s.max()))
    out["fill"].append(float(np.median(s)))
    return out


def fold_constants(X, S, fold_idx):
    """Constants of each evaluation fold f from the writers of the other fold (never from fold f itself)."""
    out = {}
    for f in (0, 1):
        src = fold_idx[f] if MUTATE == "const_from_eval" else fold_idx[1 - f]
        c = constants(X, S, src)
        bad = [NAMES[j] for j in range(N_VALUES) if not c["U"][j] > c["L"][j]]
        if bad:
            raise SystemExit("degenerate clipping interval (fold %d): %s" % (f, ", ".join(bad)))
        out[f] = c
    return out


def quantize(X, S, c):
    """(n, 11) integers in 0..G; the number of filled values per measure."""
    V = np.column_stack([X, S]).astype(float)
    filled = np.isnan(V).sum(axis=0)
    fill = np.array(c["fill"])
    V = np.where(np.isnan(V), fill, V)
    L, U = np.array(c["L"]), np.array(c["U"])
    V = np.clip(V, L, U)
    return np.rint(G * (V - L) / (U - L)).astype(np.int64), filled[:len(utility.METRICS)]


# ---------------------------------------------------------------- attackers

def credit_min(dist):
    """dist (D, N): candidate 0 is true; 1/k when it is among the k minima."""
    mn = dist.min(axis=1, keepdims=True)
    tie = dist <= mn
    return np.where(tie[:, 0], 1.0 / tie.sum(axis=1), 0.0)


def credit_min_axis(dist):
    """dist (..., N): candidate 0 is true; 1/k when it is among the k minima (over the last axis)."""
    mn = dist.min(axis=-1, keepdims=True)
    tie = dist <= mn
    return np.where(tie[..., 0], 1.0 / tie.sum(axis=-1), 0.0)


def single_credits(Qc, ys):
    """M3 credit of analysis 10 per measure: Qc (D, N, 11) candidate values (candidate 0 true), ys (r, 10, 2) the
    released (measure m, score) per redraw; (10,) mean over redraws and draws of the credit with the L1 distance
    |q_m - y_m| + |q_s - y_s| over the N candidates."""
    M10 = Qc.shape[-1] - 1
    dm = np.abs(Qc[None, :, :, :M10] - ys[:, None, None, :, 0])  # (r, D, N, 10)
    ds = np.abs(Qc[None, :, :, -1:] - ys[:, None, None, :, 1])  # (r, D, N, 10)
    return credit_min_axis(np.moveaxis(dm + ds, 2, -1)).mean(axis=(0, 1))  # over (r, D, 10, N) -> (10,)


def credit_max(ll):
    return credit_min(-ll)


class TextModel:
    """Gaussian prediction of the 10 measures (grid units) from text features (+ the candidate's score)."""

    def __init__(self, F, T, diag):
        A = np.column_stack([np.ones(len(F)), F])
        self.beta, *_ = np.linalg.lstsq(A, T, rcond=None)
        with np.errstate(all="ignore"):
            res = T - A @ self.beta
            S = res.T @ res / max(len(T) - A.shape[1], 1)
        if not np.isfinite(S).all():
            raise SystemExit("a text model has a non-finite covariance")
        self.S = np.diag(np.diag(S)) if diag else S

    def predict(self, F):
        with np.errstate(all="ignore"):  # Accelerate (macOS) flags spurious matmul warnings; checked below
            out = np.column_stack([np.ones(len(F)), F]) @ self.beta
        if not np.isfinite(out).all():
            raise SystemExit("a text model predicted a non-finite value")
        return out

    def chol(self, extra_var):
        S = self.S + extra_var * np.eye(self.S.shape[0])
        return np.linalg.cholesky(S + 1e-9 * np.trace(S) / len(S) * np.eye(len(S)))


def whiten(Lc, V):
    """L^-1 v for each row v of V (..., 10)."""
    sh = V.shape
    return solve_triangular(Lc, V.reshape(-1, sh[-1]).T, lower=True).T.reshape(sh)


# ---------------------------------------------------------------- utility

def pearson(a, b):
    if len(a) < 3 or a.std() == 0 or b.std() == 0:
        return np.nan
    return float(np.corrcoef(a, b)[0, 1])


def corrected(x, s, var):
    """Correlation corrected for independent noise of known variance on both; nan where undefined; clipped to
    [-1, 1] (the second value says whether it was)."""
    if len(x) < 3:
        return np.nan, False
    vx, vs = x.var(ddof=1) - var, s.var(ddof=1) - var
    if vx <= 0 or vs <= 0:
        return np.nan, False
    r = np.cov(x, s, ddof=1)[0, 1] / math.sqrt(vx * vs)
    return float(np.clip(r, -1, 1)), bool(abs(r) > 1)


def c_release(Q, g, eps):
    """The 32 noisy statistics of one prompt (grid units) and n."""
    x, s = Q[:, :len(utility.METRICS)].astype(float), Q[:, -1].astype(float)
    rt = c_rates(eps)
    vals = {"sx": x.sum(0), "sxx": (x ** 2).sum(0), "sxs": (x * s[:, None]).sum(0), "ss": s.sum(), "sss": (s ** 2).sum()}
    out = {k: v + dlap(g, rt[k], np.shape(v)) for k, v in vals.items()}
    out["n"] = len(Q)
    return out


def c_corr(st):
    n = st["n"]
    num = n * st["sxs"] - st["sx"] * st["ss"]
    dx = n * st["sxx"] - st["sx"] ** 2
    ds = n * st["sss"] - st["ss"] ** 2
    with np.errstate(invalid="ignore", divide="ignore"):
        r = np.where((dx > 0) & (ds > 0), num / np.sqrt(np.where(dx > 0, dx, 1) * max(ds, 1e-300)), np.nan)
    return np.clip(r, -1, 1)


def discrepancy(u, ref):
    """d_m = |u - ref|, infinite where u is undefined or of the other sign; D = median over the measures."""
    d = np.where(np.isnan(u) | (np.sign(u) != np.sign(ref)), np.inf, np.abs(u - ref))
    return float(np.median(d))


# ---------------------------------------------------------------- main

def ci_level(v, cells):
    """Two-sided percentile interval with a Bonferroni level over `cells` cells; inf kept as inf."""
    v = np.asarray(v, dtype=float)
    v = v[~np.isnan(v)]
    if not len(v):
        return None
    a = ALPHA / cells / 2
    lo, hi = np.quantile(v, [a, 1 - a]) if np.isfinite(v).all() else (np.sort(v)[int(math.floor(a * (len(v) - 1)))],
                                                                       np.sort(v)[int(math.ceil((1 - a) * (len(v) - 1)))])
    return [float(lo), float(hi)]


def match_verdict(eps, N, ci):
    crit = CRIT / N
    if bound(eps, N) <= crit:
        return "prevented (proof)"
    if ci is None:
        return "undetermined"
    if ci[1] <= crit:
        return "prevented (measured)"
    if ci[0] > crit:
        return "not prevented"
    return "undetermined"


def util_verdict(ci):
    if ci is None:
        return "undetermined"
    if ci[1] <= MARGIN:
        return "pass"
    if ci[0] > MARGIN:
        return "fail"
    return "undetermined"


def load(args, seed):
    writers = run_main.load_writers(args.source, seed, args)
    order = sorted(writers, key=lambda w: (w.prompt, w.writer))
    tasks = [(w, seed) for w in order]
    if args.workers > 1:
        with ProcessPoolExecutor(args.workers) as ex:
            out = list(ex.map(_writer_work, tasks, chunksize=8))
    else:
        out = [_writer_work(t) for t in tasks]
    excluded, kept = {}, []
    for w, r in zip(order, out):
        if r[2]:
            excluded[r[2]] = excluded.get(r[2], 0) + 1
        else:
            kept.append((w, r))
    return kept, excluded


def run(args):
    t0 = time.time()
    if MUTATE:
        parts = os.path.normpath(os.path.abspath(args.out)).split(os.sep)
        if "results" in parts and ".tmp" not in parts:
            raise SystemExit("DEF_MUTATE is set: not writing into results/")
    seed = seeds.read_seed()
    kept, excluded = load(args, seed)
    W = len(kept)
    prompts_of = [r[0] for _, r in kept]
    ids_of = [r[1] for _, r in kept]
    X = np.array([[np.nan if v is None else v for v in r[3]] for _, r in kept], dtype=float)
    S = np.array([r[5] for _, r in kept], dtype=float)
    Fall = np.array([r[6] for _, r in kept], dtype=float)
    prompts = sorted(set(prompts_of))
    by_prompt = {p: [i for i in range(W) if prompts_of[i] == p] for p in prompts}
    pool_ids = {p: [ids_of[i] for i in by_prompt[p]] for p in prompts}  # sorted: kept is in (prompt, writer) order
    fold_a, fold_b = matching.split_folds(seed, prompts)
    fold_of = {p: (0 if p in fold_a else 1) for p in prompts}
    sample = matching.eval_sample(seed, {p: pool_ids[p] for p in prompts}, args.per_prompt_sample)
    in_sample = np.array([ids_of[i] in set(sample[prompts_of[i]]) for i in range(W)])
    sizes_all = {p: len(by_prompt[p]) for p in prompts}
    sizes_500 = {p: len(sample[p]) for p in prompts}

    # positive controls (klicke only)
    controls = {}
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
        tasks = [(kept[i][0], seed, task_max[prompts_of[i]]) for i in range(W) if in_sample[i]]
        if args.workers > 1:
            with ProcessPoolExecutor(args.workers) as ex:
                mine = list(ex.map(_control_work, tasks, chunksize=4))
        else:
            mine = [_control_work(t) for t in tasks]
        cache = dp_utility_r0.load_main_of(args.main_cache, [(p, w) for p, w, _ in mine])
        diff = sum(1 for p, w, v in mine
                   if run_main._clean([cache[(p, w)]["utility"]["R0"][k] for k in utility.METRICS]) != run_main._clean(v))
        controls["R0 measures of the sample identical to the main cache"] = diff == 0
    for name, ok in controls.items():
        print("positive control %s: %s" % (name, "ok" if ok else "FAILED"), flush=True)
    if not all(controls.values()):
        raise SystemExit(2)

    # constants per evaluation fold, from the other fold's writers
    fold_idx = {f: np.array([i for i in range(W) if fold_of[prompts_of[i]] == f]) for f in (0, 1)}
    consts = fold_constants(X, S, fold_idx)
    Q, filled = np.zeros((W, N_VALUES), dtype=np.int64), {}
    for f in (0, 1):
        Q[fold_idx[f]], filled[f] = quantize(X[fold_idx[f]], S[fold_idx[f]], consts[f])
    filled_count = {m: int(sum(filled[f][j] for f in (0, 1))) for j, m in enumerate(utility.METRICS)}
    V = np.column_stack([X, S])
    clipped = {}
    for j in range(N_VALUES):
        n = 0
        for f in (0, 1):
            v = V[fold_idx[f], j]
            v = v[~np.isnan(v)]
            n += int(np.sum((v < consts[f]["L"][j]) | (v > consts[f]["U"][j])))
        clipped[NAMES[j]] = n

    # candidate sets (as the main computation) and the negative-control writer B
    Ns = [n for n in args.ns]
    cand_of = {}
    for i in range(W):
        p = prompts_of[i]
        base = by_prompt[p][0]
        me = i - base
        for N in Ns:
            rows = []
            for d in range(matching.DRAWS[N]):
                dec = matching.draw_decoys(seed, p, ids_of[i], N, pool_ids[p], {me}, d)
                if dec is None:
                    break
                rows.append([i] + [base + j for j in dec[0]])
            if rows:
                cand_of[(i, N)] = np.array(rows)
    nc = {}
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

    if args.single:
        return run_single(args, t0, seed, dict(
            W=W, X=X, S=S, Q=Q, prompts=prompts, prompts_of=prompts_of, ids_of=ids_of, in_sample=in_sample,
            fold_a=fold_a, fold_b=fold_b, sizes_all=sizes_all, sizes_500=sizes_500, controls=controls,
            excluded=excluded, filled_count=filled_count, clipped=clipped, Ns=Ns, cand_of=cand_of, nc=nc))

    # text-only attackers: models per evaluation fold trained on the other fold
    feats = {"M1": Fall[:, :2], "M2": Fall}
    M10 = len(utility.METRICS)

    def models_for(eps):
        """{(name, version, with_score): (whitened predictions (W, 10), chol per fold)} for eps (None: no noise)."""
        out = {}
        rate = rate_local(eps) if eps is not None else None
        var = dlap_var(rate) if rate is not None else 0.0
        noise = np.zeros((W, M10))
        if eps is not None:
            for i in range(W):
                g = rng(seed, "defense", prompts_of[i], ids_of[i], "", "", "eps:%s:train" % eps)
                noise[i] = dlap(g, rate, M10)
        for name, F in feats.items():
            for with_score in (True, False):
                for version in (("i", "ii") if eps is not None else ("i",)):
                    zpred, chol = np.zeros((W, M10)), {}
                    for f in (0, 1):
                        tr, ev = fold_idx[1 - f], fold_idx[f]
                        Qtr = training_q(X, S, consts, f, tr)
                        T = Qtr[:, :M10].astype(float) + (noise[tr] if version == "ii" else 0.0)
                        Ftr = np.column_stack([F[tr], Qtr[:, -1]]) if with_score else F[tr]
                        Fev = np.column_stack([F[ev], Q[ev, -1]]) if with_score else F[ev]
                        mdl = TextModel(Ftr, T, diag=(name == "M1"))
                        chol[f] = mdl.chol(var if version == "i" else 0.0)
                        zpred[ev] = whiten(chol[f], mdl.predict(Fev))
                    out[(name, version, with_score)] = (zpred, chol)
        return out

    def released(i, eps, r):
        g = rng(seed, "defense", prompts_of[i], ids_of[i], "", "", "eps:%s:r%d" % (eps, r))
        return Q[i] + dlap(g, rate_local(eps), N_VALUES)

    # per-writer credits: acc[(form, attacker, N)] = (W,) with nan outside
    acc = {}

    def put(key, i, v):
        acc.setdefault(key, np.full(W, np.nan))[i] = v

    eps_list = [None] + EPS
    for eps in eps_list:
        form = "M(inf)" if eps is None else "L(%g)" % eps
        mods = models_for(eps)
        rate = rate_local(eps) if eps is not None else None
        for i in range(W):
            ys = (Q[i][None].astype(float) if eps is None else
                  np.array([released(i, eps, r) for r in range(R_NOISE)], dtype=float))  # (r, 11)
            f = fold_of[prompts_of[i]]
            wy = {k: whiten(ch[f], ys[:, :M10]) for k, (_, ch) in mods.items()}  # (r, 10)
            for N in Ns:
                cand = cand_of.get((i, N))
                if cand is None:
                    continue
                Qc = Q[cand]  # (D, N, 11)
                if eps is not None:
                    put((form, "M3", N), i, float(np.mean([credit_min(np.abs(Qc - y).sum(-1)).mean() for y in ys])))
                for key, (zpred, _) in mods.items():
                    name, version, with_score = key
                    zc = zpred[cand]  # (D, N, 10)
                    vals = []
                    for r in range(len(ys)):
                        ll = -0.5 * ((zc - wy[key][r]) ** 2).sum(-1)
                        if with_score:
                            dz = np.abs(Qc[:, :, -1] - ys[r, -1])
                            ll = ll + (-rate * dz if rate is not None else np.where(dz == 0, 0.0, -np.inf))
                        vals.append(credit_max(ll).mean())
                    put((form, "%s-%s%s" % (name, version, "" if with_score else "-noscore"), N), i, float(np.mean(vals)))
        if eps is not None:
            for (i, N), (b, cand) in nc.items():
                y = released(b, eps, 0).astype(float)
                put((form + "|negative control", "M3", N), i, float(credit_min(np.abs(Q[cand] - y).sum(-1)).mean()))
        print("eps %s done (%.0f s)" % (eps, time.time() - t0), flush=True)

    # aggregates per sample
    report = {}
    for sname, mask in (("all", np.ones(W, bool)), ("main500", in_sample)):
        idx = np.where(mask)[0]
        R, cols = aggregate.resamples(seed, [prompts_of[i] for i in idx], sname)
        n_cells = len(EPS) * len(Ns)
        out = {"writers": int(len(idx)), "matching": {}, "utility": {}}
        groups = {}
        for (form, att, N), v in acc.items():
            groups.setdefault((form, N), {})[att] = v[idx]
        for (form, N), atts in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1])):
            eps = None if form.startswith("M(") else float(re.findall(r"\(([^)]+)\)", form)[0])
            cell = {"chance": 1.0 / N, "attackers": {}}
            boots = {}
            for att, v in sorted(atts.items()):
                if np.all(np.isnan(v)):
                    continue
                bm = aggregate._boot_mean(v, R)
                boots[att] = bm
                pt = float(np.nanmean(v))
                cell["attackers"][att] = {"acc": pt, "x_chance": pt * N, "ci": aggregate.ci(bm),
                                          "writers": int(np.sum(~np.isnan(v)))}
            with_s = [a for a in boots if a != "M3" and not a.endswith("noscore")]
            no_s = [a for a in boots if a.endswith("noscore")]
            # M(inf): the main text-only attacker uses the 10 measures only (notes, implementation choices); the score
            # version is listed as secondary. L(eps): the score version is the main one.
            pairs = ((("text_only_strongest", no_s), ("text_only_strongest_with_score", with_s)) if eps is None
                     else (("text_only_strongest", with_s), ("text_only_strongest_noscore", no_s)))
            for label, names in pairs:
                if not names:
                    continue
                pts = [cell["attackers"][a]["acc"] for a in names]
                bmax, _ = aggregate._nanmax_rows(np.vstack([boots[a] for a in names]))
                pick = names[int(np.argmax(pts))]
                cell[label] = {"attacker": pick, "acc": max(pts), "x_chance": max(pts) * N, "ci": aggregate.ci(bmax)}
            if "M3" in boots and "negative control" not in form:
                sim = ci_level(boots["M3"], n_cells)
                cell["M3_simultaneous_ci"] = sim
                cell["bound"] = bound(eps, N)
                cell["verdict"] = match_verdict(eps, N, sim)
                if sim is not None and sim[0] > bound(eps, N) and MUTATE != "no_f1":
                    raise SystemExit("F1: M3 above the DP bound at %s N=%d: the mechanism is not eps-DP" % (form, N))
            out["matching"]["%s|%d" % (form, N)] = cell

        # utility: raw r, clipped r, L(eps) corrected U2 (draw 0), C(eps)
        Xs, Ss, Qs = X[idx], S[idx], Q[idx]
        pr = np.array([prompts_of[i] for i in idx])

        def per_prompt(fn, rows=None):
            """mean over prompts of fn(rows of the prompt) -> (10,) array"""
            vals = []
            for p in prompts:
                ix = np.where(pr == p)[0] if rows is None else rows[cols[p]]
                vals.append(fn(ix))
            return prompt_mean(vals)

        def raw_r(ix):
            out_ = []
            for j in range(M10):
                ok = ~np.isnan(Xs[ix, j])
                out_.append(pearson(Xs[ix, j][ok], Ss[ix][ok]))
            return out_

        def clip_r(ix):
            return [pearson(Qs[ix, j].astype(float), Qs[ix, -1].astype(float)) for j in range(M10)]

        Ynoisy = {eps: np.array([released(i, eps, 0) for i in idx], dtype=float) for eps in EPS}
        corrected_clipped = {}

        def l_r(eps, count=False):
            var = dlap_var(rate_local(eps))

            def fn(ix):
                res = [corrected(Ynoisy[eps][ix, j], Ynoisy[eps][ix, -1], var) for j in range(M10)]
                if count:
                    corrected_clipped[eps] = corrected_clipped.get(eps, 0) + sum(c for _, c in res)
                return [r for r, _ in res]
            return fn

        def c_r(eps, b):
            def fn(ix):
                p = pr[ix[0]] if len(ix) else ""
                g = rng(seed, "defense_c", p, "", "", "", "eps:%s:b%d" % (eps, b))
                return c_corr(c_release(Qs[ix], g, eps))
            return fn

        ref = per_prompt(raw_r)
        boot_ref = np.array([per_prompt(raw_r, R[b]) for b in range(len(R))])
        u = {"raw_r": dict(zip(utility.METRICS, map(float, ref))),
             "clipped_r": dict(zip(utility.METRICS, map(float, per_prompt(clip_r)))),
             "clipped_D": discrepancy(per_prompt(clip_r), ref), "forms": {}}
        n_ucells = len(EPS) * 2
        for eps in EPS:
            for form, mk in (("L(%g)" % eps, lambda b: l_r(eps, count=(b < 0))), ("C(%g)" % eps, lambda b: c_r(eps, b))):
                point = per_prompt(mk(-1))
                Db = np.array([discrepancy(per_prompt(mk(b), R[b]), boot_ref[b]) for b in range(len(R))])
                sim = ci_level(Db, n_ucells)
                u["forms"][form] = {"U2": dict(zip(utility.METRICS, map(float, point))),
                                    "D": discrepancy(point, ref), "D_simultaneous_ci": sim, "verdict": util_verdict(sim)}
            u["forms"]["L(%g)" % eps]["corrected_clipped_to_pm1"] = int(corrected_clipped.get(eps, 0))
        out["utility"] = u

        # epsilon verdicts and the overall conclusion (design section 7)
        ev = {}
        for eps in EPS:
            cells = [out["matching"].get("L(%g)|%d" % (eps, N), {}).get("verdict", "undetermined") for N in Ns]
            m = ("pass" if all(c.startswith("prevented") for c in cells) else
                 "fail" if any(c == "not prevented" for c in cells) else "undetermined")
            ul = out["utility"]["forms"]["L(%g)" % eps]["verdict"]
            both = ("compatible" if m == "pass" and ul == "pass" else
                    "incompatible" if m == "fail" or ul == "fail" else "undetermined")
            ev["%g" % eps] = {"matching": m, "matching_by_N": dict(zip(map(str, Ns), cells)), "utility_L": ul,
                              "utility_C": out["utility"]["forms"]["C(%g)" % eps]["verdict"], "L": both,
                              "all_by_proof": all(c == "prevented (proof)" for c in cells)}
        comp = [e for e, v in ev.items() if v["L"] == "compatible"]
        if any(ev[e]["all_by_proof"] for e in comp):
            concl = "compatible for any attacker"
        elif comp:
            concl = "compatible within the threat model (M3)"
        elif all(v["L"] == "incompatible" for v in ev.values()):
            concl = "per-writer measures are not compatible either (against M3)"
        else:
            concl = "cannot be established"
        out["epsilon"] = ev
        out["conclusion_L"] = concl
        report[sname] = out

    result = {"seed_file_sha256": run_main._sha(os.path.join(HERE, "..", "SEED")),
              "config_sha256": run_main._sha(os.path.join(HERE, "..", "config.json")),
              "code_sha256": run_main._sha(os.path.abspath(__file__)),
              "source": args.source, "excluded": excluded, "sample_sizes": {"all": sizes_all, "main500": sizes_500},
              "folds": [fold_a, fold_b], "positive_controls": {k: bool(v) for k, v in controls.items()},
              "parameters": {"eps": EPS, "N": Ns, "grid": G, "noise_redraws": R_NOISE, "clip_quantiles": [Q_LO, Q_HI],
                             "criterion_x_chance": CRIT, "utility_margin": MARGIN, "alpha": ALPHA,
                             "bonferroni_cells": {"matching": len(EPS) * len(Ns), "utility": len(EPS) * 2}},
              "filled_values": filled_count, "clipped_values": clipped,
              "note": "exploratory analysis 9 (decided after the main results); aggregates only; the noise is a "
                      "simulation for evaluation, not a deployable implementation",
              "samples": report, "seconds": round(time.time() - t0)}
    if MUTATE:
        result["mutate"] = MUTATE
    write_json(args.out, result)
    return result


def write_json(path, result):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    part = "%s.%d.part" % (path, os.getpid())
    try:
        with open(part, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(run_main._clean(result), indent=1, sort_keys=True) + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(part, path)
    finally:
        if os.path.exists(part):
            os.remove(part)
    print("wrote", path, flush=True)

# ---------------------------------------------------------------- analysis 10 (--single)

def run_single(args, t0, seed, c):
    """One measure and the score per writer, each of the 10 measures a separate release (notes, part 6)."""
    W, X, S, Q, Ns = c["W"], c["X"], c["S"], c["Q"], c["Ns"]
    prompts, prompts_of, ids_of = c["prompts"], c["prompts_of"], c["ids_of"]
    M10 = len(utility.METRICS)
    n_mcells, n_ucells = single_cells(len(EPS_SINGLE), len(Ns))

    def released(i, eps, r):
        """(10, 2): row m is the release (measure m, score) of writer i; independent noise per measure."""
        z = np.array([dlap(rng(seed, "defense_single", prompts_of[i], ids_of[i], "", "", "m%d:eps:%s:r%d" % (j, eps, r)),
                           rate_single(eps), N_SINGLE) for j in range(M10)])
        return np.column_stack([Q[i, :M10], np.full(M10, Q[i, -1])]) + z

    acc = {}  # (eps, N) -> (W, 10); (eps, N, "nc") likewise

    def put(key, i, v):
        if key not in acc:
            acc[key] = np.full((W, M10), np.nan)
        acc[key][i] = v

    for eps in EPS_SINGLE:
        for i in range(W):
            ys = np.array([released(i, eps, r) for r in range(R_NOISE)], dtype=float)  # (r, 10, 2)
            for N in Ns:
                cand = c["cand_of"].get((i, N))
                if cand is None:
                    continue
                put((eps, N), i, single_credits(Q[cand].astype(float), ys))
        for (i, N), (b, cand) in c["nc"].items():
            y = released(b, eps, 0).astype(float)  # (10, 2): B's release, scored against A's candidate set
            put((eps, N, "nc"), i, single_credits(Q[cand].astype(float), y[None]))
        print("single eps %s done (%.0f s)" % (eps, time.time() - t0), flush=True)

    report = {}
    for sname, mask in (("all", np.ones(W, bool)), ("main500", c["in_sample"])):
        idx = np.where(mask)[0]
        R, cols = aggregate.resamples(seed, [prompts_of[i] for i in idx], sname)
        out = {"writers": int(len(idx)), "measures": {}}
        Xs, Ss, Qs = X[idx], S[idx], Q[idx]
        pr = np.array([prompts_of[i] for i in idx])

        def per_prompt(fn, rows=None):
            vals = []
            for p in prompts:
                ix = np.where(pr == p)[0] if rows is None else rows[cols[p]]
                vals.append(fn(ix))
            return prompt_mean(vals)

        def raw_r(ix):
            out_ = []
            for j in range(M10):
                ok = ~np.isnan(Xs[ix, j])
                out_.append(pearson(Xs[ix, j][ok], Ss[ix][ok]))
            return out_

        def clip_r(ix):
            return [pearson(Qs[ix, j].astype(float), Qs[ix, -1].astype(float)) for j in range(M10)]

        ref = per_prompt(raw_r)
        boot_ref = np.array([per_prompt(raw_r, R[b]) for b in range(len(R))])
        clipped_r = per_prompt(clip_r)
        Y0 = {eps: np.array([released(i, eps, 0) for i in idx], dtype=float) for eps in EPS_SINGLE}  # (n, 10, 2)
        n_clip = {}

        def l_r(eps, count=False):
            var = dlap_var(rate_single(eps))

            def fn(ix):
                res = [corrected(Y0[eps][ix, j, 0], Y0[eps][ix, j, 1], var) for j in range(M10)]
                if count:
                    for j, (_, cl) in enumerate(res):
                        n_clip[(eps, j)] = n_clip.get((eps, j), 0) + int(cl)
                return [r for r, _ in res]
            return fn

        def dvec(u, rf):
            return np.where(np.isnan(u) | (np.sign(u) != np.sign(rf)), np.inf, np.abs(u - rf))

        util = {}
        for eps in EPS_SINGLE:
            point = per_prompt(l_r(eps, count=True))
            Db = np.array([dvec(per_prompt(l_r(eps), R[b]), boot_ref[b]) for b in range(len(R))])  # (B, 10)
            util[eps] = (point, dvec(point, ref), Db)

        boots = {k: np.array([aggregate._boot_mean(v[idx, j], R) for j in range(M10)]) for k, v in acc.items()}
        verdicts = {}
        for j, m in enumerate(utility.METRICS):
            mo = {"raw_r": float(ref[j]), "clipped_r": float(clipped_r[j]), "epsilon": {}}
            for eps in EPS_SINGLE:
                point, d, Db = util[eps]
                sim_u = ci_level(Db[:, j], n_ucells)
                cell = {"U2": float(point[j]), "d": float(d[j]), "d_simultaneous_ci": sim_u,
                        "utility_verdict": util_verdict(sim_u), "corrected_clipped_to_pm1": n_clip.get((eps, j), 0),
                        "matching": {}}
                for N in Ns:
                    if (eps, N) not in acc:
                        continue
                    v = acc[(eps, N)][idx, j]
                    bm = boots[(eps, N)][j]
                    pt = float(np.nanmean(v))
                    sim = ci_level(bm, n_mcells)
                    mc = {"chance": 1.0 / N, "acc": pt, "x_chance": pt * N, "ci": aggregate.ci(bm),
                          "simultaneous_ci": sim, "bound": bound(eps, N), "verdict": match_verdict(eps, N, sim),
                          "writers": int(np.sum(~np.isnan(v)))}
                    if sim is not None and sim[0] > bound(eps, N) and MUTATE != "no_f1":
                        raise SystemExit("F1: M3 above the DP bound at %s eps=%g N=%d: the mechanism is not eps-DP"
                                         % (m, eps, N))
                    if (eps, N, "nc") in acc:
                        vn = acc[(eps, N, "nc")][idx, j]
                        if not np.all(np.isnan(vn)):
                            pn = float(np.nanmean(vn))
                            mc["negative_control"] = {"acc": pn, "x_chance": pn * N,
                                                      "ci": aggregate.ci(boots[(eps, N, "nc")][j]),
                                                      "writers": int(np.sum(~np.isnan(vn)))}
                    cell["matching"][str(N)] = mc
                cells = [cell["matching"].get(str(N), {}).get("verdict", "undetermined") for N in Ns]
                mv = ("pass" if all(x.startswith("prevented") for x in cells) else
                      "fail" if any(x == "not prevented" for x in cells) else "undetermined")
                uv = cell["utility_verdict"]
                cell["matching_verdict"] = mv
                cell["all_by_proof"] = all(x == "prevented (proof)" for x in cells)
                cell["both"] = ("compatible" if mv == "pass" and uv == "pass" else
                                "incompatible" if mv == "fail" or uv == "fail" else "undetermined")
                verdicts[(m, eps)] = cell
                mo["epsilon"]["%g" % eps] = cell
            out["measures"][m] = mo
        comp = [k for k, v in verdicts.items() if v["both"] == "compatible"]
        if comp:
            concl = "compatible for some measure"
        elif all(v["both"] == "incompatible" for v in verdicts.values()):
            concl = "one measure and the score are not compatible either (against M3)"
        else:
            concl = "cannot be established"
        out["compatible"] = [{"measure": m, "eps": e, "by_proof": verdicts[(m, e)]["all_by_proof"]} for m, e in comp]
        out["conclusion"] = concl
        report[sname] = out

    result = {"seed_file_sha256": run_main._sha(os.path.join(HERE, "..", "SEED")),
              "config_sha256": run_main._sha(os.path.join(HERE, "..", "config.json")),
              "code_sha256": run_main._sha(os.path.abspath(__file__)),
              "source": args.source, "excluded": c["excluded"],
              "sample_sizes": {"all": c["sizes_all"], "main500": c["sizes_500"]},
              "folds": [c["fold_a"], c["fold_b"]],
              "positive_controls": {k: bool(v) for k, v in c["controls"].items()},
              "parameters": {"eps": EPS_SINGLE, "N": Ns, "grid": G, "values_per_release": N_SINGLE,
                             "noise_redraws": R_NOISE, "clip_quantiles": [Q_LO, Q_HI], "criterion_x_chance": CRIT,
                             "utility_margin": MARGIN, "alpha": ALPHA, "bootstrap": aggregate.B,
                             "bonferroni_cells": {"matching": n_mcells, "utility": n_ucells}},
              "filled_values": c["filled_count"], "clipped_values": c["clipped"],
              "note": "exploratory analysis 10 (decided after the results of analysis 9); one measure and the score "
                      "per writer, each measure a separate release; aggregates only; the noise is a simulation for "
                      "evaluation, not a deployable implementation; the simultaneous intervals use near-extreme "
                      "order statistics of 2,000 resamples (conservative)",
              "samples": report, "seconds": round(time.time() - t0)}
    if MUTATE:
        result["mutate"] = MUTATE
    write_json(args.out, result)
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--source", choices=["klicke", "synthetic"], default="klicke")
    ap.add_argument("--root")
    ap.add_argument("--per-prompt", type=int, default=None, help="with --source synthetic")
    ap.add_argument("--per-prompt-sample", type=int, default=125)
    ap.add_argument("--ns", type=int, nargs="+", default=NS)
    ap.add_argument("--main-cache")
    ap.add_argument("--compare-main")
    ap.add_argument("--compare-all")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--single", action="store_true", help="analysis 10: one measure and the score per writer")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    if args.source == "klicke" and not (args.main_cache and args.compare_main and args.compare_all):
        raise SystemExit("--source klicke needs --main-cache, --compare-main and --compare-all (positive controls)")
    run(args)


if __name__ == "__main__":
    main()
