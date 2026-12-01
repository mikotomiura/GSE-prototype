"""技術版の 2 版（GSE_project_tech_v2.pptx）で新しく描く図（略は tc）。

出どころ: .steering/20261126-gse-concept-field-companion/design.md（2026-12-01・判断 26〜31）・
/Users/johnd/GSE-prototype-s1-shiori/src-tauri/src/analysis/probe_arbiter.rs の冒頭のコメントと定数・
probe_scheduler.rs の ProbeConfig::default()・ADR-059（しおり・Accepted）。
本人の記録の中身・日ごとの値は描かない。決めていないこと・まだ作っていないものは「これから」「案」「未決」と書く。
図の文字は textlay.SkT で記録し、組む側でネイティブの文字として重ねる（handdrawn-deck Skill のルール 2b）。
幅 1200px の図を 11.8 インチに置くので、26px でおよそ 18pt。
実行: .venv/bin/python figs_v2tc.py（img/ に fig_v2tc_*.png と .json を書く）"""
from figs import PALE
from sketch import INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT
from textlay import SkT

W = 1200


def box(sk, x, y, w, h, col, lines, size=30, sub=26, fill=True, sub_col=GRAY, dashed=False):
    if dashed:
        _dash_rect(sk, x, y, w, h, col)
    else:
        sk.rect(x, y, w, h, col, 3, fill=PALE.get(col, WHITE) if fill else WHITE)
    lh = [size * 1.4] + [sub * 1.4] * (len(lines) - 1)
    top = y + h / 2 - sum(lh) / 2
    for i, t in enumerate(lines):
        sk.text(x + w / 2, top + lh[i] / 2, t, size if i == 0 else sub, INK if i == 0 else sub_col, "mm")
        top += lh[i]


def _dash_rect(sk, x, y, w, h, col, step=22):
    for xx in range(int(x), int(x + w - 8), step):
        e = min(xx + 12, x + w)
        sk.line(xx, y, e, y, col, 3, jit=0.5, passes=1)
        sk.line(xx, y + h, e, y + h, col, 3, jit=0.5, passes=1)
    for yy in range(int(y), int(y + h - 8), step):
        e = min(yy + 12, y + h)
        sk.line(x, yy, x, e, col, 3, jit=0.5, passes=1)
        sk.line(x + w, yy, x + w, e, col, 3, jit=0.5, passes=1)


def harrow(sk, x1, y, x2, col=GRAY):
    sk.arrow(x1, y, x2, y, col, 4, 16)


def varrow(sk, x, y1, y2, col=GRAY):
    sk.arrow(x, y1, x, y2, col, 4, 16)


def _ribbon(sk, x, y, h=70, col=ORANGE):
    sk._poly([(x, y), (x + 34, y), (x + 34, y + h), (x + 17, y + h - 16), (x, y + h), (x, y)], col, 4)


def _tag(sk, x, y, s, col=GRAY):
    """「これから」などの小さな札（中心 x, y）"""
    w = 26 * len(s) + 30
    sk.rect(x - w / 2, y - 22, w, 44, col, 2, fill=WHITE, jit=0.8)
    sk.text(x, y, s, 26, col, "mm")


# ---------------------------------------------------------------- 全体像
def fig_whole():
    sk = SkT(W, 500, 801)
    cols = [("観測", ["本文を", "保存しない"], TEAL, ["入力の層", "キーの種類と時刻", "IME・フォーカス"]),
            ("検査", ["分かる範囲を", "先に測る"], INDIGO, ["gse-replay と", "検査の道具", "予測・定義・漏れ"]),
            ("表", ["手跡としおり", "量を返さない"], PLUM, ["画面の窓", "手跡の背景と帯", "しおりの入口"]),
            ("関わり", ["問う・誘う", "くじから始める"], ORANGE, ["調停器", "候補 → 抑止", "→ 機会 → くじ"])]
    for i, (a, ls, c, tech) in enumerate(cols):
        x = 10 + i * 300
        box(sk, x, 10, 260, 160, c, [a] + ls, 32, 26)
        if i < 3:
            harrow(sk, x + 263, 90, x + 297)
        varrow(sk, x + 130, 174, 200)
        box(sk, x, 204, 260, 140, c, tech, 28, 26, fill=False)
    _dash_rect(sk, 610, 395, 580, 100, INDIGO)
    sk.text(900, 425, "推定器 Mh-D（今は HMM 0.5.0）", 28, INDIGO, "mm")
    sk.text(900, 467, "くじに勝てたら時機を任される挑戦者", 26, INK, "mm")
    sk.arrow(1150, 390, 1150, 350, INDIGO, 3, 12)
    sk.text(20, 425, "推定器は割付にも結果にも使わない", 28, PLUM, "lm")
    sk.text(20, 467, "比べは打鍵としおりの記録から機械で数える", 26, GRAY, "lm")
    sk.save(OUT + "fig_v2tc_whole.png")


