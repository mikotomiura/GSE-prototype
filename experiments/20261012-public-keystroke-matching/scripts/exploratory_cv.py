"""Exploratory analysis 8 of notes.md, "Exploratory analyses, part 4" (decision 99; decided after the results of the
main computation and of analyses 6 and 7; not preregistered; the answers to questions 1 to 4 stay those of the
registered attackers): the penalty lambda chosen on the training prompts (cross-fitting).

Under the registered split (config.json "split", matching.split_folds), the writers of one pair of prompts are the
training data of the attacker that is evaluated on the other pair, and the pairs are then swapped. For each family
(A2 and A1' from analysis 6's cache, A2-scan from analysis 7's cache), form and N, lambda in {2, 4, 8, 16} is chosen
by the mean per-writer accuracy over the sampled writers of the other pair (ties: the lambda closer to 8, then the
larger), and that lambda's values of the evaluated writers become the attackers A2-cv, A1p-cv and A2scan-cv. No
alignment is computed and no random number is drawn: the decoys, draws and resamples are those of the main
computation. Only aggregates are written; no writer ID, no per-writer value.

    python -I scripts/exploratory_cv.py --source klicke --root raw/klicke/extracted/WritingTask \
        --main-cache raw/derived/main_cache/33fa95833296d7a5 --compare-main results/main.json \
        --lambda-cache raw/derived/explore_cache/analysis6/235471612bb2e745 \
        --compare-lambda results/exploratory_lambda.json \
        --scan-cache raw/derived/explore_cache/analysis7/268b6f9c30209685 \
        --compare-scan results/exploratory_scan.json --out results/exploratory_cv_lambda.json --workers 12

It stops, writing nothing, unless: the pool and the sample are those of main.json; the main strongest attacker formed
again equals main.json; analysis 6's and analysis 7's cache folders are the fingerprints of the current code (this
script is kept out of the fingerprint, as exploratory_scan.py is) and their cells formed again equal
exploratory_lambda.json and exploratory_scan.json; every evaluated writer has every lambda of every family that
applies to the form.
"""
import contextlib
import json
import os
import sys
from types import SimpleNamespace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import exploratory_lambda as X  # noqa: E402  (unchanged: its code is part of the caches' fingerprints)
import aggregate  # noqa: E402
import dp_utility_r0  # noqa: E402
import evaluate  # noqa: E402
import matching  # noqa: E402
import run_main  # noqa: E402

FAMILIES = (("A2", 6), ("A1p", 6), ("A2scan", 7))
FORMS, LAMS, NS = X.FORMS, X.LAMS, X.NS
NOTE = ("exploratory analysis 8 (decision 99), decided after the main results and analyses 6 and 7, not "
        "preregistered; lambda chosen on the writers of the other pair of prompts (the registered split); "
        "aggregates only")


def mutate():
    return os.environ.get("EXC_MUTATE", "")


def cv_name(fam):
    return "%s-cv" % fam


@contextlib.contextmanager
def outside_fingerprint():
    """Hide this script (and its self-test) from sys.modules while a cache fingerprint is computed, so that the
    fingerprint is the one analyses 6 and 7 wrote (exploratory_lambda.fingerprint counts every module of this
    folder that the process has loaded)."""
    mine = {k: m for k, m in list(sys.modules.items())
            if getattr(m, "__file__", None) and os.path.basename(m.__file__) in ("exploratory_cv.py",)}
    for k in mine:
        del sys.modules[k]
    try:
        yield
    finally:
        sys.modules.update(mine)


def fold_of(prompts, seed):
    """{prompt: 0 or 1} by the registered split."""
    a, b = matching.split_folds(seed, prompts)
    return {**{p: 0 for p in a}, **{p: 1 for p in b}}


