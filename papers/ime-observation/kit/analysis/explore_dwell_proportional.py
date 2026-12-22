#!/usr/bin/env python3
# kit: selftest
"""Exploratory analysis, not registered: does the dwell error change with the length of the pair (a proportional
difference)?

The registered analysis summarises the difference of `dwell_ms` from the duration of the ground-truth session (observed
minus ground truth) by one bias and one pair of limits of agreement (`l1.py`, `dwell_error`). Those limits describe a
difference that does not depend on the length of the session. This script asks, for the same one-to-one pairs, whether it
does: for each pair it takes the difference d = observed - reference and the mean m = (observed + reference) / 2 (ms),
and reports, per scope and speed, the ordinary least-squares slope of d on m (no unit), the intercept, and a 95%
percentile interval of the slope from a bootstrap that resamples whole blocks. As a ratio scale it also reports the median
and the 2.5th and 97.5th percentiles of log(observed / reference). The per-pair (speed, m, d) values are written
unrounded so that a scatter plot can be drawn later. No threshold is set: an interval of the slope that excludes 0 is read
as a difference that changes with the length, one that contains 0 as a proportional difference not shown.

It runs the frozen analysis unchanged and only listens to it, exactly as `explore_dwell_quantiles.py` does (which this
script imports for the shared parts): the analysis code is imported from an export of a freezing tag (`--code`), the
whole analysis is run as registered into a scratch directory outside the repository, and every call of `l1.evaluate` is
recorded. The pairs of the primary comparison are those whose observation input has the SHA-256 of the run's
`obs.jsonl`; the speed of a pair and its block (the `block_id` of the trial row of the plan, found by the pair's
`trial_id`) come from the plan. Before anything is written the script requires, as the quantile script does, that the
per-speed number of pairs, bias and median absolute difference recomputed from the pairs equal the values of the frozen
`e1_l1.json` written in the scratch directory, that the per-speed duration figures of that file equal those of the
registered result file (`--registered`), and that the cell's whole block of the scratch `e1_l1.json` and
`e1_detection.json` equals that of the registered files beside `--registered`, every count, string and flag exactly and
every float within a relative 1e-12, the SHA-256 of the matching output aside. The pairs are taken from the matching
output that this run's frozen `l1` read (the SHA-256 that the scratch `e1_l1.json` records). This differs from the
quantile script, which takes the matching output with the registered SHA-256: that SHA-256 covers bytes with floats
whose last digits depend on the version of Python (the registered files were computed with Python 3.14 on macOS), and
the first run of this script on another machine stopped on it; the change was recorded before the second run. Both
SHA-256 are written, with the largest float difference. A pair whose observed `dwell_ms` is 0 is left out, as in the registered analysis. A pair whose trial
is not in the plan (so its block cannot be found) stops the script; it is never dropped silently. The output records the
SHA-256 of the registered matching output per scope and of every analysis module of the export.

Least squares: with the pairs (m_i, d_i), slope = sum((m_i - mean m)(d_i - mean d)) / sum((m_i - mean m)^2) and intercept =
mean d - slope * mean m. When every m is the same (or there are fewer than two pairs) the slope is undefined and is
reported as null with a null interval.

Interval: `stats.cluster_bootstrap` with B = `--bootstrap` resamples of the blocks (a block is the tuple of its pairs
(m, d), passed whole), a 95% percentile interval, and the seed `_sub_seed(--seed, "dwell_proportional", cell, scope,
speed or "pooled")` (the SHA-256 of the colon-joined text, first 8 bytes). For a speed the blocks are those that have a
pair at that speed. `cluster_bootstrap` raises on a non-finite statistic, so the statistic handles the one case where the
slope is undefined: a resample whose pairs all have the same m. Its value there is 0.0 (the null slope, so the interval
is not made to look more extreme by such resamples), fixed before any result was seen; the number of such resamples is
written per interval (`n_degenerate_resamples`). With fewer than two blocks the interval is null.

Ratio scale: a pair whose reference length is 0 or less (or whose observed dwell is 0 or less) is left out of the ratio
only, and the numbers left out are written. Percentiles use linear interpolation between order statistics (the
`explore_dwell_quantiles.percentile`).

usage:
  python explore_dwell_proportional.py --code <export of the freezing tag> --run <run directory> \\
      --config <experiment/config.json> --seed <n> --seed-file <experiment/SEED> --prereg <preregistration.md> \\
      --registered <experiment/results/.../e1_l1.json> --scratch <empty directory outside this directory> \\
      --bootstrap 2000 --out <result file>
  python explore_dwell_proportional.py --selftest
"""

