"""GSE の全体の設計と研究コンセプトの現状（2026-11-28）のデッキの図（sketch.py の手描き風の線で描く）。

出どころ: docs/research-positioning.md（2026-11-26 の現行版）・docs/architecture/gse-design-map.md・
ADR-025・040・043・047・048・054・056・
.steering/20261126-gse-concept-field-companion/（decisions.md 判断 1〜14・design.md・inventory.md・枝 docs/gse-concept-field-companion）・
.steering/_handoff/gse-mhd-revision-plan-after-stage1.md・docs/project-outputs.md。
本人の記録の中身・日ごとの値は描かない。
実行: .venv/bin/python figs_all.py（img/ に fig_all_*.png・chart_all_*.png を書く）"""
from figs import PALE, harrow
from sketch import Sk, INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT


def box(sk, x, y, w, h, col, lines, size=26, sub_size=22, fill=True, sub_col=GRAY):
    sk.rect(x, y, w, h, col, 3, fill=PALE.get(col, WHITE) if fill else WHITE)
    lh = [size * 1.45] + [sub_size * 1.45] * (len(lines) - 1)
    top = y + h / 2 - sum(lh) / 2
    for i, t in enumerate(lines):
        sk.text(x + w / 2, top + lh[i] / 2, t, size if i == 0 else sub_size, INK if i == 0 else sub_col, "mm")
        top += lh[i]


def varrow(sk, x, y1, y2, col=GRAY, width=4):
    sk.arrow(x, y1, x, y2, col, width, 16)


# ---------------------------------------------------------------- 1 問いから設計まで
def fig_question():
    sk = Sk(1500, 700, 601)
    box(sk, 200, 20, 1100, 120, INDIGO,
        ["1 つの問い", "本文を保存しない観測から、作業の停滞について何が言えるか"], 32, 24)
    checks = [("予測", "手前を見分けるか"), ("定義", "定義で結論が動くか"), ("漏れ", "内容が推測されるか"),
              ("対応（段 1）", "観測と申告は合うか")]
    for i, (a, b) in enumerate(checks):
        x = 30 + i * 370
        box(sk, x, 210, 330, 120, TEAL if i < 3 else ORANGE, [a, b], 28, 22)
        sk.arrow(750, 145, x + 165, 205, GRAY, 3, 12)
    box(sk, 250, 400, 1000, 110, PLUM, ["4 面の地図", "読める所・読めない所・漏れる所・定義しだいの所"], 30, 23)
    for x in (195, 565, 935, 1305):
        sk.arrow(x, 335, 750 + (x - 750) * 0.4, 395, GRAY, 3, 12)
    varrow(sk, 750, 515, 575)
    box(sk, 250, 580, 1000, 100, OLIVE, ["系の設計は地図の上に置く", "読める所の量だけを判断に使う・読めない所では判断を保留する"], 28, 22)
    sk.save(OUT + "fig_all_question.png")


# ---------------------------------------------------------------- 2 位置づけの移り
def fig_history():
    sk = Sk(1500, 620, 602)
    steps = [(ORANGE, "〜10 月", ["推定して介入", "詰まる前に推定し", "身体回帰へ招待"]),
             (PLUM, "10-31〜11-04", ["推定が崩れた", "公開データ 3 つで", "手前を見分けない"]),
             (TEAL, "11-15", ["3 つの検査", "どこまで言えるか", "予測・定義・漏れ"]),
             (INDIGO, "11-26", ["表を組み直す", "描かない・二つの時計", "裏の厳密さは残す"]),
             (OLIVE, "11-28", ["余白としおり", "本人が区切りを", "挟み、戻す"])]
    for i, (c, when, ls) in enumerate(steps):
        x = 20 + i * 296
        sk.text(x + 130, 40, when, 26, c, "mm")
        box(sk, x, 80, 260, 230, c, ls, 28, 22)
        if i < 4:
            harrow(sk, x + 263, 195, x + 293)
    sk.text(750, 370, "外したもの: 「詰まる前に」・Wall・Nudge を本体で出すこと・EH3 の実施", 25, INK, "mm")
    sk.text(750, 420, "残したもの: 本文を保存しない観測・招待は採点しない・推定は契機を作らない", 25, INK, "mm")
    sk.text(750, 470, "そして今: 推定（Mh-D）の弱さと、申告の聞き方が、いちばんの課題として残る", 25, ORANGE, "mm")
    sk.text(750, 560, "出どころ: research-positioning §1.4・ADR-015・040・047・049・054・コンセプトの判断 1〜19", 21, GRAY, "mm")
    sk.save(OUT + "fig_all_history.png")