def choose(res, fold, train_fold, fam, f, N):
    """The lambda of a family, form and N chosen on the writers of train_fold (None when no writer has it)."""
    best = None
    for lam in LAMS:
        key = ("full", f, X.name(fam, lam), N)
        vals = [r["full"][key]["acc"] for r in res if fold[r["prompt"]] == train_fold and key in r["full"]]
        if not vals:
            return None
        m = float(np.mean(vals))
        tie = (-abs(lam - 8), lam) if mutate() != "tie_flip" else (abs(lam - 8), -lam)
        rank = (m,) + tie
        if best is None or rank > best[0]:
            best = (rank, lam)
    return best[1]


def incomplete(res):
    """The (family, form, N) that some writer has for some lambda but not every writer has for every lambda: a family
    applies to a form and N when any writer has any of its lambdas there, and then every writer of both folds must
    have every lambda (A1' does not apply to R4, so it has no cell there for anyone)."""
    out = []
    for fam, _ in FAMILIES:
        for f in FORMS:
            for N in NS:
                keys = [("full", f, X.name(fam, lam), N) for lam in LAMS]
                have = [sum(k in r["full"] for k in keys) for r in res]
                if any(have) and any(h != len(keys) for h in have):
                    out.append("%s|%s|%d" % (fam, f, N))
    return out


def chosen_table(res, fold):
    """{(fam, form, N, evaluated fold): lambda}; the training fold is the other one."""
    out = {}
    for fam, _ in FAMILIES:
        for f in FORMS:
            for N in NS:
                for ev in (0, 1):
                    train = ev if mutate() == "own_fold" else 1 - ev
                    lam = choose(res, fold, train, fam, f, N)
                    if lam is not None:
                        out[(fam, f, N, ev)] = lam
    return out


def joint_table(res, fold):
    """{(form, N, evaluated fold): (family, lambda)} chosen together on the other fold (the supplement to analysis 8):
    the highest mean over the training writers; ties: lambda closer to 8, then the larger, then the family order."""
    out = {}
    order = {fam: i for i, (fam, _) in enumerate(FAMILIES)}
    for f in FORMS:
        for N in NS:
            for ev in (0, 1):
                train = ev if mutate() == "own_fold" else 1 - ev
                best = None
                for fam, _ in FAMILIES:
                    for lam in LAMS:
                        key = ("full", f, X.name(fam, lam), N)
                        vals = [r["full"][key]["acc"] for r in res if fold[r["prompt"]] == train and key in r["full"]]
                        if not vals:
                            continue
                        rank = (float(np.mean(vals)), -abs(lam - 8), lam, -order[fam])
                        if best is None or rank > best[0]:
                            best = (rank, (fam, lam))
                if best is not None:
                    out[(f, N, ev)] = best[1]
    return out


def build_joint(res, fold, jt):
    """Per writer: the cell of Acv, the chosen (family, lambda) of its fold."""
    out, missing = [], 0
    for r in res:
        full = {}
        for (f, N, ev), (fam, lam) in jt.items():
            if fold[r["prompt"]] != ev:
                continue
            src = r["full"].get(("full", f, X.name(fam, lam), N))
            if src is None:
                missing += 1
                continue
            full[("full", f, "Acv", N)] = src
        out.append({"prompt": r["prompt"], "writer": r["writer"], "full": full, "window": {}})
    return out, missing


def build(res, fold, table):
    """Per writer: the cv attackers' cells, taken from the chosen lambda's cell of the same writer."""
    out, missing = [], 0
    for r in res:
        full = {}
        for (fam, f, N, ev), lam in table.items():
            if fold[r["prompt"]] != ev:
                continue
            src = r["full"].get(("full", f, X.name(fam, lam), N))
            if src is None:
                missing += 1
                continue
            full[("full", f, cv_name(fam), N)] = src
        out.append({"prompt": r["prompt"], "writer": r["writer"], "full": full, "window": {}})
    return out, missing


