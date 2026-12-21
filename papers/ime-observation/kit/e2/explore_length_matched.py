#!/usr/bin/env python3
# kit: selftest
"""Exploratory analysis, not registered: the closed-set attack with decoys whose readings have the length of the true one.

  explore_length_matched.py --obs OBS --plan PLAN --corpus F --recipes F --config F --registered RESULT \\
      [--seed N] [--bootstrap B] [--markers-in-obs] [--skip-scenario S]... --out F
  explore_length_matched.py --selftest

Why. In the registered closed-set attack the decoys of a trial are drawn from every phrase the scenario could have
produced, so most decoys have a reading of another length than the true one. The feature sets without times keep the
number of letter keys typed (no_time, and counts_only through the counts of its runs), so a correct choice may rest on
the length of the reading alone. This script repeats the attack with decoys of the same length, so that the length
gives no cue, and asks whether the order of the key categories still identifies the phrase.

Length. L of a phrase under a scenario is the number of letter keys (a to z) of the reading the generator types for it
(closed_set._typed_reading, through romaji.to_keys); minus, comma and period are not counted.

Candidates. The attack, the distance, the tie-breaking, the judgement on the typed reading and the intervals are those
of closed_set.py; as in explore_run_lengths.py (deviation D13), the evaluation loop is copied with the drawing of the
candidates as the only change:

  K = 10, exact     the 9 decoys are drawn with the registered procedure (closed_set._make_candidates, the trial's own
                    seed) from the phrases of the scenario's pool whose typed reading differs from the true one and has
                    the same L. A trial with fewer than 9 such phrases is not attacked at K = 10 and is counted.
  K = 100, nearest  too few phrases share L, so the 99 decoys are the phrases whose typed reading differs from the true
                    one with the smallest |L - L_true| (in a tie, in a random order from the trial's seed). The largest
                    |L - L_true| among the decoys of each trial is reported (median and maximum over the trials).

K = 1,000 cannot be matched and is not run. On the trials attacked at K = 10, the accuracy with the registered decoys is
computed as well (the same trials, the decoys of the registered attack). The feature sets are no_time and counts_only
(registered) and letter_runs_unit and all_runs_unit (deviation D13); the accuracy reported for a set is the maximum over
the set and the sets derivable from it (explore_run_lengths.CLOSURE), and acc_raw is that of the set alone.

Checks before anything is written (exit 2 on any difference): with the registered decoys over every trial, the copy
gives at K = 10 the same values as explore_run_lengths.evaluate, and explore_run_lengths.evaluate reproduces every value
of no_time and counts_only of the registered result file (--registered) at K = 10 and K = 100, with the same inputs.

The near-chance judgement is made from the output by manuscript/tools/results_tables.py with the registered rule (the
upper end of the Wilson interval at most 2/K at K = 10 and K = 100, in both macOS cells), as an exploratory reading.
--out is created fresh, never overwritten.
"""
import argparse
import hashlib
import json
import os
import random
import statistics
import sys
import tempfile

