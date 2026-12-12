"""Exploratory analysis 14 (notes.md, "Exploratory analyses, part 9"; decision 26, 1 of the strengthening task): the
regression coefficients of analysis 11 (rho-zCDP on the 55 pair sums) with the noise drawn again R = 1,000 times on a
grid of rho, the effect of the projection alone, and the monotonicity in rho. Decided after the results of analysis 11;
the procedure and the criterion were committed before this script was written (commit 031813fa).

The 55 pair sums per prompt are not in the aggregate JSON, so this runs where the cache is (G-GEAR), with the same
preparation and positive controls as analysis 11 (defense_v2.prepare). Only the sample itself is used (no bootstrap).

Positive control: the noise-free taus, beta_no_noise and the analysis 11 releases (rho 0.1 and 0.5, draw tag r0) are
rebuilt from the pair sums and must equal results/exploratory_defense_tau.json; otherwise nothing is written.

    python -I scripts/regress14.py --source klicke --root raw/klicke/extracted/WritingTask \\
        --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \\
        --compare-all results/main_all.json --tau results/exploratory_defense_tau.json --workers 12 \\
        --out results/exploratory_regression_redraw.json

Only aggregates are written: differences, shares, quantiles, eigenvalue and condition number summaries. No beta, tau
or r-tilde value, no writer ID.

Mutants for the self-test: DEF2_MUTATE=half_sens (in defense_v2.sens_S), REGRESS_MUTATE=no_sqrt55|reuse_r0|no_proj_base.
"""
import argparse
import hashlib
import json
import math
import os
import sys
import time
from types import SimpleNamespace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import defense_v2 as V2  # noqa: E402
import run_main  # noqa: E402
import seeds  # noqa: E402

MUTATE = os.environ.get("REGRESS_MUTATE", "")
R = 1000
GRID = [0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10]
MARGIN = 0.1  # defense.MARGIN (the utility margin of analysis 11)
LEVEL = 0.95
EIG_FLOOR = 1e-6  # as defense_v2.psd_corr
TAU_SHA256 = "92332fc3bcf3192361bb7e841de3b6d896c610bf5f1bd0f752e36e16101927bf"  # analysis 11 run record
TOL = 5e-7 + 1e-12  # the JSON is rounded to 6 decimals (run_main._clean)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sigma(n, rho):
    """SD of the Gaussian noise on each of the 55 pair sums of a prompt of n writers (L2 sensitivity sqrt(55) 2(n-1))."""
    l2 = (1.0 if MUTATE == "no_sqrt55" else math.sqrt(len(V2.PAIRS))) * V2.sens_S(n)
    return l2 / math.sqrt(2 * rho)


def redraw_tags(r=R):
    if MUTATE == "reuse_r0":
        return ["r0"] * r
    return ["x%d" % i for i in range(r)]


def noise(seed, p, n, rho, tags):
    """(len(tags), 55): the zCDP noise of prompt p at rho, one row per draw tag (as defense_v2.tau_sample)."""
    s = sigma(n, rho)
    return np.array([V2.rng2(seed, "defense_tau_zcdp", p, "", "", "", "rho:%s:%s" % (rho, t)).normal(0, s, len(V2.PAIRS))
                     for t in tags])


def base_betas(Rm):
    """The reference: the same post-processing as the release (projection, then the solve), on noise-free matrices."""
    if MUTATE == "no_proj_base":
        return np.linalg.solve(Rm[:, :V2.M10, :V2.M10], Rm[:, :V2.M10, V2.M10][..., None])[..., 0]
    return V2.betas(Rm)


def raw_betas(Rm):
    """Coefficients solved directly from the r-tilde matrices, without the projection (nan where R_xx is singular)."""
    try:
        return np.linalg.solve(Rm[:, :V2.M10, :V2.M10], Rm[:, :V2.M10, V2.M10][..., None])[..., 0]
    except np.linalg.LinAlgError:
        return np.full((len(Rm), V2.M10), np.nan)


