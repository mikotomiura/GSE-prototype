"""段 1 の研究設計と計画（現状）のデッキ（GSE_stage1_design_plan.pptx）の図（sketch.py の手描き風の線で描く）。

出どころ: docs/preregistration-stage1.md（2026-11-28 の改訂まで）・
experiments/20261128-stage1-interval-coverage/（被覆の模擬）・
.steering/20261121-stage1-prereg-values-and-stop-rule/attack-me/prereg-stage1/round-1・round-2 の verdict.md・
.steering/20261126-gse-concept-field-companion/decisions.md（枝 docs/gse-concept-field-companion）。
本人の記録の中身・判定・日ごとの値は描かない。
実行: .venv/bin/python figs_s1.py（img/ に fig_s1_*.png・chart_s1_*.png を書く）"""
from figs import PALE, node, harrow
from sketch import Sk, INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT


def box(sk, x, y, w, h, col, lines, size=26, sub_size=22, fill=True):
    """枠と複数行（1 行目は太め・続きは灰）"""
    sk.rect(x, y, w, h, col, 3, fill=PALE.get(col, WHITE) if fill else WHITE)
    n = len(lines)
    lh = [size * 1.45] + [sub_size * 1.45] * (n - 1)
    top = y + h / 2 - sum(lh) / 2
    for i, t in enumerate(lines):
        sk.text(x + w / 2, top + lh[i] / 2, t, size if i == 0 else sub_size, INK if i == 0 else GRAY, "mm")
        top += lh[i]


# ---------------------------------------------------------------- 1 全体の地図
def fig_map():
    sk = Sk(1500, 620, 501)
    box(sk, 250, 20, 1000, 120, INDIGO, ["研究の問い", "本文を保存しない観測で、停滞の中身をどこまで見分け、どこで保留すべきか"], 30, 23)
    xs = [40, 540, 1040]
    items = [(ORANGE, ["段 1（いまここ）", "観測と申告を照らす", "3 名・各 56 日", "招待を出さない"]),
             (GRAY, ["段 1 の後", "MhD を学んで直す", "C4 で学ぶ", "床・新・上限で比べる"]),
             (GRAY, ["段 2", "招待の比べ", "段 1 で確かめた", "条件だけを移す"])]
    for x, (c, ls) in zip(xs, items):
        box(sk, x, 250, 420, 250, c, ls, 30, 24)
        sk.arrow(750, 150, x + 210, 240, GRAY, 3, 14)
    harrow(sk, 470, 375, 530)
    harrow(sk, 970, 375, 1030)
    sk.text(750, 565, "主張の上限は「3 名それぞれの結果の一致」。集団の効果と、新しい人への当てはまりは言わない", 23, GRAY, "mm")
    sk.save(OUT + "fig_s1_map.png")


# ---------------------------------------------------------------- 2 コンセプト
def fig_concept():
    sk = Sk(1500, 640, 502)
    # 表
    sk.rect(30, 30, 700, 560, ORANGE, 3, fill=PALE[ORANGE])
    sk.text(380, 75, "表: 場＝相棒（描かない）", 30, INK, "mm")
    sk.text(380, 120, "何が現れ、何が現れず、何を判断しないかの約束", 22, GRAY, "mm")
    for i, (t, s) in enumerate([("手跡", "手が動けば自分の跡"), ("同居者", "止まると見えてくる"),
                                ("仕組みの面", "開いたときだけ短く答え合わせ")]):
        box(sk, 70, 170 + i * 130, 620, 105, ORANGE, [t, s], 27, 22, fill=False)
    # 二つの時計
    sk.text(380, 570, "時計の時間は姿を、作業の時間は現れ方を変える（未決あり）", 21, GRAY, "mm")
    # 裏
    sk.rect(800, 30, 670, 560, INDIGO, 3, fill=PALE[INDIGO])
    sk.text(1135, 75, "裏: 厳密さを担う", 30, INK, "mm")
    sk.text(1135, 120, "計測・推定・3 つの検査は残す", 22, GRAY, "mm")
    box(sk, 840, 170, 590, 105, INDIGO, ["計測", "打鍵の種類と時刻・ポインタ・フォーカス"], 27, 22, fill=False)
    box(sk, 840, 300, 590, 105, INDIGO, ["推定（MhD）", "入力・ラベル・モデル・頑健さが弱い"], 27, 22, fill=False)
    box(sk, 840, 430, 590, 105, INDIGO, ["申告（C4）", "割り込む聞き方とラベルの質が課題"], 27, 22, fill=False)
    sk.arrow(795, 330, 740, 330, GRAY, 4, 16)
    sk.text(1135, 570, "表は裏が許した量だけを使う", 22, GRAY, "mm")
    sk.save(OUT + "fig_s1_concept.png")


