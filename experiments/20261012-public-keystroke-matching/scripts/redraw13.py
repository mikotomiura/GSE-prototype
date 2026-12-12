"""Exploratory analysis 13 (notes.md, "Exploratory analyses, part 8"; decision 22, 1 of the strengthening task):
the noise of the analysis 11 release, drawn again R = 1,000 times on the same sample. Decided after the results of
analysis 11; the procedure was committed before this script was written (commit f31ba62d).

Input: only aggregates of results/exploratory_defense_tau.json (per prompt, Kendall's tau-a of each measure with the
score without noise, and the prompt sizes). No keystroke log, text or cache is read. The noise depends only on tau,
n_p and eps / k, so the redraws are exact for the mechanism of analysis 11, conditional on the sample.

Positive control: the release of analysis 11 (draw tag r0) is rebuilt from the same aggregates and must equal the
values in the JSON; otherwise nothing is written.

    python -I scripts/redraw13.py --tau results/exploratory_defense_tau.json --out results/exploratory_redraw.json

Mutants for the self-test: DEF2_MUTATE=half_sens|no_split (in defense_v2.tau_rate), REDRAW_MUTATE=reuse_r0.
"""
import argparse
import hashlib
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import defense_v2 as V2  # noqa: E402
import run_main  # noqa: E402
import seeds  # noqa: E402

MUTATE = os.environ.get("REDRAW_MUTATE", "")
R = 1000
TAU_SHA256 = "92332fc3bcf3192361bb7e841de3b6d896c610bf5f1bd0f752e36e16101927bf"  # analysis 11 run record
LIMITS = (0.05, 0.1)
TOL = 5e-7 + 1e-12  # the JSON is rounded to 6 decimals (run_main._clean): half a unit of the last digit


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def pair_sum(tau, n):
    """S from tau-a without noise (tau = S / M, M = n(n - 1)/2; S is an integer). tau is rounded to 6 decimals in the
    JSON, so S is recovered exactly only while M * 5e-7 < 0.5."""
    M = n * (n - 1) / 2
    if M * 5e-7 >= 0.5:
        raise SystemExit("prompt of %d writers: S cannot be recovered from tau rounded to 6 decimals" % n)
    return float(np.rint(tau * M))


def redraw_tags(r=R):
    if MUTATE == "reuse_r0":
        return ["r0"] * r
    return ["x%d" % i for i in range(r)]


def release(seed, tau_p, sizes, metrics, k, eps, tags):
    """r-tilde per prompt (dict p -> (len(tags), 10)) and the number clipped per tag, as defense_v2.tau_sample."""
    rt_p, clipped = {}, np.zeros(len(tags), dtype=int)
    for p in sorted(tau_p):
        n = sizes[p]
        M = n * (n - 1) / 2
        S = np.array([pair_sum(tau_p[p][m], n) for m in metrics])
        Z = np.column_stack([V2.tau_noise(seed, p, k, j, eps, n, tags) for j in range(len(metrics))])
        T = (S[None, :] + Z) / M
        rt_p[p] = V2.r_tilde(T)[0]
        clipped += np.sum(np.abs(T) > 1, axis=1)
    return rt_p, clipped


def no_noise(tau_p, sizes, metrics):
    rstar_p = {p: V2.r_tilde(np.array([pair_sum(tau_p[p][m], sizes[p]) for m in metrics])
                             / (sizes[p] * (sizes[p] - 1) / 2))[0] for p in sorted(tau_p)}
    return rstar_p, np.mean([rstar_p[p] for p in sorted(tau_p)], axis=0)


def control(seed, smp, metrics):
    """Rebuild the analysis 11 release (r0) and compare with the JSON; returns a list of failures."""
    tau_p, sizes = smp["tau_no_noise"], smp["prompt_sizes"]
    rstar_p, rstar = no_noise(tau_p, sizes, metrics)
    bad = []
    for name, f in smp["forms"].items():
        rt_p, clipped = release(seed, tau_p, sizes, metrics, f["k"], f["eps"], ["r0"])
        rt = np.mean([rt_p[p][0] for p in sorted(tau_p)], axis=0)
        d = np.abs(rt - rstar)
        checks = [("D", float(np.median(d)), f["D"])]
        checks += [("r_tilde:" + m, rt[j], f["r_tilde"][m]) for j, m in enumerate(metrics)]
        checks += [("d:" + m, d[j], f["d"][m]["d"]) for j, m in enumerate(metrics)]
        checks += [("ppe:%s:%s" % (p, m), abs(rt_p[p][0][j] - rstar_p[p][j]), f["per_prompt_error"][p][m])
                   for p in sorted(tau_p) for j, m in enumerate(metrics)]
        bad += ["%s %s" % (name, c) for c, a, b in checks if not abs(a - b) <= TOL]  # names only, no value
        if int(clipped[0]) != f["clipped_release"]:
            bad.append("%s clipped" % name)
    return bad