import argparse
import hashlib
import json
import math
import os
import sys

import explore_dwell_quantiles as q

SPEEDS = q.SPEEDS
SCOPES = q.SCOPES
PRIMARY = q.PRIMARY
DEFINITION_OF_OS = q.DEFINITION_OF_OS
TAG = "dwell_proportional"
RATIO_PERCENTILES = (0.025, 0.975)


def _sub_seed(seed, *tags):
    h = hashlib.sha256((":".join([str(seed)] + [str(t) for t in tags])).encode("utf-8")).digest()
    return int.from_bytes(h[:8], "big")


def to_md(obs, ref):
    """(m, d) of one pair: the mean and the difference (observed minus reference)."""
    return ((obs + ref) / 2.0, float(obs - ref))


def ols(points):
    """(slope, intercept) of d on m by least squares, or None when m has no spread or fewer than two points."""
    if len(points) < 2:
        return None
    ms = [m for m, _d in points]
    if max(ms) == min(ms):
        return None
    n = float(len(points))
    mm = math.fsum(ms) / n
    md = math.fsum(d for _m, d in points) / n
    sxx = math.fsum((m - mm) ** 2 for m in ms)
    sxy = math.fsum((m - mm) * (d - md) for m, d in points)
    slope = sxy / sxx
    return (slope, md - slope * mm)


def block_clusters(rows):
    """One cluster per block: the tuple of the (m, d) of the block's rows. rows are (speed, block, m, d)."""
    by_block = {}
    for _sp, block, m, d in rows:
        by_block.setdefault(block, []).append((m, d))
    return [tuple(by_block[b]) for b in sorted(by_block, key=lambda b: (b is None, str(b)))]


def slope_fit(rows, B, seed, stats):
    """The slope, intercept and block-bootstrap interval of the rows (speed, block, m, d)."""
    points = [(m, d) for _sp, _b, m, d in rows]
    clusters = block_clusters(rows)
    out = {"n": len(points), "n_blocks": len(clusters), "slope": None, "intercept": None, "ci95_block": [None, None],
           "n_degenerate_resamples": 0, "bootstrap": B, "seed": seed}
    fit = ols(points)
    if fit is None:
        return out
    out["slope"], out["intercept"] = fit
    degenerate = [0]

    def stat(sample):
        f = ols([p for c in sample for p in c])
        if f is None:
            degenerate[0] += 1
            return 0.0
        return f[0]
    lo, hi = stats.cluster_bootstrap(clusters, stat, B, seed)
    out["ci95_block"] = [lo, hi]
    out["n_degenerate_resamples"] = degenerate[0]
    return out


def ratio_summary(pairs):
    """Median and 2.5 / 97.5 percentiles of log(observed / reference) over (obs, ref) pairs; a pair with a reference or an
    observation of 0 or less is left out and counted."""
    logs, n_ref, n_obs = [], 0, 0
    for obs, ref in pairs:
        if ref <= 0:
            n_ref += 1
        elif obs <= 0:
            n_obs += 1
        else:
            logs.append(math.log(obs / float(ref)))
    xs = sorted(logs)
    out = {"n": len(xs), "n_reference_nonpositive_excluded": n_ref, "n_observed_nonpositive_excluded": n_obs,
           "log_ratio_median": q.percentile(xs, 0.5)}
    for p in RATIO_PERCENTILES:
        out["log_ratio_p%s" % ("%g" % (100 * p))] = q.percentile(xs, p)
    return out


def scope_block(call, cell, scope, B, seed, stats):
    """All figures of one scope from the recorded primary call. call["rows"] are (speed, block, obs, ref) of the pairs
    whose observed dwell is not 0."""
    rows = call["rows"]
    for speed, block, _o, _g in rows:
        if speed is None or block is None:
            raise SystemExit("cell %s, %s: a pair's trial is not in the plan, so its speed and block cannot be found"
                             % (cell, scope))
    md = [(sp, b) + to_md(o, g) for sp, b, o, g in rows]

    def fit(subset, speed):
        return slope_fit(subset, B, _sub_seed(seed, TAG, cell, scope, speed or "pooled"), stats)

    out = {"n_pairs": len(rows), "n_blocks": len(set(b for _sp, b, _o, _g in rows)),
           "pooled": fit(md, None), "by_speed": {}, "ratio": {"pooled": ratio_summary([(o, g) for _s, _b, o, g in rows]),
                                                               "by_speed": {}}}
    for sp in SPEEDS:
        sub = [r for r in md if r[0] == sp]
        if sub:
            out["by_speed"][sp] = fit(sub, sp)
            out["ratio"]["by_speed"][sp] = ratio_summary([(o, g) for s, _b, o, g in rows if s == sp])
    out["pairs"] = [[sp, m, d] for sp, _b, m, d in md]
    return out


