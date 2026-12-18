"""解析の script の自己検査（合成のデータ・本人の記録を使わない）。

A. 部品: 結果の量・介入の区間（行の無いカードは窓の終わりで閉じる）・S1-K2 の明示の 4 区間の欠け・
   Δ の重み・経験分布の取り出し・反転の 1 次式と総当たりの一致・τ ＝ 0 で p と一致・PAVA・日の再標本・
   S1-K6 の最中／区切り・Wilson・設定の検査・現地の日。
B. 検定の振る舞い: 合成の機会と結果に、くじと同じ 1/3 ずつの引き直しを当てる。
   効果なしで p がおよそ一様、効果ありで検出する。一定の効果で反転の区間の被覆が 0.90 以上。
C. 端から端まで（--replay-bin を渡したとき）: 合成の NDJSON を本物の gse-replay で再生し、
   記録の腕を作り、引き直しの経路（道具 1・--arm-new-card-dist）を通して検定まで回す。
   新しいカードの長さが渡した列の値で、同じ種で 2 回呼べば同じになる。

    python3 -I selftest.py [--replay-bin <gse-replay>] [--quick]
"""

from __future__ import annotations

import json
import math
import random
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analysis as A  # noqa: E402

SEC = 1000
MIN = 60 * SEC
JST = 9 * 3600
#: 2026-11-07 09:00 UTC（JST 18:00）。
T0 = 1_794_042_000_000


def cfg(**over) -> dict:
    """検査用の設定。★ 値は検査のための仮の値で、事前登録の値ではない。"""
    c = {
        "utc_offset_secs": JST,
        "window_ms": 120 * SEC,
        "stall_gap_ms": 5 * SEC,
        "work_key_categories": "all",
        "intervention_margin_ms": [0, 0],
        "incomplete_window": {"kind": "explicit", "feat_hole_ms": 60 * SEC},
        "new_card_rule": {"kind": "fixed_ms", "ms": 20 * SEC},
        "since_press_mid_ms": 30 * SEC,
        "redraws": 99,
        "alpha": 0.05,
        "delta_k1_ms": None,
        "delta_k2": None,
        "n_k": None,
        "mirror_live_bits": 2,
        "mirror_live_window_ms": 2000,
        "epsilon_r": None,
        "n_r": None,
    }
    c.update(over)
    return A.check_config(c)


FAILS: list[str] = []


def check(cond: bool, msg: str) -> None:
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


# ---------------------------------------------------------------------------
# A. 部品
# ---------------------------------------------------------------------------


