"""解析の script の自己検査（合成の記録だけ・人の記録を使わない）。失敗は "FAIL <名前>" を出して終了コード 1。

usage: python3 -I selftest.py
"""
import json
import os
import random
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import analyze as an  # noqa: E402
import episodes as ep  # noqa: E402
import judge as jg  # noqa: E402
import mhd  # noqa: E402
import records as rc  # noqa: E402

FAILS = []


def check(name, cond):
    if not cond:
        FAILS.append(name)
        print("FAIL " + name)


def rng(i=0):
    return np.random.default_rng(1000 + i)


# ---------------------------------------------------------------- 判定の部品
def t_stuck_class():
    sc = jg.stuck_class
    check("A3 (i)", sc("stuck", None, None) == 1)
    check("A3 (ii) q2=2", sc("working", None, 2) == 1)
    check("A3 (ii) q2=3 は詰まりでない", sc("working", 5, 3) == 0)
    check("A3 作業で Q2 なしは欠測", sc("working", 5, None) == jg.MISSING)
    check("A3 (iii) q1=4", sc("deliberating", 4, None) == 1)
    check("A3 熟考 q1=3", sc("deliberating", 3, 1) == 0)
    check("A3 熟考で Q1 なしは欠測", sc("deliberating", None, 1) == jg.MISSING)
    check("A3 資料・会話・離席は詰まりでない", all(sc(c, 5, 1) == 0 for c in jg.NONSTUCK_ALWAYS))
    check("A3 回答不能は数えない", sc("cannot_answer", None, None) is None)
    try:
        sc("unknown", 1, 1)
        check("A3 知らない類で止まる", False)
    except ValueError:
        pass
    check("A3 判断 38", jg.stuck_class_d38("deliberating", 5, 1) == 0 and jg.stuck_class_d38("stuck") == 1)
    check("A3 判断 38 の感度", jg.stuck_class_d38_sens("deliberating", 4) == 1
          and jg.stuck_class_d38_sens("working", None, 1) == 0)
    check("A3 格子 q2≤3", jg.stuck_class("working", None, 3, q2_thr=3) == 1)
    check("A3 枝", jg.which_branch("working", None, 1) == "ii" and jg.which_branch("deliberating", 5, None) == "iii")


def t_positive():
    """判断 72: 手応えの 4 値から陽性を決める（主・感度 (a)・感度 (b)）。"""
    pm = jg.positive_main
    check("陽性 主: not_progressed は 1", pm("not_progressed") == 1)
    check("陽性 主: slightly・progressed は 0", pm("slightly") == 0 and pm("progressed") == 0)
    check("陽性 主: away_from_task は陰性の側（0・分母に入る）", pm("away_from_task") == 0)
    check("陽性 主: 答えなし・cannot_answer は数えない", pm(None) is None and pm("cannot_answer") is None)
    for f in (pm, jg.positive_sens_a, jg.positive_sens_b):
        try:
            f("stuck")
            check("陽性: 知らない値で止まる", False)
        except ValueError:
            pass
    sa, sb = jg.positive_sens_a, jg.positive_sens_b
    check("感度 (a): not_progressed と slightly が 1・ほかは 0",
          [sa(v) for v in jg.PROGRESS] == [1, 1, 0, 0] and sa(None) is None)
    check("感度 (b): away_from_task だけ分母から外す",
          [sb(v) for v in jg.PROGRESS] == [1, 0, 0, None] and sb(None) is None)
    # cls_of: 旧い計器の回答は陽性の判定に使わず、振りもしない・答えなしは振る
    old = {"status": "old_instrument", "prog": None, "lat": 1000, "cat": "stuck"}
    check("旧い計器の回答は数えず振りもしない", an.cls_of(old, flip=1) is None)
    un = {"status": "unanswered", "prog": None, "lat": None}
    check("答えなしは振るときだけ数える", an.cls_of(un) is None and an.cls_of(un, flip=1) == 1)
    cap = {"status": "answered", "prog": "not_progressed", "lat": rc.LATENCY_CAP_MS + 1}
    check("遅れの上限超えは数えない", an.cls_of(cap) is None)


def t_ratio():
    M = jg.day_weights(rng(), [20])
    r = jg.judge_ratio(M, np.zeros(20), np.full(20, 3.0))
    check("H1 0/60 は Wilson で支持", r["verdict"] == jg.SUPPORT and r["wilson"] and abs(r["hi"] - 0.0602) < 1e-3)
    M1 = jg.day_weights(rng(), [1])
    r = jg.judge_ratio(M1, np.ones(1), np.ones(1))
    check("H1 SD 0 の下端も Wilson（1/1 は判定不能）", r["verdict"] == jg.UNDET and r["lo"] < 0.5)
    r = jg.judge_ratio(M, np.full(20, 3.0), np.full(20, 3.0))
    check("H1 全部詰まりは反証", r["verdict"] == jg.REFUTE)
    check("H1 回答なしは判定不能", jg.judge_ratio(M, np.zeros(20), np.zeros(20))["verdict"] == jg.UNDET)
    # H1 の下限（判断 69）: 29 件は判定不能・30 件は判定・支持には読みの文
    t29 = np.zeros(20)
    t29[:9] = 2
    t29[9:20] = 1
    r = jg.judge_h1(M, np.zeros(20), t29)
    check("H1 29 件は下限で判定不能", t29.sum() == 29 and r["verdict"] == jg.UNDET and r["reason"] == "floor")
    t30 = t29.copy()
    t30[10] = 2
    r = jg.judge_h1(M, np.zeros(20), t30)
    check("H1 30 件で判定し支持に読みの文", r["verdict"] == jg.SUPPORT and r.get("note") == jg.H1_SUPPORT_NOTE)
    check("H1 反証には読みの文を付けない", "note" not in jg.judge_h1(M, np.full(20, 3.0), np.full(20, 3.0)))