def share_le(x, lim):
    return float(np.mean(x <= lim))


def q(x, a):
    return float(np.quantile(x, a))


def summarise(rt_p, rstar_p, rstar, clipped, k):
    prompts = sorted(rt_p)
    rt = np.mean([rt_p[p] for p in prompts], axis=0)  # (R, 10)
    d = np.abs(rt - rstar)
    e = np.stack([np.abs(rt_p[p] - rstar_p[p]) for p in prompts], axis=1)  # (R, 4, 10)
    if k not in (1, len(rstar)):
        raise ValueError("k = %d: only the forms A_10 and A_1" % k)
    if k == len(rstar):
        mx, Dm = d.max(axis=1), np.median(d, axis=1)
        over = (e > 0.1).sum(axis=(1, 2))
        return {"all_within": {"%g" % lim: share_le(mx, lim) for lim in LIMITS},
                "max_d": {"median": q(mx, 0.5), "q95": q(mx, 0.95)},
                "D": {"median": q(Dm, 0.5), "q95": q(Dm, 0.95)},
                "prompt_cells_over_0.1": {"of": int(e.shape[1] * e.shape[2]), "median": q(over, 0.5),
                                          "q95": q(over, 0.95), "share_zero": float(np.mean(over == 0))},
                "clipped_total": int(clipped.sum())}
    # A_1: each measure is its own release; summarise per measure, then min and median over the 10
    within = {"%g" % lim: [share_le(d[:, j], lim) for j in range(d.shape[1])] for lim in LIMITS}
    q95 = [q(d[:, j], 0.95) for j in range(d.shape[1])]
    zero = [float(np.mean((e[:, :, j] > 0.1).sum(axis=1) == 0)) for j in range(d.shape[1])]
    return {"within_per_measure": {lim: {"min": min(v), "median": float(np.median(v)), "values": v}
                                   for lim, v in within.items()},
            "d_q95_per_measure": {"max": max(q95), "median": float(np.median(q95)), "values": q95},
            "prompt_cells_over_0.1_zero_share": {"min": min(zero), "median": float(np.median(zero)), "values": zero},
            "clipped_total": int(clipped.sum())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tau", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--r", type=int, default=R)
    ap.add_argument("--no-sha-check", action="store_true", help="self-test only (synthetic input)")
    a = ap.parse_args()
    if not a.no_sha_check and (MUTATE or V2.MUTATE):
        raise SystemExit("a mutant is set (REDRAW_MUTATE / DEF2_MUTATE): only the self-test may run it")
    t0 = time.time()
    tsha = sha256(a.tau)
    if not a.no_sha_check and tsha != TAU_SHA256:
        raise SystemExit("input sha256 %s is not the analysis 11 output of the run record" % tsha)
    src = json.load(open(a.tau))
    seed = seeds.read_seed()
    metrics = list(V2.utility.METRICS)
    bad = []
    for sname, smp in src["samples"].items():
        bad += ["%s: %s" % (sname, b) for b in control(seed, smp, metrics)]
    if bad:
        print("positive control FAILED (%d):" % len(bad), *bad[:10], sep="\n  ")
        raise SystemExit(1)
    print("positive control ok (%.0f s)" % (time.time() - t0), flush=True)
    tags = redraw_tags(a.r)
    out = {}
    for sname, smp in src["samples"].items():
        tau_p, sizes = smp["tau_no_noise"], smp["prompt_sizes"]
        rstar_p, rstar = no_noise(tau_p, sizes, metrics)
        out[sname] = {"prompt_sizes": sizes, "forms": {}}
        for name, f in smp["forms"].items():
            rt_p, clipped = release(seed, tau_p, sizes, metrics, f["k"], f["eps"], tags)
            out[sname]["forms"][name] = dict(k=f["k"], eps=f["eps"], **summarise(rt_p, rstar_p, rstar, clipped, f["k"]))
        print("analysis 13 %s done (%.0f s)" % (sname, time.time() - t0), flush=True)
    result = {"analysis": 13, "redraws": a.r, "limits": list(LIMITS), "input_sha256": tsha,
              "code_sha256": sha256(os.path.abspath(__file__)), "code_sha256_defense_v2": sha256(V2.__file__),
              "code_sha256_defense": sha256(V2.D.__file__), "code_sha256_seeds": sha256(seeds.__file__),
              "seed_file_sha256": run_main._sha(os.path.join(HERE, "..", "SEED")),
              "measures": metrics, "positive_control": "the analysis 11 release (r0) rebuilt and equal to the JSON",
              "note": "exploratory analysis 13 (decided after the results of analysis 11); the noise of analysis 11 drawn "
                      "again on the same sample (draw tags x0..x%d); aggregates only; no verdict" % (a.r - 1),
              "samples": out, "seconds": round(time.time() - t0, 1)}
    with open(a.out, "w") as fh:
        json.dump(result, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%.0f s)" % (a.out, time.time() - t0))


if __name__ == "__main__":
    main()