def part_a() -> None:
    c = cfg()
    rec = A.Records()
    rec.feat_ts = list(range(T0, T0 + 600 * SEC, SEC))
    t = T0 + 100 * SEC
    # 窓 [t, t+120s): 押下 t+2s, t+3s, t+20s（間 17s）, t+21s … 最後 t+100s → 端まで 20s
    rec.presses = [(t + x * SEC, "alphabetic") for x in (2, 3, 20, 21, 100)]
    out = A.Outcomes(rec, c)
    y = out.of(t)
    # 間隔: 2,1,17,79,20 → g=5s 以上は 17+79+20 = 116s
    check(y["stall_ms"] == 116 * SEC, f"止まりの総長 {y['stall_ms']}")
    check(y["first_press_ms"] == 2 * SEC, "最初の作業の打鍵まで")
    check(y["bookmark"] == 0, "しおりなし")
    # しおり（窓の中・窓の外）
    rec2 = A.Records(feat_ts=rec.feat_ts, presses=rec.presses,
                     shiori=[(t + 130 * SEC, True)])
    check(A.Outcomes(rec2, c).of(t)["bookmark"] == 0, "窓の外のしおりは数えない")
    rec2.shiori = [(t + 119 * SEC, True)]
    check(A.Outcomes(rec2, c).of(t)["bookmark"] == 1, "窓の中のしおり")
    rec2.shiori = [(t + 10 * SEC, False)]
    check(A.Outcomes(rec2, c).of(t)["bookmark"] == 0, "戻しただけは数えない")
    # 押下の無い窓は L で打ち切る
    check(A.Outcomes(rec, c).of(T0 + 300 * SEC)["first_press_ms"] == 120 * SEC, "押下の無い窓")
    check(A.Outcomes(rec, c).of(T0 + 300 * SEC)["stall_ms"] == 120 * SEC, "押下の無い窓の止まり")
    # 介入の区間: (a) のカード [t+19s, t+22s] の押下は作業の打鍵に数えない
    rec3 = A.Records(feat_ts=rec.feat_ts, presses=rec.presses)
    rec3.arms = [{"t": t + 19 * SEC, "scheduled_ts": t, "stratum": "random", "arm": "ask",
                  "probe_id": "P1", "_file": 0}]
    rec3.label_ts = {"P1": t + 22 * SEC}
    y3 = A.Outcomes(rec3, c).of(t)
    # 押下 2,3,100 が残る → 間隔 2,1,97,20 → 97+20 = 117s
    check(y3["stall_ms"] == 117 * SEC, f"カードの中の押下を除く {y3['stall_ms']}")
    # しおりのメモの欄の区間も同じく除く（shiori_memo の open_ts〜t・条件 16）
    recmemo = A.Records(feat_ts=rec.feat_ts, presses=rec.presses, memo=[(t + 19 * SEC, t + 22 * SEC)])
    ymemo = A.Outcomes(recmemo, c).of(t)
    check(ymemo["stall_ms"] == 117 * SEC, f"メモの欄の中の押下を除く {ymemo['stall_ms']}")
    # 余白で前後に広げる
    y4 = A.Outcomes(rec3, cfg(intervention_margin_ms=[17 * SEC, 0])).of(t)
    check(y4["first_press_ms"] == 100 * SEC, "余白の前")
    # 感度: 窓に重なる介入の区間（3 秒）と、それを除いて数え直した止まり（97 − 3 ＋ 20 = 114 秒）
    y3s = A.Outcomes(rec3, c).of(t)
    check(y3s["intervention_overlap_ms"] == 3 * SEC
          and y3s["stall_excl_intervention_ms"] == 114 * SEC, f"感度の量 {y3s}")
    # 閉じた行の無いカードは、次の一時停止の始まりか、ファイルの終わりで閉じる（果てまで延ばさない）
    rec3.label_ts = {}
    rec3.file_bounds = [(T0, T0 + 600 * SEC)]
    rec3.pause_on = [t + 60 * SEC]
    y = A.Outcomes(rec3, c).of(t)
    check(y["first_press_ms"] == 2 * SEC and y["stall_ms"] == 117 * SEC, "閉じた行の無いカード（一時停止で閉じる）")
    rec3.presses = [*rec.presses, (T0 + 400 * SEC, "alphabetic")]
    check(A.Outcomes(rec3, c).of(T0 + 390 * SEC)["first_press_ms"] == 10 * SEC,
          "一時停止の後の打鍵は作業の打鍵に数える")
    rec3.pause_on = []
    o = A.Outcomes(rec3, c)
    # ★ 窓の終わり（scheduled_ts ＋ L ＝ t ＋ 120 秒）で閉じる（判断 2）。窓の後の打鍵は作業に数える
    check(o.of(t)["first_press_ms"] == 2 * SEC and o.of(T0 + 390 * SEC)["first_press_ms"] == 10 * SEC,
          "一時停止が無ければ、その機会の窓の終わりで閉じる（ファイルの終わりまで延ばさない）")
    check(any(a == t + 19 * SEC and b == t + 120 * SEC for a, b in o.spans),
          f"行の無いカードの区間は [t, scheduled_ts ＋ L] {o.spans}")
    rec3.file_bounds = [(T0, t + 50 * SEC), (t + 300 * SEC, T0 + 600 * SEC)]
    check(any(a == t + 19 * SEC and b == t + 50 * SEC for a, b in A.Outcomes(rec3, c).spans),
          "ファイルの終わりが窓の終わりより早ければファイルの終わりで閉じる")
    rec3.file_bounds = [(T0, T0 + 600 * SEC), (t + 40 * SEC, T0 + 700 * SEC)]
    check(any(a == t + 19 * SEC and b == t + 40 * SEC for a, b in A.Outcomes(rec3, c).spans),
          "次の記録の始まりが早ければそこで閉じる")
    # 腕の行の無いプローブ（確かめ用）も同じ規則（scheduled_ts から窓の終わりまで）
    rec3b = A.Records(feat_ts=rec.feat_ts, file_bounds=[(T0, T0 + 600 * SEC)])
    rec3b.assigned = {"Q": (t, "random", False, 0)}
    check(A.Outcomes(rec3b, c).spans == [(t, t + 120 * SEC)], "腕の行の無いプローブも窓の終わりで閉じる")
    # 作業の打鍵の集合
    rec5 = A.Records(feat_ts=rec.feat_ts, presses=[(t + 2 * SEC, "modifier"),
                                                   (t + 50 * SEC, "alphabetic")])
    y5 = A.Outcomes(rec5, cfg(work_key_categories=["alphabetic"])).of(t)
    check(y5["first_press_ms"] == 50 * SEC, "数えない category")
    # S1-K2 の明示の欠け（判断 3）
    feat = [*range(T0, T0 + 200 * SEC, SEC), *range(T0 + 210 * SEC, T0 + 600 * SEC, SEC)]
    rec6 = A.Records(feat_ts=feat)
    o6 = A.Outcomes(rec6, c)
    check(o6.usable(T0 + 150 * SEC), "feat の 60 秒未満の切れ目では除かない")
    feat2 = [*range(T0, T0 + 200 * SEC, SEC), *range(T0 + 260 * SEC, T0 + 900 * SEC, SEC)]
    o7 = A.Outcomes(A.Records(feat_ts=feat2), c)
    check(o7.missing_kinds(T0 + 150 * SEC) == ["feat_hole"] and o7.usable(T0 + 260 * SEC),
          f"feat の 60 秒以上の穴 {o7.missing['feat_hole']}")
    o60 = A.Outcomes(A.Records(feat_ts=[*range(T0, T0 + 200 * SEC, SEC), *range(T0 + 259 * SEC, T0 + 900 * SEC, SEC)]), c)
    o59 = A.Outcomes(A.Records(feat_ts=[*range(T0, T0 + 200 * SEC, SEC), *range(T0 + 258 * SEC, T0 + 900 * SEC, SEC)]), c)
    check(not o60.usable(T0 + 150 * SEC) and o59.usable(T0 + 150 * SEC), "ちょうど 60 秒の差は穴・59 秒は穴でない")
    # 穴 (199 s, 260 s) は開いた区間: 窓が 199 秒で終われば重ならない・260 秒から始まれば重ならない
    check(o7.usable(T0 + 79 * SEC) and not o7.usable(T0 + 79 * SEC + 1), "穴の端は開いている")
    check(o7.missing_kinds(T0 + 10 * SEC - 20 * SEC) == ["record_edge"]
          and o7.missing_kinds(T0 + 800 * SEC) == ["record_edge"], "記録の端（最初の feat の前・最後の後）")
    check(o7.usable(T0 + 899 * SEC - 120 * SEC) and not o7.usable(T0 + 899 * SEC - 120 * SEC + 1),
          "最後の feat 行で終わる窓は使える")
    rec8 = A.Records(feat_ts=list(range(T0, T0 + 900 * SEC, SEC)))
    rec8.pause_spans = A.on_off_spans([(T0 + 300 * SEC, True), (T0 + 310 * SEC, False)], T0 + 900 * SEC)
    rec8.hook_dead_spans = A.on_off_spans([(T0 + 600 * SEC, True)], T0 + 700 * SEC)
    o8 = A.Outcomes(rec8, c)
    check(o8.missing_kinds(T0 + 250 * SEC) == ["pause"] and o8.usable(T0 + 310 * SEC + 1)
          and o8.usable(T0 + 180 * SEC - 1), f"一時停止の区間 {rec8.pause_spans}")
    check(o8.missing_kinds(T0 + 650 * SEC) == ["hook_dead"] and o8.usable(T0 + 701 * SEC)
          and not o8.usable(T0 + 700 * SEC), f"フックの停止の区間 {rec8.hook_dead_spans}")
    check(A.on_off_spans([(5, True), (7, True), (9, False), (12, False)], 99) == [(5, 10)],
          "始まりの重ねは最初を採る")
    check(A.Outcomes(A.Records(), c).missing_kinds(T0) == ["record_edge"], "feat の無い記録は全部欠け")
    # 除いた数を区間の種類と腕ごとに数える
    rec9 = A.Records(feat_ts=feat2)
    rec9.arms = [{"t": T0 + 150 * SEC, "scheduled_ts": T0 + 150 * SEC, "stratum": "random", "arm": "ask",
                  "probe_id": None, "_file": 0},
                 {"t": T0 + 300 * SEC, "scheduled_ts": T0 + 300 * SEC, "stratum": "random", "arm": "none",
                  "probe_id": None, "_file": 0}]
    r9 = A.section_k(rec9, c, None)
    check(r9["excluded_incomplete_window_by_arm"] == {"ask": 1}
          and r9["excluded_by_missing_kind_and_arm"] == {"feat_hole": {"ask": 1}},
          f"欠けの数え {r9['excluded_by_missing_kind_and_arm']}")
    # Δ の重み
    units = [("on", "ask", 10.0), ("on", "none", 4.0), ("on", "none", 6.0),
             ("off", "ask", 1.0), ("off", "none", 0.0), ("pre", "ask", 100.0)]
    d = A.weighted_delta(units, "ask")
    want = 3 / 5 * (10 - 5) + 2 / 5 * (1 - 0)
    check(abs(d["delta"] - want) < 1e-12 and d["dropped_strata"] == ["pre"], f"Δ の重み {d}")
    check(A.weighted_delta([("on", "none", 1.0)], "ask")["delta"] is None, "腕の無い Δ")
    # p
    check(A.p_two_sided(2.0, [0.0, 1.0, -3.0, 2.0]) == 3 / 5, "両側の p")
    check(A.p_two_sided(2.0, [0.0, None, 1.0]) is None, "定まらない引き直しがあれば p を出さない")
    # Wilson（草案 S1-R2 の見込み: 25/34 でおよそ [0.57, 0.85]）
    lo, hi = A.wilson(25, 34)
    check(round(lo, 2) == 0.57 and round(hi, 2) == 0.85, f"Wilson {lo:.3f} {hi:.3f}")
    check(A.wilson(0, 0) is None, "Wilson の 0 件")
    # 鏡
    recm = A.Records()
    recm.mirror = [
        {"bits": 2, "window_ms": 2000, "correct": True, "skipped": False, "t": T0},
        {"bits": 2, "window_ms": 2000, "correct": False, "skipped": False, "t": T0},
        {"bits": 0, "window_ms": 500, "correct": True, "skipped": False},
        {"bits": 2, "window_ms": 2000, "correct": None, "skipped": False},
        {"bits": 4, "window_ms": 500, "correct": None, "skipped": True},
    ]
    r = A.section_r(recm, c)
    check(r["live"]["n"] == 2 and r["live"]["correct"] == 1 and r["skipped"] == 1
          and r["not_chosen"] == 1 and r["anchor_b0"]["n"] == 1, f"鏡の数え {r['live']}")
    check(r["judgement"].startswith("判定しない"), "空欄なら判定しない")
    # 設定: 既定値を持たない
    for bad in ({k: v for k, v in cfg().items() if k != "window_ms"},
                {**cfg(), "window_ms": None}, {**cfg(), "stall_gap_ms": 0},
                {**cfg(), "work_key_categories": ["letters"]},
                {**cfg(), "new_card_rule": {"kind": "fixed_ms"}},
                {**cfg(), "new_card_rule": {"kind": "median_open"}},
                {**cfg(), "new_card_rule": {"kind": "empirical_random", "ms": 1}},
                {**cfg(), "incomplete_window": "exclude"},
                {**cfg(), "incomplete_window": {"kind": "explicit", "feat_hole_ms": 0}},
                {**cfg(), "incomplete_window": {"kind": "explicit"}},
                {**cfg(), "hole_gap_ms": 2000},
                {k: v for k, v in cfg().items() if k != "since_press_mid_ms"},
                {**cfg(), "since_press_mid_ms": -1}, {**cfg(), "window_ms": 120_500},
                {**cfg(), "surprise": 1}):
        try:
            A.check_config(bad)
            check(False, f"設定の検査をすり抜けた: {sorted(set(bad) ^ set(cfg()))}")
        except SystemExit:
            pass
    check(True, "設定の検査（欠け・null・0・知らない値・余分なキー・消したキー hole_gap_ms と median_open）")
    check(A.check_config(cfg(new_card_rule={"kind": "empirical_random"}))["new_card_rule"]["kind"]
          == "empirical_random", "経験分布の規則は通る")
    # 現地の日（4:00 区切り・eh3::local_day と同じ）
    jst_0359 = 1_796_324_340_000  # 2026-12-04 03:59 JST
    check(A.local_day(jst_0359 + MIN, JST) - A.local_day(jst_0359, JST) == 1, "現地の 4:00 区切り")
    # 新しい (a) のカードの長さの経験分布（S1-K5・判断 5）
    recn = A.Records()
    recn.arms = [{"t": 100, "arm": "ask", "probe_id": p, "stratum": "random"} for p in ("a", "b", "c", "d")]
    recn.arms += [{"t": 100, "arm": "ask", "probe_id": "e", "stratum": "low_operation_end"},
                  {"t": 100, "arm": "invite", "probe_id": "f", "stratum": "random"},
                  {"t": 100, "arm": "ask", "probe_id": "g", "stratum": "random"},
                  {"t": 100, "arm": "ask", "probe_id": "h", "stratum": "random"}]
    recn.label_ts = {"a": 110, "b": 130, "c": 120, "d": 140, "e": 999, "f": 999, "h": 90}
    check(A.empirical_lengths(recn) == [10, 20, 30, 40],
          f"経験分布は無作為の層の (a) の閉じたカードだけ（層化・(b)・行なし・負を除く） {A.empirical_lengths(recn)}")
    recn.label_skip = {"d": "superseded"}
    check(A.empirical_lengths(recn) == [10, 20, 30], "差し替えで閉じたカードを除く")
    recn.label_skip = {"d": "ended"}
    check(A.empirical_lengths(recn) == [10, 20, 30], "終了・一時停止で下ろしたカードを除く")
    recn.label_skip = {"d": "expired"}
    check(A.empirical_lengths(recn) == [10, 20, 30, 40], "期限で下ろしたカードは入れる（対照）")
    with tempfile.TemporaryDirectory() as wd:
        args, dist = A.card_args(recn, {"kind": "empirical_random"}, wd)
        f = Path(args[1])
        check(args[0] == "--arm-new-card-dist" and json.loads(f.read_text()) == dist
              and (f.stat().st_mode & 0o777) == 0o600, "経験分布を 0600 の一時ファイルに書いて渡す")
        try:
            A.card_args(A.Records(), {"kind": "empirical_random"}, wd)
            check(False, "空の経験分布を止めない")
        except SystemExit:
            check(True, "空の経験分布は止める")
        check(A.card_args(recn, {"kind": "fixed_ms", "ms": 7}, wd) == (["--arm-new-card-ms", "7"], None),
              "固定の規則")
    # 元の鍵の再生が記録の腕を再現しなければ、p があっても判定しない
    fake = {"usable_by_day_kind_and_arm": {"none": {"ask": 500, "invite": 500, "none": 500}},
            "arms_reproduced": False,
            "comparisons": {"ask": {"stall_ms": {"delta": 9.0, "p": 0.001}},
                            "invite": {"bookmark": {"delta": 0.3, "p": 0.001}}}}
    cj = cfg(n_k=10, delta_k1_ms=1000, delta_k2=0.1)
    check(all(v.startswith("判定不能（元の鍵") for v in A.judge_k(fake, cj).values()),
          "再現しない記録は判定不能")
    fake["arms_reproduced"] = True
    check(A.judge_k(fake, cj)["ask"].startswith("あり"), "再現する記録は判定する（対照）")
    del fake["arms_reproduced"]
    check(A.judge_k(fake, cj)["ask"].startswith("判定不能（元の鍵"), "再現の印が無ければ判定しない")
    # 再現しないなら p そのものを出さない
    rng0 = random.Random(3)
    recs = synth(rng0, 60, 0, 0.1)
    rk = A.section_k(recs, c, iid_draws(recs, rng0, 9), arms_reproduced=False)
    check(all("p" not in e for comp in rk["comparisons"].values() for e in comp.values()),
          "再現しない記録には p を出さない")
    # 入力の契約: session_start の無い記録・時間の重なる記録・ID の有無が混ざった記録は止める
    with tempfile.TemporaryDirectory() as td:
        def w(name: str, rows: list) -> str:
            f = Path(td) / name
            f.write_text("".join(json.dumps(r) + "\n" for r in rows))
            return str(f)
        a1 = w("a1.ndjson", [{"type": "meta", "session_start": T0, "o1_install_id": "aaaa"},
                             {"type": "feat", "t": T0 + 10 * SEC}])
        no_start = w("ns.ndjson", [{"type": "feat", "t": T0 + 20 * SEC}])
        later_noid = w("b.ndjson", [{"type": "meta", "session_start": T0 + 100 * SEC}])
        # ローテートの数 ms の重なり（前の記録の session_end が次の始まりより少し後）は受ける
        r1 = w("r1.ndjson", [{"type": "meta", "session_start": T0 + 200 * SEC, "o1_install_id": "aaaa"},
                             {"type": "meta", "session_end": T0 + 300 * SEC + 40}])
        r2 = w("r2.ndjson", [{"type": "meta", "session_start": T0 + 300 * SEC, "o1_install_id": "aaaa"}])
        check(A.analyze([r1, r2], c, None, 1)["install_id_checked"] is True, "ローテートの数 ms の重なりは受ける")
        # 記録のファイルの間（終了から起動まで）は差の長さによらず記録の端（2026-12-11 の研究者の選択）
        e1 = w("e1.ndjson", [{"type": "meta", "session_start": T0, "o1_install_id": "aaaa"},
                             *[{"type": "feat", "t": T0 + x * SEC} for x in range(0, 400)]])
        e2 = w("e2.ndjson", [{"type": "meta", "session_start": T0 + 430 * SEC, "o1_install_id": "aaaa"},
                             *[{"type": "feat", "t": T0 + x * SEC} for x in range(439, 900)]])
        oe = A.Outcomes(A.read_records([e1, e2]), c)
        check(oe.missing_kinds(T0 + 300 * SEC) == ["record_edge"] and oe.usable(T0 + 279 * SEC)
              and oe.usable(T0 + 439 * SEC) and not oe.missing["feat_hole"],
              f"40 秒のファイルの切れ目は記録の端 {oe.missing['record_edge']}")
        # shiori_memo の行を読んで区間にする
        rm = w("rm.ndjson", [{"type": "meta", "session_start": T0, "o1_install_id": "aaaa"},
                             {"type": "shiori_memo", "t": T0 + 40 * SEC, "open_ts": T0 + 10 * SEC,
                              "closed_by": "enter"}])
        recr = A.read_records([rm])
        check(recr.memo == [(T0 + 10 * SEC, T0 + 40 * SEC)]
              and (T0 + 10 * SEC, T0 + 40 * SEC) in A.intervention_spans(recr, [0, 0], 120 * SEC),
              "shiori_memo の行を介入の区間に読む")
        for files, what in (([a1, no_start], "session_start の無い記録"),
                            ([a1, a1], "同じ記録の二重"),
                            ([a1, later_noid], "ID のある記録と無い記録の混ざり")):
            try:
                A.analyze(files, c, None, 1)
                check(False, f"{what}を止めない")
            except SystemExit:
                check(True, f"{what}は止める")
        check(A.analyze([later_noid], c, None, 1)["install_id_checked"] is False, "ID の無い記録は確かめていないと出す")
    # 2 人分の記録は止める
    with tempfile.TemporaryDirectory() as td:
        fs = []
        for i, iid in enumerate(("aaaa", "bbbb")):
            f = Path(td) / f"{i}.ndjson"
            f.write_text(json.dumps({"type": "meta", "session_start": T0 + i, "o1_install_id": iid}) + "\n")
            fs.append(str(f))
        try:
            A.analyze(fs, c, None, 1)
            check(False, "2 人分の記録を止めない")
        except SystemExit:
            check(True, "2 人分の記録は止める")
    part_a_inference(c)