# ---------------------------------------------------------------- 3 公開の人の打鍵での照合
def chart_release():
    sk = Sk(1500, 620, 603)
    rows = [("文字と数字を隠す（公開の実例の形）", 100.0, ORANGE),
            ("キーの種類と押した時刻だけ", 86.7, ORANGE),
            ("時刻を 1 秒に丸める", 86.7, ORANGE),
            ("区間ごとの差分プライバシー ε 0.5", 48.8, PLUM),
            ("押下の 4 分の 1 を間引く", 14.3, TEAL)]
    x0, x1 = 600, 1380
    for i, (lab, v, c) in enumerate(rows):
        y = 40 + i * 95
        sk.text(570, y + 30, lab, 24, INK, "rm")
        w = (x1 - x0) * v / 100
        sk.rect(x0, y + 8, w, 46, c, 3, fill=PALE[c])
        sk.text(x0 + w + 14, y + 30, f"{v:g}%", 26, c, "lm")
    sk.line(x0, 30, x0, 520, INK, 3, passes=1)
    sk.text(750, 555, "KLiCKe 500 人・同じ課題の 1,000 本から本当の本文を選べた割合（候補の本文と加工を知る攻撃者）", 22, GRAY, "mm")
    sk.text(750, 595, "間引きは書く過程の指標を崩し、差分プライバシーは記録全体では保証が足し合わさる。どの形も勧めない", 22, GRAY, "mm")
    sk.save(OUT + "chart_all_release.png")


# ---------------------------------------------------------------- 4 表と裏
def fig_layers():
    sk = Sk(1500, 680, 604)
    sk.rect(30, 20, 1440, 260, ORANGE, 3, fill=PALE[ORANGE])
    sk.text(70, 60, "表（余白・人が触れる面）", 30, ORANGE, "lm")
    for i, (a, b) in enumerate([("手跡", "行為の性質だけ"), ("同居者", "止まると見えてくる"),
                                ("しおり", "本人が挟み、戻す"), ("仕組みの面", "開いたときだけ")]):
        box(sk, 70 + i * 345, 110, 315, 140, ORANGE, [a, b], 28, 22, fill=False)
    varrow(sk, 400, 380, 290, ORANGE)
    varrow(sk, 1100, 380, 290, ORANGE)
    sk.text(750, 335, "表は、裏が「許した」と実測した量だけを使う", 28, INK, "mm")
    sk.rect(30, 390, 1440, 270, INDIGO, 3, fill=PALE[INDIGO])
    sk.text(70, 430, "裏（厳密さを担う）", 30, INDIGO, "lm")
    for i, (a, b) in enumerate([("観測と記録", "本文を保存しない"), ("推定（Mh-D）", "契機を作らない"),
                                ("申告（C4）", "無作為の時刻の枠"), ("3 つの検査", "予測・定義・漏れ")]):
        box(sk, 70 + i * 345, 480, 315, 140, INDIGO, [a, b], 28, 22, fill=False)
    sk.save(OUT + "fig_all_layers.png")


