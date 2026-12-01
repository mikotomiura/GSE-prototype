"""概要版の 2 版（GSE_project_overview_v2.pptx）のために足した図。

出どころ: .steering/20261126-gse-concept-field-companion/（design.md 2026-12-01 版・判断 26〜31・inventory-v2.md）。
一般の人向けに、新しいコンセプトを短い言葉で描く。本人の記録の中身・日ごとの値は描かない。
図の文字は textlay.SkT で記録し、組む側でネイティブの文字として重ねる（handdrawn-deck Skill のルール 2b）。
幅 1200px の図を 11.8 インチに置くので、26px でおよそ 18pt。
実行: .venv/bin/python figs_v2ov.py（img/ に fig_v2ov_*.png と .json を書く）"""
import math

from figs import PALE
from sketch import INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT, person, laptop
from textlay import SkT

W = 1200


def box(sk, x, y, w, h, col, lines, size=30, sub=26, fill=True, sub_col=GRAY):
    sk.rect(x, y, w, h, col, 3, fill=PALE.get(col, WHITE) if fill else WHITE)
    lh = [size * 1.4] + [sub * 1.4] * (len(lines) - 1)
    top = y + h / 2 - sum(lh) / 2
    for i, t in enumerate(lines):
        sk.text(x + w / 2, top + lh[i] / 2, t, size if i == 0 else sub, INK if i == 0 else sub_col, "mm")
        top += lh[i]


def harrow(sk, x1, y, x2, col=GRAY):
    sk.arrow(x1, y, x2, y, col, 4, 16)


def dice(sk, cx, cy, s=80):
    sk.rect(cx - s / 2, cy - s / 2, s, s, INK, 3, fill=WHITE)
    q = s / 4
    for dx, dy in ((-q, -q), (0, 0), (q, q)):
        r = s / 13
        sk.d.ellipse([(cx + dx - r) * 2, (cy + dy - r) * 2, (cx + dx + r) * 2, (cy + dy + r) * 2], fill=INK)


def ribbon(sk, x, y, h=70, w=34, col=ORANGE):
    sk._poly([(x, y), (x + w, y), (x + w, y + h), (x + w / 2, y + h - 16), (x, y + h), (x, y)], col, 4)


def ticks(sk, x1, x2, y, gap, col=INK, hh=14):
    x = x1
    while x < x2:
        sk.line(x, y - hh, x, y + hh, col, 3, jit=0.5, passes=1)
        x += gap


# ---------------------------------------------------------------- ひとことで（GSE 全体）
def fig_whole():
    sk = SkT(W, 470, 801)
    cols = [("観測", ["打った中身は", "保存しない"], TEAL),
            ("検査", ["何が言えるかを", "先に確かめる"], INDIGO),
            ("表", ["手の跡としおり", "数字は返さない"], PLUM),
            ("関わり", ["問う・誘うは", "くじから始める"], ORANGE)]
    for i, (a, ls, c) in enumerate(cols):
        x = 10 + i * 300
        box(sk, x, 20, 260, 190, c, [a] + ls, 34, 26)
        if i < 3:
            harrow(sk, x + 263, 115, x + 297)
    # 分かる所 / 分からない所
    sk.rect(10, 280, 570, 170, TEAL, 3, fill=PALE[TEAL])
    sk.check(60, 330, 30, TEAL, 6)
    sk.text(100, 330, "分かったと言える所", 30, TEAL, "lm")
    sk.text(40, 395, "→ そこだけで関わる", 28, INK, "lm")
    sk.rect(620, 280, 570, 170, GRAY, 3, fill=WHITE)
    sk.text(670, 330, "?", 40, GRAY, "mm")
    sk.text(710, 330, "分からない所", 30, GRAY, "lm")
    sk.text(650, 395, "→ 分からないまま扱う", 28, INK, "lm")
    sk.save(OUT + "fig_v2ov_whole.png")


# ---------------------------------------------------------------- 余白としおり
def fig_margin():
    sk = SkT(W, 500, 802)
    # 左: 画面と余白
    sk.rect(30, 30, 520, 300, INK, 3, fill=WHITE)
    sk.hatch(36, 36, 508, 288, (236, 233, 228), gap=14, width=2)
    sk.rect(100, 75, 340, 190, INK, 3, fill=WHITE)
    sk.text(270, 170, "作業", 34, INK, "mm")
    sk.rect(536, 150, 14, 50, ORANGE, 3, fill=PALE[ORANGE])
    sk.text(290, 385, "余白: GSE が出しゃばらない約束", 30, PLUM, "mm")
    sk.text(290, 432, "判定しない ・ 数字を返さない", 26, INK, "mm")
    sk.text(290, 474, "出すかはくじ ・ 出さない時もある", 26, INK, "mm")
    # 右: しおり
    ribbon(sk, 640, 70, 90, 40, ORANGE)
    sk.text(660, 200, "挟む", 30, ORANGE, "mm")
    harrow(sk, 700, 120, 740)
    box(sk, 745, 30, 260, 230, TEAL, ["挟んでいる間", "記録は続く", "問わない", "誘わない"], 30, 26)
    harrow(sk, 1010, 120, 1048)
    box(sk, 1052, 60, 138, 170, INDIGO, ["戻る", "本人が", "決めた時"], 30, 26)
    sk.text(915, 385, "しおり: 本人が一手で区切りを挟み", 30, ORANGE, "mm")
    sk.text(915, 432, "一手で戻す", 26, INK, "mm")
    sk.text(915, 474, "長さもタイマーも決めない", 26, INK, "mm")
    sk.save(OUT + "fig_v2ov_margin.png")


