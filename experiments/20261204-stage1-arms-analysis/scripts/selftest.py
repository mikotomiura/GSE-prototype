"""解析の script の自己検査（合成のデータ・本人の記録を使わない）。

A. 部品: 結果の量・介入の区間・観測区間・Δ の重み・Wilson・設定の検査・現地の日。
B. 検定の振る舞い: 合成の機会と結果に、くじと同じ 1/3 ずつの引き直しを当てる。
   効果なしで p がおよそ一様、効果ありで検出する。
C. 端から端まで（--replay-bin を渡したとき）: 合成の NDJSON を本物の gse-replay で再生し、
   記録の腕を作り、引き直しの経路（道具 1）を通して検定まで回す。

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
        "hole_gap_ms": 5 * SEC,
        "window_ms": 120 * SEC,
        "stall_gap_ms": 5 * SEC,
        "work_key_categories": "all",
        "intervention_margin_ms": [0, 0],
        "incomplete_window": "exclude",
        "new_card_rule": {"kind": "fixed_ms", "ms": 20 * SEC},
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
    check(o.of(t)["first_press_ms"] == 2 * SEC and o.of(T0 + 390 * SEC)["first_press_ms"] == 120 * SEC,
          "一時停止が無ければファイルの終わりで閉じる")
    rec3.file_bounds = [(T0, T0 + 200 * SEC), (T0 + 300 * SEC, T0 + 600 * SEC)]
    check(A.Outcomes(rec3, c).of(T0 + 390 * SEC)["first_press_ms"] == 10 * SEC,
          "次のファイルの打鍵は落とさない")
    # 作業の打鍵の集合
    rec5 = A.Records(feat_ts=rec.feat_ts, presses=[(t + 2 * SEC, "modifier"),
                                                   (t + 50 * SEC, "alphabetic")])
    y5 = A.Outcomes(rec5, cfg(work_key_categories=["alphabetic"])).of(t)
    check(y5["first_press_ms"] == 50 * SEC, "数えない category")
    # 観測区間: feat の穴をまたぐ窓は使えない
    rec6 = A.Records(feat_ts=[*range(T0, T0 + 200 * SEC, SEC), *range(T0 + 210 * SEC, T0 + 600 * SEC, SEC)])
    o6 = A.Outcomes(rec6, c)
    check(o6.usable(T0 + 10 * SEC) and not o6.usable(T0 + 150 * SEC)
          and o6.usable(T0 + 300 * SEC), "観測区間の欠け")
    check(not o6.usable(T0 + 590 * SEC), "記録の端")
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
        {"bits": 2, "window_ms": 2000, "correct": True, "skipped": False},
        {"bits": 2, "window_ms": 2000, "correct": False, "skipped": False},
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
                {**cfg(), "incomplete_window": "keep"}, {**cfg(), "surprise": 1}):
        try:
            A.check_config(bad)
            check(False, f"設定の検査をすり抜けた: {sorted(set(bad) ^ set(cfg()))}")
        except SystemExit:
            pass
    check(True, "設定の検査（欠け・null・0・知らない値・余分なキー）")
    # 現地の日（4:00 区切り・eh3::local_day と同じ）
    jst_0359 = 1_796_324_340_000  # 2026-12-04 03:59 JST
    check(A.local_day(jst_0359 + MIN, JST) - A.local_day(jst_0359, JST) == 1, "現地の 4:00 区切り")
    # 新しい (a) のカードの長さの規則
    recn = A.Records()
    recn.arms = [{"t": 0, "arm": "ask", "probe_id": p} for p in ("a", "b", "c", "d")]
    recn.label_ts = {"a": 10, "b": 30, "c": 20, "d": 40}
    check(A.new_card_ms(recn, {"kind": "median_open"}) == 25, "中央値の規則")
    recn.label_skip = {"d": "superseded"}
    check(A.new_card_ms(recn, {"kind": "median_open"}) == 20, "差し替えで閉じたカードを中央値から除く")
    recn.label_skip = {"d": "ended"}
    check(A.new_card_ms(recn, {"kind": "median_open"}) == 20, "終了・一時停止で下ろしたカードを中央値から除く")
    recn.label_skip = {"d": "expired"}
    check(A.new_card_ms(recn, {"kind": "median_open"}) == 25, "期限で下ろしたカードは中央値に数える（対照）")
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
        # shiori_memo の行を読んで区間にする
        rm = w("rm.ndjson", [{"type": "meta", "session_start": T0, "o1_install_id": "aaaa"},
                             {"type": "shiori_memo", "t": T0 + 40 * SEC, "open_ts": T0 + 10 * SEC,
                              "closed_by": "enter"}])
        recr = A.read_records([rm])
        check(recr.memo == [(T0 + 10 * SEC, T0 + 40 * SEC)]
              and (T0 + 10 * SEC, T0 + 40 * SEC) in A.intervention_spans(recr, [0, 0]),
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
    check(A.new_card_ms(recn, {"kind": "fixed_ms", "ms": 7}) == 7, "固定の規則")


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
    c = cfg(redraws=k, window_ms=150 * SEC, new_card_rule={"kind": "fixed_ms", "ms": 15 * SEC})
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
                extra = []
                drop: set = set()
                for o in opps:
                    ts = o["scheduled_ts"]
                    extra.append((ts + 2 * SEC, json.dumps(
                        {"type": "probe_arm", "t": ts + 2 * SEC, "scheduled_ts": ts,
                         "stratum": o["stratum"], "arm": o["arm"], "p_ask": 1 / 3,
                         "p_invite": 1 / 3, "p_none": 1 / 3, "probe_id": None,
                         "since_press_ms": None, "since_focus_ms": None})))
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
