"""本人の記録（探索）で、解析の部品が止まらずに通り、件数が数えられるかだけを確かめる。

出すのは件数と自己検査の結果だけ（類・Q1・Q2・判定・推定・日ごとの値を出さない）。判定の関数は走らせて
例外が出ないことだけを見る（戻り値は捨てる）。
usage: count_check.py --records DIR --work DIR --replay PATH --utc-offset-secs N
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "../../20261102-stall-decomposition/o1"))
import analyze as an  # noqa: E402
import build_o1  # noqa: E402
import records as rc  # noqa: E402


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--records", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--replay", required=True)
    ap.add_argument("--utc-offset-secs", type=int, required=True)
    ap.add_argument("--manifest")
    a = ap.parse_args(argv)
    paths, n_clock = rc.select_paths(a.records, a.manifest)

    def mid(p):
        build_o1.build(a.replay, a.work, p)
        return json.load(open(os.path.join(a.work, os.path.basename(p)[:-len(".ndjson")] + ".json")))
    P = rc.build_person(paths, a.utc_offset_secs, mid)
    P.update(id="self", off=a.utc_offset_secs, completed_early=True)
    ans = P["answers"]
    out = {
        "records": len(paths),
        "excluded_clock_files": n_clock,
        "c0_selfcheck_mismatch_files": P["selfcheck_bad"],
        "dropped_card_ops": P["dropped"],
        "probes": len(ans),
        "random_probes": sum(1 for x in ans if x["stratum"] == "random"),
        "status_counts": {s: sum(1 for x in ans if x["status"] == s) for s in ("answered", "unanswered", "over_cap", "no_label")},
        "crossday": sum(1 for x in ans if x["crossday"]),
        "unobserved": sum(1 for x in ans if x["unobserved"]),
        "in_stall": {k: sum(1 for x in ans if x["in_" + k]) for k in an.KINDS},
        "stalls": {b: {k: len(P["stalls"][b][k]) for k in an.KINDS} for b in ("E2", "E1")},
        "e1_with_inner_reonsets": sum(1 for s in P["stalls"]["E1"]["C0"] if s["n_inner"] > 0),
        "stalls_crossed_display": sum(1 for s in P["stalls"]["E2"]["C0"] if s["crossed"]),
        "stalls_prehand": sum(1 for s in P["stalls"]["E2"]["C0"] if s["pre_display_hand"]),
        "answers_with_cue": sum(1 for x in ans if x["cues"] is not None),
        "answers_missing_ewma": sum(1 for x in ans if x["feat"]["ewma_x"] is None),
        "late_start_known": P["late_start"] is not None,
    }
    # 判定と記述の関数が止まらずに通るか（戻り値は出さない）
    ran = {}
    for name, f in (("h1", lambda: an.h1_person(P, 1)), ("a7", lambda: an.a7(P)), ("a3", lambda: an.a3_counts(P)),
                    ("b5", lambda: an.b5(P)), ("b6", lambda: an.b6(P)), ("h4b", lambda: an.h4b(P, 1)),
                    ("e7", lambda: an.e7_select(P, an.observed_days(P, "window"))),
                    ("j", lambda: an.j_eval(P, an.observed_days(P, "early"), "j1_silent", 1, "x"))):
        try:
            f()
            ran[name] = "ok"
        except Exception as e:  # noqa: BLE001
            ran[name] = type(e).__name__
    out["functions"] = ran
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