def min_eig(Rm):
    return np.linalg.eigvalsh((Rm + np.swapaxes(Rm, -1, -2)) / 2)[..., 0]


def pair_sums_of(V, pr, prompts):
    """Per prompt: the 55 pair sums of the sample itself (no resample) and the prompt size."""
    S, n_of = {}, {}
    for p in prompts:
        rows = np.where(pr == p)[0]
        n_of[p] = len(rows)
        S[p] = V2.pair_sums(V2.sign_matrices(V[rows]), np.ones((1, len(rows)), dtype=np.float32))[0]  # (55,)
    return S, n_of


def M(n):
    return n * (n - 1) / 2


def release(seed, S, n_of, prompts, rho, tags):
    """(len(tags), 10) mean coefficients over prompts, and (len(tags),) whether the projection acted in any prompt."""
    bs, acted = [], np.zeros(len(tags), bool)
    for p in prompts:
        Rm = V2.tau_matrix((S[p][None, :] + noise(seed, p, n_of[p], rho, tags)) / M(n_of[p]))
        acted |= min_eig(Rm) < EIG_FLOOR
        bs.append(V2.betas(Rm))
    return np.mean(bs, axis=0), acted


def reference(S, n_of, prompts):
    Rm = {p: V2.tau_matrix(S[p][None, :] / M(n_of[p])) for p in prompts}
    bstar = np.mean([base_betas(Rm[p]) for p in prompts], axis=0)[0]
    b0 = np.mean([raw_betas(Rm[p]) for p in prompts], axis=0)[0]
    eig = {p: float(min_eig(Rm[p])[0]) for p in prompts}
    cond = {p: float(np.linalg.cond(Rm[p][0, :V2.M10, :V2.M10])) for p in prompts}
    return bstar, b0, eig, cond


def q(x, a):
    return float(np.quantile(np.asarray(x, dtype=float), a))


def summarise(b, bstar, b0, acted):
    """Summary of R redraws of the coefficients b (R, 10) against the references bstar and b0 (10,)."""
    d = np.abs(b - bstar)
    Dm = np.median(d, axis=1)
    D0 = np.median(np.abs(b - b0), axis=1)
    return {"D_beta": {"median": q(Dm, 0.5), "q05": q(Dm, 0.05), "q95": q(Dm, LEVEL)},
            "share_D_le": {"0.1": float(np.mean(Dm <= MARGIN)), "0.05": float(np.mean(Dm <= 0.05))},
            "share_all_10_le_0.1": float(np.mean((d <= MARGIN).all(axis=1))),
            "share_projection_acted": float(np.mean(acted)),
            "against_unprojected": {"median": q(D0, 0.5), "share_le_0.1": float(np.mean(D0 <= MARGIN))},
            "survives": bool(np.mean(Dm <= MARGIN) >= LEVEL)}


def monotone(per_rho, key):
    vals = [per_rho["%s" % r]["D_beta"][key] for r in GRID]
    steps = [bool(b < a) for a, b in zip(vals, vals[1:])]
    return {"decreasing_steps": steps, "monotone": all(steps)}


def rho_star(per_rho):
    ok = [per_rho["%s" % r]["survives"] for r in GRID]
    for i in range(len(GRID)):
        if all(ok[i:]):
            return GRID[i]
    return None