# ---------------------------------------------------------------- 推定
def fig_challenger():
    sk = SkT(W, 470, 802)
    steps = [("段 1", ["くじで出し", "確率つきで記録"], ORANGE, False),
             ("門（案）", ["学習器の上限", "記録で机上の評価"], INDIGO, True),
             ("段 2（案）", ["同じ見た目の誘い", "推定器 対 くじ"], INDIGO, True),
             ("結果", ["勝てば時機を任す", "負ければくじのまま"], TEAL, True)]
    for i, (a, ls, c, dashed) in enumerate(steps):
        x = 10 + i * 300
        box(sk, x, 20, 265, 170, c, [a] + ls, 30, 26, dashed=dashed)
        if i < 3:
            harrow(sk, x + 268, 105, x + 297)
    sk.rect(10, 250, 1180, 200, GRAY, 3, fill=PALE[GRAY])
    sk.text(40, 290, "今の推定器の扱い", 30, PLUM, "lm")
    sk.text(40, 340, "HMM 0.5.0 は段 1 の終わりまで直さない（ADR-044）", 26, INK, "lm")
    sk.text(40, 383, "調停器の入力に推定の欄が無い（検査で縛る）", 26, INK, "lm")
    sk.text(40, 426, "直しは段 1 の後に、記録で学ぶ計画（案）", 26, INK, "lm")
    sk.text(1160, 300, "点線は", 26, GRAY, "rm")
    sk.text(1160, 342, "まだ決めていない段", 26, GRAY, "rm")
    sk.save(OUT + "fig_v2tc_challenger.png")


