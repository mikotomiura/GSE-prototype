"""Self-test of exploratory analyses 11 and 12 (defense_v2.py) without human data or cache.
Analysis 11:
(a) sensitivity audit: on synthetic prompts (n = 50 and 200), 1,000 neighbouring pairs (one writer replaced by an
    extreme writer: every value at the maximum, at the minimum, or missing) move no pair sum S by more than 2(n - 1);
(b) the noise rate times 2(n - 1) is eps / k, the probability ratio is at most e^(eps/k) over the whole output for
    shifts up to 2(n - 1), and the sampled noise has the variance and the distribution of |Z| of the two-sided
    geometric distribution; a constructed neighbour attains 2(n - 1);
(c) the pair sums from the count matrix equal a plain loop over the expanded resample;
(d) a missing value adds 0 to S (S equals S without that writer; not filled);
(e) sin with clipping, the cells (12), the zCDP conversion at known values, the projection to a correlation matrix;
(f) a synthetic run writes no writer ID, its verdicts follow the rule and its reference equals sin(pi tau / 2).
Analysis 12:
(g) the u of a cross-fitting fold does not depend on that fold's values (the writer is not in its own F);
(h) the attacker of a pair does not depend on that pair's released values (it learns on the other pair);
(i) synthetic 1 (x independent of the text): u is near uniform and the interval of M1, M2 and M4 at N = 10
    contains chance (and the point is within 0.35 of it); M4+ is printed only (it knows the publisher's quantiles);
(j) synthetic 2 (x linear in the text, SD depending on the text): in X(inf) M4 beats M2, and in P M4 drops;
(k) spearman_pairs equals the pairwise Spearman; pit at the ends and inside; a requested N without a cell makes the
    matching verdict undetermined; M4 survives a constant measure;
(l) a synthetic run writes no writer ID, no per-writer array, no text feature (keys on an allowlist), and its
    verdicts follow the rules.
Each mutant (DEF2_MUTATE=half_sens, no_split, fill_missing, in_sample, train_on_eval, no_hetero) must make the test
fail.

    python -I scripts/selftest_defense_v2.py            # PASS
    python -I scripts/selftest_defense_v2.py --mutants  # every mutant killed
"""
import json
import math
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import aggregate  # noqa: E402
import defense as D  # noqa: E402
import defense_v2 as V  # noqa: E402

FAIL = []
MUTANTS = ("half_sens", "no_split", "fill_missing", "in_sample", "train_on_eval", "no_hetero")


def check(name, ok):
    print("%s: %s" % ("ok  " if ok else "FAIL", name), flush=True)
    if not ok:
        FAIL.append(name)


def S_of(V_):
    return V.pair_sums(V.sign_matrices(V_), np.ones((1, len(V_))))[0]


# ---------------------------------------------------------------- analysis 11

def test_sensitivity():
    g = np.random.default_rng(11)
    worst = 0.0
    ok = True
    for n in (50, 200):
        for t in range(500):
            Vx = g.normal(size=(n, 11))
            Vx[g.random((n, 11)) < 0.05] = np.nan
            j = int(g.integers(0, n))
            kind = t % 3
            V2 = Vx.copy()
            V2[j] = (np.nanmax(Vx) + 1) if kind == 0 else (np.nanmin(Vx) - 1) if kind == 1 else np.nan
            dS = np.abs(S_of(Vx) - S_of(V2)).max()
            worst = max(worst, dS / (2 * (n - 1)))
            ok &= dS <= V.sens_S(n)
    check("sensitivity audit: |dS| <= sens_S(n) over 1,000 neighbouring pairs (worst %.2f of 2(n-1))" % worst, ok)
    # the worst case by construction: writer j at the minimum of measures a and b (product +1 with every other
    # writer) is replaced by one at the maximum of a and the minimum of b (product -1): S_ab moves by exactly 2(n - 1)
    n, a, b = 50, 2, 10
    Vx = g.normal(size=(n, 11))
    Vx[0, a], Vx[0, b] = Vx[:, a].min() - 1, Vx[:, b].min() - 1
    V2 = Vx.copy()
    V2[0, a] = Vx[:, a].max() + 1
    dS = abs(S_of(Vx) - S_of(V2))[V.PAIRS.index((a, b))]
    check("sensitivity: a constructed neighbour moves S by exactly 2(n - 1) and that is within sens_S(n)",
          dS == 2 * (n - 1) and dS <= V.sens_S(n))