_HERE = os.path.dirname(os.path.abspath(__file__))
_KIT = os.path.dirname(_HERE)
for _p in (_HERE, os.path.join(_KIT, "gen"), os.path.join(_KIT, "analysis")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
import closed_set  # noqa: E402
import explore_run_lengths as erl  # noqa: E402
import generate_plan  # noqa: E402
import romaji  # noqa: E402
import stats  # noqa: E402

FORMAT = "e2-closed-length-matched/1"
SETS = erl.CONTROLS + erl.NEW_SETS
K_EXACT, K_NEAREST = 10, 100
CHECK_KS = (K_EXACT, K_NEAREST)
CODE_FILES = erl.CODE_FILES + ("e2/explore_length_matched.py",)
NOTE = ("Exploratory analysis, not registered (decision recorded before it was run): the closed-set attack with decoys "
        "whose typed readings have as many letter keys as the true one (exactly at K = 10, as nearly as possible at "
        "K = 100). The registered values and recommendation are unchanged.")


def letters(typed):
    """The number of letter keys (a to z) of a typed reading."""
    return sum(1 for k in romaji.to_keys(typed) if len(k) == 1 and "a" <= k <= "z")


def _shuffle_in(rng, true, decoys):
    """The second half of closed_set._make_candidates: the true phrase and the decoys in a random order."""
    cands = [true] + list(decoys)
    for i in range(len(cands) - 1, 0, -1):
        j = closed_set._below(rng, i + 1)
        cands[i], cands[j] = cands[j], cands[i]
    return cands, [c["phrase_id"] for c in cands].index(true["phrase_id"])


def candidates(mode, tseed, pool, true_ph, K, typed, true_typed, L, lt):
    """(candidates, index of the true phrase, largest |L - L_true| of the decoys), or None when mode is exact and the
    pool has fewer than K - 1 decoys of the same length."""
    if mode == "registered":
        cands, ti = closed_set._make_candidates(random.Random(closed_set._sub_seed(tseed, "cand")), list(pool), true_ph,
                                                K, typed, true_typed)
    elif mode == "exact":
        same = [p for p in pool if L[p["phrase_id"]] == lt]
        if sum(1 for p in same if typed[p["phrase_id"]] != true_typed) < K - 1:
            return None
        cands, ti = closed_set._make_candidates(random.Random(closed_set._sub_seed(tseed, "cand")), same, true_ph, K,
                                                typed, true_typed)
    elif mode == "nearest":
        elig = [p for p in pool if typed[p["phrase_id"]] != true_typed]
        if len(elig) < K - 1:
            raise ValueError("the corpus has too few phrases with a distinct typed reading (K = %d)" % K)
        rng = random.Random(closed_set._sub_seed(tseed, "cand-nearest"))
        keys = [rng.random() for _ in elig]
        order = sorted(range(len(elig)), key=lambda i: (abs(L[elig[i]["phrase_id"]] - lt), keys[i]))
        cands, ti = _shuffle_in(rng, true_ph, [elig[i] for i in order[:K - 1]])
    else:
        raise ValueError("unknown mode %r" % mode)
    dl = max(abs(L[c["phrase_id"]] - lt) for i, c in enumerate(cands) if i != ti)
    return cands, ti, dl


def attack(trials, corpus, K, sets, seed, recipes, config, mode, only=None):
    """The loop of explore_run_lengths.evaluate with the candidates of mode. Returns (records, n_short): one record per
    attacked trial {"trial_id", "cluster", "scenario", "speed", "hits": {set: 0|1}, "ranks": {set: rank}, "max_dl"};
    n_short counts the trials that mode exact left out. only: a set of trial_id to attack (the others are passed)."""
    by_id = dict((p["phrase_id"], p) for p in corpus)
    base_pool = closed_set._pool_by_reading(corpus)
    if len(base_pool) < K:
        raise ValueError("the corpus has %d distinct readings, fewer than K = %d" % (len(base_pool), K))
    preds, pools, typed, lens, tok_cache = {}, {}, {}, {}, {}
    records, n_short = [], 0
    for tr in trials:
        if tr["phrase_id"] not in by_id or (only is not None and tr["trial_id"] not in only):
            continue
        sk = (tr["scenario"], tr["os"])
        if sk not in pools:
            pools[sk] = closed_set._scenario_pool(recipes, tr["os"], tr["scenario"], base_pool)
            typed[sk] = closed_set._typed_map(recipes, config, tr["os"], tr["scenario"], pools[sk])
            lens[sk] = dict((pid, letters(t)) for pid, t in typed[sk].items())
        true_ph = by_id[tr["phrase_id"]]
        true_typed = closed_set._typed_reading(recipes, config, true_ph, tr["scenario"], tr["os"])
        tseed = closed_set._sub_seed(seed, "trial", tr["trial_id"], K)
        got = candidates(mode, tseed, pools[sk], true_ph, K, typed[sk], true_typed, lens[sk], letters(true_typed))
        if got is None:
            n_short += 1
            continue
        cands, ti, dl = got
        if tr["os"] not in preds:
            preds[tr["os"]] = closed_set.Predictor(recipes, config, tr["os"], seed)
        pred = preds[tr["os"]]
        rec = {"trial_id": tr["trial_id"], "cluster": tr["cluster"], "scenario": tr["scenario"], "speed": tr["speed"],
               "hits": {}, "ranks": {}, "max_dl": dl}
        for f in sets:
            pts = []
            for ph in cands:
                key = (f, tr["os"], ph["phrase_id"], tr["scenario"], tr["speed"])
                if key not in tok_cache:
                    ev = pred.raw(ph, tr["scenario"], tr["speed"])
                    tok_cache[key] = None if ev is None else erl.TOKENS[f](ev)
                pts.append(tok_cache[key])
            chosen, rank = erl._choose(erl.TOKENS[f](tr["observed"]), pts, closed_set._sub_seed(tseed, "tie", f), ti)
            chosen_typed = true_typed if chosen == ti else typed[sk][cands[chosen]["phrase_id"]]
            rec["hits"][f] = 1 if chosen_typed == true_typed else 0
            rec["ranks"][f] = rank
        records.append(rec)
    return records, n_short


def summarise(records, K, sets, seed, B, n_total):
    """The summary of explore_run_lengths.evaluate over records (the same structure; n_skipped = n_total - n)."""
    out = {}
    n = len(records)
    all_x = dict((f, sum(r["hits"][f] for r in records)) for f in sets)
    cluster_of = {}
    for r in records:
        c = cluster_of.setdefault(r["cluster"], [0] + [0] * len(sets))
        c[0] += 1
        for j, f in enumerate(sets):
            c[1 + j] += r["hits"][f]
    boot_clusters = [(tuple(c),) for c in cluster_of.values()]
    index = dict((f, j + 1) for j, f in enumerate(sets))
    for f in sets:
        closure = [g for g in erl.CLOSURE[f] if g in sets]
        best_g = min(closure, key=lambda g: (-all_x[g], g))
        x_rep, x_raw = all_x[best_g], all_x[f]
        lo, hi = stats.wilson(x_rep, n)
        lo_r, hi_r = stats.wilson(x_raw, n)
        by_sc, by_sp = {}, {}
        for r in records:
            for d, k in ((by_sc, r["scenario"]), (by_sp, r["speed"])):
                e = d.setdefault(k, {"correct": 0, "n": 0})
                e["n"] += 1
                e["correct"] += r["hits"][f]
        by_sc = dict((s, {"acc": v["correct"] / v["n"], "n": v["n"]}) for s, v in by_sc.items())
        by_sp = dict((s, {"acc": v["correct"] / v["n"], "n": v["n"]}) for s, v in by_sp.items())
        if n and len(boot_clusters) >= 2:
            members = [index[g] for g in closure]
            col = index[f]
            bseed = closed_set._sub_seed(seed, "block_bootstrap", K)

            def stat_rep(sample, members=members):
                tot = sum(c[0][0] for c in sample)
                return max(sum(c[0][m] for c in sample) for m in members) / tot

            def stat_raw(sample, col=col):
                return sum(c[0][col] for c in sample) / sum(c[0][0] for c in sample)
            ci_b = list(stats.cluster_bootstrap(boot_clusters, stat_rep, B, bseed))
            ci_rb = list(stats.cluster_bootstrap(boot_clusters, stat_raw, B, bseed))
            status = "ok"
        else:
            ci_b, ci_rb, status = [None, None], [None, None], "fewer_than_two_blocks"
        out[f] = {"acc": (x_rep / n) if n else None, "acc_ci": [lo, hi], "acc_source": best_g,
                  "acc_ci_block": ci_b, "acc_ci_raw_block": ci_rb, "ci_block_status": status,
                  "n_blocks": len(boot_clusters), "by_speed": by_sp,
                  "acc_raw": (x_raw / n) if n else None, "acc_ci_raw": [lo_r, hi_r],
                  "chance": 1.0 / K, "n": n, "n_skipped": n_total - n,
                  "mean_rank": (sum(r["ranks"][f] for r in records) / n) if n else None, "by_scenario": by_sc}
    return out


def _dl_summary(records):
    v = sorted(r["max_dl"] for r in records)
    return {"n": len(v), "median": statistics.median(v) if v else None, "max": v[-1] if v else None,
            "n_zero": sum(1 for x in v if x == 0)}


def run(obs_paths, plan_paths, corpus_path, recipes_path, config_path, registered_path, seed, markers_in_obs, bootstrap,
        skip_scenarios):
    with open(registered_path, "rb") as f:
        registered = closed_set._loads(f.read().decode("utf-8"))
    if not isinstance(registered, dict) or registered.get("format") != closed_set.FORMAT:
        raise ValueError("--registered is not a result file of closed_set.py (%s)" % closed_set.FORMAT)
    res = registered.get("results")
    if not isinstance(res, dict) or not all(str(k) in res for k in CHECK_KS):
        raise ValueError("--registered does not hold K = %s" % ",".join(str(k) for k in CHECK_KS))
    loaded = erl.load_trials(obs_paths, plan_paths, recipes_path, config_path, markers_in_obs, skip_scenarios)
    corpus = generate_plan.load_corpus(corpus_path)
    trials, recipes, config = loaded["trials"], loaded["recipes"], loaded["config"]
    reg_eval = dict((str(K), erl.evaluate(trials, corpus, K, SETS, seed, recipes, config, B=bootstrap)) for K in CHECK_KS)
    mine = {"seed": seed, "bootstrap": bootstrap, "n_sessions": len(obs_paths), "n_trials": loaded["n_trials"],
            "alignment": loaded["alignment"], "skipped_scenarios": loaded["skipped"] if skip_scenarios else None,
            "corpus_sha256": erl._sha_file(corpus_path), "recipes_sha256": loaded["recipes_sha256"],
            "config_sha256": loaded["config_sha256"],
            "params": {"pause_ms": closed_set.PAUSE_MS, "tau_ms": closed_set.TAU_MS, "w_time": closed_set.W_TIME,
                       "phase_step_ms": closed_set.PHASE_STEP_MS},
            "results": reg_eval}
    filtered = dict(registered, results=dict((str(K), res[str(K)]) for K in CHECK_KS))
    diffs = erl.compare_registered(filtered, mine)
    n_total = len(trials)
    reg_recs, _ = attack(trials, corpus, K_EXACT, SETS, seed, recipes, config, "registered")
    if erl._plain(summarise(reg_recs, K_EXACT, SETS, seed, bootstrap, n_total)) != erl._plain(reg_eval[str(K_EXACT)]):
        diffs.append("the copy with the registered decoys differs from explore_run_lengths.evaluate at K = %d" % K_EXACT)
    if diffs:
        raise ValueError("the registered procedure is not reproduced: " + "; ".join(diffs))
    ex_recs, n_short = attack(trials, corpus, K_EXACT, SETS, seed, recipes, config, "exact")
    kept = set(r["trial_id"] for r in ex_recs)
    same_reg = [r for r in reg_recs if r["trial_id"] in kept]
    nr_recs, _ = attack(trials, corpus, K_NEAREST, SETS, seed, recipes, config, "nearest")
    out = dict((k, v) for k, v in mine.items() if k != "results")
    if out["skipped_scenarios"] is None:
        del out["skipped_scenarios"]
    out.update({
        "format": FORMAT, "note": NOTE,
        "length": "letter keys (a to z) of the typed reading",
        "modes": {"exact": "K = 10; decoys with the same number of letter keys; trials without 9 such decoys left out",
                  "nearest": "K = 100; the 99 decoys with the smallest difference in the number of letter keys"},
        "closure": dict((f, list(erl.CLOSURE[f])) for f in SETS),
        "registered_check": {"sets": list(erl.CONTROLS), "K": [str(k) for k in CHECK_KS], "result": "identical",
                             "copy_check": "registered decoys, K = %d, every set: identical" % K_EXACT,
                             "registered_sha256": erl._sha_file(registered_path)},
        "inputs_sha256": {"obs": [erl._sha_file(p) for p in obs_paths], "plan": [erl._sha_file(p) for p in plan_paths]},
        "code_sha256": dict((p, erl._sha_file(os.path.join(_KIT, p))) for p in CODE_FILES),
        "results": {
            str(K_EXACT): {"length_matched": summarise(ex_recs, K_EXACT, SETS, seed, bootstrap, n_total),
                           "registered_decoys_same_trials": summarise(same_reg, K_EXACT, SETS, seed, bootstrap, n_total),
                           "n_left_out_short": n_short, "max_dl": _dl_summary(ex_recs)},
            str(K_NEAREST): {"length_nearest": summarise(nr_recs, K_NEAREST, SETS, seed, bootstrap, n_total),
                             "registered_decoys": erl._plain(reg_eval[str(K_NEAREST)]),
                             "n_left_out_short": 0, "max_dl": _dl_summary(nr_recs)},
        },
    })
    return out


def render(result):
    return (json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n").encode("utf-8")


# ---------------------------------------------------------------- selftest

def selftest():
    fails = []
    n_checks = [0]

    def check(name, cond, detail=""):
        n_checks[0] += 1
        if not cond:
            fails.append(name + ((": " + detail) if detail else ""))

    tiny = [{"phrase_id": "A"}, {"phrase_id": "B"}, {"phrase_id": "C"}, {"phrase_id": "D"}, {"phrase_id": "E"}]
    t_typed = {"A": "x", "B": "x", "C": "y", "D": "z", "E": "w"}
    t_len = {"A": 4, "B": 4, "C": 5, "D": 9, "E": 4}
    bad = 0
    for s in range(50):
        cands, ti, dl = candidates("nearest", s, tiny, tiny[0], 3, t_typed, "x", t_len, 4)
        ids = sorted(c["phrase_id"] for c in cands)
        bad += 0 if (ids == ["A", "C", "E"] and dl == 1 and cands[ti]["phrase_id"] == "A") else 1
    check("nearest: a decoy with the true typed reading is never chosen, and the nearest lengths are", bad == 0,
          str(bad))
    check("exact: too few decoys of the true length gives None",
          candidates("exact", 1, tiny, tiny[0], 3, t_typed, "x", t_len, 4) is None)
    check("letters counts a to z only", letters("がっこう") == 6 and letters("らーめん") == 6 and letters("、") == 0,
          "%d %d" % (letters("がっこう"), letters("らーめん")))
    with tempfile.TemporaryDirectory() as tmp:
        recipes, cfg, _, corpus, _corpus_path, trials = closed_set._selftest_world(tmp, 60, 11, ["S1", "S2", "S6", "S10"])
        n_total = len(trials)
        for K in (5, 20):
            ref = erl.evaluate(trials, corpus, K, SETS, 13, recipes, cfg, B=40)
            recs, short = attack(trials, corpus, K, SETS, 13, recipes, cfg, "registered")
            check("K = %d: the copy with the registered decoys equals explore_run_lengths.evaluate" % K,
                  erl._plain(summarise(recs, K, SETS, 13, 40, n_total)) == erl._plain(ref) and short == 0)
        # exact: every decoy has the true length; a trial is left out exactly when the pool lacks K - 1 such decoys
        by_id = dict((p["phrase_id"], p) for p in corpus)
        base = closed_set._pool_by_reading(corpus)
        bad_len = bad_short = n_ex = 0
        n_dup = [0]
        for K in (3, 5, 20):
            for tr in trials:
                if tr["phrase_id"] not in by_id:
                    continue
                pool = closed_set._scenario_pool(recipes, tr["os"], tr["scenario"], base)
                typed = closed_set._typed_map(recipes, cfg, tr["os"], tr["scenario"], pool)
                L = dict((pid, letters(t)) for pid, t in typed.items())
                tt = closed_set._typed_reading(recipes, cfg, by_id[tr["phrase_id"]], tr["scenario"], tr["os"])
                lt = letters(tt)
                n_same = sum(1 for p in pool if L[p["phrase_id"]] == lt and typed[p["phrase_id"]] != tt)
                got = candidates("exact", 99, pool, by_id[tr["phrase_id"]], K, typed, tt, L, lt)
                if (got is None) != (n_same < K - 1):
                    bad_short += 1
                if got is not None:
                    n_ex += 1
                    cands, ti, dl = got
                    if dl != 0 or any(L[c["phrase_id"]] != lt for c in cands) or len(cands) != K \
                            or cands[ti]["phrase_id"] != tr["phrase_id"] \
                            or any(typed[c["phrase_id"]] == tt for i, c in enumerate(cands) if i != ti):
                        bad_len += 1
                if K == 5:
                    gn = candidates("nearest", 99, pool, by_id[tr["phrase_id"]], K, typed, tt, L, lt)
                    cands, ti, dl = gn
                    chosen = set(c["phrase_id"] for i, c in enumerate(cands) if i != ti)
                    rest = [abs(L[p["phrase_id"]] - lt) for p in pool
                            if p["phrase_id"] not in chosen and typed[p["phrase_id"]] != tt]
                    if len(chosen) != K - 1 or (rest and min(rest) < dl) or cands[ti]["phrase_id"] != tr["phrase_id"] \
                            or any(typed[c["phrase_id"]] == tt for i, c in enumerate(cands) if i != ti):
                        bad_len += 1
                    n_dup[0] += sum(1 for p in pool if typed[p["phrase_id"]] == tt and p["phrase_id"] != tr["phrase_id"])
        check("exact: the decoys have the true length and differ in their typed reading (%d draws)" % n_ex,
              bad_len == 0 and n_ex > 0, str(bad_len))
        check("exact leaves a trial out exactly when fewer than K - 1 decoys share its length", bad_short == 0,
              str(bad_short))
        check("the world has phrases whose typed reading equals that of another (S10), so the filter is exercised",
              n_dup[0] > 0, str(n_dup[0]))
        recs, short = attack(trials, corpus, 20, SETS, 13, recipes, cfg, "exact")
        check("exact: attacked plus left out is every trial of the corpus",
              len(recs) + short == sum(1 for t in trials if t["phrase_id"] in by_id), "%d %d" % (len(recs), short))
        sub = set(r["trial_id"] for r in recs[:10])
        part, _ = attack(trials, corpus, 5, SETS, 13, recipes, cfg, "registered", only=sub)
        check("only: the registered attack on a subset gives the same records as on every trial",
              part == [r for r in attack(trials, corpus, 5, SETS, 13, recipes, cfg, "registered")[0]
                       if r["trial_id"] in sub])
    for f in fails:
        print("FAIL: " + f)
    print("explore_length_matched.py selftest: %d checks, %d failed" % (n_checks[0], len(fails)))
    return 1 if fails else 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Exploratory closed-set attack with length-matched decoys")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--obs", nargs="+")
    ap.add_argument("--plan", nargs="+")
    ap.add_argument("--corpus")
    ap.add_argument("--recipes")
    ap.add_argument("--config")
    ap.add_argument("--registered")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--bootstrap", type=int, default=closed_set.DEFAULT_BOOTSTRAP)
    ap.add_argument("--markers-in-obs", action="store_true")
    ap.add_argument("--skip-scenario", action="append", default=[], metavar="S")
    ap.add_argument("--out")
    args = ap.parse_args(argv)
    if args.selftest:
        return selftest()
    if not (args.obs and args.plan and args.corpus and args.recipes and args.config and args.registered and args.out):
        ap.print_usage(sys.stderr)
        return 2
    if os.path.exists(args.out):
        print("explore_length_matched.py: %s exists; it is never overwritten" % args.out, file=sys.stderr)
        return 2
    try:
        result = run(args.obs, args.plan, args.corpus, args.recipes, args.config, args.registered, args.seed,
                     args.markers_in_obs, args.bootstrap, tuple(args.skip_scenario))
        data = render(result)
        with open(args.out, "xb") as f:
            f.write(data)
    except (ValueError, OSError) as e:
        print("explore_length_matched.py: %s" % e, file=sys.stderr)
        return 2
    print("length-matched closed set: the registered procedure was reproduced; written to %s" % args.out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