# ---------------------------------------------------------------- 5 違和感の場所
def fig_unease():
    sk = Sk(1500, 620, 605)
    sk.text(750, 30, "研究者の違和感（2026-11-26）: 全体が従来の GUI の形で硬い", 28, INK, "mm")
    items = [("入力の形", True, ORANGE), ("メディア表現", True, ORANGE), ("介入と関わり方", True, ORANGE),
             ("推論の形", False, INDIGO)]
    for i, (t, sel, c) in enumerate(items):
        x = 40 + i * 360
        sk.rect(x, 90, 320, 110, c, 3, fill=PALE[c] if sel else WHITE)
        sk.text(x + 160, 145, t, 30, INK, "mm")
        if sel:
            sk.check(x + 290, 110, 14, TEAL, 5)
    sk.text(1260, 235, "判断 1 では挙がらず、判断 13 で", 22, INDIGO, "mm")
    sk.text(1260, 268, "入力・ラベル・モデル・頑健さの全部", 22, INDIGO, "mm")
    sk.text(40, 330, "活かす感覚", 28, INK, "lm")
    box(sk, 260, 300, 360, 70, TEAL, ["道具・物の感覚"], 26)
    box(sk, 650, 300, 360, 70, TEAL, ["時間の感覚"], 26)
    sk.text(1040, 335, "（身体・気配は選ばれなかった）", 22, GRAY, "lm")
    sk.text(40, 440, "ワクワクの種類", 28, INK, "lm")
    box(sk, 260, 410, 360, 70, PLUM, ["仕組みが分かる快感"], 26)
    box(sk, 650, 410, 360, 70, PLUM, ["育つ楽しさ"], 26)
    box(sk, 1040, 410, 360, 70, PLUM, ["鏡の驚き"], 26)
    sk.text(750, 540, "育つ・鏡は「本人に自分の量を返さない」（ADR-025 D1）・「育たず溜まらない」（ADR-048）とぶつかる", 23, ORANGE, "mm")
    sk.text(750, 585, "→ 規則を変えずに両立させる形を探した（判断 4・8・10）", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_unease.png")


# ---------------------------------------------------------------- 7 二つの時計
def fig_clocks():
    sk = Sk(1500, 640, 607)
    box(sk, 40, 60, 560, 200, INDIGO, ["時計の時間", "朝・夕方・週（暦の日付）"], 32, 24)
    box(sk, 900, 60, 560, 200, TEAL, ["作業の時間", "打鍵・止まり・使い込み"], 32, 24)
    box(sk, 500, 360, 500, 200, OLIVE, ["同居者", "二つの時計が出会う所"], 32, 24)
    sk.arrow(320, 265, 560, 355, INDIGO, 4, 16)
    sk.text(300, 320, "姿だけを決める", 26, INDIGO, "mm")
    sk.text(300, 355, "（暦だけ・ゆっくり・経年変化）", 22, GRAY, "mm")
    sk.arrow(1180, 265, 940, 355, TEAL, 4, 16)
    sk.text(1200, 320, "現れ方だけを決める", 26, TEAL, "mm")
    sk.text(1200, 355, "（止まると見えてくる）", 22, GRAY, "mm")
    sk.text(750, 600, "混ぜない: 作業の時間から経過が読めると ADR-025 D1・ADR-056 D2 にぶつかる。本人からは何も溜めない", 23, ORANGE, "mm")
    sk.save(OUT + "fig_all_clocks.png")


# ---------------------------------------------------------------- 8 部品の仕分け（判断 7）
def fig_prune():
    sk = Sk(1500, 660, 608)
    cols = [(TEAL, "残す（段 1 で使う）", ["観測と記録・申告のカード", "手跡（背景・帯・止まりの層）", "HMM 0.5.0（床と手がかり）",
                                         "再生・提出・自己記述", "介入判断のロジック（評価用）"]),
            (INDIGO, "凍結する", ["壁紙に書く層（同居者を書く手段）", "招待の図像（しおりの後に比べる）", "層 A（スマホ側）",
                                 "使っていない Proposed の ADR", "G1（過去の検査の器）"]),
            (ORANGE, "削る候補（別のタスク）", ["Nudge のカードの面", "EH3 の割り当て・台帳・肖像", "メイン画面の計器盤の形",
                                            "3 状態の名前の残り", "古いリンクハブ"])]
    for i, (c, t, items) in enumerate(cols):
        x = 30 + i * 490
        sk.rect(x, 20, 450, 560, c, 3, fill=PALE[c])
        sk.text(x + 225, 65, t, 28, INK, "mm")
        for j, it in enumerate(items):
            sk.rect(x + 25, 110 + j * 90, 400, 70, c, 2, fill=WHITE)
            sk.text(x + 225, 145 + j * 90, it, 22, INK, "mm")
    sk.text(750, 625, "どれも研究者が 1 件ずつ決めた候補（判断 7）。実際に消すのは別のタスクで、段 1 の後のものもある", 22, GRAY, "mm")
    sk.save(OUT + "fig_all_prune.png")


# ---------------------------------------------------------------- 9 研究計画（段）
def fig_plan():
    sk = Sk(1500, 700, 609)
    sk.text(750, 25, "主の流れ（人のデータ）", 26, INK, "mm")
    steps = [(ORANGE, ["本人の段 1", "探索・手応えの", "カードを試す"]),
             (PLUM, ["3 名の確認", "事前登録を凍結", "C4 で H1〜H3"]),
             (INDIGO, ["Mh-D を直す", "C4 で学ぶ", "床・新・上限"]),
             (TEAL, ["採択後の群", "同じ事前登録で", "直接の再現"]),
             (OLIVE, ["段 2", "しおりあり／なし", "招待の比べは段 3"])]
    for i, (c, ls) in enumerate(steps):
        x = 20 + i * 296
        box(sk, x, 60, 260, 210, c, ls, 30, 23)
        if i < 4:
            harrow(sk, x + 262, 165, x + 294)
    sk.arrow(150, 330, 150, 280, ORANGE, 3, 12)
    sk.text(175, 318, "いまここ", 26, ORANGE, "lm")
    sk.text(750, 380, "並ぶ流れ（人のデータを使わずに進められるもの）", 26, INK, "mm")
    side = [(TEAL, ["3 つの検査の道具", "4 面の地図を出す", "手跡が最初の利用例"]),
            (PLUM, ["漏れの机上の検査", "手跡・同居者の姿が", "何を運ぶか"]),
            (INDIGO, ["論文の組み直し", "予測と定義を 1 本の", "方法の論文に"]),
            (GRAY, ["表の設計", "しおりの媒体・見た目", "同居者の姿・仕組みの面"])]
    for i, (c, ls) in enumerate(side):
        x = 40 + i * 365
        box(sk, x, 420, 330, 200, c, ls, 28, 22)
    sk.text(750, 665, "凍結・push・PR は、全体の直しとこのスライドでの議論の後", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_plan.png")


# ---------------------------------------------------------------- 10 少人数で強く言う形
def fig_smalln():
    sk = Sk(1500, 600, 610)
    x0, x1 = 360, 1400

    def X(v):
        return x0 + (v + 0.2) / 0.6 * (x1 - x0)
    sk.line(X(0), 40, X(0), 420, GRAY, 2, passes=1)
    sk.text(X(0), 25, "効果 0", 22, GRAY, "mm")
    rows = [("A さん（Windows・文章）", 0.12, 0.04, 0.20), ("B さん（macOS・コード）", 0.09, -0.02, 0.20),
            ("C さん（IME を主に使う）", 0.15, 0.06, 0.24)]
    for i, (lab, v, a, b) in enumerate(rows):
        y = 100 + i * 110
        sk.text(330, y, lab, 25, INK, "rm")
        sk.line(X(a), y, X(b), y, TEAL, 6, jit=0.3, passes=1)
        sk.ellipse(X(v), y, 11, 11, TEAL, 3, fill=TEAL)
    sk.line(x0, 430, x1, 430, INK, 3)
    sk.text(750, 470, "（形の説明のための仮の図。値は無い）", 22, GRAY, "mm")
    sk.text(750, 520, "人ごとの区間を主にし、3 名それぞれの結果の一致を見る。集団の平均・新しい人への当てはまりは言わない", 23, INK, "mm")
    sk.text(750, 562, "人数ではなく、1 人あたりの件数と作業の様式の対照（OS・文章とコード・IME）で選ぶ", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_smalln.png")


# ---------------------------------------------------------------- 11 いちばんの弱さ
def fig_weak():
    sk = Sk(1500, 660, 611)
    cards = [(ORANGE, "推定が弱い", ["停滞と短い休止を見分ける", "AUC: HMM 0.48〜0.54", "人の中で学んで 0.59 前後", "（O1・本人を含む 3 人）"]),
             (ORANGE, "正解のラベルが出ない", ["本人の段 1 で詰まりの申告は", "無作為の枠で 1/143", "言葉にしにくく、", "最中は気づかない"]),
             (PLUM, "寄与が伝わらない", ["予測と定義の論文 2 本は", "新しい寄与が無いとして", "査読に回らなかった", "→ 1 本の方法の論文へ"]),
             (INDIGO, "人数が少ない", ["確認は 3 名", "大学の立場で多く集めにくい", "→ 少人数で強く言える", "問いと設計へ"])]
    for i, (c, t, ls) in enumerate(cards):
        x = 20 + i * 370
        sk.rect(x, 30, 340, 520, c, 3, fill=PALE[c])
        sk.text(x + 170, 85, t, 28, INK, "mm")
        for j, l in enumerate(ls):
            sk.text(x + 170, 180 + j * 70, l, 23, INK if j < 2 else GRAY, "mm")
    sk.text(750, 610, "表のコンセプトは、裏の弱さを隠さずに保留する形（ADR-047）で成り立つ。裏を強くするのは別のタスク", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_weak.png")


# ---------------------------------------------------------------- 12 申告の板挟み
def fig_probe_tension():
    sk = Sk(1500, 560, 612)
    box(sk, 40, 60, 560, 260, ORANGE, ["割り込むカード", "無作為の時刻に出る", "関わりは本人が起こす", "という余白の形と食い違う"], 30, 23)
    box(sk, 900, 60, 560, 260, INDIGO, ["無作為の時刻の枠", "答えた停滞の偏りを避ける", "ラベルの主の枠（ADR-043 D5）", "減らすと質が落ちうる"], 30, 23)
    sk.arrow(610, 190, 890, 190, GRAY, 4, 16)
    sk.arrow(890, 220, 610, 220, GRAY, 4, 16)
    sk.text(750, 160, "引き換え", 26, GRAY, "mm")
    sk.text(750, 400, "解き方（判断 23）: 記録から見えることは聞かず、進みの手応えだけを言葉にさせない一手で", 26, INK, "mm")
    sk.text(750, 450, "無作為の時刻の枠は保つ。カードは 1 問・1 回押せば閉じる。3 名の版に入れる（凍結の前に本人で試す）", 23, GRAY, "mm")
    sk.text(750, 500, "手放すのは活動の内訳と、熟考と詰まりの区別。区別は段 2 以降に一部の回の 2 択で確かめる", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_probe.png")


# ---------------------------------------------------------------- 13 やめたもの・保ったもの
def fig_dropped():
    sk = Sk(1500, 620, 613)
    cols = [(ORANGE, "やめた", ["Wall（段階的な介入）", "Nudge を本体で出すこと", "EH3 の実施", "「詰まる前に」の言い方"]),
            (TEAL, "保った", ["本文を保存しない観測", "招待は採点しない", "推定は契機を作らない", "本人に自分の量を返さない"]),
            (INDIGO, "やらない", ["身体活動のセンシング", "打鍵の内容・URL の記録", "打鍵の少ない作業の主張", "大規模 N の確証研究"])]
    for i, (c, t, items) in enumerate(cols):
        x = 30 + i * 490
        sk.rect(x, 20, 450, 520, c, 3, fill=PALE[c])
        sk.text(x + 225, 70, t, 32, INK, "mm")
        for j, it in enumerate(items):
            sk.rect(x + 25, 120 + j * 100, 400, 78, c, 2, fill=WHITE)
            if i == 0:
                sk.cross(x + 55, 159 + j * 100, 12, ORANGE, 4)
            elif i == 1:
                sk.check(x + 55, 159 + j * 100, 12, TEAL, 4)
            sk.text(x + 240, 159 + j * 100, it, 23, INK, "mm")
    sk.text(750, 590, "ADR-015・018・040・049・017 D10・research-positioning §4.5・§9.3", 22, GRAY, "mm")
    sk.save(OUT + "fig_all_dropped.png")


# ---------------------------------------------------------------- 14 余白は描かない・現れる 4 つ
def dotted_frame(sk, x1, y1, x2, y2, col=GRAY):
    for k in range(int(x1), int(x2) - 10, 36):
        sk.line(k, y1, min(k + 18, x2), y1, col, 3, passes=1)
        sk.line(k, y2, min(k + 18, x2), y2, col, 3, passes=1)
    for k in range(int(y1), int(y2) - 10, 36):
        sk.line(x1, k, x1, min(k + 18, y2), col, 3, passes=1)
        sk.line(x2, k, x2, min(k + 18, y2), col, 3, passes=1)


def trace(sk, x, y, w, col=TEAL, width=5, amp=14, seed=0):
    import math
    pts = [(x + t, y + amp * math.sin(t / 26.0 + seed) + amp * 0.5 * math.sin(t / 9.0 + 2 * seed)) for t in range(0, int(w), 8)]
    sk.curve(pts, col, width)


def ribbon(sk, x, y, w=46, h=110, col=ORANGE):
    pts = [(x, y), (x + w, y), (x + w, y + h), (x + w / 2, y + h - 22), (x, y + h), (x, y)]
    sk.path(pts, col, 5)


def cohab(sk, x, y, col=OLIVE):
    for dx, dy, r in ((0, 0, 13), (40, -18, 9), (70, 10, 11), (28, 30, 7)):
        sk.ellipse(x + dx, y + dy, r, r, col, 3, fill=PALE[col])


def fig_margin():
    sk = Sk(1500, 720, 614)
    dotted_frame(sk, 40, 30, 1460, 580)
    sk.text(750, 72, "余白 ＝ 絵ではなく、何が現れ、何が現れず、何を判断しないかの約束の総体（描かない）", 25, INK, "mm")
    items = [(TEAL, "手（手跡）", ["手が動くと自分の跡", "時計: 作業の時間", "運ばない: 量・累計"]),
             (OLIVE, "同居者", ["止まると見えてくる", "姿は暦の日付だけ", "運ばない: 経過・判断"]),
             (ORANGE, "しおり", ["本人が一手で挟み、戻す", "余白が静かになる", "ラベルにしない"]),
             (PLUM, "仕組みの面", ["開いたときだけ", "短い答え合わせ", "運ばない: 本人の量"])]
    for i, (c, a, ls) in enumerate(items):
        x = 80 + i * 345
        sk.rect(x, 120, 315, 420, c, 3, fill=PALE[c])
        sk.text(x + 157, 165, a, 30, INK, "mm")
        if i == 0:
            trace(sk, x + 40, 255, 235)
        elif i == 1:
            cohab(sk, x + 110, 250)
        elif i == 2:
            ribbon(sk, x + 134, 205, col=ORANGE)
        else:
            sk.rect(x + 95, 215, 125, 85, PLUM, 3, fill=WHITE)
            for j in range(3):
                sk.line(x + 112, 237 + j * 22, x + 200, 237 + j * 22, GRAY, 3, passes=1)
        for j, l in enumerate(ls):
            sk.text(x + 157, 375 + j * 50, l, 23, INK if j == 0 else GRAY, "mm")
    sk.text(750, 625, "余白は本人の状態を判断せず、自分の仕組みだけを明かす。キャラクターも層も描かない（判断 9・16・18）", 24, GRAY, "mm")
    sk.text(750, 672, "表は、裏が「許した」と実測した量だけを使う（前提の約束）", 24, GRAY, "mm")
    sk.save(OUT + "fig_all_margin.png")


# ---------------------------------------------------------------- 15 しおりの体験の核（4 つの段）
def fig_bookmark():
    sk = Sk(1500, 700, 615)
    steps = [(TEAL, "1. 手を動かす", "行為に応じて手跡が立つ", "状態名・点数・累計は出さない"),
             (OLIVE, "2. 手が止まる", "跡が静まり、同居者が見える", "考え中か離席かを決めない"),
             (ORANGE, "3. しおりを挟む", "本人が一手で区切りを作る", "余白は静かに。応答を求めない"),
             (INDIGO, "4. 戻す", "挟んだ時の手跡を一度見せ", "今の手へ移る。理由を聞かない")]
    for i, (c, t, a, b) in enumerate(steps):
        x = 20 + i * 370
        sk.rect(x, 30, 330, 290, c, 3, fill=WHITE)
        sk.text(x + 165, 70, t, 29, c, "mm")
        if i == 0:
            trace(sk, x + 40, 190, 250, TEAL, 6)
        elif i == 1:
            trace(sk, x + 40, 170, 120, TEAL, 3, amp=6)
            cohab(sk, x + 200, 200)
        elif i == 2:
            ribbon(sk, x + 140, 120, w=50, h=130, col=ORANGE)
            sk.text(x + 165, 290, "（記録は止めない）", 21, GRAY, "mm")
        else:
            for k in range(x + 30, x + 150, 22):
                sk.line(k, 140, k + 11, 140, GRAY, 2, passes=1)
                sk.line(k, 240, k + 11, 240, GRAY, 2, passes=1)
            sk.line(x + 30, 140, x + 30, 240, GRAY, 2, passes=1)
            sk.line(x + 150, 140, x + 150, 240, GRAY, 2, passes=1)
            trace(sk, x + 40, 190, 100, TEAL, 3, amp=8, seed=1)
            sk.arrow(x + 160, 190, x + 200, 190, GRAY, 3, 12)
            trace(sk, x + 210, 190, 95, TEAL, 6, amp=10, seed=2)
        sk.text(x + 165, 370, a, 24, INK, "mm")
        sk.text(x + 165, 415, b, 22, GRAY, "mm")
        if i < 3:
            harrow(sk, x + 333, 175, x + 367)
    sk.text(750, 500, "「しおりを挟む」は、作業が未完でも自分で区切りを作れる操作の比喩", 26, INK, "mm")
    sk.text(750, 548, "詰まりの申告・休憩の完了・集中の採点にはしない。離れる長さと戻る時は本人が決める（ADR-018 D2）", 23, GRAY, "mm")
    sk.text(750, 610, "媒体の候補: キー・画面の縁を引く動き・机上の小さな二位置の道具（未決）", 23, GRAY, "mm")
    sk.text(750, 655, "どの媒体でも、短い操作で戻せ、作業アプリの入力を妨げないこと", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_bookmark.png")


# ---------------------------------------------------------------- 16 しおりの 3 つの約束（判断 19）
def fig_bookmark_rules():
    sk = Sk(1500, 640, 616)
    cols = [(INDIGO, "一時停止と分ける", ["しおりの間も記録は続く", "変えるのは表示だけ", "記録の稼働の表示はそのまま", "止めたいときは一時停止"]),
            (TEAL, "記録は時刻だけ", ["挟む・戻すの時刻だけ", "推定の入力にもラベルにも", "使わない（ADR-023 D2）", "再開はあり・なしで分けて報告"]),
            (ORANGE, "戻すと、挟んだ時の手跡", ["1 枚だけ保ち、一度見せる", "次に挟むと上書きする", "離れた長さは表さない", "根拠: 直前を指す目立つ手がかり"])]
    for i, (c, t, ls) in enumerate(cols):
        x = 30 + i * 490
        sk.rect(x, 20, 450, 470, c, 3, fill=PALE[c])
        sk.text(x + 225, 70, t, 29, INK, "mm")
        for j, l in enumerate(ls):
            sk.text(x + 225, 160 + j * 80, l, 23, INK if j < 2 else GRAY, "mm")
    sk.text(750, 545, "確かめること: 手跡を 1 枚保つことが「育たず溜まらない」（ADR-048）に当たらないかを、漏れの検査で", 23, ORANGE, "mm")
    sk.text(750, 595, "評価で避けること: 再開の速さを良し悪しにしない・しおりを使った回数を成功として読まない", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_bookmark_rules.png")


# ---------------------------------------------------------------- 17 誰が起こすか
def fig_origin():
    sk = Sk(1500, 620, 617)
    rows = [(TEAL, "作業の行為", "手跡と同居者の現れ方が変わる", "今ある（段 1 の後期）", "状態の判定や休む指示として読まれないか"),
            (ORANGE, "本人", "しおりを挟む・戻す", "最初に作る核", "直感的に使え、作業への復帰に役立つか"),
            (INDIGO, "余白の側", "しおりを使える機会を控えめに示す", "核を確かめた後に比べる", "招待の利益が割り込みの負担を上回るか")]
    sk.text(170, 40, "起点", 24, GRAY, "mm")
    sk.text(560, 40, "候補", 24, GRAY, "mm")
    sk.text(930, 40, "順番", 24, GRAY, "mm")
    sk.text(1260, 40, "まだ言えないこと", 24, GRAY, "mm")
    for i, (c, a, b, o, q) in enumerate(rows):
        y = 75 + i * 150
        sk.rect(30, y, 1440, 125, c, 3, fill=PALE[c] if i == 1 else WHITE)
        sk.text(170, y + 62, a, 29, INK, "mm")
        sk.text(560, y + 62, b, 24, INK, "mm")
        sk.text(930, y + 62, o, 24, c, "mm")
        sk.text(1262, y + 62, q, 20, GRAY, "mm")
    sk.text(750, 545, "右上の Nudge のカードと招待の図像は中心に置かない。研究用の質問カードは介入と用途が違うので別に扱う", 23, INK, "mm")
    sk.text(750, 590, "招待の効果は、招待のなし／ありを比べないと分からない（自発の場面だけでは言えない）", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_origin.png")


# ---------------------------------------------------------------- 18 全体のどこが動くか
def fig_ripple():
    sk = Sk(1500, 860, 618)
    rows = [("表（余白）", "現れる 4 つ（手・同居者・しおり・仕組みの面）", "描かない・量を返さない", ORANGE),
            ("入力", "しおりの操作の入口が 1 つ増える", "打鍵の観測・本文を保存しない", ORANGE),
            ("記録", "挟む・戻すの時刻の事象が増える", "一時停止・削除・提出の流れ", ORANGE),
            ("推定（Mh-D）", "なし（しおりを入力にもラベルにもしない）", "推定は契機を作らない", INDIGO),
            ("介入の判定", "働きかけは「しおりの機会」を示す候補に", "判断のロジックは評価に残す", ORANGE),
            ("申告（C4）", "類を聞かず、進みの手応えを一手で", "無作為の時刻の枠", ORANGE),
            ("アウトカム", "再開をしおりあり・なしで分ける", "再開の定義（時計の事実）", ORANGE),
            ("漏れの検査", "保った手跡 1 枚を対象に足す", "描き直しと 2 つの予測器", ORANGE),
            ("研究計画", "段 2 はしおりあり／なし・招待は段 3", "段 1 の形（56 日・前期と後期）", ORANGE)]
    sk.text(180, 30, "層", 24, GRAY, "mm")
    sk.text(700, 30, "動く", 24, ORANGE, "mm")
    sk.text(1205, 30, "変わらない", 24, INDIGO, "mm")
    for i, (a, b, c, col) in enumerate(rows):
        y = 60 + i * 82
        sk.rect(30, y, 300, 68, col, 3, fill=PALE[col])
        sk.text(180, y + 34, a, 25, INK, "mm")
        sk.rect(350, y, 700, 68, col, 2, fill=WHITE if col == INDIGO else PALE[ORANGE])
        sk.text(700, y + 34, b, 22, INK if col == ORANGE else GRAY, "mm")
        sk.rect(1070, y, 400, 68, INDIGO, 2, fill=WHITE)
        sk.text(1270, y + 34, c, 21, INK, "mm")
    sk.text(750, 825, "裏の厳密さ（観測・推定・3 つの検査）は変えない。動くのは表の構成・入力と記録に 1 つずつ・申告のカード・段 2・言葉", 22, GRAY, "mm")
    sk.save(OUT + "fig_all_ripple.png")


# ---------------------------------------------------------------- 19 研究として確かめること
def fig_bookcheck():
    sk = Sk(1500, 600, 619)
    cards = [(TEAL, "意味", ["説明の前に触れて", "何が起きたと思うか", "監視・指示・成績と", "読まれないか"]),
             (OLIVE, "操作", ["使いたい場面・", "使わない理由・誤操作", "戻る負担", "キー・縁・実物の差"]),
             (ORANGE, "しおりの効果", ["あり／なしを", "人の中で日ごとに", "無作為に比べる", "招待はその後"]),
             (INDIGO, "質問の負担", ["無作為の問いの", "延期・無回答・復帰", "しおりを正解の", "ラベルにしない"]),
             (PLUM, "表現の境界", ["手跡・同居者・", "保った 1 枚から", "判断や本人の量が", "読めないか"])]
    for i, (c, t, ls) in enumerate(cards):
        x = 20 + i * 296
        sk.rect(x, 30, 270, 440, c, 3, fill=PALE[c])
        sk.text(x + 135, 80, t, 29, INK, "mm")
        for j, l in enumerate(ls):
            sk.text(x + 135, 170 + j * 70, l, 22, INK if j < 2 else GRAY, "mm")
    sk.text(750, 530, "意味と操作は機械の検査では分からない。表現の境界は記録から描き直して机上で先に回せる", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_bookcheck.png")


# ---------------------------------------------------------------- 11-28 一般向けの 1 章
def fig_oneline():
    from sketch import person, laptop, desk, cloud
    sk = Sk(1500, 640, 620)
    desk(sk, 40, 470, 400)
    laptop(sk, 260, 400, 170)
    person(sk, 170, 270, 1.6, arms="chin")
    cloud(sk, 150, 110, 230, 110)
    sk.text(150, 110, "考えている？", 26, INK, "mm")
    cloud(sk, 380, 170, 250, 110)
    sk.text(380, 170, "行き詰まった？", 26, INK, "mm")
    sk.text(255, 460, "手が止まった", 26, GRAY, "mm")
    harrow(sk, 520, 300, 640)
    box(sk, 650, 210, 330, 180, INDIGO, ["ツールは", "見分けられる？", "どこまで？"], 32, 26)
    sk.arrow(990, 260, 1110, 150, TEAL, 4, 16)
    sk.arrow(990, 340, 1110, 450, ORANGE, 4, 16)
    box(sk, 1120, 60, 360, 170, TEAL, ["見分けられる所", "だけで手を出す"], 30, 26)
    box(sk, 1120, 370, 360, 170, ORANGE, ["見分けられない所は", "口を出さず本人に任せる"], 28, 24)
    sk.text(750, 600, "記録するのは打鍵の時刻と種類だけ。書いた文章は残さない", 26, INK, "mm")
    sk.save(OUT + "fig_all_oneline.png")


def fig_diff():
    sk = Sk(1500, 760, 621)
    rows = [("止まり", "悪いもの・減らす対象", "考える時間も入っている。一律に消さない"),
            ("ツールの役", "状態を当てて、先回りで知らせる", "当てられる所だけで動き、他は本人に返す"),
            ("確かめ方", "当てる精度を 1 つの数で示す", "定義を変えても残るか・中身が漏れないかまで測る"),
            ("記録", "中身を見ないから安全、とみなす", "時刻と種類だけでも漏れうると測り、出す量を絞る"),
            ("本人に返すもの", "点数・集中度・作業時間", "点数は返さない。手の跡と、自分で挟むしおり")]
    sk.text(190, 30, "", 24, GRAY, "mm")
    sk.text(590, 30, "これまでの発想", 28, GRAY, "mm")
    sk.text(1170, 30, "GSE", 30, ORANGE, "mm")
    for i, (a, b, c) in enumerate(rows):
        y = 70 + i * 130
        sk.rect(30, y, 300, 110, INDIGO, 3, fill=PALE[INDIGO])
        sk.text(180, y + 55, a, 27, INK, "mm")
        sk.rect(350, y, 480, 110, GRAY, 2, fill=WHITE)
        sk.text(590, y + 55, b, 23, GRAY, "mm")
        harrow(sk, 835, y + 55, 865)
        sk.rect(870, y, 600, 110, ORANGE, 3, fill=PALE[ORANGE])
        sk.text(1170, y + 55, c, 23, INK, "mm")
    sk.text(750, 735, "「これまでの発想」は特定の製品ではなく、よくある設計の考え方（2026-10 までの GSE 自身も含む）", 21, GRAY, "mm")
    sk.save(OUT + "fig_all_diff.png")


def fig_value():
    sk = Sk(1500, 700, 622)
    cols = [(TEAL, "使う人に", "狙い（これから確かめる）", ["見張られている感じが少ない", "考える時間を邪魔されにくい", "自分で区切れて、戻りやすい"]),
            (INDIGO, "作る人・研究に", "すでに示したこと", ["推定で止まりの手前は当てられなかった", "止まりの定義で結論が動く", "中身を残さなくても漏れうる"]),
            (ORANGE, "これから出せるもの", "道具と地図", ["どこまで言えるかの地図", "同じ検査を回す道具", "控えめに関わる画面の形"])]
    for i, (c, t, sub, items) in enumerate(cols):
        x = 30 + i * 490
        sk.rect(x, 20, 450, 600, c, 3, fill=PALE[c])
        sk.text(x + 225, 70, t, 32, INK, "mm")
        sk.text(x + 225, 115, sub, 23, c, "mm")
        for j, it in enumerate(items):
            sk.rect(x + 25, 160 + j * 145, 400, 115, c, 2, fill=WHITE)
            sk.text(x + 225, 217 + j * 145, it, 23, INK, "mm")
    sk.text(750, 665, "使う人への効き目はまだ確かめていない。言えるのは、検査で示したことと、作れる道具まで", 23, GRAY, "mm")
    sk.save(OUT + "fig_all_value.png")


if __name__ == "__main__":
    for f in (fig_oneline, fig_diff, fig_value, fig_question, fig_history, chart_release, fig_layers, fig_unease, fig_margin, fig_bookmark, fig_bookmark_rules, fig_origin, fig_ripple, fig_bookcheck, fig_clocks, fig_prune,
              fig_plan, fig_smalln, fig_weak, fig_probe_tension, fig_dropped):
        f()
        print(f.__name__)