def unit_set(rng: random.Random, n: int, tau_ms: float, arms: list[str] | None = None) -> list:
    """合成の機会（日の種類 3 つ・日ごとに 10 機会）。y ＝ y0 ＋ τ·[腕が ask]。units の形 (種類, 腕, 結果, 時刻)。"""
    out = []
    for i in range(n):
        ts = T0 + (i // 10) * 86_400_000 + (i % 10) * 7 * MIN
        kind = ("pre", "on", "off")[(i // 10) % 3]
        arm = arms[i] if arms is not None else rng.choice(["ask", "invite", "none"])
        y0 = rng.uniform(0, 60 * SEC) + (20 * SEC if kind == "on" else 0)
        y = y0 + (tau_ms if arm == "ask" else 0.0)
        out.append((kind, arm, {o: (y if o == "stall_ms" else y0) for o in A.OUTCOMES}, ts, y0))
    return out


def part_a_inference(c: dict) -> None:
    """反転の区間・日の再標本・PAVA・S1-K6 の部品。"""
    rng = random.Random(11)
    base = unit_set(rng, 90, 15 * SEC)
    obs = [u[:4] for u in base]
    rmap = {u[3]: u[1] for u in base}
    draws = []
    # ★ 引き直しは 99 回（19 回だと p の最小が 0.05 で、α ＝ 0.05 では全点が受け入れられ区間の検査が空振りする・
    #   /cross-review の Codex）
    for _ in range(99):
        d = []
        for kind, _a, y, ts, _y0 in base:
            d.append((kind, rng.choice(["ask", "invite", "none"]), y, ts))
        draws.append(d)
    e = A.compare(obs, draws, rmap, "ask", "stall_ms", c, "t")
    # τ ＝ 0 で今の p と一致
    dys = A.null_deltas(draws, "ask", "stall_ms")
    drs = [A.weighted_delta([(s, a, 1.0 if rmap[ts] == "ask" else 0.0) for s, a, _, ts in d], "ask")["delta"]
           for d in draws]
    check(A.p_tau(0.0, e["delta"], 1.0, dys, drs) == e["p"] == A.p_two_sided(e["delta"], dys),
          f"τ ＝ 0 の反転の p が今の p と一致 {e['p']}")
    # 1 次式 ＝ 総当たり（y0 ＝ y − τ r を作って Δ を数え直す）
    ok = True
    for tau in (-30 * SEC, -1 * SEC, 0.0, 7 * SEC, 15 * SEC, 44 * SEC):
        def adj(units):
            return [(s, a, y["stall_ms"] - tau * (1.0 if rmap[ts] == "ask" else 0.0)) for s, a, y, ts in units]
        t_obs = A.weighted_delta(adj(obs), "ask")["delta"]
        brute = (1 + sum(1 for d in draws if abs(A.weighted_delta(adj(d), "ask")["delta"])
                         >= abs(t_obs) - 1e-9 * max(1.0, abs(t_obs)))) / (1 + len(draws))
        ok &= abs(brute - A.p_tau(tau, e["delta"], 1.0, dys, drs)) < 1e-12
    check(ok, "反転の 1 次式が総当たり（y0 を作って数え直す）と一致")
    iv = e["interval"]
    check(iv["lo"] is not None and iv["lo"] <= e["delta"] <= iv["hi"] and iv["grid"][0] == -120 * SEC
          and iv["grid"][2] == SEC and iv["lo"] > -120 * SEC and iv["hi"] < 120 * SEC
          and not iv["at_grid_edge"], f"反転の区間は点推定を含み格子より狭い・格子は −L〜＋L を 1 秒おき {iv}")
    # compare の中の D_r（層で絞った記録の腕の写像から作る）を通した区間が、総当たりの区間と一致する
    acc = []
    for tau in A.tau_grid("stall_ms", c["window_ms"]):
        def adj2(units):
            return [(s, a, y["stall_ms"] - tau * (1.0 if rmap[ts] == "ask" else 0.0)) for s, a, y, ts in units]
        t_obs = A.weighted_delta(adj2(obs), "ask")["delta"]
        cnt = sum(1 for d in draws if abs(A.weighted_delta(adj2(d), "ask")["delta"])
                  >= abs(t_obs) - 1e-9 * max(1.0, abs(t_obs)))
        if (1 + cnt) / (1 + len(draws)) >= c["alpha"]:
            acc.append(tau)
    check(acc and (acc[0], acc[-1]) == (iv["lo"], iv["hi"]), f"compare の区間が総当たりの区間と一致 {acc[:1]}〜{acc[-1:]}")
    st = iv["grid"][2]
    check(iv["reported"] == [iv["lo"] - st, iv["hi"] + st], f"報告の区間は隣の格子点まで広げる {iv['reported']}")
    check(A.reported_interval({"lo": None, "hi": None}) is None, "区間が無ければ報告の区間も無い")
    # 既知の値: 格子 −2〜2（刻み 1）で p ＝ [0.5, 1, 1, 0.5, 0.5] → 受け入れ {−1, 0} → 報告 [−2, 1]
    ivk = A.invert([-2.0, -1.0, 0.0, 1.0, 2.0], -0.5, 1.0, [1.0], [0.0], 0.75)
    check((ivk["lo"], ivk["hi"]) == (-1.0, 0.0) and not ivk["at_grid_edge"]
          and A.reported_interval(ivk) == [-2.0, 1.0], f"報告の区間の既知の値 {ivk}")
    # 飛び飛びの印を計算から出す（p が [1, 0.5, 1]）
    iv3 = A.invert([0.0, 0.5, 1.0], 0.0, 1.0, [1.0], [2.0], 0.75)
    check(iv3["noncontiguous"] and iv3["accepted_points"] == 2, f"飛び飛びの印 {iv3}")
    check(A.reported_interval(iv3) is None, "飛び飛びなら報告の区間を出さない")
    eb = A.compare(obs, draws, rmap, "invite", "bookmark", c, "t")
    check(eb["interval"]["grid"] == [-1.0, 1.0, eb["interval"]["grid"][2]]
          and abs(eb["interval"]["grid"][2] - 0.01) < 1e-12, "しおりの格子は −1〜＋1 を 0.01 おき")
    check("interval" not in A.compare(obs, draws, rmap, "ask", "intervention_overlap_ms", c, "t"),
          "感度の量には反転の区間を出さない")
    # 区間の印: 受け入れた点が飛び飛び・端
    iv2 = A.invert([-2.0, -1.0, 0.0, 1.0, 2.0], 0.0, 1.0, [0.0], [0.0], 0.5)
    check(iv2["at_grid_edge"] and not iv2["noncontiguous"], f"格子の端に届いた印 {iv2}")
    check(A.reported_interval(iv2) is None, "格子の端に届いたら報告の区間を出さない")
    # 定まらない引き直しがあれば p も区間も出さない
    bad = [*draws, [u for u in draws[0] if u[1] != "ask"]]
    eb2 = A.compare(obs, bad, rmap, "ask", "stall_ms", c, "t")
    check(eb2["p"] is None and "interval" not in eb2, "定まらない引き直しがあれば区間を出さない")
    # 判定: 区間で「δ より小さい」・端と飛び飛びでは言わない
    fake = {"usable_by_day_kind_and_arm": {"none": {"ask": 500, "invite": 500, "none": 500}},
            "arms_reproduced": True,
            "comparisons": {"ask": {"stall_ms": {"delta": 1.0, "p": 0.5, "interval": {
                "lo": -2000.0, "hi": 3000.0, "noncontiguous": False, "at_grid_edge": False,
                "grid": [-120000.0, 120000.0, 1000.0]}}},
                "invite": {"bookmark": {"delta": 0.01, "p": 0.5, "interval": {
                    "lo": -0.05, "hi": 0.2, "noncontiguous": False, "at_grid_edge": False,
                    "grid": [-1.0, 1.0, 0.01]}}}}}
    cj = cfg(n_k=10, delta_k1_ms=5000, delta_k2=0.1)
    j = A.judge_k(fake, cj)
    check(j["ask"] == "δ より小さい" and j["invite"] == "判定不能", f"区間による判定 {j}")
    fake["comparisons"]["ask"]["stall_ms"]["interval"]["at_grid_edge"] = True
    check(A.judge_k(fake, cj)["ask"].startswith("判定不能（反転の区間が格子の端"), "端に届いたら言わない")
    fake["comparisons"]["ask"]["stall_ms"]["interval"].update(at_grid_edge=False, noncontiguous=True)
    check(A.judge_k(fake, cj)["ask"].startswith("判定不能（反転の区間が格子の端"), "飛び飛びなら言わない")
    fake["comparisons"]["ask"]["stall_ms"]["interval"].update(noncontiguous=False, hi=5000.0)
    check(A.judge_k(fake, cj)["ask"] == "判定不能", "区間の端が δ ちょうどなら内側と言わない")
    fake["comparisons"]["ask"]["stall_ms"]["interval"].update(hi=4000.0)
    check(A.judge_k(fake, cj)["ask"] == "判定不能",
          "隣の棄却点（上端 ＋ 1 秒）が δ に届くなら内側と言わない（格子の刻みの分を外へ広げる）")
    # 日ごとの和からの Δ は weighted_delta と同じ
    rs = random.Random(5)
    same = True
    for _ in range(50):
        sub = [rs.choice(obs) for _ in range(rs.randint(0, 40))]
        days: dict = {}
        for s_, a_, y_, ts_ in sub:
            days.setdefault(A.local_day(ts_, JST), []).append((s_, a_, y_["stall_ms"]))
        got = A.delta_of_sums([A.day_sums(v, "ask") for v in days.values()])
        want = A.weighted_delta([(s_, a_, y_["stall_ms"]) for s_, a_, y_, _ in sub], "ask")["delta"]
        same &= (got is None and want is None) or (got is not None and want is not None
                                                   and abs(got - want) < 1e-6 * max(1.0, abs(want)))
    check(same, "日ごとの和からの Δ が weighted_delta と一致（定まらないときも）")
    # 日の再標本: 決定的・日は現地の日・定まらない再標本を捨てて数える
    b1 = A.day_bootstrap(obs, "ask", "stall_ms", JST, e["delta"], "x")
    b2 = A.day_bootstrap(obs, "ask", "stall_ms", JST, e["delta"], "x")
    check(b1 == b2 and b1["days"] == 9 and b1["valid"] + b1["dropped"] == 500
          and b1["interval"][0] < e["delta"] < b1["interval"][1], f"日の再標本 {b1}")
    sd = (b1["interval"][1] - b1["interval"][0]) / 2 / A.Z95
    check(abs(sd - b1["sd"]) < 1e-9, "正規近似（点 ± 1.96 SD）")
    one = [u for u in obs if u[3] < T0 + 86_400_000 and u[1] in ("ask", "none")]
    one += [(k, "none", y, ts + 2 * 86_400_000) for k, a, y, ts in obs[:3]]
    b3 = A.day_bootstrap(one, "ask", "stall_ms", JST, 0.0, "y")
    check(b3["dropped"] > 0 and b3["valid"] + b3["dropped"] == 500,
          f"Δ の定まらない再標本は捨てて数える {b3['dropped']}")
    check(b3["interval"] is not None and b3["valid"] >= 100, "収束が下限以上なら区間を出す（対照）")
    keep = A.BOOT_MIN_VALID
    A.BOOT_MIN_VALID = b3["valid"] + 1
    try:
        b4 = A.day_bootstrap(one, "ask", "stall_ms", JST, 0.0, "y")
    finally:
        A.BOOT_MIN_VALID = keep
    check(b4["interval"] is None, "収束した再標本が下限未満なら区間を出さない")
    oneday = [u for u in obs if A.local_day(u[3], JST) == A.local_day(obs[0][3], JST)]
    b5 = A.day_bootstrap(oneday, "ask", "stall_ms", JST, 0.0, "w")
    check(b5["days"] == 1 and b5["interval"] is None, "日が 1 つなら日の再標本の区間を出さない（幅 0 を出さない）")
    # PAVA
    check(all(abs(x - y) < 1e-12 for x, y in zip(A.pava([0.5, 0.7, 0.6, 0.9], [1, 1, 1, 1]),
                                                [0.5, 0.65, 0.65, 0.9])), "PAVA（等しい重み）")
    f = A.pava([0.8, 0.5], [3, 1])
    check(abs(f[0] - 0.725) < 1e-12 and f[0] == f[1], f"PAVA（重み） {f}")
    check(A.pava([0.1, 0.2, 0.3], [5, 1, 2]) == [0.1, 0.2, 0.3], "単調ならそのまま")
    # S1-K6: 最中／区切り（T 以前の最後の押下・全キー・介入の区間の内外を問わない）
    recp = A.Records(feat_ts=list(range(T0, T0 + 600 * SEC, SEC)),
                     presses=[(T0 + 100 * SEC, "modifier"), (T0 + 300 * SEC, "alphabetic")])
    recp.memo = [(T0 + 99 * SEC, T0 + 101 * SEC)]
    op = A.Outcomes(recp, c)
    check(op.since_press_class(T0 + 130 * SEC) == "mid" and op.since_press_class(T0 + 131 * SEC) == "boundary"
          and op.since_press_class(T0 + 50 * SEC) == "boundary" and op.since_press_class(T0 + 300 * SEC) == "mid",
          "最中は 30 秒以下・押下なしは区切り・区間の中の押下も数える")
    # 鏡の日の再標本と曲線
    recm = A.Records()
    for d in range(30):
        for k in range(2):
            recm.mirror.append({"bits": 2, "window_ms": 2000, "correct": (d + k) % 3 != 0, "skipped": False,
                                "t": T0 + d * 86_400_000 + k * MIN})
    recm.mirror.append({"bits": 0, "window_ms": 2000, "correct": True, "skipped": False, "t": T0})
    rr = A.section_r(recm, c)
    db = rr["live"]["day_bootstrap"]
    check(db["days"] == 30 and db["valid"] == 500 and db["interval"][0] < 40 / 60 < db["interval"][1],
          f"鏡の日の再標本 {db}")
    cv = rr["curves_by_window"]["2000"]
    check([x["bits"] for x in cv] == [0, 2] and cv[0]["pava"] == cv[1]["pava"]
          and abs(cv[0]["pava"] - (1 + 40) / 61) < 1e-12, f"鏡の曲線の PAVA {cv}")


# ---------------------------------------------------------------------------
# B. 検定の振る舞い（合成の機会・1/3 ずつの引き直し）
# ---------------------------------------------------------------------------


def synth(rng: random.Random, n_opp: int, ask_extra_ms: int, invite_p: float) -> A.Records:
    """機会を 7 分ごとに置き、各窓に打鍵とひとつの止まりを置く。日の種類を 3 つに分ける。"""
    rec = A.Records()
    t = T0
    days_kind = ["before", "on", "off"]
    for i in range(n_opp):
        ts = t + i * 7 * MIN
        arm = rng.choice(["ask", "invite", "none"])
        rec.arms.append({"t": ts + 2 * SEC, "scheduled_ts": ts, "stratum": "random", "arm": arm,
                         "probe_id": None})
        d = A.local_day(ts, JST)
        rec.handmark_day.setdefault(d, days_kind[d % 3])
        # 止まりの長さ（層で基準を変える: 重みが要ることを入れる）
        base = rng.uniform(0, 40 * SEC) + (20 * SEC if days_kind[d % 3] == "on" else 0)
        pause = base + (ask_extra_ms if arm == "ask" else 0)
        start = ts + rng.randint(0, 30 * SEC)
        # 最初の押下の時刻を揺らす（揃えると最初の作業の打鍵までの時間が常に 0 になり、検定が退化する）
        x = ts + rng.randint(0, 8 * SEC)
        while x < ts + 7 * MIN - 5 * SEC:
            if not (start <= x < start + pause):
                rec.presses.append((x, "alphabetic"))
            x += SEC
        p = invite_p if arm == "invite" else 0.1
        if rng.random() < p:
            rec.shiori.append((ts + rng.randint(5, 100) * SEC, True))
    rec.feat_ts = list(range(T0 - MIN, T0 + n_opp * 7 * MIN, SEC))
    rec.presses.sort()
    rec.shiori.sort()
    return rec


def iid_draws(rec: A.Records, rng: random.Random, k: int) -> list:
    return [[(int(a["scheduled_ts"]), "random", rng.choice(["ask", "invite", "none"]))
             for a in rec.arms] for _ in range(k)]


def ks_uniform(ps: list[float]) -> float:
    ps = sorted(ps)
    n = len(ps)
    return max(max(abs((i + 1) / n - p), abs(i / n - p)) for i, p in enumerate(ps))


def part_b(quick: bool) -> None:
    reps = 60 if quick else 200
    k = 99
    n_opp = 150
    c = cfg(redraws=k)
    rng = random.Random(int((Path(__file__).resolve().parents[1] / "SEED").read_text()))
    for label, extra, ip in (("効果なし", 0, 0.1), ("効果あり", 25 * SEC, 0.4)):
        ps: dict = {("ask", "stall_ms"): [], ("invite", "bookmark"): [], ("ask", "first_press_ms"): []}
        for _ in range(reps):
            rec = synth(rng, n_opp, extra, ip)
            res = A.section_k(rec, c, iid_draws(rec, rng, k))
            for (arm, o) in ps:
                ps[(arm, o)].append(res["comparisons"][arm][o]["p"])
        for (arm, o), v in ps.items():
            rate = sum(1 for p in v if p < 0.05) / len(v)
            if label == "効果なし":
                d = ks_uniform(v)
                # K = 99 の p は 1/100 刻みなので、刻みの分を許す。KS の 1% の棄却点 1.63/√n
                bound = 1.63 / math.sqrt(len(v)) + 0.01
                check(rate <= 0.05 + 3 * math.sqrt(0.05 * 0.95 / len(v)),
                      f"{label} {arm}/{o}: p<0.05 の割合 {rate:.3f}")
                check(d <= bound, f"{label} {arm}/{o}: p の一様さ KS {d:.3f} ≤ {bound:.3f}")
            elif (arm, o) in A.PRIMARY:
                check(rate >= 0.8, f"{label} {arm}/{o}: 検出の割合 {rate:.3f}")
    # 一定の効果 τ0 での反転の区間の被覆（名目 95%・下限 0.90・判断 2 の帰無の形）
    for tau0 in (0.0, 25 * SEC):
        cover = 0
        edge = 0
        for _ in range(reps):
            base = unit_set(rng, n_opp, tau0)
            obs = [u[:4] for u in base]
            rmap = {u[3]: u[1] for u in base}
            # 引き直し: 腕だけを 1/3 ずつ引き直し、結果は「y0 ＋ τ0·[記録の腕が ask]」のまま（記録の結果）
            draws = [[(kd, rng.choice(["ask", "invite", "none"]), y, ts) for kd, _a, y, ts, _ in base]
                     for _ in range(k)]
            iv = A.compare(obs, draws, rmap, "ask", "stall_ms", c, "cov")["interval"]
            cover += 1 if iv["lo"] is not None and iv["lo"] <= tau0 <= iv["hi"] else 0
            edge += 1 if iv["at_grid_edge"] or iv["noncontiguous"] else 0
        check(cover / reps >= 0.90, f"反転の区間の被覆 τ0 ＝ {tau0 / SEC:.0f} 秒: {cover / reps:.3f}")
        check(edge == 0, f"τ0 ＝ {tau0 / SEC:.0f} 秒: 区間が端に届かず連なる（{edge} 回）")


# ---------------------------------------------------------------------------
# C. 端から端まで（本物の gse-replay）
# ---------------------------------------------------------------------------

FRAME = (
    '{{"type":"probe_frame","t":{t},"frame_seed":{seed},"anchor_ms":{anchor},'
    '"arbiter_version":"s1-arbiter-2","lambda_per_ms":1.111111111111111e-6,"gap_min_ms":360000,'
    '"cap_window_ms":1200000,"cap_count":2,"max_gap_ms":1320000,"away_idle_ms":180000,'
    '"warmup_ms":31000,"strata_enabled":true,"strat_low_op_min_gap_ms":90000,'
    '"strat_resume_min_gap_ms":15000,"strat_guard_after_any_ms":360000,"strat_cap_count":1,'
    '"strat_cap_window_ms":1200000,"strat_yield_before_random_ms":120000,"no_ask_enabled":false,'
    '"no_ask_block_ms":3600000,"no_ask_fraction":0.2,"eod_window_start_min":1020,'
    '"eod_window_end_min":1380,"eod_idle_ms":1200000,"eod_yield_before_random_ms":120000,'
    '"arms_enabled":true,"arm_p_ask":0.3333333333333333,"arm_p_invite":0.3333333333333333,'
    '"arm_p_none":0.3333333333333333,"invite_window_ms":180000}}'
)


def write_ndjson(path: Path, start: int, end: int, seed: int, presses: list[int],
                 extra: list[tuple[int, str]]) -> None:
    rows: list[tuple[int, int, str]] = []
    rows.append((start, 0, json.dumps({"type": "meta", "session_start": start})))
    rows.append((start, 1, FRAME.format(t=start, seed=seed, anchor=start)))
    for t in range(start, end, SEC):
        rows.append((t, 2, f'{{"type":"feat","t":{t}}}'))
    for t in presses:
        rows.append((t, 3, f'{{"type":"key","t":{t},"category":"alphabetic","press":true}}'))
    for t, line in extra:
        rows.append((t, 4, line))
    rows.sort(key=lambda r: (r[0], r[1]))
    rows.append((end, 9, json.dumps({"type": "meta", "session_end": end})))
    path.write_text("\n".join(r[2] for r in rows) + "\n", encoding="utf-8")


def workload(rng: random.Random, start: int, end: int) -> list[int]:
    out = []
    t = start + 5 * SEC
    while t < end - 10 * SEC:
        out.append(t)
        t += rng.randint(800, 2500)
    return out


def part_c(replay_bin: str, quick: bool) -> None:
    reps = 8 if quick else 20
    k = 99
    hours = 10
    c = cfg(redraws=k, window_ms=150 * SEC, new_card_rule={"kind": "empirical_random"})
    rng = random.Random(int((Path(__file__).resolve().parents[1] / "SEED").read_text()) + 1)
    with tempfile.TemporaryDirectory(prefix="s1-arms-selftest-") as td:
        tdp = Path(td)
        for label, effect in (("効果なし", False), ("効果あり", True)):
            ps_ask: list = []
            ps_inv: list = []
            for rep in range(reps):
                start = T0 + rep * 86_400_000
                end = start + hours * 3_600_000
                seed = rng.randrange(1, 2**53)
                presses = workload(rng, start, end)
                f = tdp / f"s{rep}.ndjson"
                write_ndjson(f, start, end, seed, presses, [])
                # 1. 本物の調停器が引く腕（元の鍵）を受け取る
                r = subprocess.run([replay_bin, str(f), "--probes", "--utc-offset-secs", str(JST),
                                    "--arm-recorded-key", "--arm-new-card-ms", "0"],
                                   capture_output=True, text=True, check=True)
                opps = json.loads(r.stdout)["draws"][0]["opportunities"]
                # 2. 腕の行を書き、効果を入れる（(a) は窓の頭の 90 秒の押下を消す・(b) はしおりを挟む）
                #    (a) のカードは割り当てと閉じた行を持つ（経験分布の元）。長さは 0.1〜0.4 秒（作業の打鍵の
                #    間隔 0.8 秒より短く、効果なしの比べを答える操作の時間で傾けない）
                extra = []
                drop: set = set()
                for i, o in enumerate(opps):
                    ts = o["scheduled_ts"]
                    pid = f"P{rep}-{i}" if o["arm"] == "ask" else None
                    extra.append((ts + 2 * SEC, json.dumps(
                        {"type": "probe_arm", "t": ts + 2 * SEC, "scheduled_ts": ts,
                         "stratum": o["stratum"], "arm": o["arm"], "p_ask": 1 / 3,
                         "p_invite": 1 / 3, "p_none": 1 / 3, "probe_id": pid,
                         "since_press_ms": None, "since_focus_ms": None})))
                    if pid is not None:
                        extra.append((ts + 2 * SEC, json.dumps(
                            {"type": "probe_assignment", "probe_id": pid, "scheduled_ts": ts,
                             "session_elapsed_ms": ts - start, "stratum": o["stratum"]})))
                        lt = ts + 2 * SEC + rng.randint(100, 400)
                        extra.append((lt, json.dumps(
                            {"type": "realtime_label", "probe_id": pid, "source": "random_probe",
                             "q1_friction": 3, "q2_progress": 3, "answered": True, "skip_reason": "none",
                             "latency_ms": lt - ts - 2 * SEC, "analysis_window_start_ms": 0,
                             "analysis_window_end_ms": 1, "ts": lt})))
                    if effect and o["stratum"] == "random" and o["arm"] == "ask":
                        drop.update(p for p in presses if ts <= p < ts + 90 * SEC)
                    pb = (0.7 if o["arm"] == "invite" else 0.05) if effect else 0.15
                    if o["stratum"] == "random" and rng.random() < pb:
                        extra.append((ts + 20 * SEC, json.dumps(
                            {"type": "shiori", "t": ts + 20 * SEC, "on": True, "by": "person"})))
                        extra.append((ts + 40 * SEC, json.dumps(
                            {"type": "shiori", "t": ts + 40 * SEC, "on": False, "by": "person"})))
                write_ndjson(f, start, end, seed, [p for p in presses if p not in drop], extra)
                res = A.analyze([str(f)], c, replay_bin, seed=1000 + rep)
                rd = res["redraw"]
                check(res.get("arms_reproduced", {}).get("ok") is True,
                      f"{label} {rep}: 解析の中で元の鍵の再生が記録の腕を再現する")
                if rep == 0:
                    check(isinstance(rd, dict) and rd["redraws"] == k
                          and rd["recorded_opportunities"] == len(opps),
                          f"{label}: 引き直しの経路が回る（機会 {len(opps)}）")
                    n_ask = sum(1 for o in opps if o["stratum"] == "random" and o["arm"] == "ask")
                    check(rd["new_card_ms"] is None and rd["new_card_dist_len"] == n_ask
                          and res["new_card_rule"] == {"kind": "empirical_random", "dist_len": n_ask}
                          and rd["new_cards_total"] > 0 and rd["new_cards_outside_dist"] == 0,
                          f"{label}: 経験分布で引き直す（列 {n_ask}・新しいカード {rd.get('new_cards_total')}）")
                    check(res["analysis_version"] == "s1-kr-3" and rd["replay_version"],
                          "出力に解析の版と再生の版を刻む")
                    # 同じ種で 2 回呼べば new_cards が同じで、長さはすべて列の値（v2）
                    dist = A.empirical_lengths(A.read_records([str(f)]))
                    dp = tdp / "dist.json"
                    dp.write_text(json.dumps(dist))
                    outs = []
                    for _ in range(2):
                        r3 = subprocess.run([replay_bin, str(f), "--probes", "--utc-offset-secs", str(JST),
                                             "--arm-seed", "77", "--arm-redraws", "3",
                                             "--arm-new-card-dist", str(dp)],
                                            capture_output=True, text=True, check=True)
                        outs.append([d["new_cards"] for d in json.loads(r3.stdout)["draws"]])
                    flat = [x["ms"] for d in outs[0] for x in d]
                    check(outs[0] == outs[1] and flat and set(flat) <= set(dist) and len(set(flat)) > 1,
                          f"{label}: new_cards は同じ種で同じ・長さは列の値（{len(flat)} 枚）")
                # ★ 合成の記録は抑止・割り当て・ラベルの行を持たないので、base_mismatches は 0 にならない
                #   （再生の抑止が記録の欠けに数えられる）。代わりに、書いた腕の行が元の鍵の再生と一致するかを見る
                r2 = subprocess.run([replay_bin, str(f), "--probes", "--utc-offset-secs", str(JST),
                                     "--arm-recorded-key", "--arm-new-card-ms", "0"],
                                    capture_output=True, text=True, check=True)
                again = json.loads(r2.stdout)
                same = again["draws"][0]["opportunities"] == opps == again["recorded"]
                check(same, f"{label} {rep}: 書いた腕の行が元の鍵の再生と一致する")
                comp = res["section_k"]["random"]["comparisons"]
                ps_ask.append(comp["ask"]["stall_ms"].get("p", 1.0))
                ps_inv.append(comp["invite"]["bookmark"].get("p", 1.0))
            ra = sum(1 for p in ps_ask if p < 0.05) / reps
            ri = sum(1 for p in ps_inv if p < 0.05) / reps
            if effect:
                check(ra >= 0.75, f"端から端 {label}: 問いの代価の検出 {ra:.2f}")
                check(ri >= 0.75, f"端から端 {label}: 誘いの効果の検出 {ri:.2f}")
            else:
                check(ra <= 0.25 and ri <= 0.25,
                      f"端から端 {label}: p<0.05 の割合 ask {ra:.2f} invite {ri:.2f}")


def main(argv: list[str]) -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--replay-bin")
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args(argv)
    part_a()
    part_b(a.quick)
    if a.replay_bin:
        part_c(a.replay_bin, a.quick)
    else:
        print("skip C（--replay-bin が無い）")
    print(f"\n{len(FAILS)} 件の失敗" if FAILS else "\nすべて緑")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