def t_diff():
    M = jg.day_weights(rng(1), [20])
    t1, t2 = np.full(20, 5.0), np.full(20, 1.0)
    s1 = np.zeros(20)
    s1[:4] = 1
    s2 = np.zeros(20)
    s2[:12] = 1
    r = jg.judge_diff(M, s1, t1, s2, t2)
    check("H2 片側 4 件は下限で判定不能", r["verdict"] == jg.UNDET and r["reason"] == "floor")
    s1b = np.zeros(20)
    s1b[:2] = 1
    s2b = np.zeros(20)
    s2b[:7] = 1
    check("H2 合計 9 件は判定不能", jg.judge_diff(M, s1b, t1, s2b, t2)["reason"] == "floor")
    M40 = jg.day_weights(rng(2), [20, 20])
    t = np.full(40, 50.0)
    s1 = np.ones(40)
    s2 = np.array([3.0, 4.0] * 20)
    r = jg.judge_diff(M40, s1, t, s2, t, [20, 20])
    check("H2 下端 > 0 と上端 < 0.10 の重なりは支持", r["verdict"] == jg.SUPPORT and r.get("small") is True)
    s = np.full(20, 0.0)
    r = jg.judge_diff(jg.day_weights(rng(1), [10, 10]), s + np.r_[np.ones(10), np.zeros(10)] * 1, t1,
                      s + np.r_[np.ones(10), np.zeros(10)] * 1, t1, [10, 10])
    check("H2 同じ割合は判定（反証か判定不能）", r["verdict"] in (jg.REFUTE, jg.UNDET))


def t_within_person():
    """判断 69: H2・H3 は人の中の量。人の間の水準の差だけでは差も AUC も出ない。"""
    # H2: 人 A は C1・C2 とも 0.5、人 B は C1・C2 とも 0。A は C2 の中の回答が多いので、合わせて数えると差が出るが、人の中では 0
    nd = 20
    M = jg.day_weights(rng(8), [nd, nd])
    t1 = np.r_[np.full(nd, 2.0), np.full(nd, 8.0)]
    s1 = np.r_[np.full(nd, 1.0), np.zeros(nd)]
    t2 = np.r_[np.full(nd, 8.0), np.full(nd, 2.0)]
    s2 = np.r_[np.full(nd, 4.0), np.zeros(nd)]
    r = jg.judge_diff(M, s1, t1, s2, t2, [nd, nd])
    check("H2 人の中の差（人の間の水準を混ぜない）", r["est"] is not None and abs(r["est"]) < 1e-12)
    check("H2 合わせて数えると差が出る形（対照）", s2.sum() / t2.sum() - s1.sum() / t1.sum() > 0.25)
    # H2 の重み: 差の有効な件数 n1 n2 / (n1 + n2)。A の差 0.2（n 2・8 → 1.6/日）、B の差 0（n 8・2 → 1.6/日）・C は差 0.5（n 1・1 → 0.5/日）
    one = np.ones((1, 3))
    v = jg._diff_pooled(one, np.array([0.0, 0.0, 0.0]), np.array([2.0, 8.0, 1.0]), np.array([1.6, 0.0, 0.5]),
                        np.array([8.0, 2.0, 1.0]), [(0, 1), (1, 2), (2, 3)])[0]
    check("H2 重みは差の有効な件数", abs(v - (1.6 * 0.2 + 1.6 * 0 + 0.5 * 0.5) / 3.7) < 1e-12)
    # H3: 人 A は詰まりも詰まりでないも手がかり 1、人 B は 0。人の中では同順位だけで 0.5、合わせると分かれる
    day = np.r_[np.repeat(np.arange(nd), 2), np.repeat(np.arange(nd, 2 * nd), 2)]
    y = np.r_[np.r_[np.ones(15), np.zeros(25)], np.r_[np.ones(5), np.zeros(35)]]
    who = np.r_[np.zeros(2 * nd, int), np.ones(2 * nd, int)]
    sc = np.r_[np.ones(2 * nd), np.zeros(2 * nd)]
    r = jg.judge_auc(jg.day_weights(rng(9), [nd, nd]), day, y, sc, who)
    check("H3 人の中の対だけ（水準の差は 0.5）", abs(r["est"] - 0.5) < 1e-12)
    check("H3 合わせた AUC は分かれる形（対照）", jg.auc_ties(y, sc) > 0.6)


def t_contributors():
    """判断 75: H2・H3 の件数の下限は合わせた推定に入った人の件数だけで数え、入った人が 2 名未満なら判定不能。"""
    nd = 20
    M = jg.day_weights(rng(11), [nd, nd])
    # H2: 人 A は C1・C2 の両方がある（陽性 3 件ずつ）・人 B は C2 だけ（陽性 20 件）。合計では C2 が 5 件を越えるが、入った人の C1 は 3 件
    t1 = np.r_[np.ones(nd), np.zeros(nd)]
    s1 = np.r_[np.r_[np.ones(3), np.zeros(nd - 3)], np.zeros(nd)]
    t2 = np.ones(2 * nd)
    s2 = np.r_[np.r_[np.ones(3), np.zeros(nd - 3)], np.ones(nd)]
    r = jg.judge_diff(M, s1, t1, s2, t2, [nd, nd])
    check("H2 入った人の件数だけで下限（入っていない人の陽性は数えない）",
          r["verdict"] == jg.UNDET and r["reason"] == "floor" and r["k_c2"] == 3 and r["persons_with_both"] == 1)
    # 入った人が 1 名（件数は足りる）→ 判定不能
    t1b = np.r_[np.full(nd, 10.0), np.full(nd, 5.0)]
    s1b = np.r_[np.full(nd, 1.0), np.full(nd, 1.0)]
    t2b = np.r_[np.full(nd, 10.0), np.zeros(nd)]
    s2b = np.r_[np.full(nd, 5.0), np.zeros(nd)]
    r = jg.judge_diff(M, s1b, t1b, s2b, t2b, [nd, nd])
    check("H2 入った人が 1 名なら判定不能（件数は足りる）",
          r["verdict"] == jg.UNDET and r["reason"] == "fewer_than_2_contributors" and r["persons_with_both"] == 1)
    t2c = np.full(2 * nd, 10.0)
    s2c = np.r_[np.full(nd, 5.0), np.full(nd, 5.0)]
    r = jg.judge_diff(M, s1b, t1b, s2c, t2c, [nd, nd])
    check("H2 入った人が 2 名なら判定する", r["persons_with_both"] == 2 and r["verdict"] in (jg.SUPPORT, jg.UNDET, jg.REFUTE)
          and r.get("reason") != "fewer_than_2_contributors")
    # H3: 人 A は陽性 5・陰性 15（対がある）・人 B は陽性 15 だけ（対がない）。合計の陰性は足りるが、対がある人の陽性は 5
    day = np.arange(35) % nd
    y = np.r_[np.ones(5), np.zeros(15), np.ones(15)]
    who = np.r_[np.zeros(20, int), np.ones(15, int)]
    sc = np.random.default_rng(3).random(35)
    r = jg.judge_auc(jg.day_weights(rng(12), [nd]), day, y, sc, who)
    check("H3 対がある人の件数だけで下限（対のない人の陽性は数えない）",
          r["verdict"] == jg.UNDET and r["reason"] == "floor" and r["n_pos"] == 5 and r["persons_with_pairs"] == 1)
    # 対がある人が 1 名（件数は足りる）→ 判定不能
    y2 = np.r_[np.ones(12), np.zeros(12), np.zeros(15)]
    who2 = np.r_[np.zeros(24, int), np.ones(15, int)]
    day2 = np.arange(39) % nd
    r = jg.judge_auc(jg.day_weights(rng(13), [nd]), day2, y2, np.random.default_rng(4).random(39), who2)
    check("H3 対がある人が 1 名なら判定不能（件数は足りる）",
          r["verdict"] == jg.UNDET and r["reason"] == "fewer_than_2_contributors" and r["persons_with_pairs"] == 1)