# ---------------------------------------------------------------- 3 段 1 の形（56 日）
def fig_timeline():
    sk = Sk(1500, 560, 503)
    x0, x1 = 60, 1440
    W = (x1 - x0) / 56

    def X(d):
        return x0 + d * W
    e = 31
    sk.rect(X(0), 120, X(e) - X(0), 120, INDIGO, 3, fill=PALE[INDIGO])
    sk.text((X(0) + X(e)) / 2, 160, "前期 28〜35 日（人ごとに無作為）", 28, INK, "mm")
    sk.text((X(0) + X(e)) / 2, 205, "H1〜H3 と見分け（S1-J）はここだけ", 23, GRAY, "mm")
    sk.hatch(X(28), 125, X(35) - X(28), 110, INDIGO, 12, 2)
    sk.rect(X(e), 120, X(e + 1) - X(e), 120, ORANGE, 3, fill=ORANGE)
    for k in range(e + 1, 56, 2):
        a, b = ("on", "off") if (k // 2) % 2 else ("off", "on")
        for j, lab in enumerate((a, b)):
            d = k + j
            if d >= 56:
                break
            col = ORANGE if lab == "on" else GRAY
            sk.rect(X(d), 120, W, 120, col, 2, fill=PALE[ORANGE] if lab == "on" else WHITE)
    sk.text((X(e) + X(56)) / 2, 290, "後期 21〜28 日: 初日は手跡あり、その後 2 日ずつ on と off", 24, ORANGE, "mm")
    sk.line(x0, 330, x1, 330, INK, 3)
    for d, lab in [(0, "1 日目"), (28, "28"), (35, "35"), (56, "56 日目")]:
        sk.line(X(d), 322, X(d), 342, INK, 3, passes=1)
        sk.text(X(d), 372, lab, 24, INK, "mm")
    # 問い
    for i in range(46):
        x = x0 + 12 + i * 30
        sk.line(x, 60, x, 95, TEAL, 3, passes=1)
    sk.text(x0, 30, "無作為の時刻の問い（名目 30 分に 2 回・6 分空け・1 時間に最大 9 回）", 24, TEAL, "lm")
    sk.text(750, 440, "終了の条件（56 日の時点）: 観測日 25・詰まり 10・詰まりでない 10・C1 と C2 の中の回答 各 20", 24, GRAY, "mm")
    sk.text(750, 495, "下限を満たしても早く終わらない。数えるのは 56 日の窓の中だけ", 22, GRAY, "mm")
    sk.save(OUT + "fig_s1_timeline.png")


# ---------------------------------------------------------------- 4 停滞の定義
def fig_stall():
    sk = Sk(1500, 640, 504)
    x0 = 60
    # 打鍵の行
    sk.text(x0, 40, "打鍵（挿入・削除）", 24, INK, "lm")
    for x in list(range(120, 330, 22)) + list(range(1180, 1400, 22)):
        sk.line(x, 70, x, 110, INK, 3, passes=1)
    s, t0, r = 330, 820, 1180
    for xx, col in ((s, ORANGE), (t0, INDIGO), (r, TEAL)):
        sk.line(xx, 170, xx, 540, col, 3, passes=1)
    sk.text(s, 145, "s", 30, ORANGE, "mm")
    sk.text(t0, 145, "t0 ＝ s ＋ θ", 28, INDIGO, "mm")
    sk.text(r, 145, "再開", 28, TEAL, "mm")
    sk.arrow(s + 10, 200, t0 - 10, 200, GRAY, 3, 12)
    sk.text((s + t0) / 2, 230, "θ: 押下の間隔の 0.99 分位（人ごと）", 22, GRAY, "mm")
    sk.text((t0 + r) / 2, 230, "条件 A が続く", 22, GRAY, "mm")
    sk.text(400, 90, "条件 A: 直前の 30 秒の 挿入 − 削除 が 1 未満", 24, INK, "lm")
    # C2・C1（帯の塗りが縦の線を覆う。説明は帯の中）
    sk.text(x0, 345, "C2", 30, PLUM, "lm")
    sk.text(x0, 385, "手は動くが進まない", 22, PLUM, "lm")
    sk.rect(s, 320, r - s, 90, PLUM, 3, fill=PALE[PLUM])
    sk.text((s + r) / 2, 365, "ポインタやフォーカスの動きが 30 秒以上途切れない", 24, INK, "mm")
    sk.text(x0, 465, "C1", 30, OLIVE, "lm")
    sk.text(x0, 505, "活動も止まる", 22, OLIVE, "lm")
    sk.rect(s, 440, r - s, 90, OLIVE, 3, fill=PALE[OLIVE])
    sk.text((s + r) / 2, 485, "打鍵・ポインタ・フォーカスのどれも無い", 24, INK, "mm")
    sk.text(750, 580, "C0 は条件 A の停滞。C2 は C0 の部分集合、C1 は活動で同じ検出器を回したもの。C0 は gse-replay と全件一致を確かめる", 22, GRAY, "mm")
    sk.save(OUT + "fig_s1_stall.png")


# ---------------------------------------------------------------- 5 問いのカードと詰まりの定義
def fig_card():
    sk = Sk(1500, 620, 505)
    box(sk, 30, 200, 330, 200, TEAL, ["Q3（7 択）", "カードが出る前の", "30 秒、何をしていたか"], 28, 22)
    rows = [(ORANGE, "詰まり", "(i) それだけで詰まり", "Q1 → Q2"),
            (INDIGO, "熟考", "(iii) Q1 摩擦が 4 以上なら詰まり", "Q1 → Q2"),
            (PLUM, "作業", "(ii) Q2 前進が 2 以下なら詰まり", "Q2 → Q1"),
            (GRAY, "資料・会話・離席", "詰まりでない", "Q3 だけ"),
            (GRAY, "回答不能", "どちらにも数えない", "Q3 だけ")]
    for i, (c, a, b, q) in enumerate(rows):
        y = 25 + i * 115
        sk.arrow(365, 300, 460, y + 45, GRAY, 3, 12)
        sk.rect(470, y, 330, 90, c, 3, fill=PALE.get(c, WHITE))
        sk.text(635, y + 45, a, 27, INK, "mm")
        sk.text(830, y + 45, b, 25, INK, "lm")
        sk.text(1380, y + 45, q, 24, GRAY, "mm")
    sk.text(1380, 10, "問いの順", 22, GRAY, "mm")
    sk.text(750, 600, "Q1・Q2 は 1〜5 のボタン（初期値なし）。途中で閉じると、作業の Q2 なし・熟考の Q1 なしは欠測", 22, GRAY, "mm")
    sk.save(OUT + "fig_s1_card.png")


# ---------------------------------------------------------------- 6 仮説と判定の境
def fig_bounds():
    sk = Sk(1500, 700, 506)
    x0, x1 = 360, 1440

    def line(y, lo, hi, ticks, zones, label, sub):
        def X(v):
            return x0 + (v - lo) / (hi - lo) * (x1 - x0)
        sk.text(30, y - 10, label, 28, INK, "lm")
        sk.text(30, y + 30, sub, 21, GRAY, "lm")
        for a, b, c, t in zones:
            sk.blob_rect(X(a), y - 32, X(b) - X(a), 64, PALE[c])
            sk.text((X(a) + X(b)) / 2, y - 52, t, 22, c, "mm")
        sk.line(x0, y, x1, y, INK, 3)
        for v in ticks:
            sk.line(X(v), y - 8, X(v), y + 8, INK, 3, passes=1)
            sk.text(X(v), y + 34, f"{v:g}", 22, INK, "mm")
    line(110, 0, 1, [0, 0.5, 1], [(0, 0.5, TEAL, "区間の上端がここなら支持"), (0.5, 1, ORANGE, "下端がここなら反証")],
         "H1 混合", "停滞の中の詰まりの割合 < 0.5")
    line(280, -0.2, 0.4, [-0.2, 0, 0.1, 0.4], [(-0.2, 0.1, ORANGE, "上端 < 0.10 で反証"), (0, 0.4, TEAL, "下端 > 0 で支持")],
         "H2 空回り", "C2 − C1 の詰まりの割合の差")
    line(450, 0.2, 1.0, [0.3, 0.5, 0.7, 1.0], [(0.3, 0.7, TEAL, "区間が全部ここなら支持"), (0.7, 1.0, ORANGE, "下端 > 0.7 で反証")],
         "H3 先回りの弱さ", "手がかり 4 つの AUC（人の中の対）")
    line(620, -1, 1, [-1, -0.5, 0, 0.5, 1], [(-0.5, 0.5, TEAL, "区間が全部ここなら通す")],
         "H4b 日を単位に", "日の間の相関 ρ1")
    sk.save(OUT + "fig_s1_bounds.png")


# ---------------------------------------------------------------- 7 人の中の量（判断 69）
def fig_within():
    sk = Sk(1500, 560, 507)
    sk.text(370, 30, "3 名をつないで数えると", 28, ORANGE, "mm")
    sk.text(1120, 30, "人の中で比べてから合わせる（直した形）", 28, TEAL, "mm")
    # 左: A は詰まり多く C2 の回答も多い / B は少ない
    for k, (lab, h1, h2, c) in enumerate([("A さん", 0.5, 0.5, INDIGO), ("B さん", 0.05, 0.05, OLIVE)]):
        y = 110 + k * 190
        sk.text(40, y + 50, lab, 26, c, "lm")
        sk.rect(170, y, 140 if k == 0 else 420, 40, c, 2, fill=PALE[c])
        sk.text(320 if k == 0 else 600, y + 20, "C1 の中", 21, GRAY, "lm")
        sk.rect(170, y + 60, 420 if k == 0 else 140, 40, c, 2, fill=PALE[c])
        sk.text(600 if k == 0 else 320, y + 80, "C2 の中", 21, GRAY, "lm")
        sk.text(170, y + 135, f"詰まりの割合は C1 も C2 も {h1:g}", 22, INK, "lm")
    sk.text(370, 500, "回答の配分の差だけで、差が出てしまう", 24, ORANGE, "mm")
    sk.line(760, 60, 760, 520, GRAY, 2, passes=1)
    box(sk, 820, 110, 600, 110, TEAL, ["H2: 人ごとの差を合わせる", "重み ＝ n1 × n2 ÷ (n1 ＋ n2)"], 27, 22)
    box(sk, 820, 260, 600, 110, TEAL, ["H3: 人の中の組だけで AUC", "同じ人の詰まり × 詰まりでない"], 27, 22)
    box(sk, 820, 410, 600, 90, TEAL, ["この例の差は 0（人の間の差が入らない）"], 25)
    sk.save(OUT + "fig_s1_within.png")


# ---------------------------------------------------------------- 8 開け方の 3 段
def fig_open():
    sk = Sk(1500, 560, 508)
    steps = [(INDIGO, "段 a", "前期の前 6 割の日", "S1-J3 の条件を 2 つ選ぶ", "出すのは選んだ条件だけ"),
             (PLUM, "段 b", "56 日の前 6 割の日", "S1-E7 の定義・MhD の係数・H4b", "割合の点推定は出さない"),
             (ORANGE, "段 c", "残り全部", "H1〜H3・見分けの確かめ・評価", "a と b の選びと一致するか確かめる")]
    for i, (c, a, b, d, e) in enumerate(steps):
        x = 30 + i * 490
        box(sk, x, 120, 440, 270, c, [a, b, d, e], 32, 22)
        if i < 2:
            harrow(sk, x + 445, 255, x + 485)
        sk.text(x + 220, 420, "結果をコミットしてから次へ", 22, GRAY, "mm")
    sk.text(750, 50, "記録は凍結の後、全員が 56 日を終えてから、3 段に分けて開ける", 26, INK, "mm")
    sk.text(750, 500, "段の外の日の申告は、類・Q1・Q2 を消し、答えたかどうかだけを残す", 23, GRAY, "mm")
    sk.save(OUT + "fig_s1_open.png")


# ---------------------------------------------------------------- 9 MhD の分け方
def fig_mhd():
    sk = Sk(1500, 520, 509)
    x0, x1 = 60, 1440
    m = x0 + (x1 - x0) * 0.6
    sk.rect(x0, 120, m - x0, 110, INDIGO, 3, fill=PALE[INDIGO])
    sk.text((x0 + m) / 2, 175, "学習 0.6（観測日の前から）", 28, INK, "mm")
    sk.rect(m, 120, x1 - m, 110, ORANGE, 3, fill=PALE[ORANGE])
    sk.text((m + x1) / 2, 175, "評価 0.4", 28, INK, "mm")
    sk.text(750, 60, "候補は 2 つだけ: 固定の baseline の再較正と、基本 5 量の正則化ロジスティック回帰", 24, INK, "mm")
    sk.text(x0, 290, "昇格の条件: 較正の傾き [0.5, 2.0] と切片 [−0.5, 0.5] の区間がどちらも内側", 24, INK, "lm")
    sk.text(x0, 345, "人ごとに観測日 50 日・詰まりのあった日 30 日が要る（S1-E4）", 24, INK, "lm")
    sk.cross(x0 + 18, 425, 18, ORANGE, 5)
    sk.text(x0 + 50, 425, "56 日では 1 人で届かない見込み。段 1 ではほぼ判定不能と前もって書いてある", 24, ORANGE, "lm")
    sk.text(750, 490, "MhD の弱さ（入力・ラベル・モデル・頑健さ）は段 1 の後に入力から直す（コンセプトの判断 13）", 22, GRAY, "mm")
    sk.save(OUT + "fig_s1_mhd.png")


# ---------------------------------------------------------------- 10 被覆の模擬
def chart_coverage():
    sk = Sk(1500, 560, 510)
    x0, x1 = 300, 1300
    lo, hi = 0.85, 1.00

    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)
    top, bot = 60, 430
    sk.blob_rect(X(0.90), top, X(0.98) - X(0.90), bot - top, PALE[TEAL])
    sk.text((X(0.90) + X(0.98)) / 2, top - 25, "帯 [0.90, 0.98]", 26, TEAL, "mm")
    rows = [("H1", 0.877, 0.956, INDIGO), ("H2", 0.900, 0.993, PLUM), ("H3", 0.877, 0.973, ORANGE)]
    for i, (lab, a, b, c) in enumerate(rows):
        y = 120 + i * 105
        sk.text(60, y, lab, 32, c, "lm")
        sk.line(X(a), y, X(b), y, c, 8, jit=0.3, passes=1)
        sk.ellipse(X(a), y, 10, 10, c, 3, fill=c)
        sk.ellipse(X(b), y, 10, 10, c, 3, fill=c)
        sk.text(X(a) - 16, y + 34, f"最低 {a:.3f}", 22, c, "rm")
        sk.text(X(b) + 16, y + 34, f"最高 {b:.3f}", 22, c, "lm")
    sk.line(x0, bot, x1, bot, INK, 3)
    for v in [0.85, 0.90, 0.95, 0.98, 1.00]:
        sk.line(X(v), bot, X(v), bot + 12, INK, 3, passes=1)
        sk.text(X(v), bot + 36, f"{v:.2f}", 22, INK, "mm")
    sk.text(750, 520, "95% 区間の被覆（24 点・各 300 組）。3 つとも帯の外なので、結論に注記を添える（判定の値は変えない）", 22, GRAY, "mm")
    sk.save(OUT + "chart_s1_coverage.png")