# ---------------------------------------------------------------- 段 1 の調停器
def fig_arbiter():
    sk = SkT(W, 520, 803)
    box(sk, 10, 30, 200, 190, GRAY, ["候補の時刻", "種から決まる", "間隔も無作為", "最大 22 分"], 28, 26)
    harrow(sk, 213, 125, 243)
    # 抑止の連鎖（先頭から順）
    sk.rect(247, 10, 330, 380, PLUM, 3, fill=PALE[PLUM])
    sk.text(412, 42, "抑止の連鎖（順に）", 28, PLUM, "mm")
    chain = ["1 しおりの間", "2 離席 180 秒", "3 始めの 31 秒", "4 空け 6 分", "5 20 分に 2 回", "6 別のカード"]
    for j, t in enumerate(chain):
        sk.text(275, 92 + j * 48, t, 26, INK, "lm")
    varrow(sk, 412, 393, 425)
    box(sk, 247, 430, 330, 80, GRAY, ["出さずに記録（理由つき）"], 26, 26, fill=False)
    harrow(sk, 580, 125, 610)
    box(sk, 614, 60, 150, 130, TEAL, ["機会", "全部を通過"], 28, 26)
    sk.text(689, 225, "区切りか最中か", 26, TEAL, "mm")
    sk.text(689, 263, "を記録", 26, TEAL, "mm")
    harrow(sk, 767, 125, 797)
    box(sk, 801, 60, 130, 130, ORANGE, ["くじ", "1/3 ずつ"], 30, 26)
    arms = [("問う", "カード", INDIGO), ("誘う", "タブが伸びる", ORANGE), ("何もしない", "枠だけ", GRAY)]
    for i, (a, b, c) in enumerate(arms):
        y = 10 + i * 112
        box(sk, 975, y, 215, 100, c, [a, b], 28, 26)
        sk.arrow(933, 125, 971, y + 50, GRAY, 3, 12)
    _tag(sk, 866, 240, "これから", ORANGE)
    sk.rect(614, 370, 576, 140, TEAL, 3, fill=PALE[TEAL])
    sk.text(902, 405, "どの腕でも、その後を同じ窓で記録", 26, INK, "mm")
    sk.text(902, 447, "腕と確率も記録（これから）", 26, INK, "mm")
    sk.text(902, 489, "種から再生: gse-replay --probes", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2tc_arbiter.png")


def fig_log():
    sk = SkT(W, 500, 804)
    # 時間の線と候補
    sk.line(30, 110, 1170, 110, INK, 3)
    sk.text(1170, 150, "時間 →", 26, GRAY, "rm")
    marks = [(120, "x", "しおりの間", PLUM), (300, "x", "空け 6 分", PLUM), (500, "o", "問う", INDIGO),
             (700, "o", "何もしない", GRAY), (900, "o", "誘う", ORANGE)]
    for x, k, lab, c in marks:
        if k == "x":
            sk.cross(x, 110, 20, PLUM, 5)
        else:
            sk.ellipse(x, 110, 18, 18, c, 4, fill=PALE.get(c, WHITE))
        sk.text(x, 55, lab, 26, c, "mm")
    sk.text(30, 160, "x 出さなかった候補　o 機会（くじを引いた）", 26, GRAY, "lm")
    # 行の種類
    sk.rect(10, 210, 570, 280, TEAL, 3, fill=PALE[TEAL])
    sk.text(295, 245, "今ある行（v0.1.49）", 30, TEAL, "mm")
    for j, t in enumerate(["probe_suppressed: 理由", "probe_assignment: 層", "shiori: 時刻・向き・by", "day_question: 日の問い"]):
        sk.text(40, 300 + j * 48, t, 26, INK, "lm")
    _dash_rect(sk, 620, 210, 570, 280, ORANGE)
    sk.text(905, 245, "足す行（これから・名前は未決）", 28, ORANGE, "mm")
    for j, t in enumerate(["腕と割付の確率", "機会が区切りか最中か", "誘いの開閉の時刻", "本文・推定の値は入らない"]):
        sk.text(650, 300 + j * 48, t, 26, INK if j < 3 else PLUM, "lm")
    sk.save(OUT + "fig_v2tc_log.png")


def fig_shiori():
    sk = SkT(W, 500, 805)
    box(sk, 10, 30, 230, 140, ORANGE, ["挟む", "トレイの項目", "（一手）"], 30, 26)
    harrow(sk, 243, 100, 278)
    box(sk, 282, 30, 300, 140, GRAY, ["shiori の行", "t・on: true", "by: person"], 28, 26, fill=False)
    harrow(sk, 585, 100, 620)
    effects = [("調停器", "抑止の先頭 bookmark", PLUM), ("手跡（on の日）", "その 1 枚で止め淡く", TEAL),
               ("記録", "止めない・続く", INDIGO)]
    for i, (a, b, c) in enumerate(effects):
        y = 10 + i * 100
        box(sk, 625, y, 565, 88, c, [a, b], 28, 26)
    _ribbon(sk, 25, 365, 60, TEAL)
    box(sk, 75, 330, 235, 140, TEAL, ["戻る", "本人が決めた時"], 30, 26)
    harrow(sk, 313, 400, 348)
    box(sk, 352, 330, 300, 140, GRAY, ["shiori の行", "t・on: false", "by: person／quit"], 28, 26, fill=False)
    harrow(sk, 655, 400, 690)
    box(sk, 694, 330, 496, 140, TEAL, ["止めた 1 枚を見せて今へ", "1.5 秒見せて 1 秒で寄せる", "離れた長さは渡さない"], 28, 26)
    sk.save(OUT + "fig_v2tc_shiori.png")


# ---------------------------------------------------------------- 鏡
def fig_bbit():
    sk = SkT(W, 500, 806)
    sk.text(20, 35, "打鍵の時刻と種類", 28, INK, "lm")
    xs = [40, 62, 90, 160, 178, 196, 300, 330, 420, 445, 470, 560, 600, 640, 690]
    for x in xs:
        sk.line(x + 20, 70, x + 20, 115, INK, 3, jit=0.4, passes=1)
    for i in range(4):
        x = 40 + i * 180
        sk.rect(x, 140, 170, 60, INDIGO, 3, fill=PALE[INDIGO])
        sk.text(x + 85, 170, f"窓 {i + 1}", 26, INK, "mm")
        varrow(sk, x + 85, 204, 240)
        sk.rect(x + 25, 245, 120, 56, ORANGE, 3, fill=WHITE)
        sk.text(x + 85, 273, ["01", "11", "00", "10"][i], 28, ORANGE, "mm")
    sk.text(40, 340, "窓ごとに b ビットまでの入力（図は b = 2）", 26, ORANGE, "lm")
    harrow(sk, 760, 273, 800)
    sk.rect(805, 150, 380, 210, TEAL, 3, fill=WHITE)
    sk.curve([(830, 300), (880, 250), (930, 290), (990, 220), (1060, 280), (1150, 230)], TEAL, 5)
    sk.text(995, 185, "手跡の描画", 28, TEAL, "mm")
    sk.rect(10, 385, 1180, 105, PLUM, 3, fill=PALE[PLUM])
    sk.text(40, 418, "窓 w 個からの照合の成功率 ≦ 2^(b・w) ／ N", 30, INK, "lm")
    sk.text(40, 462, "N は候補の数（一様な事前分布。偏るときは min-entropy の形で書く）", 26, GRAY, "lm")
    sk.save(OUT + "fig_v2tc_bbit.png")


def fig_observers():
    sk = SkT(W, 520, 807)
    # 同じ刺激: 2 枚の面
    for i, (lab, c) in enumerate((("A", TEAL), ("B", TEAL))):
        x = 470 + i * 140
        sk.rect(x, 20, 120, 100, c, 3, fill=WHITE)
        sk.curve([(x + 10, 90), (x + 40, 60), (x + 70, 85), (x + 110, 45)], c, 4)
        sk.text(x + 60, 145, lab, 28, INK, "mm")
    sk.text(600, 190, "同じ刺激: 片方は今の打鍵、片方は別の日の自分の再生", 26, GRAY, "mm")
    obs = [("本人", ["どちらが今の自分か", "2 択・1 日 1 回・約 1 分"], TEAL, 10),
           ("理想の観測者", ["今の打鍵の時刻を持ち", "画面との相関で当てる"], INDIGO, 410),
           ("攻撃者", ["時刻を持たず画面だけ", "本文・誰か・判断・経過"], PLUM, 810)]
    for a, ls, c, x in obs:
        box(sk, x, 262, 380, 150, c, [a] + ls, 30, 26)
    sk.arrow(520, 212, 220, 256, GRAY, 3, 12)
    sk.arrow(600, 212, 600, 256, GRAY, 3, 12)
    sk.arrow(680, 212, 980, 256, GRAY, 3, 12)
    sk.text(200, 445, "本人 対 観測者: 見分けは", 26, INK, "mm")
    sk.text(200, 485, "随伴性の検出で尽きるか", 26, INK, "mm")
    sk.text(1000, 445, "攻撃者: 上限の内か", 26, INK, "mm")
    sk.text(1000, 485, "時刻だけの予測器を超えるか", 26, INK, "mm")
    sk.text(600, 450, "b を試行ごとに", 26, ORANGE, "mm")
    sk.text(600, 490, "無作為に変える", 26, ORANGE, "mm")
    sk.save(OUT + "fig_v2tc_observers.png")


# ---------------------------------------------------------------- これから作るもの
def fig_build():
    sk = SkT(W, 500, 808)
    cards = [("調停器", ["腕の割付", "記録の行種"], ORANGE),
             ("しおりの入口", ["右の縁のタブ", "両 OS"], ORANGE),
             ("再生の一致", ["gse-replay", "--probes"], TEAL),
             ("手跡の入力", ["窓ごと", "b ビットに縛る"], PLUM),
             ("鏡の課題", ["窓と試行の行", "本文なし"], PLUM),
             ("過去の再生", ["本人の時刻列を", "端末の中だけで"], PLUM),
             ("机上の道具", ["理想の観測者", "と攻撃者"], INDIGO),
             ("上限の証明", ["縛る", "単体テスト"], INDIGO)]
    for i, (a, ls, c) in enumerate(cards):
        x = 10 + (i % 4) * 297
        y = 10 + (i // 4) * 200
        box(sk, x, y, 280, 180, c, [a] + ls, 30, 26)
    sk.text(600, 455, "変えない: 本文を保存しない ・ 生ログを外へ送らない ・ 本人に量を返さない", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2tc_build.png")


if __name__ == "__main__":
    for f in (fig_whole, fig_challenger, fig_arbiter, fig_log, fig_shiori, fig_bbit, fig_observers, fig_build):
        f()
        print(f.__name__)
