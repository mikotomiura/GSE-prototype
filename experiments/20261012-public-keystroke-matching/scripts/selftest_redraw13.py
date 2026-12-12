"""Self-test of redraw13.py (analysis 13). Synthetic taus, plus the positive control on the analysis 11 output (an
aggregate JSON; prints no value). --mutants runs each mutant and expects it to fail.

    python -I scripts/selftest_redraw13.py [--mutants]
"""
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
TAU = os.path.join(HERE, "..", "results", "exploratory_defense_tau.json")
MUTANTS = {"half_sens": "DEF2_MUTATE", "no_split": "DEF2_MUTATE", "reuse_r0": "REDRAW_MUTATE"}
EXPECT = {"half_sens": "positive control", "no_split": "positive control", "reuse_r0": "redraw tags differ from r0"}


def tests():
    import json

    import defense as D
    import defense_v2 as V2
    import redraw13 as RD
    import seeds

    seed = seeds.read_seed()
    metrics = list(V2.utility.METRICS)
    fails = []

    def check(name, ok):
        print(("ok   " if ok else "FAIL ") + name, flush=True)
        if not ok:
            fails.append(name)

    # 1. the noise of one S has the variance of the two-sided geometric distribution (n = 50, 200; k = 10, 1)
    tags = ["v%d" % i for i in range(20000)]
    for n in (50, 200):
        for k, eps in ((10, 1.0), (1, 0.25)):
            z = V2.tau_noise(seed, "SYN", k, 0, eps, n, tags)
            th = D.dlap_var(V2.tau_rate(eps, k, n))
            check("noise variance n=%d k=%d within 5%% (%.3f)" % (n, k, z.var() / th), abs(z.var() / th - 1) < 0.05)
            # the rate is (eps / k) / (2 (n - 1)) as in the procedure (independent of defense_v2)
            check("rate n=%d k=%d is (eps/k)/(2(n-1))" % (n, k),
                  abs(V2.tau_rate(eps, k, n) - (eps / k) / (2 * (n - 1))) < 1e-15)

    # 2. the redraws are not the release: with tags x0..x9 the noise differs from r0
    r0 = V2.tau_noise(seed, "SYN", 10, 0, 1.0, 200, ["r0"])[0]
    xs = V2.tau_noise(seed, "SYN", 10, 0, 1.0, 200, RD.redraw_tags(10))
    check("redraw tags differ from r0", len(set(RD.redraw_tags(10))) == 10 and not np.all(xs == r0))

    # 3. the summaries on a hand-made case (2 prompts, 10 measures, R = 4)
    rstar_p = {"A": np.zeros(10), "B": np.zeros(10)}
    rstar = np.zeros(10)
    off = np.array([0.0, 0.04, 0.08, 0.2])  # per redraw, added to measure 0 in both prompts
    rt_p = {p: np.zeros((4, 10)) for p in "AB"}
    for p in "AB":
        rt_p[p][:, 0] = off
    s10 = RD.summarise(rt_p, rstar_p, rstar, np.zeros(4, int), 10)
    check("A_10 all within 0.05 = 2/4", s10["all_within"]["0.05"] == 0.5)
    check("A_10 all within 0.1 = 3/4", s10["all_within"]["0.1"] == 0.75)
    check("A_10 cells over 0.1: share zero 3/4", s10["prompt_cells_over_0.1"]["share_zero"] == 0.75
          and s10["prompt_cells_over_0.1"]["of"] == 20)
    check("A_10 D median 0", s10["D"]["median"] == 0.0)
    s1 = RD.summarise(rt_p, rstar_p, rstar, np.zeros(4, int), 1)
    w = s1["within_per_measure"]["0.05"]
    check("A_1 measure 0 within 0.05 = 1/2, others 1", w["values"][0] == 0.5 and w["min"] == 0.5 and w["median"] == 1.0)
    # errors that cancel between prompts: +x on A, -x on B gives d = 0 but per-prompt errors x
    rt_c = {"A": np.zeros((4, 10)), "B": np.zeros((4, 10))}
    rt_c["A"][:, 1] = 0.3
    rt_c["B"][:, 1] = -0.3
    sc = RD.summarise(rt_c, rstar_p, rstar, np.array([1, 0, 2, 0]), 10)
    check("cancelling errors: all within 0.05 = 1, cells over 0.1 = 2 in every redraw",
          sc["all_within"]["0.05"] == 1.0 and sc["prompt_cells_over_0.1"]["median"] == 2
          and sc["prompt_cells_over_0.1"]["share_zero"] == 0.0 and sc["clipped_total"] == 3)
    # quantiles: max_d over redraws 0, 0.04, 0.08, 0.2 -> median 0.06, q95 by numpy's linear rule
    check("A_10 max_d median and q95", abs(s10["max_d"]["median"] - 0.06) < 1e-12
          and abs(s10["max_d"]["q95"] - np.quantile(off, 0.95)) < 1e-12)
    zs = s1["prompt_cells_over_0.1_zero_share"]
    check("A_1 q95 of measure 0 and zero share (measure 0: 3/4)",
          abs(s1["d_q95_per_measure"]["values"][0] - np.quantile(off, 0.95)) < 1e-12
          and s1["d_q95_per_measure"]["max"] == s1["d_q95_per_measure"]["values"][0]
          and zs["values"][0] == 0.75 and zs["min"] == 0.75 and zs["median"] == 1.0)
    # the noise-free reference rebuilt from tau and n: S is an integer, tau = S / M
    n = 120
    S = 1234
    tau = S / (n * (n - 1) / 2)
    check("pair sum recovered from tau", RD.pair_sum(tau, n) == S)
    # ... also from tau rounded to 6 decimals as in the JSON, at the largest prompt size (1,329 writers)
    n = 1329
    M = n * (n - 1) / 2
    Ss = np.random.default_rng(0).integers(-int(M), int(M), 20000)
    check("pair sum recovered from tau rounded to 6 decimals (n=1329)",
          all(RD.pair_sum(round(int(x) / M, 6), n) == x for x in Ss))

    # 4. the positive control on the analysis 11 output (aggregates only; no value printed)
    if os.path.exists(TAU):
        src = json.load(open(TAU))
        bad = sum(len(RD.control(seed, smp, metrics)) for smp in src["samples"].values())
        check("positive control on analysis 11 output (%d mismatches)" % bad, bad == 0)
    else:
        check("analysis 11 output present", False)
    # 5. main() end to end on a synthetic analysis 11 output (built with the same release; R = 50; scratch output)
    import tempfile
    rng = np.random.default_rng(1)
    sizes = {"P1": 60, "P2": 80}
    tau_p = {p: {m: RD.pair_sum(float(rng.uniform(-0.3, 0.3)), n) / (n * (n - 1) / 2) for m in metrics}
             for p, n in sizes.items()}
    rstar_p, rstar = RD.no_noise(tau_p, sizes, metrics)
    forms = {}
    for k in (10, 1):
        for eps in (0.5, 2.0):
            rt_p, cl = RD.release(seed, tau_p, sizes, metrics, k, eps, ["r0"])
            rt = np.mean([rt_p[p][0] for p in sorted(sizes)], axis=0)
            d = np.abs(rt - rstar)
            forms["A_%d(%g)" % (k, eps)] = {
                "k": k, "eps": eps, "D": float(np.median(d)), "clipped_release": int(cl[0]),
                "r_tilde": dict(zip(metrics, map(float, rt))), "d": {m: {"d": float(d[j])} for j, m in enumerate(metrics)},
                "per_prompt_error": {p: {m: float(abs(rt_p[p][0][j] - rstar_p[p][j])) for j, m in enumerate(metrics)}
                                     for p in sizes}}
    with tempfile.TemporaryDirectory() as td:
        fin, fout = os.path.join(td, "tau.json"), os.path.join(td, "out.json")
        json.dump({"samples": {"all": {"tau_no_noise": tau_p, "prompt_sizes": sizes, "forms": forms}}}, open(fin, "w"))
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "redraw13.py"), "--tau", fin, "--out", fout,
                            "--r", "50", "--no-sha-check"], capture_output=True, text=True)
        ok = r.returncode == 0 and os.path.exists(fout)
        out = json.load(open(fout)) if ok else {}
        f10 = out.get("samples", {}).get("all", {}).get("forms", {}).get("A_10(2)", {})
        f1 = out.get("samples", {}).get("all", {}).get("forms", {}).get("A_1(2)", {})
        check("main() end to end on synthetic input", ok and out.get("redraws") == 50
              and set(f10) >= {"all_within", "max_d", "D", "prompt_cells_over_0.1", "clipped_total"}
              and set(f1) >= {"within_per_measure", "d_q95_per_measure", "prompt_cells_over_0.1_zero_share"}
              and f10["prompt_cells_over_0.1"]["of"] == 20)
        # the output carries no tau or r-tilde (only prompt sizes and summaries)
        flat = json.dumps(out)
        check("output has no tau_no_noise / r_tilde", "tau_no_noise" not in flat and "r_tilde" not in flat)
    return fails


def main():
    if "--mutants" in sys.argv:
        base = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], capture_output=True, text=True)
        if base.returncode:
            print("the unmutated self-test does not pass; mutants not run")
            sys.exit(1)
        survived = []
        for m, var in MUTANTS.items():
            env = dict(os.environ, **{var: m})
            r = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], env=env, capture_output=True,
                               text=True)
            failed = [l[5:] for l in r.stdout.splitlines() if l.startswith("FAIL ")]
            hit = any(EXPECT[m] in f for f in failed)
            print("%-10s %s  %s" % (m, "killed" if r.returncode and hit else "SURVIVED", "; ".join(failed)[:300]))
            if not (r.returncode and hit):
                survived.append(m)
        sys.exit(1 if survived else 0)
    fails = tests()
    print("PASS" if not fails else "FAILED: %d" % len(fails))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
