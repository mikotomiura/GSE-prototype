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
    M40 = jg.day_weights(rng(2), [40])
    t = np.full(40, 50.0)
    s1 = np.ones(40)
    s2 = np.array([3.0, 4.0] * 20)
    r = jg.judge_diff(M40, s1, t, s2, t)
    check("H2 下端 > 0 と上端 < 0.10 の重なりは支持", r["verdict"] == jg.SUPPORT and r.get("small") is True)
    s = np.full(20, 0.0)
    r = jg.judge_diff(M, s + np.r_[np.ones(10), np.zeros(10)] * 1, t1, s + np.r_[np.ones(10), np.zeros(10)] * 1, t1)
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


def t_readings():
    S, R_, U = jg.SUPPORT, jg.REFUTE, jg.UNDET
    check("H1 読み: 全員支持は再現", jg.read_h1([S, S, S]) == jg.REPLICATED)
    check("H1 読み: 1 人でも反証は再現しない", jg.read_h1([S, R_, S]) == jg.NOT_REPLICATED)
    check("H1 読み: それ以外は一部", jg.read_h1([S, U, S]) == jg.PARTIAL)
    check("H1 読み: 2 名未満は判定不能", jg.read_h1([S]) == U)
    check("H3 読み: 1 つでも反証", jg.read_h3([S, R_, U, S]) == jg.H3_CUE_FOUND)
    check("H3 読み: 全部支持", jg.read_h3([S] * 4) == S)
    check("H3 読み: それ以外は判定不能", jg.read_h3([S, S, U, S]) == U)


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
    r = jg.judge_auc(M, day, y, np.zeros(120))
    check("H3 同順位は 0.5 で支持", r["verdict"] == jg.SUPPORT and abs(r["est"] - 0.5) < 1e-12)
    r = jg.judge_auc(M, day, y, y.astype(float))
    check("H3 完全に分かれると反証", r["verdict"] == jg.REFUTE)
    y9 = np.zeros(120)
    y9[:9] = 1
    check("H3 詰まり 9 件は下限で判定不能", jg.judge_auc(M, day, y9, np.zeros(120))["reason"] == "floor")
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
    check("E3 範囲の内側は昇格", mhd.promote({"ci": {"intercept": (-0.2, 0.2), "slope": (0.8, 1.5)}}, True)[0] == "promote")
    check("E3 傾きが丸ごと外は不昇格", mhd.promote({"ci": {"intercept": (-0.2, 0.2), "slope": (2.1, 3)}}, True)[0] == "not_promote")
    check("E3 E4 に届かなければ判定不能", mhd.promote({"ci": {"intercept": (0, 0), "slope": (1, 1)}}, False) == (jg.UNDET, "E4"))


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
        cat = "stuck" if rng_.random() < p else rng_.choice(["external_material", "away", "conversation"])
        rows.append({"type": "probe_assignment", "probe_id": pid, "scheduled_ts": pt, "stratum": "random"})
        rows.append({"type": "activity_label", "probe_id": pid, "category": cat, "answered": True,
                     "recall_window_start_ms": pt - 31_000, "recall_window_end_ms": pt - 1_000, "latency_ms": 4000,
                     "t": pt + 4000})
        rows.append({"type": "realtime_label", "probe_id": pid, "ts": pt + 4000, "q1_friction": None, "q2_progress": None})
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
            x["cat"] = "stuck"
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
    B = {"E7": {}, "E8_fit": {}, "H4b": {}}
    for Q in people2:
        hb = an.h4b(Q, 1, "E1")
        B["H4b"][Q["id"]] = hb
        tr, _ = mhd.split_days(an.observed_days(Q, "window"), an.blocks_for(Q, hb["pass"]))
        B["E7"][Q["id"]] = {"choice": an.e7_select(Q, tr)["choice"]}
        B["E8_fit"][Q["id"]] = {"beta": mhd.fit_main(an.mhd_rows(Q, tr), [])["beta"].tolist()}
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
    out = an.stage_c(people2, 1, A, B)
    check("段 c: 被覆の注記", set(out["verdicts"]["coverage_note"]) == {"H1", "H2", "H3"})
    check("段 c: H1 の読み", out["verdicts"]["H1_reading"] in (jg.REPLICATED, jg.PARTIAL, jg.NOT_REPLICATED))
    check("段 c: 試した条件を全部出す", all(len(v) == len(an.JCONDS) for v in out["J3_tried"].values()))
    check("段 c: B6 の件数の内訳（重みなし）", out["B6"]["Q0"]["stalls_with_answer"] > 0
          and sum(out["B6"]["Q0"]["count_share_first"].values()) == out["B6"]["Q0"]["stalls_with_answer"])
    check("段 c が走る", "verdicts" in out and "MhD" in out and "F3" in out)
    check("段 c: H2 の主は支持", out["verdicts"]["H2"]["verdict"] == jg.SUPPORT)
    check("段 c: 格子は 6 組", len(out["sensitivities"]["grid"]) == 6)
    f3 = out["F3"]["Q0"]["mot"]["on_minus_off"]
    check("F3: 後期の on と off の日", f3["days_on"] == 5 and f3["days_off"] == 4)
    check("F3: 初日は差に入れない", len(out["F3"]["Q0"]["mot"]["late_first"]) == 1)
    check("E4 に届かない人は判定不能", out["MhD"]["Q0"]["verdict"] == jg.UNDET and out["MhD"]["Q0"]["reason"] == "E4")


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
    for f in (t_stage_guard, t_stuck_class, t_ratio, t_diff, t_within_person, t_readings, t_seed, t_segment, t_a7_half, t_auc, t_pool_flip_h4b, t_episodes, t_records_parts, t_fit,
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
