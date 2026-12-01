"""手跡の整理と設計 v2（2026-12-01 のコンセプトに合わせた版）の図（GSE_handmark_design_v2.pptx）。

元の figs3.py は変えない。figs3.py の図を、文字を焼かない形（textlay.SkT・handdrawn-deck のルール 2b）で描き直し、
新しいコンセプトの図（約束・b ビット・偽カーソルとの差・しおりとの関係・段 1 の割付・前の形の案）を足した。
出どころ: ADR-048・ADR-050・ADR-051・ADR-056・ADR-059・analysis/handmark/trace.rs・S-CX・S-SN・
.steering/20261126-gse-concept-field-companion/design.md（2026-12-01）と decisions.md 判断 26〜31。
漏れの机上の検査の数は experiments/20261115-handmark-leak-desk/notes.md と 20261121-handmark-stopped-desk/notes.md。
幅 1200px の図を 11.8 インチ以下に置くので、文字は 26px 以上（およそ 18pt 以上）。
実行: .venv/bin/python figs_v2hm.py（img/ に fig_v2hm_*.png と .json を書く）"""
import math
import random

from figs import PALE
from figs_redo import box, harrow, varrow, _ribbon
from sketch import INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT, person, laptop
from textlay import SkT

W = 1200


def cursor(sk, cx, cy, s=1.0):
    sk.path([(cx, cy), (cx, cy + 44 * s), (cx + 12 * s, cy + 33 * s), (cx + 24 * s, cy + 52 * s), (cx + 32 * s, cy + 47 * s),
             (cx + 20 * s, cy + 28 * s), (cx + 36 * s, cy + 28 * s), (cx, cy)], INK, 3)


def grass(sk, x0, y0, x1, y1, cx, cy, col=TEAL, seed=7, step=(34, 56), reach=170):
    rnd = random.Random(seed)
    for gx in range(int(x0), int(x1), step[0]):
        for gy in range(int(y0), int(y1), step[1]):
            x = gx + rnd.uniform(-5, 5)
            y = gy + rnd.uniform(-5, 5)
            d = math.hypot(x - cx, y - cy)
            bend = max(0.0, 1 - d / reach) * 0.9
            ang = -math.pi / 2 + bend * (1.0 if x > cx else -1.0)
            c = col if bend > 0.05 else OLIVE
            sk.line(x, y, x + 30 * math.cos(ang), y + 30 * math.sin(ang), c, 3, jit=0.6, passes=1)


# ---------------------------------------------------------------- 1 手跡とは
def fig_place():
    """GSE 全体の 4 つの流れの中の手跡"""
    sk = SkT(W, 470, 801)
    steps = [("観測", "本文を保存しない", GRAY), ("検査", "予測・定義・漏れ", INDIGO),
             ("表", "手跡 ・ しおり", ORANGE), ("関わり", "問う ・ 誘う", TEAL)]
    for i, (a, b, c) in enumerate(steps):
        x = 10 + i * 300
        box(sk, x, 30, 260, 140, c, [a, b], 32, 26)
        if i < 3:
            harrow(sk, x + 265, 100, x + 295)
    sk.ellipse(750, 100, 165, 92, ORANGE, 4)
    varrow(sk, 750, 200, 250, ORANGE)
    sk.rect(160, 260, 880, 190, ORANGE, 4, fill=PALE[ORANGE])
    sk.text(600, 310, "手跡 = 余白の縁に現れる自分の手の跡", 32, INK, "mm")
    sk.text(600, 365, "行為の性質だけを返す（量・系の判断は返さない）", 28, INK, "mm")
    sk.text(600, 412, "鏡の課題の刺激にもなる", 28, ORANGE, "mm")
    sk.save(OUT + "fig_v2hm_place.png")


