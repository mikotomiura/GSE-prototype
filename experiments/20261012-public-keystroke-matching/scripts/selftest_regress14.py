"""Self-test of regress14.py (analysis 14). No KLiCKe data: synthetic pair sums and hand-made matrices, then the whole
script on the synthetic corpus against an analysis 11 output made from the same corpus (positive control end to end).
--mutants runs each mutant and expects it to fail on its target check.

    python -I scripts/selftest_regress14.py [--mutants]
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
MUTANTS = {"half_sens": "DEF2_MUTATE", "no_sqrt55": "REGRESS_MUTATE", "reuse_r0": "REGRESS_MUTATE",
           "no_proj_base": "REGRESS_MUTATE"}
EXPECT = {"half_sens": "positive control", "no_sqrt55": "positive control", "reuse_r0": "redraw tags differ from r0",
          "no_proj_base": "reference is projected"}
CLEAN_ENV = {k: v for k, v in os.environ.items() if k not in ("DEF2_MUTATE", "REGRESS_MUTATE", "DEF_MUTATE")}


def tests():
    import defense_v2 as V2
    import regress14 as RG
    import seeds

    seed = seeds.read_seed()
    fails = []

    def check(name, ok):
        print(("ok   " if ok else "FAIL ") + name, flush=True)
        if not ok:
            fails.append(name)

    # 1. the noise of each pair sum has SD sqrt(55) 2 (n - 1) / sqrt(2 rho) (written out, independent of defense_v2)
    tags = ["v%d" % i for i in range(2000)]
    for n in (50, 200):
        for rho in (0.1, 2):
            z = RG.noise(seed, "SYN", n, rho, tags)
            th = math.sqrt(55) * 2 * (n - 1) / math.sqrt(2 * rho)
            check("noise SD n=%d rho=%g within 5%% (%.3f)" % (n, rho, z.std() / th), abs(z.std() / th - 1) < 0.05)
            check("noise is 55 per draw n=%d" % n, z.shape == (2000, 55))

    # 2. the redraws are not the release: x0..x9 differ from r0
    r0 = RG.noise(seed, "SYN", 200, 0.1, ["r0"])[0]
    xs = RG.noise(seed, "SYN", 200, 0.1, RG.redraw_tags(10))
    check("redraw tags differ from r0", len(set(RG.redraw_tags(10))) == 10 and not np.any(np.all(xs == r0, axis=1)))

    # 3. the reference goes through the projection: a hand-made matrix that is not positive semidefinite
    Rm = np.eye(11)
    Rm[0, 1] = Rm[1, 0] = 0.95
    Rm[1, 2] = Rm[2, 1] = 0.95
    Rm[0, 2] = Rm[2, 0] = -0.6
    Rm[:10, 10] = Rm[10, :10] = np.linspace(0.5, 0.05, 10)
    Rm = Rm[None]
    check("hand-made matrix is not PSD", RG.min_eig(Rm)[0] < 0)
    check("reference is projected (equals defense_v2.betas and differs from the direct solve)",
          np.allclose(RG.base_betas(Rm), V2.betas(Rm)) and np.abs(RG.base_betas(Rm) - RG.raw_betas(Rm)).max() > 0.01)
    good = np.eye(11)
    good[:10, 10] = good[10, :10] = 0.3
    check("on a positive definite matrix the projection does not move the coefficients (< 1e-5)",
          np.abs(V2.betas(good[None]) - RG.raw_betas(good[None])).max() < 1e-5)

    # 4. the summaries on a hand-made case (R = 4, 10 measures; reference 0)
    bstar, b0 = np.zeros(10), np.full(10, 0.2)
    b = np.zeros((4, 10))
    b[:, :6] = np.array([0.0, 0.04, 0.08, 0.2])[:, None]  # 6 of 10 measures move, so the median of d is that offset
    s = RG.summarise(b, bstar, b0, np.array([False, False, True, True]))
    check("share D <= 0.1 = 3/4", s["share_D_le"]["0.1"] == 0.75)
    check("share D <= 0.05 = 2/4", s["share_D_le"]["0.05"] == 0.5)
    check("share all 10 within 0.1 = 3/4", s["share_all_10_le_0.1"] == 0.75)
    check("share projection acted = 1/2", s["share_projection_acted"] == 0.5)
    check("D median = 0.06", abs(s["D_beta"]["median"] - 0.06) < 1e-12)
    check("D q95 between 0.08 and 0.2 and survives is False", 0.08 < s["D_beta"]["q95"] < 0.2 and not s["survives"])
    check("against unprojected: median over redraws of (0.2, 0.16, 0.12, 0) = 0.14",
          abs(s["against_unprojected"]["median"] - 0.14) < 1e-12)
    small = RG.summarise(np.full((20, 10), 0.09), bstar, b0, np.zeros(20, bool))
    check("survives when every redraw is within 0.1", small["survives"])
    edge = np.zeros((1000, 10))
    edge[:950] = 0.1
    edge[950:] = 0.2
    e = RG.summarise(edge, bstar, b0, np.zeros(1000, bool))
    check("criterion is the share: 950 of 1,000 at 0.1 survives although the interpolated 95% point is above 0.1",
          e["survives"] and e["D_beta"]["q95"] > 0.1)
    e2 = RG.summarise(np.vstack([edge[:949], np.full((51, 10), 0.2)]), bstar, b0, np.zeros(1000, bool))
    check("949 of 1,000 at 0.1 does not survive", not e2["survives"])

    # 5. monotonicity and rho_star on hand-made grids
    def grid(meds, surv):
        return {"%s" % r: {"D_beta": {"median": m, "q95": m}, "survives": v} for r, m, v in zip(RG.GRID, meds, surv)}
    g = grid([8, 7, 6, 5, 4, 3, 2, 1], [False] * 5 + [True] * 3)
    check("monotone decreasing grid", RG.monotone(g, "median")["monotone"])
    check("rho_star is the first rho from which all survive", RG.rho_star(g) == RG.GRID[5])
    g2 = grid([8, 9, 6, 5, 4, 3, 2, 1], [False, True, False, False, False, True, False, True])
    check("a rise is caught", RG.monotone(g2, "median")["decreasing_steps"][0] is False
          and not RG.monotone(g2, "median")["monotone"])
    check("rho_star needs every larger rho to survive", RG.rho_star(g2) == RG.GRID[7])
    check("rho_star is None when the largest fails", RG.rho_star(grid([1] * 8, [True] * 7 + [False])) is None)

    # 6. the whole script on the synthetic corpus, against an analysis 11 output of the same corpus
    tmp = tempfile.mkdtemp(prefix="selftest_regress14_")
    tau = os.path.join(tmp, "tau.json")
    base = ["--source", "synthetic", "--per-prompt", "40", "--per-prompt-sample", "12"]
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "defense_v2.py"), "--analysis", "11", "--ns", "10",
                        "--out", tau] + base, capture_output=True, text=True, env=CLEAN_ENV)
    check("synthetic analysis 11 (unmutated) exits 0", r.returncode == 0)
    out = os.path.join(tmp, "out.json")
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "regress14.py"), "--tau", tau, "--r", "50",
                        "--no-sha-check", "--out", out] + base, capture_output=True, text=True, env=dict(os.environ))
    check("positive control end to end on the synthetic corpus", r.returncode == 0 and "positive control ok" in r.stdout)
    if r.returncode == 0:
        with open(out, encoding="utf-8") as f:
            res = json.load(f)
        a = res["samples"]["all"]
        check("output shape: 8 rho, monotone, rho_star, r0 position for 0.1 and 0.5",
              res["redraws"] == 50 and sorted(a["rho"]) == sorted("%s" % x for x in RG.GRID)
              and set(a["monotone"]) == {"median", "q95"} and "rho_star" in a
              and set(a["r0_position"]) == {"0.1", "0.5"})
        flat = json.dumps(res)
        check("output has no beta / tau / r-tilde keys",
              all(k not in flat for k in ('"beta"', "beta_no_noise", "tau_no_noise", "r_tilde")))
        # and none of the input's coefficients or taus appears among the output's numbers
        with open(tau, encoding="utf-8") as f:
            src = json.load(f)
        secret = set()
        for smp in src["samples"].values():
            secret |= {round(v, 6) for v in smp["regression_zcdp"]["beta_no_noise"].values()}
            secret |= {round(v, 6) for p in smp["tau_no_noise"].values() for v in p.values()}
            for w in smp["regression_zcdp"]["rho"].values():
                secret |= {round(v, 6) for v in w["beta"].values()}
        secret -= {0.0, 1.0, -1.0}
        nums = set()

        def walk(x):
            if isinstance(x, dict):
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
            elif isinstance(x, float):
                nums.add(round(x, 6))
        walk(res["samples"])
        check("output carries none of the input's coefficient or tau values (%d checked)" % len(secret),
              len(secret) > 0 and not (secret & nums))
    # the real run refuses a mutant and refuses --no-sha-check with klicke
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "regress14.py"), "--tau", tau, "--out",
                        os.path.join(tmp, "x.json"), "--source", "klicke", "--root", "x", "--main-cache", "x",
                        "--compare-main", "x", "--compare-all", "x", "--no-sha-check"],
                       capture_output=True, text=True, env=CLEAN_ENV)
    check("klicke with --no-sha-check is refused", r.returncode != 0 and "self-test only" in (r.stderr + r.stdout))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "regress14.py"), "--tau", tau, "--out",
                        os.path.join(tmp, "x.json"), "--source", "klicke", "--root", "x", "--main-cache", "x",
                        "--compare-main", "x", "--compare-all", "x", "--r", "50"],
                       capture_output=True, text=True, env=CLEAN_ENV)
    check("klicke with --r other than 1000 is refused", r.returncode != 0 and "R = 1000" in (r.stderr + r.stdout))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "regress14.py"), "--tau", tau, "--no-sha-check",
                        "--out", os.path.join(tmp, "results", "z.json")] + base, capture_output=True, text=True,
                       env=CLEAN_ENV)
    check("a synthetic run into results/ is refused", r.returncode != 0 and "results/" in (r.stderr + r.stdout))
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "regress14.py"), "--tau", tau, "--out",
                        os.path.join(tmp, "y.json")] + base, capture_output=True, text=True,
                       env=dict(CLEAN_ENV, REGRESS_MUTATE="reuse_r0"))
    check("a mutant without --no-sha-check is refused", r.returncode != 0 and "mutant" in (r.stderr + r.stdout))
    return fails


def main():
    if "--mutants" in sys.argv:
        base = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], capture_output=True, text=True,
                              env=CLEAN_ENV)
        if base.returncode:
            print("the unmutated self-test does not pass; mutants not run")
            sys.exit(1)
        survived = []
        for m, var in MUTANTS.items():
            env = dict(CLEAN_ENV, **{var: m})
            r = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], env=env, capture_output=True,
                               text=True)
            failed = [l[5:] for l in r.stdout.splitlines() if l.startswith("FAIL ")]
            hit = any(EXPECT[m] in f for f in failed)
            print("%-12s %s  %s" % (m, "killed" if r.returncode and hit else "SURVIVED", "; ".join(failed)[:300]))
            if not (r.returncode and hit):
                survived.append(m)
        sys.exit(1 if survived else 0)
    fails = tests()
    print("PASS" if not fails else "FAILED: %d" % len(fails))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