# ---------------------------------------------------------------- くじ
def fig_lottery():
    sk = SkT(W, 520, 803)
    y = 70
    sk.line(30, y, 1170, y, INK, 4)
    sk.text(30, y + 42, "朝", 26, GRAY, "mm")
    sk.text(1170, y + 42, "夕", 26, GRAY, "mm")
    for x in (150, 330, 470, 700, 860, 1040):
        sk.rect(x - 14, y - 22, 28, 44, ORANGE, 3, fill=PALE[ORANGE])
    sk.text(600, 25, "無作為の時刻の「機会」（6 分以上あけ・20 分に 2 回まで）", 26, GRAY, "mm")
    # 1 つの機会を拡大
    sk.arrow(470, 100, 380, 170, GRAY, 3, 12)
    dice(sk, 330, 230, 90)
    sk.text(330, 305, "くじ", 28, INK, "mm")
    arms = [("問う", "カードで 1 問", INDIGO), ("誘う", "縁のタブが伸びる", ORANGE), ("何もしない", "記録だけ", GRAY)]
    for i, (a, b, c) in enumerate(arms):
        yy = 140 + i * 112
        box(sk, 520, yy, 330, 96, c, [a, b], 30, 26)
        sk.arrow(385, 230, 515, yy + 48, GRAY, 3, 12)
        sk.text(890, yy + 48, "1/3", 30, c, "lm")
    sk.text(600, 495, "出すかどうかは GSE の判断ではなく、くじで決める", 30, INK, "mm")
    sk.save(OUT + "fig_v2ov_lottery.png")