def fig_role():
    """打鍵とポインタから、推定（返さない）と手跡（行為の性質だけ）へ"""
    sk = SkT(W, 520, 802)
    box(sk, 10, 60, 200, 120, INK, ["打鍵", "種類と時刻"], 30, 26, fill=False)
    box(sk, 10, 320, 200, 120, INK, ["ポインタ", "記録しない"], 30, 26, fill=False)
    box(sk, 290, 50, 330, 140, INDIGO, ["推定器", "系の判断"], 32, 26)
    harrow(sk, 215, 120, 285)
    sk.cross(690, 120, 26, ORANGE, 6)
    sk.text(730, 120, "手跡には返さない", 30, ORANGE, "lm")
    box(sk, 290, 310, 330, 150, TEAL, ["行為の性質", "速さ・リズム・止まり"], 32, 26)
    sk.arrow(215, 150, 285, 340, GRAY, 4, 16)
    harrow(sk, 215, 380, 285)
    harrow(sk, 625, 385, 700)
    box(sk, 705, 310, 230, 150, ORANGE, ["手跡", "余白の縁"], 32, 26)
    harrow(sk, 940, 385, 990)
    sk.text(1000, 360, "本人が", 28, INK, "lm")
    sk.text(1000, 405, "感じ取る", 28, INK, "lm")
    sk.text(600, 495, "ポインタは推定に入れない（ADR-050 D2）", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2hm_role.png")


def fig_oneline():
    """画面: 作業の窓・描かない余白・縁に現れる手跡・右の縁のしおりのタブ"""
    sk = SkT(W, 520, 803)
    sk.rect(20, 20, 760, 440, INK, 4, fill=WHITE)
    sk.hatch(26, 26, 748, 428, (236, 233, 228), gap=14, width=2)
    sk.rect(140, 80, 500, 290, INK, 3, fill=WHITE)
    sk.text(390, 225, "作業の窓", 32, INK, "mm")
    sk.curve([(40, 430), (110, 400), (170, 440), (240, 405), (310, 432), (380, 410)], TEAL, 5)
    sk.curve([(60, 120), (85, 190), (55, 250), (90, 320)], TEAL, 5)
    sk.rect(752, 210, 28, 50, ORANGE, 3, fill=PALE[ORANGE])
    # 注
    sk.arrow(860, 110, 700, 180, GRAY, 3, 12, curved=-20)
    sk.text(870, 95, "余白", 30, PLUM, "lm")
    sk.text(870, 140, "描かない約束", 26, INK, "lm")
    sk.arrow(860, 300, 790, 240, GRAY, 3, 12)
    sk.text(870, 290, "しおりのタブ", 30, ORANGE, "lm")
    sk.text(870, 335, "右の縁の中ほど", 26, INK, "lm")
    sk.arrow(860, 420, 400, 425, GRAY, 3, 12, curved=20)
    sk.text(870, 410, "手跡", 30, TEAL, "lm")
    sk.text(870, 455, "縁に現れる自分の手", 26, INK, "lm")
    sk.save(OUT + "fig_v2hm_oneline.png")


# ---------------------------------------------------------------- 2 今の手跡
def fig_field():
    sk = SkT(W, 520, 804)
    sk.rect(10, 20, 500, 400, INK, 3, fill=WHITE)
    cx, cy = 290, 230
    grass(sk, 40, 80, 490, 410, cx, cy)
    rnd = random.Random(3)
    for _ in range(22):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(20, 100)
        sk.ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 5, 5, ORANGE, 2, fill=ORANGE, jit=0.3)
    cursor(sk, cx, cy)
    sk.text(260, 465, "動いた所の草が倒れ、粒が寄る", 28, INK, "mm")
    ox, oy, w, h = 640, 400, 520, 330
    sk.line(ox, oy, ox + w, oy, INK, 3)
    sk.line(ox, oy, ox, oy - h, INK, 3)
    sk.text(ox + w / 2, oy + 45, "最後の入力からの秒", 26, GRAY, "mm")
    sk.text(ox + 15, oy - h - 5, "跡の量", 26, GRAY, "la")
    tmax = 9.0

    def px(t):
        return ox + t / tmax * w

    def py(v):
        return oy - v * (h - 40)
    sk.curve([(px(t / 10), py(0.5 ** ((t / 10) / 0.7))) for t in range(0, 81)], TEAL, 4)
    sk.curve([(px(t / 10), py(0.5 ** ((t / 10) / 0.9))) for t in range(0, 81)], ORANGE, 4)
    sk.line(px(8), oy, px(8), oy - 60, INK, 3, passes=1)
    sk.text(px(8), oy + 90, "8 秒で 0", 26, INK, "mm")
    sk.text(px(1.6), py(0.9), "草: 半減 0.7 秒", 26, TEAL, "la")
    sk.text(px(1.6), py(0.7), "粒: 半減 0.9 秒", 26, ORANGE, "la")
    sk.text(px(1.6), py(0.45), "育たない・溜まらない", 26, INK, "la")
    sk.save(OUT + "fig_v2hm_field.png")