class Listener(q.Listener):
    """q.Listener that also keeps, per call, the rows (speed, block, observed, reference) with the block of the plan."""

    def __call__(self, match_bytes, sessions_bytes, plan_bytes, oracle_bytes, config_bytes=None):
        result = self.original(match_bytes, sessions_bytes, plan_bytes, oracle_bytes, config_bytes)
        m = self.match._json_loads(self.match._decode(match_bytes, "match"), "match", True)
        plan = self.match.parse_plan_strata(plan_bytes)
        cell = m["config"]["cell"]
        by_speed, rows = {}, []
        for p in m["matching"]["pairs"]:
            obs = p["obs"]["dwell_ms"]
            if obs == 0:
                continue
            tid = p["gt"].get("trial_id")
            lab = self.l1._label(plan["trials"], cell, tid)
            info = plan["trials"].get(tid)
            gt = p["gt"]["end_wall_ms"] - p["gt"]["start_wall_ms"]
            by_speed.setdefault(lab[2], []).append((obs, gt))
            rows.append((lab[2], info["block_id"] if info else None, obs, gt))
        self.calls.append({"cell": cell, "definition": m.get("definition"),
                           "scope": (m.get("scope") or {}).get("name", "all_trials"),
                           "obs_sha256": m["inputs_sha256"]["obs"],
                           "match_sha256": hashlib.sha256(match_bytes).hexdigest(), "by_speed": by_speed,
                           "rows": rows})
        return result


FLOAT_REL_TOL = 1e-12
MATCH_KEY_PATH = ("inputs_sha256", "match")


def same_result(a, b, worst, path=()):
    """a (this run) equals b (the registered result file): every integer, string, boolean and null exactly and every
    float to FLOAT_REL_TOL relative to b, ignoring only the SHA-256 of the matching output (inputs_sha256/match), whose
    bytes hold floats whose last digits depend on the version of Python. worst[0] keeps the largest absolute difference
    of a float. Returns the path of the first difference, or None."""
    if path[-2:] == MATCH_KEY_PATH:
        return None
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    if isinstance(a, float) or isinstance(b, float):
        if not (num(a) and num(b)):
            return path
        d = abs(a - b)
        worst[0] = max(worst[0], d)
        return None if d <= FLOAT_REL_TOL * max(1.0, abs(b)) else path
    if type(a) is not type(b):
        return path
    if isinstance(a, dict):
        if sorted(a) != sorted(b):
            return path
        for k in sorted(a):
            p = same_result(a[k], b[k], worst, path + (k,))
            if p is not None:
                return p
        return None
    if isinstance(a, list):
        if len(a) != len(b):
            return path
        for i, (x, y) in enumerate(zip(a, b)):
            p = same_result(x, y, worst, path + (i,))
            if p is not None:
                return p
        return None
    return None if a == b else path


def require_same_cell(run_doc, registered_doc, cell, name, worst):
    """The cell's block of a result file of this run must equal that of the registered file (same_result)."""
    try:
        a, b = run_doc["cells"][cell], registered_doc["cells"][cell]
    except (KeyError, TypeError):
        raise SystemExit("%s: no cell %s in this run or in the registered file" % (name, cell))
    p = same_result(a, b, worst)
    if p is not None:
        raise SystemExit("%s, cell %s: this run differs from the registered result file at %s"
                         % (name, cell, "/".join(str(x) for x in p)))


def write_json(out, path):
    try:
        f = open(path, "x", encoding="utf-8", newline="\n")
    except FileExistsError:
        raise SystemExit("--out exists; it is not overwritten")
    with f:
        json.dump(out, f, indent=1, sort_keys=True)
        f.write("\n")


