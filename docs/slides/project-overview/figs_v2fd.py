"""知見版の第 2 版（GSE_project_findings_v2.pptx）で足した図。

出どころ: research-positioning.md §1.4（origin/main・行 45〜53）・.steering/20261126-gse-concept-field-companion/
（design.md・decisions.md 判断 26〜31・inventory-v2.md）・experiments/20261115-handmark-leak-desk/notes.md:19-25・
experiments/20261121-handmark-stopped-desk/notes.md:34-38。数は既存の知見版と inventory-v2.md の [確] の値だけ。
図の文字は textlay.SkT で記録し、組む側でネイティブの文字として重ねる（handdrawn-deck Skill のルール 2b）。
幅 1200px の図を 11.8 インチ以下に置くので、26px 以上で 18pt 前後。
実行: .venv/bin/python figs_v2fd.py（img/ に fig_v2fd_*.png と .json を書く）"""
import math

from figs import PALE
from sketch import INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT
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


def varrow(sk, x, y1, y2, col=GRAY):
    sk.arrow(x, y1, x, y2, col, 4, 16)


def dice(sk, cx, cy, s=70):
    sk.rect(cx - s / 2, cy - s / 2, s, s, INK, 3, fill=WHITE)
    for dx, dy in ((-0.25, -0.25), (0, 0), (0.25, 0.25)):
        r = s * 0.08
        sk.d.ellipse([(cx + dx * s - r) * 2, (cy + dy * s - r) * 2, (cx + dx * s + r) * 2, (cy + dy * s + r) * 2], fill=INK)


# ---------------------------------------------------------------- 位置づけ
def fig_position():
    sk = SkT(W, 500, 901)
    cols = [("観測", ["本文を", "保存しない"], TEAL, False), ("検査", ["分かる範囲を", "先に測る"], INDIGO, True),
            ("表", ["手跡としおり", "量を返さない"], PLUM, False), ("関わり", ["問う・誘う", "くじから始める"], ORANGE, False)]
    for i, (a, ls, c, hi) in enumerate(cols):
        x = 10 + i * 300
        box(sk, x, 20, 260, 160, c, [a] + ls, 32, 26, fill=hi)
        if hi:
            sk.rect(x - 8, 12, 276, 176, INDIGO, 5)
        if i < 3:
            harrow(sk, x + 263, 100, x + 297)
    sk.text(440, 225, "この資料はここ", 28, INDIGO, "mm")
    # 検査の 3 つ → 下の 3 つ
    items = [("予測", "当てられなかった", "推定器は挑戦者", "時機はくじから", INDIGO),
             ("定義", "数え方で結論が動く", "結果の定義を", "先に凍結する", OLIVE),
             ("漏れ", "本文なしでも照合", "表の入力を縛り", "鏡で確かめる", PLUM)]
    for i, (a, b, c1, c2, col) in enumerate(items):
        x = 10 + i * 400
        box(sk, x, 270, 360, 90, col, [a, b], 30, 26)
        varrow(sk, x + 180, 365, 395)
        box(sk, x, 400, 360, 95, ORANGE, [c1, c2], 28, 28, fill=False, sub_col=INK)
    sk.save(OUT + "fig_v2fd_position.png")