def fig_twostate():
    sk = SkT(W, 500, 805)
    sk.rect(10, 60, 440, 330, TEAL, 4, fill=WHITE)
    sk.text(230, 30, "手が動いている間", 30, TEAL, "mm")
    for gx in range(40, 440, 32):
        for gy in range(100, 380, 52):
            dx, dy = gx - 250, gy - 230
            lean = 18 * math.exp(-math.hypot(dx, dy) / 110) * (1 if dx > 0 else -1)
            sk.line(gx, gy, gx + lean, gy - 28, TEAL, 2, passes=1)
    cursor(sk, 250, 220, 0.9)
    sk.text(230, 430, "自分の跡（由来）", 28, INK, "mm")
    sk.rect(750, 60, 440, 330, OLIVE, 4, fill=WHITE)
    sk.text(970, 30, "打鍵が止まっている間", 30, OLIVE, "mm")
    for k in range(5):
        sk.curve([(770 + j * 42, 110 + k * 60 + 14 * math.sin(j / 1.5 + k * 1.3)) for j in range(11)], OLIVE, 3)
    sk.text(970, 430, "同居者の自律の動き", 28, INK, "mm")
    sk.arrow(470, 160, 730, 160, GRAY, 4, 16)
    sk.text(600, 125, "打鍵が止まる", 26, INK, "mm")
    sk.arrow(730, 290, 470, 290, GRAY, 4, 16)
    sk.text(600, 330, "打てば戻る", 26, INK, "mm")
    sk.text(600, 480, "どちらも系の判断を運ばない ・ 止まりの長さは返さない", 26, INDIGO, "mm")
    sk.save(OUT + "fig_v2hm_twostate.png")