def t_records_progress():
    """ADR-058・判断 72: progress_label を probe_id で問いにつなぐ。対の無い answered・旧い計器・知らない値の扱い。"""
    tmp = tempfile.mkdtemp()
    rows, _ = synth_day(20_000, np.random.default_rng(1), 0.0, 0.0, "R")
    base = next(o for o in rows if o["type"] == "meta")["session_start"]
    t0 = base + 3_000_000     # synth_day の問いより後（予定の時刻で問いを区別する）

    def card(i, kind, prog=None):
        pt = t0 + i * 100_000
        pid = f"x{i}"
        out = [{"type": "probe_assignment", "probe_id": pid, "scheduled_ts": pt, "stratum": "random"}]
        if kind == "progress":
            out.append({"type": "progress_label", "probe_id": pid, "progress": prog, "recall_window_start_ms": pt - 31_000,
                        "recall_window_end_ms": pt - 1_000, "latency_ms": 3000, "t": pt + 3000})
            out.append({"type": "realtime_label", "probe_id": pid, "ts": pt + 3000, "answered": True,
                        "q1_friction": None, "q2_progress": None})
        elif kind == "unpaired":      # answered な realtime_label だけで、対の progress_label が無い
            out.append({"type": "realtime_label", "probe_id": pid, "ts": pt + 3000, "answered": True,
                        "q1_friction": None, "q2_progress": None})
        elif kind == "closed":        # 閉じる・思い出せない: realtime_label（未回答）と activity_label（cannot_answer）
            out.append({"type": "activity_label", "probe_id": pid, "category": "cannot_answer", "answered": False,
                        "recall_window_start_ms": pt - 31_000, "recall_window_end_ms": pt - 1_000, "latency_ms": None,
                        "t": pt + 3000})
            out.append({"type": "realtime_label", "probe_id": pid, "ts": pt + 3000, "answered": False,
                        "q1_friction": None, "q2_progress": None})
        elif kind == "old":           # 7 択の古い記録（answered な activity_label）
            out.append({"type": "activity_label", "probe_id": pid, "category": "stuck", "answered": True,
                        "recall_window_start_ms": pt - 31_000, "recall_window_end_ms": pt - 1_000, "latency_ms": 3000,
                        "t": pt + 3000})
            out.append({"type": "realtime_label", "probe_id": pid, "ts": pt + 3000, "answered": True,
                        "q1_friction": None, "q2_progress": None})
        return out
    kinds = [("progress", "not_progressed"), ("progress", "slightly"), ("progress", "progressed"),
             ("progress", "away_from_task"), ("unpaired", None), ("closed", None), ("old", None)]
    extra = []
    for i, (k, v) in enumerate(kinds):
        extra += card(i, k, v)
    path = os.path.join(tmp, "gse_s1_000.ndjson")

    def dump(p, rs):
        with open(p, "w") as f:
            for o in rs:
                f.write(json.dumps(o) + "\n")
    dump(path, rows + extra)
    P = rc.build_person([path], 0, mock_mid)
    by = {x["scheduled"]: x for x in P["answers"]}
    xs = [by[t0 + i * 100_000] for i in range(len(kinds))]
    check("記録: progress_label を probe_id でつなぐ（値と状態）",
          [x["prog"] for x in xs[:4]] == ["not_progressed", "slightly", "progressed", "away_from_task"]
          and all(x["status"] == "answered" and x["instr"] == "progress" for x in xs[:4]))
    check("記録: 答えた realtime_label に対の progress_label が無い問いは無回答（unpaired の印）",
          xs[4]["status"] == "no_label" and xs[4]["unpaired"] and xs[4]["prog"] is None and an.cls_of(xs[4]) is None)
    check("記録: 閉じる・思い出せないは未回答", xs[5]["status"] == "unanswered" and not xs[5]["unpaired"])
    check("記録: 古い 7 択の answered は読めるが旧い計器（陽性に使わない）",
          xs[6]["status"] == "old_instrument" and xs[6]["instr"] == "old" and xs[6]["cat"] == "stuck"
          and an.cls_of(xs[6]) is None)
    check("記録: 陽性は not_progressed だけ", [an.cls_of(x) for x in xs[:4]] == [1, 0, 0, 0])
    # A3 の件数: 7 つの問いを前期の無作為の枠に置く
    Pe = {"first": 0, "late_start": None, "answers": [dict(x, day=0) for x in xs]}
    a3 = an.a3_counts(Pe)
    check("記録: A3 の件数（4 値・無回答・unpaired・旧い計器）",
          a3["progress"] == {"not_progressed": 1, "slightly": 1, "progressed": 1, "away_from_task": 1}
          and a3["uncounted"] == {"unanswered": 1, "no_label": 0, "unpaired_answer": 1, "over_cap": 0, "old_instrument": 1})
    # 知らない値・窓の壊れ・同じ問いの 2 行は止める
    for k, (name, mut) in enumerate((("知らない手応えの値で止まる", lambda o: o.update(progress="stuck")),
                                     ("手応えの窓が壊れていると止まる",
                                      lambda o: o.update(recall_window_start_ms=o["recall_window_end_ms"])))):
        rows_bad = [dict(o) for o in rows + extra]
        for o in rows_bad:
            if o.get("type") == "progress_label" and o["probe_id"] == "x0":
                mut(o)
        pb = os.path.join(tmp, f"bad{k}.ndjson")
        dump(pb, rows_bad)
        try:
            rc.read_rows(pb)
            check("記録: " + name, False)
        except ValueError:
            pass
    pb = os.path.join(tmp, "dup.ndjson")
    dump(pb, rows + extra + [o for o in extra if o.get("type") == "progress_label"][:1])
    try:
        rc.read_rows(pb)
        check("記録: 同じ問いの手応えの行が 2 つで止まる", False)
    except ValueError:
        pass