def run(args):
    if args.bootstrap < 1:
        raise SystemExit("--bootstrap must be at least 1")
    q.check_paths(args)
    code = os.path.abspath(os.path.join(args.code, "kit", "analysis"))
    if not os.path.isfile(os.path.join(code, "pipeline.py")):
        raise SystemExit("--code: no kit/analysis/pipeline.py under %s" % args.code)
    sys.path.insert(0, code)
    import l1  # noqa: E402  (from the export)
    import match  # noqa: E402
    import pipeline  # noqa: E402
    import stats  # noqa: E402
    for mod in (l1, match, pipeline, stats):
        if os.path.dirname(os.path.abspath(mod.__file__)) != code:
            raise SystemExit("%s was not imported from the export" % mod.__name__)
    listener = Listener(l1, match)
    l1.evaluate = listener
    os.makedirs(args.scratch, exist_ok=True)
    if os.listdir(args.scratch):
        raise SystemExit("--scratch must be empty")
    pipeline.analyse([args.run], args.config, args.seed, args.scratch, prereg=args.prereg, seed_file=args.seed_file)
    with open(os.path.join(args.run, "run.json"), "rb") as f:
        manifest = json.loads(f.read().decode("utf-8"))
    definition = DEFINITION_OF_OS[manifest["cell"]["os"]]
    obs_sha = q.sha256_file(os.path.join(args.run, "obs.jsonl"))
    with open(os.path.join(args.scratch, "e1_l1.json"), "rb") as f:
        frozen = json.loads(f.read().decode("utf-8"))
    with open(args.registered, "rb") as f:
        committed = json.loads(f.read().decode("utf-8"))
    out = {"exploratory": True,
           "note": "not registered; the slope of the dwell error (observed minus reference, ms) on the mean of the two "
                   "(ms) for the one-to-one pairs of the primary comparison, with a 95% percentile interval from a "
                   "bootstrap over blocks, and the median and 2.5 / 97.5 percentiles of log(observed / reference)",
           "percentile_method": "linear interpolation between order statistics, h = (n - 1) p",
           "bootstrap": args.bootstrap, "seed": args.seed, "seed_tag": TAG,
           "inputs_sha256": {"run_manifest": q.sha256_file(os.path.join(args.run, "run.json")), "obs": obs_sha,
                             "config": q.sha256_file(args.config), "script": q.sha256_file(os.path.abspath(__file__)),
                             "e1_l1_of_this_run": q.sha256_file(os.path.join(args.scratch, "e1_l1.json")),
                             "e1_l1_registered": q.sha256_file(args.registered)},
           "analysis_modules_sha256": dict((n, q.sha256_file(os.path.join(code, n)))
                                           for n in sorted(os.listdir(code)) if n.endswith(".py")),
           "cells": {}}
    cells = sorted(set(c["cell"] for c in listener.calls))
    if len(cells) != 1:
        raise SystemExit("one run gives one cell; the calls name %s" % cells)
    cell = cells[0]
    # The whole cell of the frozen run's e1_l1.json and e1_detection.json must equal the registered files (every count
    # and string exactly, floats within FLOAT_REL_TOL, the SHA-256 of the matching output aside; decision recorded
    # before the second run: the first run stopped because that SHA-256 differs between versions of Python).
    worst = [0.0]
    require_same_cell(frozen, committed, cell, "e1_l1.json", worst)
    reg_dir = os.path.dirname(os.path.abspath(args.registered))
    with open(os.path.join(args.scratch, "e1_detection.json"), "rb") as f:
        frozen_det = json.loads(f.read().decode("utf-8"))
    with open(os.path.join(reg_dir, "e1_detection.json"), "rb") as f:
        committed_det = json.loads(f.read().decode("utf-8"))
    require_same_cell(frozen_det, committed_det, cell, "e1_detection.json", worst)
    out["reproduction"] = {"float_rel_tol": FLOAT_REL_TOL, "largest_float_difference": worst[0],
                           "compared": ["e1_l1.json", "e1_detection.json"],
                           "e1_detection_registered_sha256": q.sha256_file(os.path.join(reg_dir, "e1_detection.json"))}
    for scope in SCOPES:
        reg = frozen["cells"][cell][definition][PRIMARY][scope]["metrics"]["by_speed"]
        try:
            com = committed["cells"][cell][definition][PRIMARY][scope]["metrics"]["by_speed"]
        except (KeyError, TypeError):
            raise SystemExit("--registered: no cell %s under %s, %s, %s" % (cell, definition, PRIMARY, scope))
        q.same_dwell(reg, com, "cell %s, %s" % (cell, scope))
        want = committed["cells"][cell][definition][PRIMARY][scope]["inputs_sha256"]["match"]
        want_run = frozen["cells"][cell][definition][PRIMARY][scope]["inputs_sha256"]["match"]
        reg_by = dict((e["stratum"]["speed"], e) for e in reg if e["stratum"].get("speed") in SPEEDS)
        call = q.primary_call(stats, listener.calls, obs_sha, definition, scope, want_run, reg_by,
                              "cell %s, %s" % (cell, scope))
        block = scope_block(call, cell, scope, args.bootstrap, args.seed, stats)
        block["match_sha256"] = want
        block["match_sha256_this_run"] = want_run
        out["cells"].setdefault(cell, {})[scope] = block
    write_json(out, args.out)
    print("wrote %s (cells: %s)" % (args.out, ", ".join(sorted(out["cells"]))))