# ---------------------------------------------------------------- 11 査読の推移
def fig_review():
    sk = Sk(1500, 600, 511)
    cols = [("round 1（11-27）", ["R1 major", "R2 major", "R3 major", "Codex major"], ORANGE),
            ("round 2（11-28）", ["R1 minor", "R2 major", "R3 minor", "Codex major"], PLUM)]
    for i, (t, vs, c) in enumerate(cols):
        x = 60 + i * 420
        sk.text(x + 170, 40, t, 28, INK, "mm")
        for j, v in enumerate(vs):
            col = TEAL if "minor" in v else ORANGE
            sk.rect(x, 80 + j * 95, 340, 75, col, 3, fill=PALE[col])
            sk.text(x + 170, 117 + j * 95, v, 26, INK, "mm")
    harrow(sk, 410, 270, 470)
    box(sk, 930, 80, 520, 200, TEAL, ["round 1 の major の多くは解消", "読みの規則・人の中の量・S1-B6", "定義の付録・種・段 a の出力"], 27, 22)
    box(sk, 930, 320, 520, 200, ORANGE, ["round 2 で新しく一致（4 者）", "カードの区間・段 b の係数", "被覆の格子の範囲"], 27, 22)
    sk.text(750, 570, "判定は major → major。重さは下がった。凍結は全体の直しの後に（研究者の指示）", 23, GRAY, "mm")
    sk.save(OUT + "fig_s1_review.png")