def test_rate():
    ok = True
    for n in (50, 1200):
        for k in (1, 10):
            for eps in V.EPS:
                ok &= abs(V.tau_rate(eps, k, n) * 2 * (n - 1) - eps / k) < 1e-12
    check("noise: rate * 2(n - 1) == eps / k (ratio of probabilities at most e^(eps/k))", ok)
    g = np.random.default_rng(12)
    rt = V.tau_rate(1.0, 10, 50)
    z = D.dlap(g, rt, 400000)
    check("noise variance within 2% of theory", abs(z.var() / D.dlap_var(rt) - 1) < 0.02)
    # the probability ratio over the whole output: P(z) proportional to alpha^|z| with alpha = exp(-rate); for
    # neighbouring S the outputs differ by a shift of at most 2(n - 1), so max_z P(z) / P(z + shift) <= e^(eps/k)
    ok = True
    for n in (50, 1200):
        for k in (1, 10):
            for eps in V.EPS:
                rate, sh = V.tau_rate(eps, k, n), 2 * (n - 1)
                zz = np.arange(-3 * sh, 3 * sh + 1)
                for d_ in (1, sh // 2, sh):
                    ok &= float(np.max(-rate * np.abs(zz) + rate * np.abs(zz + d_))) <= eps / k * (1 + 1e-9)
    check("noise: log P(z) - log P(z + shift) <= eps / k over the output for shifts up to 2(n - 1)", ok)
    # the sampler has that distribution: P(|Z| <= t) = 1 - 2 alpha^(t + 1) / (1 + alpha), at the rate of the release
    al = math.exp(-rt)
    ts = [int(x) for x in np.quantile(np.abs(z), [0.1, 0.5, 0.9])]
    got = [float(np.mean(np.abs(z) <= t)) for t in ts]
    want = [1 - 2 * al ** (t + 1) / (1 + al) for t in ts]
    check("noise: P(|Z| <= t) of the sampler matches the two-sided geometric at three t (%s vs %s)"
          % (np.round(got, 4), np.round(want, 4)), all(abs(x - y) < 0.005 for x, y in zip(got, want)))


def test_counts():
    g = np.random.default_rng(13)
    n = 30
    Vx = g.normal(size=(n, 11))
    Vx[g.random((n, 11)) < 0.1] = np.nan
    C = np.vstack([np.ones(n), np.bincount(g.integers(0, n, n), minlength=n)])
    got = V.pair_sums(V.sign_matrices(Vx), C)
    ok = True
    for r, c in enumerate(C):
        E = np.repeat(Vx, c.astype(int), axis=0)
        want = np.zeros(len(V.PAIRS))
        for j, (a, b) in enumerate(V.PAIRS):
            for i1 in range(len(E)):
                for i2 in range(i1 + 1, len(E)):
                    s = np.sign(E[i1, a] - E[i2, a]) * np.sign(E[i1, b] - E[i2, b])
                    want[j] += 0 if np.isnan(s) else s
        ok &= np.array_equal(got[r], want)
    check("pair sums from counts equal a loop over the expanded resample", ok)


def test_missing():
    g = np.random.default_rng(14)
    Vx = g.normal(size=(40, 11))
    Vx[7, 3] = np.nan
    Vx[12, 10] = np.nan
    keep = [i for i in range(40) if i not in (7,)]
    a = S_of(Vx)
    b = S_of(Vx[keep])
    j = V.PAIRS.index((3, 10))
    check("a missing value adds 0 to S (no filling)", a[j] == S_of(np.delete(Vx, 7, axis=0))[j] and np.isfinite(b).all())


def test_small():
    r, n = V.r_tilde(np.array([1.5, -2.0, 0.5]))
    check("sin with clipping and the count", np.allclose(r, [1, -1, math.sin(math.pi / 4)]) and n == 2)
    check("utility cells: 6 eps x 2 forms = 12", V.tau_cells() == 12)
    check("zCDP conversion at known values", abs(V.zcdp_eps(0.5) - 5.756522) < 1e-5 and abs(V.zcdp_eps(0.1) - 2.450788) < 1e-5)
    g = np.random.default_rng(15)
    Rm = np.repeat(np.eye(11)[None], 3, axis=0) + 0.9 * g.uniform(-1, 1, (3, 11, 11))
    P = V.psd_corr(Rm)
    check("projection: unit diagonal, eigenvalues > 0",
          np.allclose(np.diagonal(P, axis1=1, axis2=2), 1) and np.linalg.eigvalsh(P).min() > 0)


def run_script(analysis, extra=()):
    with tempfile.TemporaryDirectory(dir=os.path.join(HERE, "..")) as tmp:
        out = os.path.join(tmp, ".tmp", "v2.json")
        cmd = [sys.executable, "-I", os.path.join(HERE, "defense_v2.py"), "--analysis", str(analysis), "--source",
               "synthetic", "--per-prompt", "40", "--per-prompt-sample", "12", "--ns", "10", "--out", out] + list(extra)
        r = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ))
        check("synthetic run of analysis %d exits 0" % analysis, r.returncode == 0)
        if r.returncode:
            print(r.stdout[-2000:], r.stderr[-3000:])
            return None, None
        with open(out, encoding="utf-8") as f:
            txt = f.read()
    return json.loads(txt), txt