def control(seed, S, n_of, prompts, want):
    """Names (never values) of the analysis 11 quantities that the rebuilt pair sums do not reproduce."""
    bad = []
    metrics = list(V2.utility.METRICS)
    for p in prompts:
        tau = S[p][V2.MS] / M(n_of[p])
        for j, m in enumerate(metrics):
            if not abs(tau[j] - want["tau_no_noise"][p][m]) <= TOL:
                bad.append("tau_no_noise %s %s" % (p, m))
        if want["prompt_sizes"][p] != n_of[p]:
            bad.append("prompt_sizes %s" % p)
    bstar, _, _, _ = reference(S, n_of, prompts)
    reg = want["regression_zcdp"]
    for j, m in enumerate(metrics):
        if not abs(bstar[j] - reg["beta_no_noise"][m]) <= TOL:
            bad.append("beta_no_noise %s" % m)
    for rho in V2.RHOS:
        b, _ = release(seed, S, n_of, prompts, rho, ["r0"])
        d = np.abs(b[0] - bstar)
        w = reg["rho"]["%g" % rho]
        for j, m in enumerate(metrics):
            if not abs(b[0, j] - w["beta"][m]) <= TOL:
                bad.append("beta rho %g %s" % (rho, m))
            if not abs(d[j] - w["abs_diff"][m]) <= TOL:
                bad.append("abs_diff rho %g %s" % (rho, m))
        if not abs(float(np.median(d)) - w["median_abs_diff"]) <= TOL:
            bad.append("median_abs_diff rho %g" % rho)
    return bad


def r0_position(seed, S, n_of, prompts, bstar, b_by_rho):
    """For rho in analysis 11: the share of redraws whose D_beta is at most that of the release r0."""
    out = {}
    for rho in V2.RHOS:
        b, _ = release(seed, S, n_of, prompts, rho, ["r0"])
        r0 = float(np.median(np.abs(b[0] - bstar)))
        Dm = np.median(np.abs(b_by_rho[rho] - bstar), axis=1)
        out["%g" % rho] = {"share_redraws_le_r0": float(np.mean(Dm <= r0 + 1e-15))}
    return out


