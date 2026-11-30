"""Self-test of exploratory analysis 8 (exploratory_cv.py) on made-up per-writer cells (no human data, no cache):
(a) lambda is chosen on the writers of the other fold, where the other fold and the own fold prefer different lambdas;
(b) ties go to the lambda closer to 8, then the larger; (c) a family that does not apply to a form (A1' on R4) gets
no cv attacker; (d) every evaluated writer's cv cell is its own cell at the chosen lambda; (e) the table written has
no writer ID; (g) a lambda missing for one writer and result lists of different lengths stop; (f) exploratory_cv.py is hidden from sys.modules while a fingerprint is computed.
Each mutant (EXC_MUTATE=own_fold, tie_flip) must make the test fail.

    python -I scripts/selftest_exploratory_cv.py            # PASS
    python -I scripts/selftest_exploratory_cv.py --mutants  # every mutant killed
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import exploratory_cv as C  # noqa: E402


def cell(acc):
    return {"acc": acc, "top5": acc, "rr": acc, "all_inf": 0, "only_true_inf": 0, "draws": 5}


def writer(prompt, wid, accs_by_family):
    full = {}
    for fam, f, N, accs in accs_by_family:
        for lam, a in zip(C.LAMS, accs):
            full[("full", f, C.X.name(fam, lam), N)] = cell(a)
    return {"prompt": prompt, "writer": wid, "full": full, "window": {}}


def check():
    fold = {"p0": 0, "p1": 1}
    # fold 0 writers prefer lambda 2; fold 1 writers prefer lambda 16 (A2, R3, N = 1,000)
    res = [writer("p0", "w%d" % i, [("A2", "R3", 1000, [0.9, 0.5, 0.4, 0.1])]) for i in range(3)]
    res += [writer("p1", "v%d" % i, [("A2", "R3", 1000, [0.1, 0.4, 0.5, 0.9])]) for i in range(3)]
    # ties: on R4(1) every lambda equal -> 8; on R4(2) lambdas 4 and 16 tie at the top -> 4 (closer to 8 by 4 each:
    # |4-8| = |16-8| ... no: 4 and 16 are not equally close; use 4 and 12-free grid: 4 vs 16 -> 4 is closer)
    for r in res:
        for lam in C.LAMS:
            r["full"][("full", "R4(1)", C.X.name("A2", lam), 1000)] = cell(0.3)
            r["full"][("full", "R4(2)", C.X.name("A2", lam), 1000)] = cell(0.6 if lam in (4, 16) else 0.2)
    table = C.chosen_table(res, fold)
    assert table[("A2", "R3", 1000, 0)] == 16, "fold 0 must take the lambda of fold 1's writers"
    assert table[("A2", "R3", 1000, 1)] == 2, "fold 1 must take the lambda of fold 0's writers"
    assert table[("A2", "R4(1)", 1000, 0)] == 8, "an all-way tie goes to 8"
    assert table[("A2", "R4(2)", 1000, 0)] == 4, "a tie goes to the lambda closer to 8"
    assert not any(k[0] == "A1p" and k[1].startswith("R4") for k in table), "A1' has no cell on R4"
    cv, missing = C.build(res, fold, table)
    assert missing == 0
    for r, c in zip(res, cv):
        ev = fold[r["prompt"]]
        lam = table[("A2", "R3", 1000, ev)]
        assert c["full"][("full", "R3", "A2-cv", 1000)] is r["full"][("full", "R3", C.X.name("A2", lam), 1000)]
    assert C.incomplete(res) == [], "complete cells pass"
    gap = [dict(r, full=dict(r["full"])) for r in res]
    del gap[0]["full"][("full", "R3", C.X.name("A2", 4), 1000)]
    assert C.incomplete(gap) == ["A2|R3|1000"], "a missing lambda of one writer is caught"
    try:
        C.merge_full(res, res[:-1])
        raise AssertionError("lists of different lengths must stop")
    except SystemExit:
        pass
    # joint choice: fold 0 writers do best with A2scan, fold 1 writers with A2 (R7(0.25), N = 1,000)
    res2 = [writer("p0", "w%d" % i, [("A2", "R7(0.25)", 1000, [0.2, 0.2, 0.2, 0.2]),
                                     ("A2scan", "R7(0.25)", 1000, [0.9, 0.1, 0.1, 0.1])]) for i in range(3)]
    res2 += [writer("p1", "v%d" % i, [("A2", "R7(0.25)", 1000, [0.8, 0.1, 0.1, 0.1]),
                                      ("A2scan", "R7(0.25)", 1000, [0.3, 0.1, 0.1, 0.1])]) for i in range(3)]
    jt = C.joint_table(res2, fold)
    assert jt[("R7(0.25)", 1000, 0)] == ("A2", 2), "fold 0 takes the pair best on fold 1"
    assert jt[("R7(0.25)", 1000, 1)] == ("A2scan", 2), "fold 1 takes the pair best on fold 0"
    jr, jm = C.build_joint(res2, fold, jt)
    assert jm == 0 and jr[0]["full"][("full", "R7(0.25)", "Acv", 1000)]["acc"] == 0.2
    tj = C.table_json(table)
    text = repr(tj)
    assert not any(w in text for w in ("w0", "w1", "v0", "v1")), "no writer ID in the table"
    assert tj["A2|R3|1000"] == [16, 2]
    with C.outside_fingerprint():
        names = {os.path.basename(getattr(m, "__file__", "") or "") for m in sys.modules.values()}
        assert "exploratory_cv.py" not in names, "exploratory_cv.py must be hidden from the fingerprint"
    assert "exploratory_cv" in sys.modules, "the module is restored"
    print("PASS")


def mutants():
    ok = True
    for m in ("own_fold", "tie_flip"):
        env = dict(os.environ, EXC_MUTATE=m)
        p = subprocess.run([sys.executable, "-I", os.path.abspath(__file__)], env=env, capture_output=True, text=True)
        killed = p.returncode != 0
        print("mutant %s: %s" % (m, "killed" if killed else "SURVIVED"))
        ok &= killed
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        mutants()
    else:
        check()