# ---------------------------------------------------------------- 3 つの主張
def fig_claims():
    sk = SkT(W, 520, 804)
    pw, xs = 375, (10, 412, 815)
    heads = [("1. 問いの代価", INDIGO), ("2. 誘いの近い効果", ORANGE), ("3. 鏡", TEAL)]
    for x, (h, c) in zip(xs, heads):
        sk.rect(x, 10, pw, 500, c, 3, fill=WHITE)
        sk.text(x + pw / 2, 50, h, 32, c, "mm")
    # 1: 問う と 何もしない の打鍵
    x = xs[0]
    for j, (lab, yy, gap_end, c) in enumerate((("問う", 140, 260, INDIGO), ("何もしない", 250, 175, GRAY))):
        sk.text(x + 20, yy - 38, lab, 26, c, "lm")
        sk.line(x + 20, yy, x + pw - 20, yy, GRAY, 2, jit=0.4, passes=1)
        ticks(sk, x + 25, x + 120, yy, 18, hh=12)
        sk.rect(x + 122, yy - 18, 20, 36, c, 3, fill=PALE.get(c, WHITE))
        ticks(sk, x + gap_end, x + pw - 25, yy, 20, hh=12)
    sk.arrow(x + 150, 320, x + 255, 320, ORANGE, 3, 12)
    sk.text(x + 275, 320, "差", 28, ORANGE, "lm")
    sk.text(x + pw / 2, 395, "問うと、どれだけ", 26, INK, "mm")
    sk.text(x + pw / 2, 435, "手が止まるか", 26, INK, "mm")
    sk.text(x + pw / 2, 478, "打鍵の記録から数える", 26, GRAY, "mm")
    # 2: タブとしおり
    x = xs[1]
    sk.rect(x + 40, 100, 240, 170, INK, 3, fill=WHITE)
    sk.rect(x + 280, 150, 46, 46, ORANGE, 3, fill=PALE[ORANGE])
    sk.text(x + 140, 185, "作業", 28, GRAY, "mm")
    sk.arrow(x + 300, 240, x + 300, 290, GRAY, 3, 12)
    ribbon(sk, x + 283, 295, 50, 34, TEAL)
    sk.text(x + pw / 2, 395, "誘うと、数分のうちに", 26, INK, "mm")
    sk.text(x + pw / 2, 435, "区切りを挟むか", 26, INK, "mm")
    sk.text(x + pw / 2, 478, "何もしない時と比べる", 26, GRAY, "mm")
    # 3: 鏡
    x = xs[2]
    for k, (dx, live) in enumerate(((30, True), (200, False))):
        c = TEAL if live else GRAY
        sk.rect(x + dx, 110, 145, 120, c, 3, fill=WHITE)
        pts = [(x + dx + 12 + j * 15, 170 + 28 * math.sin(j * (0.9 if live else 1.5) + k)) for j in range(9)]
        sk.curve(pts, c, 4)
    sk.text(x + pw / 2, 290, "どちらが今の自分？", 26, INK, "mm")
    sk.text(x + pw / 2, 395, "本人には自分の手と", 26, INK, "mm")
    sk.text(x + pw / 2, 435, "分かり、他人には漏れないか", 26, INK, "mm")
    sk.text(x + pw / 2, 478, "1 日 1 回・約 1 分", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2ov_claims.png")


# ---------------------------------------------------------------- 段 1 とその後
def fig_road():
    sk = SkT(W, 520, 805)
    row1 = [("本人で試す", ["12-08 まで今の版", "その後に値を決める"], ORANGE),
            ("約束を固める", ["結果を見る前に", "事前登録を凍結"], PLUM),
            ("3 名で確かめる", ["各 56 日", "両 OS"], TEAL)]
    for i, (a, ls, c) in enumerate(row1):
        x = 10 + i * 405
        box(sk, x, 50, 360, 170, c, [a] + ls, 32, 26)
        if i < 2:
            harrow(sk, x + 364, 135, x + 402)
    sk.text(190, 20, "段 1", 28, INK, "mm")
    sk.text(190, 245, "↑ いまここ", 26, ORANGE, "mm")
    sk.curve([(1000, 225), (1000, 270), (600, 285), (190, 300)], GRAY, 4)
    sk.arrow(190, 295, 190, 320, GRAY, 4, 16)
    row2 = [("門（案）", ["推定器を机上で試す"], GRAY),
            ("段 2（案）", ["推定器の時機 対 くじ"], GRAY),
            ("段 3（案）", ["採択後の群で再現"], GRAY)]
    for i, (a, ls, c) in enumerate(row2):
        x = 10 + i * 405
        box(sk, x, 325, 360, 130, c, [a] + ls, 30, 26, fill=False)
        if i < 2:
            harrow(sk, x + 364, 390, x + 402)
    sk.text(600, 495, "推定器は、くじに勝てたときだけ時機を任される（案・まだ決めていない）", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2ov_road.png")


# ---------------------------------------------------------------- 置いて離れる（判断 32）
def fig_leave():
    sk = SkT(W, 500, 806)
    from sketch import cloud
    # 1 挟む: 画面と右の縁のタブ、一行の欄
    sk.rect(20, 30, 360, 230, INK, 3, fill=WHITE)
    sk.rect(366, 110, 14, 50, ORANGE, 3, fill=PALE[ORANGE])
    sk.rect(45, 150, 300, 64, ORANGE, 3, fill=PALE[ORANGE])
    sk.text(195, 182, "次: 2 節の図から", 26, INK, "mm")
    sk.text(195, 92, "一言は書いても", 26, GRAY, "mm")
    sk.text(195, 124, "書かなくてもよい", 26, GRAY, "mm")
    sk.text(200, 310, "1. 挟む", 32, ORANGE, "mm")
    sk.text(200, 358, "タブを押す", 26, INK, "mm")
    sk.text(200, 400, "次の一手を一言置ける", 26, INK, "mm")
    harrow(sk, 395, 150, 440)
    # 2 離れる: 窓の外を見る人、空の吹き出し
    sk.rect(470, 40, 150, 170, INK, 3, fill=(232, 240, 246))
    sk.line(545, 40, 545, 210, INK, 3)
    sk.line(470, 125, 620, 125, INK, 3)
    person(sk, 700, 130, 1.1, INK, arms=None)
    sk.line(696, 218, 684, 262, INK, 3)
    sk.line(696, 218, 712, 262, INK, 3)
    cloud(sk, 770, 62, 110, 64)
    sk.text(600, 310, "2. 置いて離れる", 32, TEAL, "mm")
    sk.text(600, 358, "続きは一言が覚えている", 26, INK, "mm")
    sk.text(600, 400, "問わない・時間を見せない", 26, INK, "mm")
    harrow(sk, 800, 150, 845)
    # 3 戻る: 一言と淡い一枚を一度だけ
    sk.rect(860, 30, 320, 230, INK, 3, fill=WHITE)
    sk.hatch(880, 50, 280, 80, (226, 220, 236), gap=12, width=2)
    sk.rect(880, 160, 280, 64, ORANGE, 3, fill=PALE[ORANGE])
    sk.text(1020, 192, "次: 2 節の図から", 26, INK, "mm")
    sk.text(1020, 310, "3. 戻る", 32, INDIGO, "mm")
    sk.text(1020, 358, "一言と一枚を", 26, INK, "mm")
    sk.text(1020, 400, "一度だけ見せて消す", 26, INK, "mm")
    sk.text(600, 470, "書いた一言はメモリにだけ置き、ディスクにも記録にも書かない（案）", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2ov_leave.png")


if __name__ == "__main__":
    for f in (fig_whole, fig_margin, fig_lottery, fig_claims, fig_road, fig_leave):
        f()
        print(f.__name__)