def t_floor():
    """判断 73: 打鍵の量だけの床と ΔAUC・昇格の条件。"""
    r = np.random.default_rng(21)
    n = 160
    feat = [{"ewma_x": float(r.random()), "log_press": float(r.normal()), "log_bs": float(r.normal()),
             "max_gap_s": float(r.random() * 10), "focus": float(r.random() < 0.5)} for _ in range(n)]
    y = np.array([1.0 if (f["log_press"] + 0.5 * f["log_bs"] + r.normal() * 0.5) > 0.3 else 0.0 for f in feat])
    rows = [{"y": y[i], "feat": feat[i], "day": i % 20} for i in range(n)]
    fl = mhd.fit_floor(rows[:100], rows[100:])
    check("床は押下の数だけの特徴（基本 5 と同じ標本）", fl["names"] == ["log_press"] and len(fl["ev"]) == 60
          and fl["beta"].shape == (2,))
    fm = mhd.fit_main(rows[:100], rows[100:])
    check("床と基本 5 は同じ評価の標本", [id(a) for a in fl["ev"]] == [id(a) for a in fm["ev"]])
    # ΔAUC: 基本 5 の予測が完全・床の予測がでたらめなら下端 > 0
    m = 200
    yy = (np.arange(m) % 2).astype(float)
    pm, pf = yy + np.random.default_rng(1).random(m) * 0.3, np.random.default_rng(2).random(m)
    unit = np.arange(m) % 20
    d = mhd.delta_auc(yy, pm, pf, unit, np.random.default_rng(5), 20)
    check("ΔAUC: 基本 5 が床を上回れば下端 > 0", d["point"] > 0.3 and d["ci"][0] > 0)
    d2 = mhd.delta_auc(yy, pf, pm, unit, np.random.default_rng(5), 20)
    check("ΔAUC: 基本 5 が床に届かなければ上端 < 0", d2["ci"][1] < 0)
    check("ΔAUC: 1 クラスなら区間なし", mhd.delta_auc(np.ones(m), pm, pf, unit, np.random.default_rng(5), 20)["ci"] is None)
    cal = {"ci": {"intercept": (-0.2, 0.2), "slope": (0.8, 1.5)}}
    check("E3 床の上（下端 > 0）と較正の内側で昇格", mhd.promote(cal, True, {"ci": (0.02, 0.2)}) == ("promote", None))
    check("E3 ΔAUC の区間が 0 を含めば判定不能", mhd.promote(cal, True, {"ci": (-0.05, 0.2)}) == (jg.UNDET, "floor"))
    check("E3 ΔAUC の区間が出なければ判定不能", mhd.promote(cal, True, {"ci": None})[0] == jg.UNDET
          and mhd.promote(cal, True, None)[0] == jg.UNDET)
    check("E3 ΔAUC の上端 < 0 は不昇格", mhd.promote(cal, True, {"ci": (-0.3, -0.01)})[0] == "not_promote")
    check("E3 E4 の門は先に当てる（床が良くても）", mhd.promote(cal, False, {"ci": (0.1, 0.2)}) == (jg.UNDET, "E4"))
    check("E3 較正の区間が無くても床に届かなければ不昇格（cross-review）",
          mhd.promote({"ci": None, "reason": "x"}, True, {"ci": (-0.3, -0.01)}) == ("not_promote", "floor")
          and mhd.promote({"ci": None, "reason": "x"}, True, {"ci": (-0.1, 0.2)}) == (jg.UNDET, "x"))
    # 負の回答の遅れは止める（終了判定の stoprule.py とそろえる・cross-review）
    tmp = tempfile.mkdtemp()
    rows, _ = synth_day(20_100, np.random.default_rng(2), 0.0, 0.0, "N")
    pt = next(o for o in rows if o["type"] == "meta")["session_start"] + 3_000_000
    for ty, extra in (("progress_label", {"progress": "progressed"}),
                      ("activity_label", {"category": "cannot_answer", "answered": False})):
        bad = dict(type=ty, probe_id="neg", recall_window_start_ms=pt - 31_000, recall_window_end_ms=pt - 1_000,
                   latency_ms=-5, t=pt, **extra)
        p = os.path.join(tmp, ty + ".ndjson")
        with open(p, "w", encoding="utf-8") as f:
            for o in rows + [{"type": "probe_assignment", "probe_id": "neg", "scheduled_ts": pt, "stratum": "random"}, bad]:
                f.write(json.dumps(o) + "\n")
        try:
            rc.read_rows(p)
            ok = False
        except ValueError:
            ok = True
        check(f"負の回答の遅れは止める（{ty}）", ok)


def t_j1_floor():
    """判断 74: S1-J1 は条件ごとの使える回答が 20 件未満なら保留すべき（SD 0 の Wilson の代えは残す）。"""
    def person(n):
        ans = [{"stratum": "random", "day": i % 5, "crossday": False, "unobserved": False, "status": "answered",
                "lat": 1000, "prog": "not_progressed", "in_C0": True, "seg": "post", "j": {"j1_silent": True}}
               for i in range(n)]
        return {"id": "J", "answers": ans}
    days = set(range(5))
    check("J1 19 件は保留すべき（全部陽性でも）", an.j_eval(person(19), days, "j1_silent", 1, "t")["label"] == "hold")
    r = an.j_eval(person(20), days, "j1_silent", 1, "t")
    check("J1 20 件なら基準で見分ける（SD 0 は Wilson で下端が出る）", r["label"] == "stuck_side" and r["n"] == 20 and r["lo"] > 0.5)


def t_readings():
    S, R_, U = jg.SUPPORT, jg.REFUTE, jg.UNDET
    check("H1 読み: 全員支持は「前期を終えた全員で支持」", jg.read_h1([S, S, S]) == jg.ALL_SUPPORT == "all_completed_support")
    check("H1 読み: 1 人でも反証は「反証した人がいる」", jg.read_h1([S, R_, S]) == jg.SOME_REFUTED == "some_person_refuted")
    check("H1 読み: それ以外は一部", jg.read_h1([S, U, S]) == jg.PARTIAL)
    check("H1 読み: 2 名未満は判定不能", jg.read_h1([S]) == U)
    check("H3 読み: 1 つでも反証", jg.read_h3([S, R_, S]) == jg.H3_CUE_FOUND)
    check("H3 読み: 3 つ全部支持", jg.read_h3([S] * 3) == S)
    check("H3 読み: それ以外は判定不能", jg.read_h3([S, U, S]) == U)
    check("H3 読みに入れる手がかりは 3 つ（フォーカスの外出は入れない・判断 76）",
          an.JUDGE_CUES == ("p_stuck", "ewma_x", "del_ratio") and "no_focus_out" not in an.JUDGE_CUES
          and an.DESCRIBE_CUES == ("no_focus_out",))