def longest_list(x):
    if isinstance(x, dict):
        return max([longest_list(v) for v in x.values()] + [0])
    if isinstance(x, list):
        return max([len(x)] + [longest_list(v) for v in x])
    return 0


def test_run11():
    d, txt = run_script(11, ["--workers", "2"])
    if d is None:
        return
    check("11: no writer ID in the output", not any(("w%03d" % i) in txt for i in range(200)))
    check("11: no per-writer array (longest list %d)" % longest_list(d), longest_list(d) <= 20)
    ok = True
    for s in d["samples"].values():
        for v in s["forms"].values():
            ok &= v["verdict"] == D.util_verdict(None if v["D_simultaneous_ci"] is None else
                                                 [float(x) for x in v["D_simultaneous_ci"]])
        ref = np.mean([[math.sin(math.pi * s["tau_no_noise"][p][m] / 2) for m in V.utility.METRICS]
                       for p in s["tau_no_noise"]], axis=0)
        ok &= np.allclose(ref, [s["r_tilde_no_noise"][m] for m in V.utility.METRICS], atol=2e-6)
    check("11: verdicts follow the rule; the reference is sin(pi tau / 2)", ok)
    check("11: both samples and both forms", set(d["samples"]) == {"all", "main500"} and
          len(d["samples"]["all"]["forms"]) == 12)


# ---------------------------------------------------------------- analysis 12

def synth(kind, per_prompt=150, d=3, seed=0):
    """Phi (23: 7 'M2' + 12 + one-hot 4), X (n, d), prompts, folds, candidate sets (N = 10, 20 draws)."""
    g = np.random.default_rng(seed)
    prompts = ["P0", "P1", "P2", "P3"]
    pr = [p for p in prompts for _ in range(per_prompt)]
    W = len(pr)
    F = g.normal(size=(W, 19))
    Phi = V.phi_matrix(F[:, :7], F[:, 7:], pr, prompts)
    if kind == 1:
        X = g.normal(size=(W, d))
    else:  # linear mean in the first features, SD driven by features 3..5 (all within the 7 of M2)
        X = np.column_stack([F[:, m] + np.exp(1.5 * F[:, 3 + m]) * g.normal(size=W) for m in range(d)])
    fold_idx = {0: np.array([i for i in range(W) if pr[i] in ("P0", "P1")]),
                1: np.array([i for i in range(W) if pr[i] in ("P2", "P3")])}
    cand = {}
    for i in range(W):
        pool = [j for j in range(W) if pr[j] == pr[i] and j != i]
        cand[(i, 10)] = np.array([[i] + list(g.choice(pool, 9, replace=False)) for _ in range(20)])
    return Phi, F[:, :7], X, pr, fold_idx, cand


def test_crossfit():
    Phi, F7, X, pr, fold_idx, _ = synth(2, per_prompt=60, d=2)
    rows = fold_idx[0]
    fold = V.cf_folds(0, [pr[i] for i in rows])
    Q1, U1, _, _ = V.publisher(Phi, X, rows, fold, 0, "t", 4)
    X2 = X.copy()
    X2[rows[fold == 2]] = X2[rows[fold == 2]] * 5 + 3
    Q2, U2, _, _ = V.publisher(Phi, X2, rows, fold, 0, "t", 4)
    check("cross-fitting: the quantiles of fold 2 do not change with fold 2's values",
          np.allclose(Q1[fold == 2], Q2[fold == 2]))
    check("cross-fitting: the other folds do change", not np.allclose(Q1[fold != 2], Q2[fold != 2]))


