"""Self-test of exploratory analysis 9 (defense.py) without human data or cache:
(a) the local mechanism: each of the 11 values moves at most G after quantisation and its noise has
    -log(alpha) * G = eps / 11 exactly (probability ratio at most e^(eps/11)); the sampled noise has the variance of the
    two-sided geometric distribution and P(0) / P(1) = 1 / alpha;
(b) the central mechanism: the rates are eps / 32 over sensitivity G (sums) and G^2 (squares and products), and the
    sampled noise of every statistic has the variance of its rate;
(b2) the mean over prompts is undefined when one prompt is (no nanmean);
(b3) the training writers of a fold's text model are quantised with that fold's constants;
(c) the constants of a fold do not change when the values of that fold change, and do change with the other fold;
(d) quantisation: ends map to 0 and G, a missing value is filled with the training median;
(e) M3 credit: 1/k among k ties, 0 when the true candidate is not a minimum;
(f) M3 on made-up values never beats B(eps, N) (4,000 records, N = 10, eps = 1 and 4, extreme candidates, the true
    position drawn uniformly as in the evaluation, where every writer is the true candidate once);
(g) a run on the synthetic corpus writes no writer ID and no text, and its verdicts follow the rules.
Analysis 10 (--single):
(h) each of the 2 values has -log(alpha) * G = eps / 2; the Bonferroni family covers the 10 measures (240 and 80
    cells for 8 eps and 3 N); credit_min_axis equals credit_min; single_credits equals a plain loop over measures,
    redraws and draws; M3 on 2 made-up values (10 distinct candidates, so that without noise it would score 1) never
    beats B(eps, N);
(i) a --single run on the synthetic corpus writes no writer ID and its verdicts follow the rules.
Each mutant (DEF_MUTATE=half_noise, const_from_eval, c_sens_g, nanmean, train_scale, per_measure_family, no_noise)
must make the test fail.

    python -I scripts/selftest_defense.py            # PASS
    python -I scripts/selftest_defense.py --mutants  # every mutant killed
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
import defense as D  # noqa: E402

FAIL = []


def check(name, ok):
    print("%s: %s" % ("ok  " if ok else "FAIL", name), flush=True)
    if not ok:
        FAIL.append(name)


def test_local():
    for eps in D.EPS:
        check("local eps=%g: rate * G == eps / 11" % eps, abs(D.rate_local(eps) * D.G - eps / D.N_VALUES) < 1e-12)
    g = np.random.default_rng(1)
    rt = D.rate_local(4.0)
    z = D.dlap(g, rt, 400000)
    check("local noise variance within 2% of theory", abs(z.var() / D.dlap_var(rt) - 1) < 0.02)
    z2 = D.dlap(g, 1.0, 400000)  # a coarse rate where P(0) / P(1) can be seen
    ratio = np.mean(z2 == 0) / np.mean(z2 == 1)
    check("P(0) / P(1) == e^rate (rate = 1)", abs(ratio / math.e - 1) < 0.03)


def test_central():
    eps = 2.0
    e = eps / D.C_STATS
    want = {"sx": e / D.G, "sxx": e / D.G ** 2, "sxs": e / D.G ** 2, "ss": e / D.G, "sss": e / D.G ** 2}
    check("central rates: eps / 32 over G or G^2", D.c_rates(eps) == want)
    g = np.random.default_rng(2)
    Q = np.random.default_rng(3).integers(0, D.G + 1, (50, D.N_VALUES))
    draws = [D.c_release(Q, g, eps) for _ in range(20000)]
    for k in want:
        v = np.array([np.ravel(d[k])[0] for d in draws])
        check("central noise variance of %s within 3%% of theory" % k, abs(v.var() / D.dlap_var(want[k]) - 1) < 0.03)


def test_prompt_mean():
    m = D.prompt_mean([[0.2, 0.3], [np.nan, 0.5], [0.4, 0.1]])
    check("mean over prompts: undefined when one prompt is", np.isnan(m[0]) and abs(m[1] - 0.3) < 1e-12)
    check("undefined measures count as d = inf in the median",
          D.discrepancy(np.array([np.nan, 0.3, np.nan]), np.array([0.2, 0.3, 0.1])) == np.inf)


def test_training_scale():
    g = np.random.default_rng(6)
    X = g.normal(size=(80, 10)) + 5
    X[40:] *= 3
    S = g.normal(size=80) + 3
    fold_idx = {0: np.arange(40), 1: np.arange(40, 80)}
    c = D.fold_constants(X, S, fold_idx)
    tr = fold_idx[1]
    check("training writers quantised with the evaluated fold's constants",
          np.array_equal(D.training_q(X, S, c, 0, tr), D.quantize(X[tr], S[tr], c[0])[0]))


def test_constants():
    g = np.random.default_rng(4)
    X = g.normal(size=(80, 10)) + 5
    S = g.normal(size=80) + 3
    fold_idx = {0: np.arange(40), 1: np.arange(40, 80)}
    c1 = D.fold_constants(X, S, fold_idx)
    X2, S2 = X.copy(), S.copy()
    X2[:40] *= 10
    S2[:40] += 7
    c2 = D.fold_constants(X2, S2, fold_idx)
    check("constants of fold 0 unchanged when fold 0 changes", c1[0] == c2[0])
    check("constants of fold 1 change when fold 0 changes", c1[1] != c2[1])


def test_quantize():
    c = {"L": [0.0] * 10 + [1.0], "U": [10.0] * 10 + [6.0], "fill": [5.0] * 10 + [3.0]}
    X = np.array([[-1.0] + [0.0] * 9, [np.nan] + [10.0] * 9, [20.0] + [5.0] * 9])
    S = np.array([1.0, 6.0, 3.5])
    q, filled = D.quantize(X, S, c)
    check("quantise: below L -> 0, above U -> G", q[0, 0] == 0 and q[2, 0] == D.G and q[1, 1] == D.G)
    check("quantise: missing filled with the median", q[1, 0] == D.G // 2 and filled[0] == 1)
    check("quantise: score scaled on its interval", q[0, -1] == 0 and q[1, -1] == D.G and q[2, -1] == D.G // 2)


def test_credit():
    d = np.array([[1.0, 1.0, 2.0], [0.0, 3.0, 3.0], [2.0, 1.0, 5.0]])
    check("credit: 1/k among ties, 1 alone, 0 when not a minimum", np.allclose(D.credit_min(d), [0.5, 1.0, 0.0]))


def test_bound():
    g = np.random.default_rng(5)
    for eps in (1.0, 4.0):
        a = D.rate_local(eps)
        base = np.zeros((10, D.N_VALUES))
        base[1:] = D.G
        acc = []
        for _ in range(4000):
            t = int(g.integers(0, 10))
            Qc = np.vstack([base[t], np.delete(base, t, axis=0)])  # the true candidate first, as credit_min expects
            y = base[t] + D.dlap(g, a, D.N_VALUES)
            acc.append(D.credit_min(np.abs(Qc - y).sum(-1)[None])[0])
        se = math.sqrt(D.bound(eps, 10) * (1 - D.bound(eps, 10)) / 4000)
        check("M3 at most B(eps, 10) + 3 SE (eps=%g)" % eps, np.mean(acc) <= D.bound(eps, 10) + 3 * se)


def test_run():
    with tempfile.TemporaryDirectory(dir=os.path.join(HERE, "..")) as tmp:
        out = os.path.join(tmp, ".tmp", "defense.json")
        cmd = [sys.executable, "-I", os.path.join(HERE, "defense.py"), "--source", "synthetic", "--per-prompt", "40",
               "--per-prompt-sample", "12", "--ns", "10", "--out", out]
        r = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ))
        check("synthetic run exits 0", r.returncode == 0)
        if r.returncode:
            print(r.stdout[-2000:], r.stderr[-2000:])
            return
        with open(out, encoding="utf-8") as f:
            txt = f.read()
        d = json.loads(txt)
    check("no writer ID in the output", not any(("w%03d" % i) in txt for i in range(200)))
    s = d["samples"]["all"]
    ok = True
    for k, c in s["matching"].items():
        if "verdict" not in c:
            continue
        eps, N = float(k.split("(")[1].split(")")[0]), int(k.split("|")[-1])
        ci = c["M3_simultaneous_ci"]
        want = D.match_verdict(eps, N, ci)
        ok &= c["verdict"] == want
        ok &= (c["verdict"] == "prevented (proof)") == (D.bound(eps, N) <= 2.0 / N)
    check("matching verdicts follow the rule", ok)
    check("utility verdicts follow the rule",
          all(v["verdict"] == D.util_verdict(None if v["D_simultaneous_ci"] is None else
                                             [float(x) for x in v["D_simultaneous_ci"]])
              for v in s["utility"]["forms"].values()))
    check("both samples reported", set(d["samples"]) == {"all", "main500"})
    m_inf = s["matching"].get("M(inf)|10", {})
    check("M(inf): the main text-only attacker does not use the score",
          m_inf.get("text_only_strongest", {}).get("attacker", "").endswith("noscore")
          and not m_inf.get("text_only_strongest_with_score", {}).get("attacker", "x").endswith("noscore"))


def test_single():
    for eps in D.EPS_SINGLE:
        check("single eps=%g: rate * G == eps / 2" % eps, abs(D.rate_single(eps) * D.G - eps / 2) < 1e-12)
    check("single: one family over the 10 measures (240 and 80 cells)", D.single_cells(8, 3) == (240, 80))
    g = np.random.default_rng(7)
    d = g.integers(0, 4, (6, 3, 10)).astype(float)
    check("credit_min_axis equals credit_min", np.allclose(D.credit_min_axis(d[0]), D.credit_min(d[0]))
          and np.allclose(D.credit_min_axis(d)[2], D.credit_min(d[2])))
    Qc = g.integers(0, D.G + 1, (3, 7, 11)).astype(float)
    Qc[:, 1, :] = Qc[:, 0, :]  # a tie with the true candidate
    ys = g.integers(0, D.G + 1, (4, 10, 2)).astype(float)
    ys[1] = np.column_stack([Qc[0, 0, :10], np.full(10, Qc[0, 0, -1])])  # an exact hit in one draw
    want = np.zeros(10)
    for m in range(10):
        for r in range(4):
            for dd in range(3):
                dist = np.abs(Qc[dd, :, m] - ys[r, m, 0]) + np.abs(Qc[dd, :, -1] - ys[r, m, 1])
                want[m] += D.credit_min(dist[None])[0] / 12
    check("single_credits equals a loop over measures, redraws and draws", np.allclose(D.single_credits(Qc, ys), want))
    for eps in (1.0, 4.0):
        a = D.rate_single(eps)
        base = np.repeat((np.arange(10) * (D.G // 9))[:, None], 2, axis=1).astype(float)  # 10 distinct candidates
        acc = []
        for _ in range(4000):
            t = int(g.integers(0, 10))
            Qc = np.vstack([base[t], np.delete(base, t, axis=0)])
            y = base[t] + D.dlap(g, a, 2)
            acc.append(D.credit_min_axis(np.abs(Qc - y).sum(-1)))
        se = math.sqrt(D.bound(eps, 10) * (1 - D.bound(eps, 10)) / 4000)
        check("single: M3 at most B(eps, 10) + 3 SE (eps=%g)" % eps, np.mean(acc) <= D.bound(eps, 10) + 3 * se)


def test_run_single():
    with tempfile.TemporaryDirectory(dir=os.path.join(HERE, "..")) as tmp:
        out = os.path.join(tmp, ".tmp", "defense_single.json")
        cmd = [sys.executable, "-I", os.path.join(HERE, "defense.py"), "--source", "synthetic", "--per-prompt", "40",
               "--per-prompt-sample", "12", "--ns", "10", "--single", "--out", out]
        r = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ))
        check("synthetic --single run exits 0", r.returncode == 0)
        if r.returncode:
            print(r.stdout[-2000:], r.stderr[-2000:])
            return
        with open(out, encoding="utf-8") as f:
            txt = f.read()
        d = json.loads(txt)
    check("single: no writer ID in the output", not any(("w%03d" % i) in txt for i in range(200)))
    check("single: both samples reported", set(d["samples"]) == {"all", "main500"})
    check("single: cells reported", d["parameters"]["bonferroni_cells"] == {"matching": 80, "utility": 80})
    ok, n = True, 0
    for s in d["samples"].values():
        check("single: all 10 measures reported", sorted(s["measures"]) == sorted(D.utility.METRICS))
        for mo in s["measures"].values():
            for e, c in mo["epsilon"].items():
                eps = float(e)
                ok &= c["utility_verdict"] == D.util_verdict(None if c["d_simultaneous_ci"] is None else
                                                             [float(x) for x in c["d_simultaneous_ci"]])
                cells = []
                for N, x in c["matching"].items():
                    ci = None if x["simultaneous_ci"] is None else [float(v) for v in x["simultaneous_ci"]]
                    ok &= x["verdict"] == D.match_verdict(eps, int(N), ci)
                    cells.append(x["verdict"])
                    n += 1
                mv = ("pass" if all(v.startswith("prevented") for v in cells) else
                      "fail" if any(v == "not prevented" for v in cells) else "undetermined")
                ok &= c["matching_verdict"] == mv
                ok &= c["both"] == ("compatible" if mv == "pass" and c["utility_verdict"] == "pass" else
                                    "incompatible" if mv == "fail" or c["utility_verdict"] == "fail" else
                                    "undetermined")
    check("single: verdicts follow the rules (%d matching cells)" % n, ok and n > 0)


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for m in ("half_noise", "const_from_eval", "c_sens_g", "nanmean", "train_scale", "per_measure_family",
                  "no_noise"):
            r = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], capture_output=True, text=True,
                               env=dict(os.environ, DEF_MUTATE=m))
            killed = r.returncode != 0
            print("mutant %s: %s" % (m, "killed" if killed else "SURVIVED"), flush=True)
            bad += not killed
        sys.exit(1 if bad else 0)
    for t in (test_local, test_central, test_prompt_mean, test_training_scale, test_constants, test_quantize, test_credit, test_bound, test_run,
              test_single, test_run_single):
        t()
    print("PASS" if not FAIL else "FAIL (%d)" % len(FAIL))
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