# ---------------------------------------------------------------- 12 次の手順
def fig_next():
    sk = Sk(1500, 460, 512)
    steps = [(INDIGO, ["1", "全体の直し", "コンセプト・申告", "MhD の入力"]),
             (ORANGE, ["2", "このスライドで", "レビューと議論"]),
             (PLUM, ["3", "事前登録に入れる", "round 2 の直しと一緒"]),
             (TEAL, ["4", "round 3 を問う", "推移を見て"]),
             (OLIVE, ["5", "凍結", "その後に", "3 名の C4 を開く"])]
    for i, (c, ls) in enumerate(steps):
        x = 20 + i * 296
        box(sk, x, 80, 260, 260, c, ls, 44, 23)
        if i < 4:
            harrow(sk, x + 262, 210, x + 294)
    sk.text(750, 30, "いまは 2 の手前。凍結・push・PR はまだしない", 26, INK, "mm")
    sk.text(750, 410, "本人の段 1 は今の形で続ける（gse-next を止めない・HMM を手で動かさない）", 23, GRAY, "mm")
    sk.save(OUT + "fig_s1_next.png")


if __name__ == "__main__":
    for f in (fig_map, fig_concept, fig_timeline, fig_stall, fig_card, fig_bounds, fig_within, fig_open, fig_mhd,
              chart_coverage, fig_review, fig_next):
        f()
        print(f.__name__)