def t_seed():
    """種は SEED だけで決まる（判断 69）。CONFIG の別の値では止まる。"""
    seed = int(open(an.SEED_FILE).read().strip())
    check("種: CONFIG に無ければ SEED", an.read_seed({}) == seed)
    try:
        an.read_seed({"seed": seed + 1})
        check("種: CONFIG の別の値で止まる", False)
    except SystemExit:
        pass


def t_auc():
    M = jg.day_weights(rng(3), [30])
    day = np.repeat(np.arange(30), 4)
    y = np.array(([1] + [0] * 3) * 30)
    who = np.r_[np.zeros(60, int), np.ones(60, int)]     # 2 人（どちらにも対がある）
    r = jg.judge_auc(M, day, y, np.zeros(120), who)
    check("H3 同順位は 0.5 で支持", r["verdict"] == jg.SUPPORT and abs(r["est"] - 0.5) < 1e-12)
    r = jg.judge_auc(M, day, y, y.astype(float), who)
    check("H3 完全に分かれると反証", r["verdict"] == jg.REFUTE)
    y9 = np.zeros(120)
    y9[:9] = 1
    check("H3 陽性 9 件は下限で判定不能", jg.judge_auc(M, day, y9, np.zeros(120), who)["reason"] == "floor")
    check("AUC の同順位", jg.auc_ties([1, 0], [1.0, 1.0]) == 0.5)


def t_pool_flip_h4b():
    check("合わせるのは前期を終えた人だけ・2 名未満は None",
          jg.pool_ok([{"completed_early": True}, {"completed_early": False}]) is None)
    check("2 名なら合わせる", len(jg.pool_ok([{"completed_early": True}] * 2 + [{"completed_early": False}])) == 2)
    check("両端で変われば判定不能", jg.combine_flip(jg.SUPPORT, [jg.SUPPORT, jg.UNDET]) == jg.UNDET)
    check("両端で同じならそのまま", jg.combine_flip(jg.REFUTE, [jg.REFUTE, jg.REFUTE]) == jg.REFUTE)
    r = np.random.default_rng(5)
    x = r.normal(0, 1, 400)
    check("H4b 独立で長い列は通る", jg.rho1_fisher(x[:-1], x[1:])["pass"])
    z = np.cumsum(r.normal(0, 1, 60))
    check("H4b 強い相関は通らない", not jg.rho1_fisher(z[:-1], z[1:])["pass"])
    check("A7 の基準", jg.a7_triggered({"tod": [("a", 0.9, 25), ("b", 0.65, 30), ("c", 0.1, 5)]}) == ["tod"]
          and jg.a7_triggered({"tod": [("a", 0.9, 25), ("b", 0.75, 30)]}) == [])


def t_a7_half():
    """S1-A7 の層に前期の前半・後半（判断 69）。"""
    check("A7 前半", an.early_half(10, 10, 30) == "first" and an.early_half(24, 10, 30) == "first")
    check("A7 後半（ちょうど半分から）", an.early_half(25, 10, 30) == "second")
    check("A7 の層は 4 つ", "half" in an.A7_LAYERS)


# ---------------------------------------------------------------- 停滞・カード・E1
def base_keys():
    return [[i * 1000, "alphabetic"] for i in range(200)]


def t_episodes():
    cd = ep.cd
    ks = base_keys() + [[400_000, "alphabetic"]] + [[700_000 + i * 1000, "alphabetic"] for i in range(40)]
    r = ep.stalls(cd.synth(ks), [])
    e1 = r["E1"]["C0"]
    check("E2 は 1 文字で 2 つに割れる", len(r["E2"]["C0"]) == 2)
    check("E1 は 1 文字では閉じない", len(e1) == 1 and e1[0]["n_inner"] == 1 and e1[0]["end"] == 700_000)
    ks2 = base_keys() + [[400_000 + i * 1000, "alphabetic"] for i in range(40)] + [[800_000, "alphabetic"]]
    r = ep.stalls(cd.synth(ks2), [])
    check("E1 は持続した再開で閉じる", len(r["E1"]["C0"]) == 2 and r["E1"]["C0"][0]["end"] == 400_000)
    r = ep.stalls(cd.synth(base_keys() + [[600_000, "alphabetic"]], intervals=((0, 500_000),)), [])
    check("E1 は区間の終わりで打ち切り", r["E1"]["C0"][0]["censored"] and r["E1"]["C0"][0]["end"] == 500_000)
    # カード: 300 秒に表示・303 秒に閉じる。区間の中の数字の押下（302 秒）と閉じた 1 秒後（304 秒）を落とす
    ks3 = base_keys() + [[302_000, "numeric"], [304_000, "numeric"], [700_000, "alphabetic"]]
    r = ep.stalls(cd.synth(ks3), [(300_000, 303_000)])
    check("カードの区間の押下を落とす（閉じた 2 秒後まで）", r["dropped"]["keys"] == 2)
    st = r["E2"]["C0"]
    check("表示をまたいだ停滞はそのまま続く", len(st) == 1 and st[0]["crossed"] and st[0]["end"] == 700_000)
    check("表示の前 10 秒に押下が無ければ印なし", not st[0]["pre_display_hand"])
    # 判断 69: 落とすのは [閉じた − 5 秒, 閉じた + 2 秒] だけ。開いたまま打った押下（閉じる 20 秒前）は残す
    ks6 = base_keys() + [[310_000, "alphabetic"], [327_000, "numeric"], [700_000, "alphabetic"]]
    r = ep.stalls(cd.synth(ks6), [(300_000, 330_000)])
    check("カードを開いたままの押下は残す（閉じる 5 秒前より前）", r["dropped"]["keys"] == 1)
    check("落とす区間は閉じた − 5 秒から", ep.card_spans([(300_000, 330_000)]) == [(325_000, 332_000)])
    check("表示より前には広げない", ep.card_spans([(300_000, 302_000)]) == [(300_000, 304_000)])
    check("閉じた時刻の無いカードは落とさない", ep.card_spans([(300_000, None)]) == [])
    ks4 = base_keys() + [[295_000, "shift"], [700_000, "alphabetic"]]
    r = ep.stalls(cd.synth(ks4), [(300_000, 303_000)])
    check("表示の直前まで手が動いていた印", any(s["pre_display_hand"] for s in r["E2"]["C0"]))
    # カードを出している間に始まった停滞（s がカードの区間の中）でも、表示の前 10 秒の押下で印が付く
    ks5 = base_keys() + [[t, "alphabetic"] for t in range(240_000, 300_000, 1000)] + [[700_000, "alphabetic"]]
    r = ep.stalls(cd.synth(ks5), [(300_000, 400_000)])
    st5 = [s for s in r["E2"]["C0"] if s["s"] > 300_000]
    check("カードの間に始まった停滞にも印", len(st5) == 1 and st5[0]["crossed"] and st5[0]["pre_display_hand"])
    check("型: 手の操作あり", r["E2"]["C0"][0]["type"] in ("hand", "silent"))