def test_attacker_rows():
    Phi, F7, X, pr, fold_idx, _ = synth(2, per_prompt=60, d=2)
    Z = V.marginal_z(X, fold_idx[1])
    Z2 = Z.copy()
    Z2[fold_idx[0]] = -Z2[fold_idx[0]] * 3
    tr = V.attacker_rows(fold_idx, 0)
    a = V.linear_attacker(F7[tr], Z[tr], F7[fold_idx[0]], diag=False)
    b = V.linear_attacker(F7[tr], Z2[tr], F7[fold_idx[0]], diag=False)
    check("the attacker of pair 0 does not depend on pair 0's released values",
          np.allclose(a[0], b[0]) and np.allclose(a[2], b[2]))


def x_chance(acc, att):
    return float(np.nanmean(acc[(att, 10)])) * 10


def ci_x_chance(acc, att, B=2000):
    """95% percentile interval of the multiple of chance at N = 10 (writers resampled)."""
    v = acc[(att, 10)]
    v = v[~np.isnan(v)]
    g = np.random.default_rng(17)
    m = np.array([v[g.integers(0, len(v), len(v))].mean() for _ in range(B)]) * 10
    return float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))


def test_synthetic_attacks():
    Phi, F7, X, pr, fold_idx, cand = synth(1)
    U, Us, accP, _, accX, pre = V.pit_core(0, X, F7, Phi, pr, fold_idx, cand, {}, 6)
    hist = np.histogram(U[~np.isnan(U)], bins=10, range=(0, 1))[0] / np.sum(~np.isnan(U))
    check("synthetic 1: u near uniform (deciles within 0.05 of 0.1: %s)" % np.round(hist, 3),
          np.abs(hist - 0.1).max() < 0.05)
    near = {a: round(x_chance(accP, a), 2) for a in V.ATTACKERS}
    # M4+ knows the publisher's cross-fitted quantiles; their estimation error differs between writers, so it can beat
    # chance even when x is independent of the text (a property of the release, measured by the main run, not a leak
    # of the implementation: the cross-fitting and attacker checks cover that). The interval check is for M1, M2, M4
    # and M4+ is printed only (researcher, 2026-12-12; notes.md).
    cis = {a: tuple(round(x, 2) for x in ci_x_chance(accP, a)) for a in V.ATTACKERS}
    print("     synthetic 1: M4+ on P %.2f x chance, interval %s (reported, not checked)" % (near["M4+"], cis["M4+"]))
    blind = ("M1", "M2", "M4")
    check("synthetic 1: the interval of M1, M2, M4 on P at N = 10 contains 1 (%s)" % {a: cis[a] for a in blind},
          all(cis[a][0] <= 1 <= cis[a][1] for a in blind))
    check("synthetic 1: the points of M1, M2, M4 on P within 0.35 of chance (stricter than the procedure; %s)"
          % {a: near[a] for a in blind}, all(abs(near[a] - 1) < 0.35 for a in blind))
    Phi, F7, X, pr, fold_idx, cand = synth(2)
    U, Us, accP, _, accX, pre = V.pit_core(0, X, F7, Phi, pr, fold_idx, cand, {}, 6)
    xs = {a: round(x_chance(accX, a), 2) for a in V.ATTACKERS}
    ps = {a: round(x_chance(accP, a), 2) for a in V.ATTACKERS}
    print("     synthetic 2: X(inf) %s, P %s" % (xs, ps))
    check("synthetic 2: in X(inf) M4 beats M2 by 15% (heteroscedastic SD)", xs["M4"] > 1.15 * xs["M2"])
    check("synthetic 2: in P, M4 is below its X(inf) value", ps["M4"] < xs["M4"])


def test_small12():
    g = np.random.default_rng(16)
    U = g.normal(size=(60, 5))
    U[3, 1] = np.nan
    U[9, 4] = np.nan
    want = [aggregate.spearman(U[:, a], U[:, b]) for a in range(5) for b in range(a + 1, 5)]
    check("spearman_pairs equals the pairwise Spearman", np.allclose(V.spearman_pairs(U), want))
    q = np.linspace(1, 19, 19)
    check("pit: below the minimum 0, above the maximum 1, at the median 0.5, missing stays missing",
          V.pit(-5, q, 0, 20) == 0 and V.pit(30, q, 0, 20) == 1 and V.pit(10, q, 0, 20) == 0.5
          and np.isnan(V.pit(np.nan, q, 0, 20)))
    check("pit with tied quantiles stays in [0, 1] and increases",
          0 <= V.pit(5, np.full(19, 5.0), 0, 10) <= 1 and V.pit(4, np.full(19, 5.0), 0, 10) < V.pit(6, np.full(19, 5.0), 0, 10))
    check("matching cells: 2 forms x 3 N = 6", V.pit_cells(3) == 6)
    pv = "prevented (measured)"
    check("matching verdict: a requested N without a cell is undetermined, not pass",
          V.matching_overall({10: pv, 100: pv}, [10, 100, 1000]) == "undetermined"
          and V.matching_overall({10: pv, 100: pv, 1000: pv}, [10, 100, 1000]) == "pass"
          and V.matching_overall({10: pv, 100: "not prevented"}, [10, 100, 1000]) == "fail")