def load_scan(args, keys, R, here):
    """Analysis 7's per-writer results from its cache and {control: what differs} (as exploratory_lambda.load_lambda
    does for analysis 6)."""
    with open(args.compare_scan, encoding="utf-8") as f:
        want7 = json.load(f)
    folder = os.path.basename(os.path.normpath(args.scan_cache))
    with outside_fingerprint():
        fp7 = X.fingerprint(args, 7)[:16]
    c7 = want7.get("caches", {})
    bad = {"analysis 7 cache of the current code": [] if folder == fp7 else [folder],
           "provenance of %s" % os.path.basename(args.compare_scan):
               [k for k, v in here.items() if want7.get(k) != v] + (["mutate"] if "mutate" in want7 else [])
               + ([] if c7.get("this") == folder else ["cache folder"])}
    out, missing = [], 0
    for p, w in keys:
        r = run_main._cache_load(args.scan_cache, (SimpleNamespace(prompt=p, writer=w), True, False))
        if r is None:
            missing += 1
            continue
        out.append(r)
    if missing:
        raise SystemExit("the analysis 7 cache lacks %d of the %d writers" % (missing, len(keys)))
    cells, _, _ = aggregate.summarise_cells(out, R, {"full": (), "window": ()})
    bad["analysis 7 cells against %s" % os.path.basename(args.compare_scan)] = sorted(
        set(cells) ^ set(want7["cells"])) + [k for k in sorted(set(cells) & set(want7["cells"]))
                                              if dp_utility_r0._dump(cells[k]) != dp_utility_r0._dump(want7["cells"][k])]
    return out, bad


def merge_full(*parts):
    out = []
    if len({len(p) for p in parts}) != 1:
        raise SystemExit("the result lists differ in length")
    for rs in zip(*parts):
        if len({(r["prompt"], r["writer"]) for r in rs}) != 1:
            raise SystemExit("the result lists are not in the same order")
        full = {}
        for r in rs:
            full.update(r["full"])
        out.append({"prompt": rs[0]["prompt"], "writer": rs[0]["writer"], "full": full, "window": {}})
    return out


def check_paths(args):
    frozen = [args.compare_main, args.compare_lambda, args.compare_scan]
    if any(X._real(args.out) == X._real(p) for p in frozen):
        raise SystemExit("--out must not be a file this run compares with")
    for c in (args.main_cache, args.lambda_cache, args.scan_cache):
        if X._under(args.out, c):
            raise SystemExit("--out must not be inside a cache")
    exp = os.path.join(HERE, "..")
    if mutate() and X._under(args.out, os.path.join(exp, "results")) \
            and not X._under(args.out, os.path.join(exp, "results", ".tmp")):
        raise SystemExit("EXC_MUTATE is set: not writing into results/")


def table_json(table):
    """{'fam|form|N': [lambda for the writers of fold 0, lambda for fold 1]} (no writer)."""
    out = {}
    for (fam, f, N, ev), lam in sorted(table.items(), key=str):
        out.setdefault("%s|%s|%d" % (fam, f, N), [None, None])[ev] = lam
    return out