def t_segment():
    """S1-B1 の段（判断 69）: 半分以上の段。どの段も半分に届かなければ mixed。"""
    seg, mixed = rc.segment({"s": 0, "o": 12, "end": 22}, 0, 30)
    check("段: どれも半分に届かなければ mixed", seg == "mixed" and mixed)
    seg, _ = rc.segment({"s": 0, "o": 15, "end": 100}, 0, 30)
    check("段: ちょうど半分ずつは mixed", seg == "mixed")
    seg, _ = rc.segment({"s": 0, "o": 10, "end": 100}, 0, 30)
    check("段: 半分以上は post", seg == "post")


def t_records_parts():
    check("日の切れ目は現地 4:00", rc.local_day(3 * 3_600_000, 0) == rc.local_day(-1, 0)
          and rc.local_day(4 * 3_600_000, 0) == 0)
    check("S1-B1 過半（ちょうど半分は中）", rc.in_stall([(15, 100)], 0, 30) and not rc.in_stall([(16, 100)], 0, 30))
    check("S1-B1 終わりの点では数えない", not rc.in_stall([(25, 100)], 0, 30))
    check("丸ごと", rc.in_stall([(0, 30)], 0, 30, "contain") and not rc.in_stall([(1, 30)], 0, 30, "contain"))
    seg, mixed = rc.segment({"s": 0, "o": 20, "end": 100}, 10, 40)
    check("段は過半で post・混在の印", seg == "post" and mixed)


def t_fit():
    r = np.random.default_rng(7)
    X = r.normal(0, 1, (80, 3))
    y = (r.random(80) < 1 / (1 + np.exp(-(X[:, 0] - 0.5)))).astype(float)
    b, conv = mhd.fit_logistic(X, y)
    Xp = np.vstack([X, np.zeros((2, 3))])
    yp = np.concatenate([y, [1, 0]])
    wp = np.concatenate([np.ones(80), [0.5, 0.5]])
    p = 1 / (1 + np.exp(-(np.hstack([np.ones((82, 1)), Xp]) @ b)))
    g = np.hstack([np.ones((82, 1)), Xp]).T @ (wp * (yp - p))
    g[1:] -= mhd.LAM * b[1:]
    check("E8 罰は和の対数尤度に λ/2‖β‖²（勾配 0）", conv and np.max(np.abs(g)) < 1e-6)
    b1, _ = mhd.fit_logistic(np.zeros((10, 1)), np.ones(10))
    check("疑似の観測で切片が有限", np.isfinite(b1).all())
    tr, ev = mhd.split_days(set(range(10)))
    check("S1-E2 0.6", tr == set(range(6)) and ev == set(range(6, 10)))
    tr, ev = mhd.split_days(set(range(10)), block_starts=[0, 7])
    check("S1-D4 境目をブロックへ", tr == set(range(7)) and ev == {7, 8, 9})
    good = {"ci": (0.05, 0.2)}
    check("E3 範囲の内側と床の上は昇格", mhd.promote({"ci": {"intercept": (-0.2, 0.2), "slope": (0.8, 1.5)}}, True, good)[0] == "promote")
    check("E3 傾きが丸ごと外は不昇格", mhd.promote({"ci": {"intercept": (-0.2, 0.2), "slope": (2.1, 3)}}, True, good)[0] == "not_promote")
    check("E3 E4 に届かなければ判定不能", mhd.promote({"ci": {"intercept": (0, 0), "slope": (1, 1)}}, False, good) == (jg.UNDET, "E4"))