# ---------------------------------------------------------------- 新しい結果: 手跡の画面の漏れ（机上）
def fig_handmark_leak():
    sk = SkT(W, 520, 902)
    # 左: 合成の対照
    sk.rect(10, 10, 640, 500, INDIGO, 3, fill=WHITE)
    sk.text(330, 50, "合成の記録で、漏れを入れて試す", 28, INDIGO, "mm")
    ox, ex, ay = 60, 610, 300
    sk.line(ox, ay, ex, ay, INK, 3)
    ticks = [("0", 0.0), ("0.02", 0.35), ("0.05", 0.5), ("0.3", 0.78), ("1", 1.0)]
    for lab, t in ticks:
        x = ox + t * (ex - ox)
        sk.line(x, ay - 10, x, ay + 10, INK, 3, jit=0.4, passes=1)
        sk.text(x, ay + 36, lab, 26, GRAY, "mm")
    sk.text((ox + ex) / 2, ay + 80, "入れた漏れの強さ λ", 26, INK, "mm")
    # 陰性
    x0 = ox
    sk.check(x0, 160, 22, TEAL, 5)
    sk.text(x0 + 30, 115, "λ=0: 20/20 組", 26, TEAL, "lm")
    sk.text(x0 + 30, 155, "漏れなしと判定", 26, TEAL, "lm")
    # 状態の経路
    xs = ox + 0.35 * (ex - ox)
    sk.arrow(xs, 205, xs, ay - 14, ORANGE, 4, 14)
    sk.text(xs + 10, 210, "状態: 0.02 で見つかる", 26, ORANGE, "lm")
    # 画素の経路
    xp = ex
    sk.arrow(xp, 245, xp, ay - 14, PLUM, 4, 14)
    sk.text(xp - 10, 250, "画素: 1 でようやく", 26, PLUM, "rm")
    sk.text(330, 450, "漏れを入れれば見つかる道具だった", 26, INK, "mm")
    sk.text(330, 488, "画素の経路は検出の力が弱い", 26, GRAY, "mm")
    # 右: 本人の記録
    sk.rect(680, 10, 510, 500, TEAL, 3, fill=PALE[TEAL])
    sk.text(935, 50, "本人の記録（止まりの層）", 28, TEAL, "mm")
    sk.text(935, 115, "28 本 ・ 11 日 ・ 止まり 894", 28, INK, "mm")
    for i in range(9):
        cx = 745 + (i % 5) * 95
        cy = 200 + (i // 5) * 85
        sk.check(cx, cy, 26, TEAL, 5)
    sk.text(935, 390, "漏れの検査は 9 版とも", 28, INK, "mm")
    sk.text(935, 430, "「満たす」", 30, TEAL, "mm")
    sk.text(935, 480, "本人 1 人・机上の検査", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2fd_hmleak.png")


# ---------------------------------------------------------------- だから何をするか
def fig_map():
    sk = SkT(W, 520, 903)
    cells = [("読める所", "例: IME の変換の区間", "結果を打鍵から数える", TEAL),
             ("読めない所", "例: 今の推定器で止まりの手前", "時機はくじ・推定器は挑戦者", ORANGE),
             ("漏れる所", "例: キーの種類の列からの照合", "本文を保存しない・表の入力を縛る", PLUM),
             ("定義しだいの所", "例: 止まりの率と作文の点の向き", "結果の定義を先に凍結する", INDIGO)]
    for i, (a, ex, to, c) in enumerate(cells):
        x = 10 + (i % 2) * 595
        y = 10 + (i // 2) * 255
        sk.rect(x, y, 585, 245, c, 3, fill=PALE.get(c, WHITE))
        sk.text(x + 25, y + 40, a, 32, c, "lm")
        sk.text(x + 25, y + 90, ex, 26, GRAY, "lm")
        sk.rect(x + 20, y + 130, 545, 95, c, 3, fill=WHITE)
        sk.text(x + 45, y + 177, "→ " + to, 28, INK, "lm")
    sk.save(OUT + "fig_v2fd_map.png")


def fig_predict():
    sk = SkT(W, 520, 904)
    # 左: AUC の点
    sk.rect(10, 10, 360, 500, INDIGO, 3, fill=WHITE)
    sk.text(190, 50, "見分ける力（AUC）", 28, INDIGO, "mm")
    base, top = 400, 120

    def yv(v):
        return base - (v - 0.40) / 0.20 * (base - top)
    for i, (lab, v) in enumerate((("CS1", 0.489), ("KLiCKe", 0.512), ("CoAuthor", 0.503))):
        bx = 45 + i * 110
        sk.rect(bx, yv(v), 80, base - yv(v), INDIGO, 3, fill=PALE[INDIGO])
        sk.text(bx + 40, base - 28, f"{v:.2f}", 26, INK, "mm")
        sk.text(bx + 40, base + 25 + (i % 2) * 34, lab, 26, GRAY, "mm")
    for xx in range(40, 350, 22):
        sk.line(xx, yv(0.5), xx + 11, yv(0.5), ORANGE, 3, jit=0.6, passes=1)
    sk.text(190, 95, "点線は当て推量 0.5", 26, ORANGE, "mm")
    harrow(sk, 378, 260, 418)
    # 右: 流れ
    sk.text(430, 40, "だから、くじから始める", 30, TEAL, "lm")
    dice(sk, 470, 120, 64)
    box(sk, 520, 80, 300, 85, ORANGE, ["問う・誘う・何もしない", "1/3 ずつ"], 26, 26)
    harrow(sk, 823, 122, 858)
    box(sk, 862, 80, 320, 85, TEAL, ["確率つきの記録", "段 1"], 28, 26)
    varrow(sk, 1020, 170, 210)
    box(sk, 862, 215, 320, 85, INDIGO, ["机上で試す（門）", "推定器の時機を評価"], 28, 26)
    sk.arrow(860, 258, 825, 258, GRAY, 4, 16)
    box(sk, 430, 215, 390, 85, INDIGO, ["同じ見た目で比べる", "推定器 対 くじ（段 2・案）"], 28, 26)
    varrow(sk, 625, 305, 345)
    box(sk, 430, 350, 390, 85, TEAL, ["勝てば時機を任せる", "負ければくじのまま"], 28, 26)
    sk.text(800, 480, "推定器は、くじに勝てたときだけ時機を任される挑戦者", 26, INK, "mm")
    sk.save(OUT + "fig_v2fd_predict.png")


def fig_leak():
    sk = SkT(W, 520, 905)
    # 左: 照合された
    sk.rect(10, 10, 360, 500, PLUM, 3, fill=WHITE)
    sk.text(190, 50, "本文なしでも照合", 28, PLUM, "mm")
    sk.text(190, 120, "キーの種類の列", 26, GRAY, "mm")
    sk.text(190, 165, "10 候補で 0.902", 30, INK, "mm")
    sk.text(190, 250, "公開の人の打鍵", 26, GRAY, "mm")
    sk.text(190, 292, "キーと時刻だけ", 26, GRAY, "mm")
    sk.text(190, 337, "1,000 候補で 86.7%", 30, INK, "mm")
    sk.text(190, 440, "手跡の画面にも", 26, PLUM, "mm")
    sk.text(190, 476, "同じ問いが向く", 26, PLUM, "mm")
    harrow(sk, 378, 260, 418)
    # 中: b ビットの縛り
    sk.text(430, 40, "手跡の入力を窓ごと b ビットに縛る", 30, TEAL, "lm")
    for i in range(6):
        x = 440 + i * 75
        sk.rect(x, 85, 65, 70, TEAL, 3, fill=PALE[TEAL])
        sk.text(x + 32, 120, "b", 28, INK, "mm")
    sk.text(670, 190, "窓 w 個", 26, GRAY, "mm")
    sk.rect(430, 230, 470, 90, INDIGO, 3, fill=WHITE)
    sk.text(665, 260, "照合の上限 2^(b·w) / N", 28, INK, "mm")
    sk.text(665, 298, "上限は証明で示す（案）", 26, GRAY, "mm")
    harrow(sk, 905, 150, 950)
    # 右: 鏡
    for i, (x, c) in enumerate(((960, TEAL), (1080, GRAY))):
        sk.rect(x, 85, 105, 130, c, 3, fill=WHITE)
        pts = [(x + 10 + j * 12, 150 + 28 * math.sin(j * (0.9 if i == 0 else 1.5) + i)) for j in range(8)]
        sk.curve(pts, c, 4)
    sk.text(1075, 50, "鏡", 30, TEAL, "mm")
    sk.text(1075, 255, "どちらが", 26, INK, "mm")
    sk.text(1075, 293, "今の自分？", 26, INK, "mm")
    sk.rect(430, 360, 760, 145, PLUM, 3, fill=PALE[PLUM])
    sk.text(810, 400, "同じ b の軸で対に測る", 28, INK, "mm")
    sk.text(810, 440, "本人が見分ける曲線 と 時刻を持たない攻撃者への漏れ", 26, INK, "mm")
    sk.text(810, 478, "攻撃の実測は上限の反証の手段", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2fd_leak.png")


def fig_define():
    sk = SkT(W, 520, 906)
    # 左: multiverse の結果
    sk.rect(10, 10, 360, 500, OLIVE, 3, fill=WHITE)
    sk.text(190, 50, "数え方で向きが動いた", 28, OLIVE, "mm")
    sk.text(190, 115, "止まりの率と作文の点", 26, GRAY, "mm")
    sk.text(190, 155, "90 の定義で", 26, GRAY, "mm")
    sk.text(190, 215, "正 10 ・ 負 73", 34, INK, "mm")
    sk.text(190, 290, "長さで調整すると", 26, GRAY, "mm")
    sk.text(190, 345, "負は 0", 34, INK, "mm")
    sk.text(190, 440, "後から定義を選べば", 26, OLIVE, "mm")
    sk.text(190, 476, "結論を選べてしまう", 26, OLIVE, "mm")
    harrow(sk, 378, 260, 418)
    # 右: 流れ
    sk.text(430, 40, "だから、結果の定義を先に決めて凍結する", 30, TEAL, "lm")
    steps = [("本人の段で", ["値を決める"], ORANGE),
             ("事前登録で", ["凍結する"], INDIGO),
             ("記録から", ["機械で数える"], TEAL)]
    for i, (a, ls, c) in enumerate(steps):
        x = 430 + i * 255
        box(sk, x, 85, 235, 165, c, [a] + ls, 28, 28, sub_col=INK)
        if i < 2:
            harrow(sk, x + 237, 167, x + 253)
    sk.rect(430, 285, 760, 220, INK, 3, fill=WHITE)
    sk.text(450, 320, "主の変数の候補（値は未決）", 28, INK, "lm")
    sk.text(450, 365, "・問う 対 何もしない: 枠の後の止まりの総長", 26, INK, "lm")
    sk.text(450, 403, "　　と、最初の打鍵までの時間", 26, INK, "lm")
    sk.text(450, 441, "・誘う 対 何もしない: 数分のうちに挟んだか", 26, INK, "lm")
    sk.text(450, 479, "・申告にも推定器にも依らない・感度は区間つきで", 26, GRAY, "lm")
    sk.save(OUT + "fig_v2fd_define.png")


if __name__ == "__main__":
    for f in (fig_position, fig_handmark_leak, fig_map, fig_predict, fig_leak, fig_define):
        f()
        print(f.__name__)