def run(args):
    check_paths(args)
    with open(args.compare_main, encoding="utf-8") as f:
        want = json.load(f)
    here = {"seed_file_sha256": run_main._sha(os.path.join(HERE, "..", "SEED")),
            "config_sha256": run_main._sha(os.path.join(HERE, "..", "config.json"))}
    if any(want.get(k) != v for k, v in here.items()):
        raise SystemExit("the seed or the config of %s is not the one of this folder" % args.compare_main)
    cfg, seed, by_prompt, pool_ids, pools, sample, excluded = X.setup(args, args.workers)
    if ({p: len(v) for p, v in pool_ids.items()} != want["writers_after_exclusion"] or excluded != want["excluded"]
            or {p: len(v) for p, v in sample.items()} != want["sample_sizes"]):
        raise SystemExit("the pool or the sample is not the one of %s" % args.compare_main)
    keys = sorted((p, w) for p, ids in sample.items() for w in ids)
    main_of = dp_utility_r0.load_main_of(args.main_cache, keys)
    R, _ = aggregate.resamples(seed, [p for p, _ in keys], "main500")
    main_res = X.main_part(main_of, keys)
    bad = {}
    base_best = X.best_of(main_res, R, evaluate.STRONGEST_FULL)
    bad["main strongest attacker"] = [g for g in base_best if dp_utility_r0._dump(aggregate.strip_boot(
        {g: base_best[g]})[g]) != dp_utility_r0._dump(want["main500"]["strongest"].get(g))]
    with outside_fingerprint():
        res6, bad6 = X.load_lambda(args, keys, R, here, main_of)
    bad.update(bad6)
    res7, bad7 = load_scan(args, keys, R, here)
    bad.update(bad7)
    fold = fold_of(sorted(sample), seed)
    lam_res = merge_full(res6, res7)
    bad["families with a lambda missing for some writer"] = incomplete(lam_res)
    table = chosen_table(lam_res, fold)
    cv_res, missing = build(lam_res, fold, table)
    jt = joint_table(lam_res, fold)
    joint_res, jmissing = build_joint(lam_res, fold, jt)
    missing += jmissing
    bad["evaluated writers without the chosen lambda"] = ["%d cells" % missing] if missing else []
    for k, v in bad.items():
        print("positive control %s: %s" % (k, "%d differ" % len(v) if v else "identical"), flush=True)
    if any(bad.values()):
        raise SystemExit(2)
    names = [cv_name(fam) for fam, _ in FAMILIES]
    cells, _, _ = aggregate.summarise_cells(cv_res, R, {"full": (), "window": ()})
    joint_cells, _, _ = aggregate.summarise_cells(joint_res, R, {"full": (), "window": ()})
    all_best = X.best_of(merge_full(main_res, cv_res), R, tuple(evaluate.STRONGEST_FULL) + tuple(names))
    new_best = X.best_of(cv_res, R, tuple(names))
    out = dict(here, source=args.source, sample="main500", sample_sizes=want["sample_sizes"], forms=FORMS,
               lams=list(LAMS), N=list(NS), attackers=names, note=NOTE,
               folds={"0": sorted(p for p in fold if fold[p] == 0), "1": sorted(p for p in fold if fold[p] == 1)},
               chosen_lambda=table_json(table),
               caches={"main500": os.path.basename(os.path.normpath(args.main_cache)),
                       "analysis6": os.path.basename(os.path.normpath(args.lambda_cache)),
                       "analysis7": os.path.basename(os.path.normpath(args.scan_cache))},
               positive_control=("the main strongest attacker formed again equals main.json; the caches of analyses "
                                 "6 and 7 are the fingerprints of the current code, pass analysis 6's per-writer "
                                 "controls again and their cells formed again equal exploratory_lambda.json and "
                                 "exploratory_scan.json; every writer of both folds has every lambda of every family that applies; the "
                                 "intervals are conditional on the chosen lambda (the choice is not repeated in each resample)"),
               chosen_joint={"%s|%d" % (f, N): [list(jt.get((f, N, 0), (None, None))), list(jt.get((f, N, 1), (None, None)))]
                             for f in FORMS for N in NS},
               joint_note=("supplement to analysis 8, decided after its results: the attacker Acv chooses the family "
                           "and lambda together on the other fold; intervals conditional on the chosen pair; Acv is "
                           "not added to the strongest attacker"),
               joint_cells=joint_cells,
               cells=cells, strongest=X.strongest_report(base_best, all_best, new_best),
               strongest_attackers=list(evaluate.STRONGEST_FULL) + names)
    if mutate():
        out["mutate"] = mutate()
    X.write(out, args.out)
    return out


def parser():
    ap = X.parser(__doc__.split("\n")[0])
    ap.add_argument("--lambda-cache", required=True, help="analysis 6's cache folder (with its fingerprint)")
    ap.add_argument("--compare-lambda", required=True, help="exploratory_lambda.json")
    ap.add_argument("--scan-cache", required=True, help="analysis 7's cache folder (with its fingerprint)")
    ap.add_argument("--compare-scan", required=True, help="exploratory_scan.json")
    return ap


def main():
    args = parser().parse_args()
    try:
        run(args)
    except (SystemExit, KeyboardInterrupt):
        raise
    except Exception as e:  # noqa: BLE001  (its message may name a writer or a log: only the type is shown)
        raise SystemExit("stopped by an error (%s)" % type(e).__name__) from None


if __name__ == "__main__":
    main()