def selftest():
    fails = []

    def check(name, cond, detail=""):
        print(("PASS " if cond else "FAIL ") + name + ("" if cond else " " + str(detail)))
        if not cond:
            fails.append(name)

    def close(a, b, tol=1e-9):
        return a is not None and b is not None and abs(a - b) <= tol

    def refused(fn):
        try:
            fn()
        except SystemExit:
            return True
        return False

    import stats  # the kit's own copy; the run imports the export's copy

    # to_md and the sign of d
    check("d is observed minus reference and m is their mean", to_md(110, 100) == (105.0, 10.0)
          and to_md(90, 100) == (95.0, -10.0), (to_md(110, 100), to_md(90, 100)))
    # least squares on known data
    ms = [100.0, 200.0, 300.0, 400.0]
    s0 = ols(list(zip(ms, [3.0, -3.0, -3.0, 3.0])))
    check("ols: slope 0", s0 is not None and close(s0[0], 0.0) and close(s0[1], 0.0), s0)
    sp = ols([(m, 0.1 * m - 5) for m in ms])
    check("ols: positive slope 0.1 and intercept -5", sp is not None and close(sp[0], 0.1) and close(sp[1], -5.0), sp)
    sn = ols([(m, -0.2 * m + 50) for m in ms])
    check("ols: negative slope -0.2 and intercept 50", sn is not None and close(sn[0], -0.2) and close(sn[1], 50.0), sn)
    check("ols: noisy data, hand-computed slope", close(ols([(1.0, 1.0), (2.0, 3.0), (3.0, 2.0)])[0], 0.5),
          ols([(1.0, 1.0), (2.0, 3.0), (3.0, 2.0)]))
    check("ols: no spread in m or fewer than two points is undefined",
          ols([(5.0, 1.0), (5.0, 2.0)]) is None and ols([(5.0, 1.0)]) is None and ols([]) is None)
    # ratio scale
    r = ratio_summary([(200, 100), (50, 100), (100, 100), (300, 100), (400, 100)])
    check("ratio: median of log(observed / reference)", close(r["log_ratio_median"], math.log(2.0)) and r["n"] == 5, r)
    xs = sorted(math.log(o / 100.0) for o in (200, 50, 100, 300, 400))
    check("ratio: the 2.5 and 97.5 percentiles are the linear interpolation",
          close(r["log_ratio_p2.5"], q.percentile(xs, 0.025)) and close(r["log_ratio_p97.5"], q.percentile(xs, 0.975)),
          r)
    r0 = ratio_summary([(200, 100), (50, 0), (60, -5), (0, 100), (300, 100)])
    check("ratio: a reference of 0 or less is left out and counted", r0["n"] == 2
          and r0["n_reference_nonpositive_excluded"] == 2 and r0["n_observed_nonpositive_excluded"] == 1, r0)
    check("ratio: median of a left-out-aware list uses only the kept pairs",
          close(r0["log_ratio_median"], (math.log(2.0) + math.log(3.0)) / 2.0), r0)
    check("ratio: nothing left gives null", ratio_summary([(1, 0)])["log_ratio_median"] is None)
    # the derived seed
    check("seed: the SHA-256 of the colon-joined tags, first 8 bytes",
          _sub_seed(7, "a", "b") == int.from_bytes(hashlib.sha256(b"7:a:b").digest()[:8], "big"))
    try:
        import explore_alt_rules as alt
        check("seed: equal to explore_alt_rules._sub_seed", alt._sub_seed(20260929, "x", "y") == _sub_seed(20260929, "x", "y"))
    except ImportError as e:
        check("seed: equal to explore_alt_rules._sub_seed", False, e)
    # blocks stay whole
    rows = [("slow", 2, 100.0, 1.0), ("slow", 1, 200.0, 2.0), ("slow", 2, 300.0, 3.0), ("mid", 1, 400.0, 4.0)]
    cl = block_clusters(rows)
    check("clusters: one per block, each block's pairs kept together in order",
          cl == [((200.0, 2.0), (400.0, 4.0)), ((100.0, 1.0), (300.0, 3.0))], cl)
    # the bootstrap: same seed same interval, tag changes the seed, blocks are not mixed
    brows = []
    for b in range(8):
        for k in range(4):
            m = 100.0 * (k + 1) + 7 * b
            brows.append(("slow", b, m, 0.1 * m + 3 * ((b * 5 + k * 3) % 7 - 3)))
    f1 = slope_fit(brows, 300, _sub_seed(1, TAG, "c", "s", "slow"), stats)
    f2 = slope_fit(brows, 300, _sub_seed(1, TAG, "c", "s", "slow"), stats)
    f3 = slope_fit(brows, 300, _sub_seed(1, TAG, "c", "s", "mid"), stats)
    check("bootstrap: the same seed gives the same interval", f1["ci95_block"] == f2["ci95_block"], (f1, f2))
    check("bootstrap: another tag gives another seed and another interval",
          f1["seed"] != f3["seed"] and f1["ci95_block"] != f3["ci95_block"], (f1["ci95_block"], f3["ci95_block"]))
    check("bootstrap: the interval brackets the slope and counts 8 blocks",
          f1["ci95_block"][0] <= f1["slope"] <= f1["ci95_block"][1] and f1["n_blocks"] == 8 and f1["n"] == 32, f1)
    seen = []

    class Spy(object):
        @staticmethod
        def cluster_bootstrap(clusters, stat, B, seed):
            seen.append([tuple(c) for c in clusters])
            return (0.0, 0.0)
    slope_fit(brows, 5, 1, Spy)
    check("bootstrap: the clusters given are the blocks, whole, not single pairs",
          len(seen) == 1 and len(seen[0]) == 8 and all(len(c) == 4 for c in seen[0]), [len(c) for c in seen[0]])
    # a resample stat that sees a mixed block would give another value: with blocks of the same two points the slope is
    # that of the two points in every resample
    two = [("slow", b, 100.0 + 100.0 * k, 5.0 + 10.0 * k) for b in range(5) for k in range(2)]
    ft = slope_fit(two, 200, 3, stats)
    check("bootstrap: identical blocks give a degenerate interval at the slope",
          close(ft["ci95_block"][0], 0.1) and close(ft["ci95_block"][1], 0.1), ft)
    # undefined slope inside resamples
    deg = [("slow", 0, 100.0, 1.0), ("slow", 0, 100.0, 5.0), ("slow", 1, 200.0, 9.0), ("slow", 1, 200.0, 2.0)]
    fd = slope_fit(deg, 400, 11, stats)
    check("bootstrap: resamples with no spread in m are counted and the interval stays finite",
          0 < fd["n_degenerate_resamples"] < 400 and all(math.isfinite(x) for x in fd["ci95_block"]), fd)

    class Direct(object):
        @staticmethod
        def cluster_bootstrap(clusters, stat, B, seed):
            v = stat([clusters[0]])  # a resample made of one block with a single m
            return (v, v)
    fv = slope_fit(deg, 5, 1, Direct)
    check("bootstrap: the statistic of a resample with no spread in m is 0.0 and is counted once",
          fv["ci95_block"] == [0.0, 0.0] and fv["n_degenerate_resamples"] == 1, fv)
    fz = slope_fit([("slow", 0, 100.0, 1.0), ("slow", 1, 100.0, 5.0)], 50, 1, stats)
    check("bootstrap: no spread in m at all gives a null slope and a null interval",
          fz["slope"] is None and fz["ci95_block"] == [None, None] and fz["n_degenerate_resamples"] == 0, fz)
    fo = slope_fit([("slow", 0, 100.0, 1.0), ("slow", 0, 200.0, 5.0)], 50, 1, stats)
    check("bootstrap: one block gives the slope and a null interval", close(fo["slope"], 4.0 / 100.0)
          and fo["ci95_block"] == [None, None] and fo["n_blocks"] == 1, fo)
    # scope_block from a recorded call
    call = {"rows": [("slow", 1, 111, 100), ("slow", 2, 210, 200), ("mid", 1, 150, 100), ("mid", 2, 90, 100),
                     ("slow", 1, 300, 0)]}
    sb = scope_block(call, "c", "under_limit", 50, 5, stats)
    check("scope: counts, speeds and the unrounded per-pair list",
          sb["n_pairs"] == 5 and sb["n_blocks"] == 2 and sorted(sb["by_speed"]) == ["mid", "slow"]
          and sb["pairs"][0] == ["slow", 105.5, 11.0] and len(sb["pairs"]) == 5, sb)
    check("scope: the pooled seed is the one of (cell, scope, pooled), a speed's its own",
          sb["pooled"]["seed"] == _sub_seed(5, "dwell_proportional", "c", "under_limit", "pooled")
          and sb["by_speed"]["mid"]["seed"] == _sub_seed(5, "dwell_proportional", "c", "under_limit", "mid"),
          sb["pooled"]["seed"])
    check("scope: a reference of 0 is left out of the ratio only and is counted",
          sb["ratio"]["pooled"]["n"] == 4 and sb["ratio"]["pooled"]["n_reference_nonpositive_excluded"] == 1, sb["ratio"])
    check("scope: the regression keeps the pair with a reference of 0", sb["pooled"]["n"] == 5, sb["pooled"])
    check("scope: a block that cannot be found stops it",
          refused(lambda: scope_block({"rows": [("slow", None, 1, 1)]}, "c", "s", 5, 1, stats))
          and refused(lambda: scope_block({"rows": [(None, 1, 1, 1)]}, "c", "s", 5, 1, stats)))
    # the listener, with stub modules
    class L1(object):
        @staticmethod
        def evaluate(*a):
            return "result"

        @staticmethod
        def _label(plan_trials, cell, tid):
            info = plan_trials.get(tid)
            return (cell, info["scenario"], info["speed"]) if info else (cell, None, None)

    class Match(object):
        @staticmethod
        def _decode(b, name):
            return b.decode("utf-8")

        @staticmethod
        def _json_loads(s, name, flag):
            return json.loads(s)

        @staticmethod
        def parse_plan_strata(b):
            return json.loads(b.decode("utf-8"))
    pair = lambda tid, obs, s, e: {"obs": {"dwell_ms": obs}, "gt": {"trial_id": tid, "start_wall_ms": s, "end_wall_ms": e}}
    mj = {"config": {"cell": "c"}, "definition": "d", "scope": {"name": "under_limit"}, "inputs_sha256": {"obs": "o"},
          "matching": {"pairs": [pair("t1", 120, 0, 100), pair("t2", 0, 0, 100), pair("t3", 50, 0, 100),
                                 pair("tx", 70, 0, 100)]}}
    plan = {"trials": {"t1": {"block_id": 4, "scenario": "s", "speed": "slow"},
                       "t2": {"block_id": 4, "scenario": "s", "speed": "slow"},
                       "t3": {"block_id": 5, "scenario": "s", "speed": "fast"}}}
    lst = Listener(L1, Match)
    check("listener: returns the result of the analysis", lst(json.dumps(mj).encode(), b"", json.dumps(plan).encode(),
                                                              b"") == "result")
    c = lst.calls[0]
    check("listener: a pair with an observed dwell of 0 is left out", len(c["rows"]) == 3, c["rows"])
    check("listener: rows carry speed, the plan's block, observed and reference",
          c["rows"][0] == ("slow", 4, 120, 100) and c["rows"][1] == ("fast", 5, 50, 100), c["rows"])
    check("listener: a trial missing from the plan gets a null block and the quantile script's pairs by speed",
          c["rows"][2] == (None, None, 70, 100) and c["by_speed"] == {"slow": [(120, 100)], "fast": [(50, 100)],
                                                                      None: [(70, 100)]}, c)
    check("listener: that call stops the scope", refused(lambda: scope_block(c, "c", "under_limit", 5, 1, stats)))
    # the reproduction check is the quantile script's: the call that does not reproduce the registered values is refused
    class Stub(object):
        @staticmethod
        def bland_altman(obs, gt):
            return {"bias": sum(o - g for o, g in zip(obs, gt)) / float(len(obs))}

        @staticmethod
        def median_abs_error(obs, gt):
            d = sorted(abs(o - g) for o, g in zip(obs, gt))
            return float(d[len(d) // 2]) if len(d) % 2 else (d[len(d) // 2 - 1] + d[len(d) // 2]) / 2.0
    good = {"obs_sha256": "o", "definition": "d", "scope": "s", "match_sha256": "m1",
            "by_speed": {"slow": [(110, 100), (90, 100)]}, "rows": []}
    reg = {"slow": {"dwell": {"n": 2, "bland_altman": {"bias": 0.0}, "mae": 10.0}}}
    check("reproduction: the registered call is chosen",
          q.primary_call(Stub, [good], "o", "d", "s", "m1", reg, "t") is good)
    bad_bias = dict(good, by_speed={"slow": [(115, 100), (90, 100)]})
    bad_n = dict(good, by_speed={"slow": [(110, 100), (90, 100), (100, 100)]})
    check("reproduction: a different bias, a different number of pairs and a different SHA-256 are refused",
          refused(lambda: q.primary_call(Stub, [bad_bias], "o", "d", "s", "m1", reg, "t"))
          and refused(lambda: q.primary_call(Stub, [bad_n], "o", "d", "s", "m1", reg, "t"))
          and refused(lambda: q.primary_call(Stub, [good], "o", "d", "s", "m9", reg, "t")))
    # the comparison of this run's result files with the registered ones
    reg_doc = {"cells": {"c": {"n": 3, "s": "x", "f": True, "v": 0.1, "inputs_sha256": {"match": "aa", "plan": "p"},
                               "xs": [1.0, 2]}}}
    run_doc = json.loads(json.dumps(reg_doc))
    run_doc["cells"]["c"]["inputs_sha256"]["match"] = "bb"
    run_doc["cells"]["c"]["v"] = 0.1 + 2.2e-16
    w = [0.0]
    check("same: another SHA-256 of the matching output and a float in the last digit pass",
          not refused(lambda: require_same_cell(run_doc, reg_doc, "c", "t", w)) and 0.0 < w[0] < 1e-15, w)
    for name, change in (("a count", lambda d: d.__setitem__("n", 4)),
                         ("a string", lambda d: d.__setitem__("s", "y")),
                         ("a flag", lambda d: d.__setitem__("f", False)),
                         ("a float beyond the tolerance", lambda d: d.__setitem__("v", 0.1 + 1e-9)),
                         ("another SHA-256 of an input other than the matching output",
                          lambda d: d["inputs_sha256"].__setitem__("plan", "q")),
                         ("a missing key", lambda d: d.pop("s")),
                         ("a list of another length", lambda d: d["xs"].append(3)),
                         ("an integer turned into a string", lambda d: d["xs"].__setitem__(1, "2"))):
        bad = json.loads(json.dumps(reg_doc))
        change(bad["cells"]["c"])
        check("same: %s is refused" % name, refused(lambda: require_same_cell(bad, reg_doc, "c", "t", [0.0])))
    check("same: a missing cell is refused", refused(lambda: require_same_cell({"cells": {}}, reg_doc, "c", "t", [0.0])))
    check("same: the ignored key is only inputs_sha256/match",
          same_result({"match": 1}, {"match": 2}, [0.0]) == ("match",))
    # paths and the output file are never overwritten
    import tempfile
    import shutil

    class A(object):
        pass
    tmp = tempfile.mkdtemp(prefix="explore_prop_selftest_")
    try:
        a = A()
        a.out, a.scratch = os.path.join(tmp, "out.json"), os.path.join(tmp, "scratch")
        q.check_paths(a)
        write_json({"b": 1, "a": [1.5]}, a.out)
        with open(a.out, "rb") as f:
            raw = f.read()
        check("output: sorted keys, indent 1, LF and a final newline",
              raw == b'{\n "a": [\n  1.5\n ],\n "b": 1\n}\n', raw)
        check("output: an existing file is refused by the path check and by the writer",
              refused(lambda: q.check_paths(a)) and refused(lambda: write_json({"c": 2}, a.out))
              and open(a.out, "rb").read() == raw)
        b = A()
        b.out, b.scratch = os.path.join(tmp, "o2.json"), os.path.join(ROOT_FOR_TEST, "experiment", "scratch-test")
        check("paths: a scratch directory inside this directory is refused", refused(lambda: q.check_paths(b)))
        b.scratch = os.path.join(tmp, "full")
        os.makedirs(b.scratch)
        open(os.path.join(b.scratch, "x"), "w").close()
        check("paths: a scratch directory that is not empty is refused", refused(lambda: q.check_paths(b)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("%d failed" % len(fails))
    return 1 if fails else 0


ROOT_FOR_TEST = q.ROOT


def main(argv):
    if argv == ["--selftest"]:
        return selftest()
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name in ("--code", "--run", "--config", "--seed-file", "--prereg", "--registered", "--scratch", "--out"):
        ap.add_argument(name, required=True)
    ap.add_argument("--seed", required=True, type=int)
    ap.add_argument("--bootstrap", required=True, type=int)
    run(ap.parse_args(argv))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