# ---------------------------------------------------------------- 合成の記録で通しの検査
def synth_day(day, rng_, stuck_c1, stuck_c2, pid0, debug_probe=False):
    """1 日の記録（行の列）。打つ 60 秒・止まる 240 秒を 8 回。止まりは交互に沈黙（C1 型）とポインタ（C2 型）。"""
    base = (day * 86_400 + 4 * 3600 + 5 * 3600) * 1000
    rows = [{"type": "meta", "session_start": base, "s1_mode": True}]
    t = base
    keys = []
    # 押下の間の 99% 点が止まり（8 回）の長い間に届かないよう、押下を多くする（θ が短いまま）
    for i in range(1000):
        keys.append(t + i * 300)
    t += 300_000
    probes = []
    for j in range(8):
        for i in range(100):
            keys.append(t + i * 600)
        t += 60_000
        kind = "C1" if j % 2 == 0 else "C2"
        stall_start = t
        if kind == "C2":
            for k in range(0, 240_000, 5000):
                rows.append({"type": "pointer_bin", "t": t + k, "moved": 1, "buttons": 0, "wheel": 0})
        pt = stall_start + 150_000
        probes.append((pt, kind))
        t += 240_000
    for k in keys:
        rows.append({"type": "key", "t": k, "press": True, "category": "alphabetic"})
    for i in range((t - base) // 10_000):
        rows.append({"type": "feat", "t": base + i * 10_000, "p_stuck": float(rng_.random()), "ewma_x": float(rng_.random())})
    for n, (pt, kind) in enumerate(probes):
        pid = f"p{pid0}_{n}"
        p = stuck_c2 if kind == "C2" else stuck_c1
        prog = "not_progressed" if rng_.random() < p else rng_.choice(["progressed", "slightly", "away_from_task"])
        rows.append({"type": "probe_assignment", "probe_id": pid, "scheduled_ts": pt, "stratum": "random"})
        # 手応えのカード（ADR-058 D2）: progress_label と、q が null の answered な realtime_label
        rows.append({"type": "progress_label", "probe_id": pid, "progress": str(prog),
                     "recall_window_start_ms": pt - 31_000, "recall_window_end_ms": pt - 1_000, "latency_ms": 4000,
                     "t": pt + 4000})
        rows.append({"type": "realtime_label", "probe_id": pid, "ts": pt + 4000, "answered": True,
                     "q1_friction": None, "q2_progress": None})
        rows.append({"type": "key", "t": pt + 3000, "press": True, "category": "numeric"})
    rows.append({"type": "day_question", "t": t - 1000, "target_day": day, "answered": True, "delayed": False,
                 "motivation": int(rng_.integers(1, 6))})
    rows.sort(key=lambda o: o.get("t", o.get("scheduled_ts", o.get("session_start", 0))))
    return rows, (base, t)


def mock_mid(path):
    """gse-replay の代わり: 記録の key・pointer_bin・focus から中間を作り、onsets は同じ検出器で出す（自己検査が通る）。"""
    keys, ptr, focus, lo, hi = [], [], [], None, None
    for line in open(path, encoding="utf-8"):
        o = json.loads(line)
        tt = o.get("t")
        if isinstance(tt, int):
            lo = tt if lo is None else min(lo, tt)
            hi = tt if hi is None else max(hi, tt)
        if o.get("type") == "key" and o.get("press"):
            keys.append([o["t"], o["category"]])
        elif o.get("type") == "pointer_bin":
            ptr.append([o["t"], 1, 0, 0])
        elif o.get("type") == "focus_transition":
            focus.append(o["t"])
    mid = ep.cd.synth(sorted(keys), pointer=[p[0] for p in ptr], focus=focus, intervals=((lo, hi),))
    dy = ep.cd.Day(mid)
    mid["onsets"] = [list(x[:2]) for x in dy.c0()[0]]
    return mid


def make_person(tmp, name, days, stuck_c1, stuck_c2, seed, late_start=None):
    d = os.path.join(tmp, name)
    os.makedirs(d)
    r = np.random.default_rng(seed)
    for k, day in enumerate(days):
        rows, _ = synth_day(day, r, stuck_c1, stuck_c2, f"{name}{k}")
        if late_start is not None:
            rows.append({"type": "handmark_day", "t": rows[-1].get("t", 0) + 1, "day": day,
                         "assigned": "early" if day < late_start else ("late_first" if day == late_start else
                                                                        ("on" if (day - late_start) % 2 else "off")),
                         "late_start_day": late_start})
        with open(os.path.join(d, f"gse_s1_{k:03d}.ndjson"), "w") as f:
            for o in rows:
                f.write(json.dumps(o) + "\n")
    return d


def t_end_to_end():
    tmp = tempfile.mkdtemp()
    days = list(range(20_000, 20_030))
    people = []
    for i, (c1, c2) in enumerate(((0.0, 0.0), (0.0, 0.0), (0.0, 0.0))):
        d = make_person(tmp, f"P{i}", days, c1, c2, 10 + i, late_start=20_020)
        P = rc.build_person(sorted(os.path.join(d, n) for n in os.listdir(d)), 0, mock_mid)
        P.update(id=f"P{i}", off=0, completed_early=True)
        people.append(P)
    P = people[0]
    check("通し: C0 の自己検査", P["selfcheck_bad"] == 0)
    check("通し: カードの押下を落とした", P["dropped"]["keys"] == 30 * 8)
    nin = {k: sum(1 for x in P["answers"] if x["in_" + k]) for k in an.KINDS}
    check("通し: 問いは C0 の中・C1 型と C2 型に分かれる", nin["C0"] == 240 and nin["C1"] == 120 and nin["C2"] == 120)
    h1 = an.h1_person(P, 1)
    check("通し: 詰まり 0 件の H1 は支持", h1["verdict"] == jg.SUPPORT and h1["n"] == 160)
    h2 = an.h2_pooled(people, 1)
    check("通し: 詰まり 0 件の H2 は下限で判定不能", h2["verdict"] == jg.UNDET and h2["reason"] == "floor")
    # C2 の詰まりが多い 3 名（C1 は 0.05・C2 は 0.6）→ H2 支持
    people2 = []
    for i in range(3):
        d = make_person(tmp, f"Q{i}", days, 0.05, 0.6, 20 + i, late_start=20_020)
        Q = rc.build_person(sorted(os.path.join(d, n) for n in os.listdir(d)), 0, mock_mid)
        Q.update(id=f"Q{i}", off=0, completed_early=True)
        people2.append(Q)
    h2 = an.h2_pooled(people2, 1)
    check("通し: C2 の詰まりが多ければ H2 は支持", h2["verdict"] == jg.SUPPORT)
    h3 = an.h3_pooled(people2, 1)
    check("通し: 手がかりがでたらめなら H3 の p_stuck は支持か判定不能", h3["p_stuck"]["verdict"] in (jg.SUPPORT, jg.UNDET))
    one = [dict(people2[0], completed_early=True), dict(people2[1], completed_early=False)]
    check("通し: 前期を終えた人が 1 名なら H2 は判定不能", an.h2_pooled(one, 1)["reason"] == "fewer_than_2_completed")
    # 封: 段 a の結果は見つける側の外の類に依らない
    import copy
    Pa = copy.deepcopy(people2[0])
    Pb = copy.deepcopy(people2[0])
    disc, ver = an.j_split(Pb)
    for x in Pb["answers"]:
        if x["day"] not in disc:
            x["prog"] = "not_progressed"
    for X in (Pa, Pb):
        an.seal(X, disc)
    ea = {c: an.j_eval(Pa, disc, c, 1, "find") for c in an.JCONDS}
    eb = {c: an.j_eval(Pb, disc, c, 1, "find") for c in an.JCONDS}
    check("封: 段 a は見つける側の外を読まない", ea == eb)
    check("封: 封をした申告は観測日に数える", an.observed_days(Pa, "early") == an.observed_days(people2[0], "early"))
    # 段 c の通し（コミットの確かめは飛ばす）
    A = {"J3": {}}
    for Q in people2:
        dq, _ = an.j_split(Q)
        evq = {c: an.j_eval(Q, dq, c, 1, "find") for c in an.JCONDS}
        oq = sorted(an.JCONDS, key=lambda c: (-(evq[c]["lo"] if evq[c]["lo"] is not None else -1), an.JCONDS.index(c)))
        A["J3"][Q["id"]] = {"chosen": oq[:2]}
    B = {"E7": {}, "H4b": {}}
    for Q in people2:
        hb = an.h4b(Q, 1, "E1")
        B["H4b"][Q["id"]] = hb
        tr, _ = mhd.split_days(an.observed_days(Q, "window"), an.blocks_for(Q, hb["pass"]))
        B["E7"][Q["id"]] = {"choice": an.e7_select(Q, tr)["choice"]}
    check("E7: C2 の詰まりが多ければ C2 を選ぶ", all(B["E7"][Q["id"]]["choice"] == "C2" for Q in people2))
    # 段 a の出力に割合の点推定を出さない（判断 69）
    tmpa = os.path.join(tmp, "stage_a_out.json")
    an.run({}, "a", tmpa, people=copy.deepcopy(people2))
    ja = json.load(open(tmpa))
    check("段 a は選んだ条件だけを出す", all(set(v) == {"chosen"} for v in ja["J3"].values()))
    check("段 a の選びは段 c の出し直しと同じ形", {k: v["chosen"] for k, v in ja["J3"].items()}
          == {k: v["chosen"] for k, v in A["J3"].items()})
    bad = {"J3": {k: {"chosen": list(reversed(v["chosen"]))} for k, v in A["J3"].items()}}
    try:
        an.stage_c(people2, 1, bad, B)
        check("段 c: 段 a と違う選びで止まる", False)
    except SystemExit:
        pass
    t_stage_b_output(people2)
    out = an.stage_c(people2, 1, A, B)
    check("段 c: 被覆の注記", set(out["verdicts"]["coverage_note"]) == {"H1", "H2", "H3"})
    check("段 c: H1 の読み", out["verdicts"]["H1_reading"] in (jg.REPLICATED, jg.PARTIAL, jg.NOT_REPLICATED))
    check("段 c: 試した条件を全部出す", all(len(v) == len(an.JCONDS) for v in out["J3_tried"].values()))
    check("段 c: B6 の件数の内訳（重みなし）", out["B6"]["Q0"]["stalls_with_answer"] > 0
          and sum(out["B6"]["Q0"]["count_share_first"].values()) == out["B6"]["Q0"]["stalls_with_answer"])
    check("段 c が走る", "verdicts" in out and "MhD" in out and "F3" in out)
    check("段 c: H2 の主は支持", out["verdicts"]["H2"]["verdict"] == jg.SUPPORT)
    sens = out["sensitivities"]
    check("段 c: 感度は両端・遅れの上限 2 つ・陽性の 2 つ・丸ごと（格子と判断 38 の定義は外した）",
          set(sens) == {"ends_all_positive", "ends_all_negative", "latency_2min", "latency_30s",
                        "pos_a_not_progressed_or_slightly", "pos_b_away_excluded", "contain"})
    sa, sb, m1 = sens["pos_a_not_progressed_or_slightly"], sens["pos_b_away_excluded"], out["verdicts"]["H1"]["Q0"]
    check("段 c: 感度 (a) は主より陽性が多く・(b) は分母が少ない（各感度に判定と点推定を並べる）",
          sa["H1"]["Q0"]["est"] > m1["est"] and sb["H1"]["Q0"]["n"] < m1["n"] and sb["H1"]["Q0"]["est"] >= m1["est"]
          and "verdict" in sa["H2"] and "verdict" in sa["H3"]["p_stuck"])
    a3 = out["A3"]["Q0"]
    check("段 c: A3 は手応えの 4 値と数えない回答の件数",
          set(a3["progress"]) == set(jg.PROGRESS) and sum(a3["progress"].values()) > 0
          and set(a3["uncounted"]) == {"unanswered", "no_label", "unpaired_answer", "over_cap", "old_instrument"})
    check("段 c: S1-E8 の当てはめは段 c の MhD に出る（学習の側だけで当てる）",
          "E8_fit" in out["MhD"]["Q0"] and "delta_auc" in out["MhD"]["Q0"]["floor"])
    vv = out["verdicts"]
    check("段 c: H3 の読みは 3 つの手がかり・フォーカスの外出は判定しない（AUC と区間は出す）",
          vv["H3_reading_cues"] == ["p_stuck", "ewma_x", "del_ratio"]
          and vv["H3"]["no_focus_out"]["verdict"] == an.NOT_JUDGED and "est" in vv["H3"]["no_focus_out"]
          and all(vv["H3"][c]["verdict"] != an.NOT_JUDGED for c in an.JUDGE_CUES))
    f3 = out["F3"]["Q0"]["mot"]["on_minus_off"]
    check("F3: 後期の on と off の日", f3["days_on"] == 5 and f3["days_off"] == 4)
    check("F3: 初日は差に入れない", len(out["F3"]["Q0"]["mot"]["late_first"]) == 1)
    check("E4 に届かない人は判定不能", out["MhD"]["Q0"]["verdict"] == jg.UNDET and out["MhD"]["Q0"]["reason"] == "E4")


def t_stage_b_output(people):
    """判断 74: 段 b の出力は S1-E7 の選んだ定義と H4b だけ（S1-E8 の当てはめは段 c）。"""
    import copy
    tmp = tempfile.mkdtemp()
    fake = os.path.join(tmp, "stage_a.json")
    json.dump({"J3": {}}, open(fake, "w"))
    out = os.path.join(tmp, "b.json")
    saved = an.committed
    an.committed = lambda path: ("h", "sha")
    try:
        r = an.run({}, "b", out, stage_a=fake, people=copy.deepcopy(people))
    finally:
        an.committed = saved
    check("段 b の出力は E7 の選びと H4b だけ（E8 の係数を出さない）",
          set(r) == {"stage", "people", "seed", "selfcheck_c0_mismatch_files", "stage_a", "E7", "H4b"}
          and all(set(v) == {"choice"} for v in r["E7"].values()))


def t_stage_guard():
    """段 b・c はコミットしていない前の段の結果では、計算を始める前に止まる（守る処理を差し替えて確かめる）。"""
    tmp = tempfile.mkdtemp()
    fake = os.path.join(tmp, "stage_a.json")
    json.dump({"J3": {}}, open(fake, "w"))
    out = os.path.join(tmp, "out.json")
    called = []
    saved = an.h4b
    an.h4b = lambda *a, **k: called.append(1) or {"pass": True}
    try:
        an.run({}, "b", out, stage_a=fake, people=[{"selfcheck_bad": 0, "id": "X"}])
        check("段の確かめ: コミットしていない段 a で止まる", False)
    except SystemExit:
        check("段の確かめ: 止まる前に計算しない", not called and not os.path.exists(out))
    finally:
        an.h4b = saved
    try:
        an.run({}, "c", out, stage_a=fake, people=[{"selfcheck_bad": 0, "id": "X"}])
        check("段の確かめ: 段 b の結果なしで止まる", False)
    except SystemExit:
        pass


def main():
    for f in (t_stage_guard, t_stuck_class, t_positive, t_records_progress, t_contributors, t_floor, t_j1_floor, t_ratio, t_diff, t_within_person, t_readings, t_seed, t_segment, t_a7_half, t_auc, t_pool_flip_h4b, t_episodes, t_records_parts, t_fit,
              t_end_to_end):
        try:
            f()
        except Exception as e:  # noqa: BLE001  例外も失敗として数える
            FAILS.append(f.__name__)
            print("FAIL " + f.__name__ + " (" + type(e).__name__ + ": " + str(e)[:200] + ")")
    print("SELFTEST " + ("PASS" if not FAILS else "FAIL"))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    random.seed(0)
    sys.exit(main())