def fig_stop():
    sk = SkT(W, 470, 806)
    ox, oy, w = 40, 350, 1120
    sk.arrow(ox, oy, ox + w, oy, INK, 3, 16)
    sk.text(ox + w, oy - 35, "時間", 26, GRAY, "rm")
    for k in range(8):
        sk.line(ox + 20 + k * 20, oy - 10, ox + 20 + k * 20, oy + 10, INK, 3, passes=1)
    sk.text(ox + 95, oy + 45, "打鍵", 26, INK, "mm")
    for k in range(5):
        sk.line(ox + 990 + k * 20, oy - 10, ox + 990 + k * 20, oy + 10, INK, 3, passes=1)
    sk.text(ox + 1030, oy + 45, "打鍵", 26, INK, "mm")
    wind = [(ox + 20 + k * 9, oy - 220 if k < 18 else oy - 220 * (0.9 ** (k - 18))) for k in range(0, 108)]
    wind += [(ox + 990, oy - 5), (ox + 1000, oy - 180), (ox + 1090, oy - 210)]
    sk.curve(wind, TEAL, 4)
    sk.text(ox + 30, oy - 260, "自分の跡", 28, TEAL, "lm")
    onset = ox + 560
    vis = [(ox + 20, oy - 15), (onset, oy - 15)]
    vis += [(onset + k * 12, oy - 15 - 130 * min(1, k / 8)) for k in range(1, 9)]
    vis += [(onset + 100 + k * 30, oy - 145 + 8 * math.sin(k)) for k in range(int((ox + 980 - onset - 100) / 30))]
    vis += [(ox + 990, oy - 140), (ox + 1005, oy - 15), (ox + 1110, oy - 15)]
    sk.path(vis, OLIVE, 4)
    sk.text(onset + 60, oy - 185, "同居者の動きが見えてくる", 28, OLIVE, "lm")
    sk.line(onset, oy - 5, onset, oy - 290, GRAY, 2, passes=1)
    sk.text(onset, oy - 310, "is_idle（約 10〜50 秒）", 26, INK, "mm")
    sk.text(600, 440, "止まりの長さは読めないように作る（机上の道具で確かめる）", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2hm_stop.png")


def fig_leak():
    sk = SkT(W, 470, 807)
    box(sk, 10, 150, 190, 130, GRAY, ["記録", "時刻・推定"], 30, 26)
    harrow(sk, 205, 215, 245)
    box(sk, 250, 150, 200, 130, PLUM, ["描き直す", "同じ種"], 30, 26)
    sk.arrow(455, 190, 520, 100, GRAY, 4, 16)
    sk.arrow(455, 245, 520, 330, GRAY, 4, 16)
    box(sk, 525, 30, 330, 130, TEAL, ["予測器 A", "行為の量"], 30, 26)
    box(sk, 525, 270, 330, 130, ORANGE, ["予測器 B", "手跡の見た目"], 30, 26)
    sk.arrow(860, 95, 925, 190, GRAY, 4, 16)
    sk.arrow(860, 335, 925, 245, GRAY, 4, 16)
    box(sk, 930, 140, 260, 150, INDIGO, ["系の判断を", "当てる"], 30, 30, sub_col=INK)
    sk.text(600, 440, "B が A を、許す幅を超えて上回らないかを見る（ADR-051 D3）", 26, INK, "mm")
    sk.save(OUT + "fig_v2hm_leak.png")


def fig_leakres():
    """机上の検査の結果（数は notes.md のまま）"""
    sk = SkT(W, 470, 808)
    cells = [("陰性の対照", ["λ = 0 ・ 20 組", "20 組とも合格"], TEAL, True),
             ("状態を混ぜた B", ["λ = 0.02 で", "検出できた"], INDIGO, True),
             ("画素を混ぜた B", ["λ = 1 で", "ようやく検出"], ORANGE, None),
             ("本人の記録", ["28 本 ・ 11 日", "9 版とも満たす"], PLUM, True)]
    for i, (h, lines, c, ok) in enumerate(cells):
        x = 10 + i * 297
        sk.rect(x, 20, 275, 330, c, 3, fill=PALE[c])
        sk.text(x + 137, 70, h, 28, c, "mm")
        for k, ln in enumerate(lines):
            sk.text(x + 137, 160 + k * 50, ln, 28, INK, "mm")
        if ok:
            sk.check(x + 137, 290, 30, c, 6)
        else:
            sk.text(x + 137, 290, "検出は鈍い", 28, c, "mm")
    sk.text(600, 395, "道具が漏れを拾えることを確かめてから、本人の記録に当てた", 26, INK, "mm")
    sk.text(600, 440, "合成の世界と本人の記録での机上の結果。人に見せた結果ではない", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2hm_leakres.png")


# ---------------------------------------------------------------- 3 文献
def fig_collision():
    sk = SkT(W, 560, 809)
    sk.ellipse(600, 230, 190, 95, ORANGE, 4, fill=PALE[ORANGE])
    sk.text(600, 205, "共存感覚", 32, INK, "mm")
    sk.text(600, 255, "自分由来の別の存在", 26, INK, "mm")
    items = [(10, 20, "companion species", "Lupton 2016 理論", ORANGE),
             (10, 200, "data doppelganger", "Seberger 2025", INDIGO),
             (10, 380, "data double（本人）", "Ruckenstein 2014", INDIGO),
             (850, 20, "主体の帰属の錯覚", "Nomura 2019 実験室", TEAL),
             (850, 200, "誰かがいる感じ", "Blanke 2014 実験室", TEAL),
             (850, 380, "data double（監視）", "Haggerty 2000", GRAY)]
    for x, y, t, s, c in items:
        sk.rect(x, y, 340, 130, c, 3, fill=WHITE)
        sk.text(x + 170, y + 42, t, 26, INK, "mm")
        sk.text(x + 170, y + 92, s, 26, GRAY, "mm")
        ex = x + 340 if x < 600 else x
        sk.line(ex, y + 65, 600 + (-190 if x < 600 else 190) * 0.95, 230, GRAY, 2, passes=1)
    sk.text(600, 400, "同じ形が先にある", 28, INK, "mm")
    sk.text(600, 450, "→ 新しい概念とは名乗れない", 28, ORANGE, "mm")
    sk.save(OUT + "fig_v2hm_collision.png")


def fig_vars():
    sk = SkT(W, 470, 810)
    cols = [("遅れ", INDIGO, ["帰属では弱い", "自己接触では", "誰かがいる感じ"], "課題で異なる"),
            ("慣性", GRAY, ["振った研究は", "見つからない"], "未検証"),
            ("予測可能性", TEAL, ["ちょうどよい所で", "生き物らしい"], "効きがある"),
            ("空間のずれ", ORANGE, ["ずれが大きいと", "他者へ帰属"], "効きがある")]
    w, gap = 280, 26
    for i, (t, c, lines, verdict) in enumerate(cols):
        x = 10 + i * (w + gap)
        sk.rect(x, 10, w, 400, c, 3, fill=PALE.get(c, WHITE))
        sk.text(x + w / 2, 60, t, 32, INK, "mm")
        for k, ln in enumerate(lines):
            sk.text(x + w / 2, 140 + k * 44, ln, 26, INK, "mm")
        sk.rect(x + 25, 320, w - 50, 64, c, 3, fill=WHITE)
        sk.text(x + w / 2, 352, verdict, 28, c, "mm")
    sk.text(600, 445, "自分のものと別の存在の両方を測ったものは見つからない", 28, INK, "mm")
    sk.save(OUT + "fig_v2hm_vars.png")


def fig_roomba():
    """Sung ら 2010: 30 世帯・6 か月。会話する世帯 19 → 6 か月目 12"""
    sk = SkT(760, 560, 811)
    ox, oy, h = 110, 440, 330
    sk.line(ox, oy, 720, oy, INK, 3)
    sk.line(ox, oy, ox, oy - h, INK, 3)
    for v in (0, 10, 20, 30):
        y = oy - v / 30 * h
        sk.text(ox - 14, y, str(v), 26, GRAY, "rm")
        if v:
            sk.line(ox, y, 720, y, (225, 220, 212), 1, passes=1)
    for x, v, lab, c in [(170, 19, "6 か月の間", TEAL), (420, 12, "6 か月目", ORANGE)]:
        y = oy - v / 30 * h
        sk.rect(x, y, 170, oy - y, c, 3, fill=PALE[c])
        sk.text(x + 85, y - 30, str(v), 32, INK, "mm")
        sk.text(x + 85, oy + 36, lab, 26, INK, "mm")
    sk.text(380, 40, "話しかけた世帯（30 世帯中）", 28, INK, "mm")
    sk.text(380, 520, "減るが、消えない", 30, ORANGE, "mm")
    sk.save(OUT + "fig_v2hm_roomba.png")


# ---------------------------------------------------------------- 4 価値
def fig_reverse():
    sk = SkT(W, 560, 812)
    sk.text(270, 25, "近い系譜", 28, INDIGO, "mm")
    sk.text(900, 25, "手跡（向きが逆）", 28, ORANGE, "mm")
    rows = [("データ肖像", "推定をより正確に", "判断を保留し見せない"),
            ("personal informatics", "長く溜めて振り返る", "溜めない ・ 8 秒で消える"),
            ("状態の周辺表示", "状態や判断を映す", "行為だけ ・ 判断を運ばない"),
            ("判断を返さない表現", "読めるかは検査しない", "読めるかを漏れで測る")]
    for i, (t, d, ours) in enumerate(rows):
        y = 60 + i * 122
        sk.rect(10, y, 520, 105, INDIGO, 3, fill=WHITE)
        sk.text(270, y + 32, t, 28, INK, "mm")
        sk.text(270, y + 75, d, 26, GRAY, "mm")
        harrow(sk, 545, y + 52, 640)
        sk.rect(655, y, 535, 105, ORANGE, 3, fill=PALE[ORANGE])
        sk.text(922, y + 52, ours, 28, INK, "mm")
    sk.save(OUT + "fig_v2hm_reverse.png")


def fig_quadrant():
    sk = SkT(W, 560, 813)
    ox, oy, w, h = 200, 480, 980, 450
    sk.arrow(ox, oy, ox + w, oy, INK, 3, 16)
    sk.arrow(ox, oy, ox, oy - h, INK, 3, 16)
    sk.text(ox + w / 2, oy + 45, "本人には自分の手と分かる →", 28, INK, "mm")
    sk.text(ox - 15, oy - h + 20, "中身・系の", 26, INK, "rm")
    sk.text(ox - 15, oy - h + 60, "判断が", 26, INK, "rm")
    sk.text(ox - 15, oy - h + 100, "読める ↑", 26, INK, "rm")
    mx, my = ox + w / 2, oy - h / 2
    sk.line(mx, oy - 10, mx, oy - h + 20, GRAY, 2, passes=1)
    sk.line(ox + 10, my, ox + w - 20, my, GRAY, 2, passes=1)
    sk.text(ox + 30, oy - h + 50, "状態の周辺表示", 28, GRAY, "la")
    sk.text(mx + 30, oy - h + 50, "自己追跡のグラフ", 28, INDIGO, "la")
    sk.text(ox + 30, my + 60, "装飾の壁紙", 28, GRAY, "la")
    sk.rect(mx + 15, my + 15, w / 2 - 40, h / 2 - 35, ORANGE, 4, fill=PALE[ORANGE])
    sk.text(mx + 40, my + 55, "手跡が狙う所", 30, ORANGE, "la")
    sk.text(mx + 40, my + 105, "約束 1: 本人には分かる", 26, INK, "la")
    sk.text(mx + 40, my + 150, "約束 2: 他には分からない", 26, INK, "la")
    sk.save(OUT + "fig_v2hm_quadrant.png")


# ---------------------------------------------------------------- 5 設計
def fig_bbit():
    """描画の入力を窓ごと b ビットに縛る"""
    sk = SkT(W, 500, 814)
    box(sk, 10, 60, 250, 150, GRAY, ["打鍵", "時刻と種類"], 32, 26)
    harrow(sk, 265, 135, 315)
    sk.rect(320, 40, 360, 190, PLUM, 4, fill=PALE[PLUM])
    sk.text(500, 85, "窓ごとに", 28, INK, "mm")
    sk.text(500, 135, "b ビットまで", 34, PLUM, "mm")
    sk.text(500, 185, "に縛る", 28, INK, "mm")
    harrow(sk, 685, 135, 735)
    box(sk, 740, 60, 210, 150, ORANGE, ["描く", "手跡"], 32, 26)
    harrow(sk, 955, 135, 1000)
    sk.rect(1005, 50, 185, 170, INK, 3, fill=WHITE)
    sk.curve([(1020, 170), (1060, 110), (1100, 160), (1140, 100), (1175, 140)], TEAL, 5)
    for i in range(6):
        x = 330 + i * 58
        sk.rect(x, 280, 50, 50, PLUM, 2, fill=WHITE if i % 2 else PALE[PLUM])
    sk.text(500, 365, "窓 w 個", 28, INK, "mm")
    sk.rect(10, 400, 1180, 90, INDIGO, 3, fill=PALE[INDIGO])
    sk.text(600, 425, "照合の成功率の上限 ≦ 2^(b·w) / N（候補 N 個・一様な事前分布）", 28, INK, "mm")
    sk.text(600, 466, "上限は証明で示し、攻撃の実測は反証の手段にする", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2hm_bbit.png")


def fig_prior():
    """最も近い先行（偽カーソル）と鏡の差"""
    sk = SkT(W, 560, 815)
    sk.text(560, 30, "偽カーソル（2012・2013）", 28, INDIGO, "mm")
    sk.text(960, 30, "鏡（案）", 28, TEAL, "mm")
    rows = [("本人が見分ける", True, True), ("見分けを曲線にする", False, True), ("機械の攻撃", False, True),
            ("漏れの上限の証明", False, True), ("打鍵で動く", False, True), ("誰か・状態・経過の漏れ", False, True)]
    for i, (lab, a, b) in enumerate(rows):
        y = 85 + i * 75
        sk.line(10, y + 37, 1190, y + 37, (225, 220, 212), 1, passes=1)
        sk.text(20, y, lab, 28, INK, "lm")
        if a:
            sk.check(560, y, 24, INDIGO, 5)
        else:
            sk.text(560, y, "―", 28, GRAY, "mm")
        sk.check(960, y, 24, TEAL, 5)
    sk.text(600, 535, "偽カーソルは、本人の発見の時間と人間の攻撃を測った", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2hm_prior.png")


def fig_shiori():
    """しおりとの関係（ADR-059・design.md §3）"""
    sk = SkT(W, 520, 816)
    # 帯: 動く → 挟む → 止めて淡く → 戻す → 1 枚 → 今へ
    xs = [10, 250, 490, 730, 970]
    labs = [("動いている", TEAL, True), ("挟む", ORANGE, None), ("止めて淡く", GRAY, False), ("戻す", ORANGE, None), ("1 枚を見せて今へ", TEAL, True)]
    for x, (lab, c, live) in zip(xs, labs):
        if live is None:
            _ribbon(sk, x + 90, 60, 90, c)
            sk.text(x + 107, 200, lab, 30, c, "mm")
        else:
            sk.rect(x, 50, 220, 130, c, 3, fill=WHITE)
            pts = [(x + 15 + j * 19, 115 + 30 * math.sin(j * 0.9)) for j in range(11)]
            sk.curve(pts, c if live else (205, 200, 192), 5)
            sk.text(x + 110, 220, lab, 28, c if c != GRAY else INK, "mm")
    for x in (230, 470, 710, 950):
        harrow(sk, x, 115, x + 20)
    sk.rect(10, 270, 1180, 230, PLUM, 3, fill=PALE[PLUM])
    sk.text(40, 310, "挟んでいる間", 30, PLUM, "lm")
    sk.text(40, 360, "記録は止めない ・ 問わない ・ 誘わない（出さなかった枠を記録）", 26, INK, "lm")
    sk.text(40, 410, "手跡 on の日: 挟んだ時の 1 枚で止めて淡く", 26, INK, "lm")
    sk.text(40, 455, "手跡 off の日: 印だけ ・ 戻る時は本人が決める（タイマーなし）", 26, INK, "lm")
    sk.save(OUT + "fig_v2hm_shiori.png")


def fig_alloc():
    """段 1 の 3 名（各 56 日）の割付"""
    sk = SkT(W, 500, 817)
    x0, x1, xm = 250, 1180, 715
    sk.text((x0 + xm) / 2, 30, "前期", 30, INK, "mm")
    sk.text((xm + x1) / 2, 30, "後期", 30, INK, "mm")
    sk.line(xm, 55, xm, 400, GRAY, 3)
    rows = [("しおり", ORANGE), ("3 つの腕", INDIGO), ("手跡", TEAL), ("鏡の課題", PLUM)]
    for i, (lab, c) in enumerate(rows):
        y = 70 + i * 85
        sk.text(10, y + 32, lab, 30, c, "lm")
        if i < 2:
            sk.rect(x0, y, x1 - x0, 64, c, 3, fill=PALE[c])
            sk.text((x0 + x1) / 2, y + 32, "全日", 28, INK, "mm")
        elif i == 2:
            sk.rect(x0, y, xm - x0 - 10, 64, GRAY, 2, fill=WHITE)
            sk.text((x0 + xm) / 2, y + 32, "無し", 28, GRAY, "mm")
            rnd = random.Random(5)
            n = 14
            cw = (x1 - xm - 10) / n
            for k in range(n):
                on = rnd.random() < 0.5
                sk.rect(xm + 10 + k * cw, y, cw - 4, 64, c, 2, fill=PALE[c] if on else WHITE)
        else:
            sk.rect(x0, y, x1 - x0, 64, c, 2, fill=WHITE)
            sk.text((x0 + x1) / 2, y + 32, "1 日 1 回（出す日は未決）", 28, INK, "mm")
    sk.text(950, 440, "塗り = on の日（日ごとのくじ・絵は例）", 26, GRAY, "mm")
    sk.text(250, 440, "日の割付と枠の割付は独立", 26, GRAY, "la")
    sk.save(OUT + "fig_v2hm_alloc.png")


def fig_daycard():
    sk = SkT(W, 520, 818)
    sk.rect(10, 20, 760, 480, INK, 3, fill=WHITE)
    sk.text(40, 60, "日の終わりの問い（手跡の日の項目の案）", 28, INK, "lm")
    items = [("由来", TEAL, "自分の作業から生まれた"),
             ("感じ", ORANGE, "そばの別の何かのよう"),
             ("反証", PLUM, "見張られている・煩わしい")]
    for i, (lab, c, q) in enumerate(items):
        y = 120 + i * 120
        sk.rect(40, y, 130, 70, c, 3, fill=PALE[c])
        sk.text(105, y + 35, lab, 28, INK, "mm")
        sk.text(195, y + 22, q, 28, INK, "lm")
        for k in range(5):
            sk.ellipse(215 + k * 60, y + 72, 13, 13, GRAY, 2, fill=WHITE)
    harrow(sk, 780, 260, 840)
    sk.rect(850, 120, 340, 280, TEAL, 4, fill=PALE[TEAL])
    sk.text(1020, 170, "その直後に", 28, INK, "mm")
    sk.text(1020, 225, "鏡の課題", 32, TEAL, "mm")
    sk.text(1020, 285, "2 枚から 1 つ", 26, INK, "mm")
    sk.text(1020, 330, "約 1 分", 26, INK, "mm")
    sk.save(OUT + "fig_v2hm_daycard.png")


def fig_old():
    """前の形（余白としおり 11-28 版・手跡の設計案 11-20）の案で、今は採っていないもの"""
    sk = SkT(W, 500, 819)
    items = [("同居者の姿の", "経年変化"), ("仕組みの面", "（何を見るかを示す頁）"),
             ("他者性のつまみ", "A 慣性 ・ C 空間のずれ"), ("右上の招待の図像", "（段 2 の主の比べ）")]
    for i, (a, b) in enumerate(items):
        x = 10 + (i % 2) * 600
        y = 20 + (i // 2) * 200
        sk.rect(x, y, 580, 170, GRAY, 3, fill=WHITE)
        sk.text(x + 300, y + 60, a, 30, INK, "mm")
        sk.text(x + 300, y + 115, b, 26, GRAY, "mm")
        sk.cross(x + 45, y + 45, 22, ORANGE, 5)
    sk.text(600, 450, "どれも design.md（12-01）に無い。採るなら改めて決める", 28, INK, "mm")
    sk.save(OUT + "fig_v2hm_old.png")


def fig_steps():
    sk = SkT(W, 470, 820)
    st = [("1", "今の版", "本人 〜12-08", GRAY),
          ("2", "本人の段", "b の範囲・試行数", TEAL),
          ("3", "凍結", "ADR・事前登録", INDIGO),
          ("4", "3 名", "各 56 日・両 OS", ORANGE)]
    w, gap = 255, 50
    for i, (n, t, d, c) in enumerate(st):
        x = 10 + i * (w + gap)
        sk.rect(x, 30, w, 230, c, 3, fill=PALE[c])
        sk.ellipse(x + 45, 75, 28, 28, c, 3, fill=WHITE)
        sk.text(x + 45, 75, n, 28, c, "mm")
        sk.text(x + w / 2, 140, t, 32, INK, "mm")
        sk.text(x + w / 2, 205, d, 26, INK, "mm")
        if i < 3:
            harrow(sk, x + w + 5, 145, x + w + gap - 5)
    sk.rect(305, 320, 885, 120, PLUM, 3, fill=WHITE)
    sk.text(747, 355, "机上で先に: 上限の証明 ・ 攻撃者と理想の観測者の道具", 26, INK, "mm")
    sk.text(747, 405, "（公開データと本人の記録・記録は外へ出さない）", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2hm_steps.png")


if __name__ == "__main__":
    for f in (fig_place, fig_role, fig_oneline, fig_field, fig_twostate, fig_stop, fig_leak, fig_leakres,
              fig_collision, fig_vars, fig_roomba, fig_reverse, fig_quadrant, fig_bbit, fig_prior, fig_shiori,
              fig_alloc, fig_daycard, fig_old, fig_steps):
        f()
        print(f.__name__)