def sample_report(seed, V, pr, prompts, tags):
    S, n_of = pair_sums_of(V, pr, prompts)
    bstar, b0, eig, cond = reference(S, n_of, prompts)
    proj = np.abs(bstar - b0)
    per_rho, b_by_rho = {}, {}
    for rho in GRID:
        b, acted = release(seed, S, n_of, prompts, rho, tags)
        b_by_rho[rho] = b
        per_rho["%s" % rho] = dict(eps_at_delta=V2.zcdp_eps(rho), **summarise(b, bstar, b0, acted))
    return {"prompt_sizes": n_of,
            "projection_effect_no_noise": ({"median": float(np.median(proj)), "max": float(np.max(proj))}
                                           if np.isfinite(proj).all() else None),
            "min_eigenvalue_no_noise": eig, "condition_number_Rxx_no_noise": cond,
            "rho": per_rho, "monotone": {"median": monotone(per_rho, "median"), "q95": monotone(per_rho, "q95")},
            "rho_star": rho_star(per_rho),
            "r0_position": r0_position(seed, S, n_of, prompts, bstar, {r: b_by_rho[r] for r in V2.RHOS if r in GRID})}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=["klicke", "synthetic"], default="klicke")
    ap.add_argument("--root")
    ap.add_argument("--per-prompt", type=int, default=None, help="with --source synthetic")
    ap.add_argument("--per-prompt-sample", type=int, default=125)
    ap.add_argument("--main-cache")
    ap.add_argument("--compare-main")
    ap.add_argument("--compare-all")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--tau", required=True, help="analysis 11 output (positive control)")
    ap.add_argument("--r", type=int, default=R)
    ap.add_argument("--no-sha-check", action="store_true", help="self-test only (synthetic input)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if not a.no_sha_check and (MUTATE or V2.MUTATE):
        raise SystemExit("a mutant is set (REGRESS_MUTATE / DEF2_MUTATE): only the self-test may run it")
    if a.source == "klicke" and not (a.main_cache and a.compare_main and a.compare_all):
        raise SystemExit("--source klicke needs --main-cache, --compare-main and --compare-all (positive controls)")
    if a.source == "klicke" and a.no_sha_check:
        raise SystemExit("--no-sha-check is for the synthetic self-test only")
    if a.source == "klicke" and a.r != R:
        raise SystemExit("the criterion was set for R = %d redraws" % R)
    parts = os.path.normpath(os.path.abspath(a.out)).split(os.sep)
    if (a.source != "klicke" or MUTATE or V2.MUTATE) and "results" in parts:
        raise SystemExit("a synthetic or mutated run does not write into results/")
    t0 = time.time()
    tsha = sha256(a.tau)
    if not a.no_sha_check and tsha != TAU_SHA256:
        raise SystemExit("input sha256 %s is not the analysis 11 output of the run record" % tsha)
    with open(a.tau, encoding="utf-8") as f:
        want = json.load(f)
    seed = seeds.read_seed()
    args = SimpleNamespace(analysis=11, source=a.source, root=a.root, per_prompt=a.per_prompt,
                           per_prompt_sample=a.per_prompt_sample, ns=list(V2.NS), main_cache=a.main_cache,
                           compare_main=a.compare_main, compare_all=a.compare_all, workers=a.workers)
    c = V2.prepare(args, seed)  # exits 2 if a positive control of analysis 11 fails
    Vals = np.column_stack([c["X"], c["S"]])
    samples = {"all": np.ones(c["W"], bool), "main500": c["in_sample"]}
    bad = []
    for sname, mask in samples.items():
        idx = np.where(mask)[0]
        pr = np.array([c["prompts_of"][i] for i in idx])
        S, n_of = pair_sums_of(Vals[idx], pr, c["prompts"])
        bad += ["%s: %s" % (sname, b) for b in control(seed, S, n_of, c["prompts"], want["samples"][sname])]
    if bad:
        print("positive control FAILED (%d):" % len(bad), *bad[:10], sep="\n  ")
        raise SystemExit(1)
    print("positive control ok (%.0f s)" % (time.time() - t0), flush=True)
    tags = redraw_tags(a.r)
    out = {}
    for sname, mask in samples.items():
        idx = np.where(mask)[0]
        pr = np.array([c["prompts_of"][i] for i in idx])
        out[sname] = sample_report(seed, Vals[idx], pr, c["prompts"], tags)
        print("analysis 14 %s done (%.0f s)" % (sname, time.time() - t0), flush=True)
    result = {"analysis": 14, "redraws": a.r, "rho_grid": GRID, "delta": V2.DELTA, "margin": MARGIN, "level": LEVEL,
              "criterion": "survives at rho if at least a share %g of the redraws have D_beta (the median over the 10 "
                           "coefficients) at most %g; rho_star is the smallest rho of the grid from which every larger "
                           "rho survives" % (LEVEL, MARGIN),
              "references": "the noise-free coefficients, eigenvalues and condition numbers are evaluation references, "
                            "not part of any release",
              "source": a.source, "input_sha256": tsha,
              "code_sha256": sha256(os.path.abspath(__file__)), "code_sha256_defense_v2": sha256(V2.__file__),
              "code_sha256_defense": sha256(V2.D.__file__), "code_sha256_seeds": sha256(seeds.__file__),
              "seed_file_sha256": run_main._sha(os.path.join(HERE, "..", "SEED")),
              "positive_controls": dict({k: bool(v) for k, v in c["controls"].items()},
                                        **{"analysis 11 noise-free taus, reference coefficients and releases r0 rebuilt": True}),
              "note": "exploratory analysis 14 (decided after the results of analysis 11); the rho-zCDP noise of the "
                      "regression of analysis 11 drawn again on the same sample (draw tags x0..x%d); aggregates only; "
                      "sampling uncertainty not included" % (a.r - 1),
              "samples": out, "seconds": round(time.time() - t0, 1)}
    if MUTATE or V2.MUTATE:
        result["mutate"] = MUTATE or V2.MUTATE
    V2.D.write_json(a.out, result)
    print("wrote %s (%.0f s)" % (a.out, time.time() - t0))


if __name__ == "__main__":
    main()