def test_m4_constant():
    """A constant (perfectly predicted) measure does not break M4 (no division by zero in the copula)."""
    g = np.random.default_rng(18)
    F = g.normal(size=(120, 5))
    Z = np.column_stack([F[:, 0] + g.normal(size=120), np.zeros(120)])
    tr, ev = np.arange(80), np.arange(80, 120)
    out = V.m4_attackers([("t:f0", "phi", tr, Z[tr], ev)], {"phi": F}, 0, 1)[0]
    check("M4 with a constant measure: finite means, SDs and copula",
          all(np.isfinite(a).all() for a in out) and np.allclose(np.diag(out[2]), 1, atol=1e-5))


def test_run12():
    d, txt = run_script(12, ["--workers", "6"])
    if d is None:
        return
    check("12: no writer ID in the output", not any(("w%03d" % i) in txt for i in range(200)))
    check("12: no per-writer array (longest list %d)" % longest_list(d), longest_list(d) <= 20)
    top = {"seed_file_sha256", "config_sha256", "code_sha256", "code_sha256_defense", "source", "analysis", "excluded",
           "sample_sizes", "folds", "positive_controls", "parameters", "note", "samples", "seconds", "preprocessing",
           "missing_values", "mutate"}
    pre_keys = {"one_minus_r2", "distance_correlation", "u_decile_shares"}
    check("12: no text feature in the output (top-level and preprocessing keys on an allowlist)",
          set(d) <= top and set(d["preprocessing"]) == pre_keys
          and all(set(v) == {"u", "x_gauss_rank"} for v in d["preprocessing"]["distance_correlation"].values()))
    ok = True
    for s in d["samples"].values():
        verd = {}
        for k, c in s["matching"].items():
            N = int(k.split("|")[1])
            ci = c["strongest"]["simultaneous_ci"]
            ok &= c["verdict"] == V.pit_match_verdict(N, None if ci is None else [float(x) for x in ci])
            ok &= c["strongest"]["acc"] == max(a["acc"] for a in c["attackers"].values())
            if k.startswith("P|"):
                verd[N] = c["verdict"]
        u = s["utility"]
        ok &= u["verdict"] == D.util_verdict(None if u["D_b_ci"] is None else [float(x) for x in u["D_b_ci"]])
        vs = [verd.get(N, "undetermined") for N in d["parameters"]["N"]]
        mv = ("pass" if vs and all(v.startswith("prevented") for v in vs) else
              "fail" if any(v == "not prevented" for v in vs) else "undetermined")
        ok &= s["matching_verdict_P"] == mv and s["P"] == (
            "compatible" if mv == "pass" and u["verdict"] == "pass" else
            "incompatible" if mv == "fail" or u["verdict"] == "fail" else "undetermined")
    check("12: verdicts follow the rules", ok)
    check("12: negative control reported for P", "negative_control" in d["samples"]["all"]["matching"]["P|10"])


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for m in MUTANTS:
            r = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], capture_output=True, text=True,
                               env=dict(os.environ, DEF2_MUTATE=m))
            killed = r.returncode != 0
            fails = [ln for ln in r.stdout.splitlines() if ln.startswith("FAIL:")]
            print("mutant %s: %s %s" % (m, "killed" if killed else "SURVIVED", fails[:3]), flush=True)
            bad += not killed
        sys.exit(1 if bad else 0)
    for t in (test_sensitivity, test_rate, test_counts, test_missing, test_small, test_small12, test_m4_constant,
              test_crossfit,
              test_attacker_rows, test_synthetic_attacks, test_run11, test_run12):
        t()
    print("PASS" if not FAIL else "FAIL (%d)" % len(FAIL))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
