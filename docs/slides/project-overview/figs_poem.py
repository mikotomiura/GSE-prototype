"""研究者の言葉（詩の面）のための図。概要版の 2 版と構想のデッキの冒頭と終わりに使う。

出どころ: .steering/20261126-gse-concept-field-companion/redo/K9-researcher-draft-20261201-v2.md §1.1（研究者の言葉）・判断 32。
詩の一行と実の仕組みを対にする（memory: feedback-research-poetic-and-pragmatic）。
図の文字は textlay.SkT で記録し、組む側でネイティブの文字として重ねる（handdrawn-deck のルール 2b）。
幅 1200px を約 9.5 インチに置くので、ラベルは 36px（約 20pt）以上にする。
実行: .venv/bin/python figs_poem.py"""
from figs import PALE
from sketch import INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT, person, laptop, cloud
from textlay import SkT

W = 1200
L = 38


def sparkle(sk, x, y, r=18, col=ORANGE):
    sk.line(x - r, y, x + r, y, col, 4, jit=0.4, passes=1)
    sk.line(x, y - r, x, y + r, col, 4, jit=0.4, passes=1)
    q = r * 0.55
    sk.line(x - q, y - q, x + q, y + q, col, 3, jit=0.4, passes=1)
    sk.line(x - q, y + q, x + q, y - q, col, 3, jit=0.4, passes=1)


def stand(sk, x, y, sc=1.0):
    person(sk, x, y, sc, INK, arms=None)
    sk.line(x - 4 * sc, y + 80 * sc, x - 16 * sc, y + 125 * sc, INK, 3)
    sk.line(x - 4 * sc, y + 80 * sc, x + 10 * sc, y + 125 * sc, INK, 3)


def plant(sk, x, y):
    sk.rect(x - 22, y, 44, 44, OLIVE, 3, fill=PALE.get(OLIVE, WHITE))
    for dx, dy, rx, ry in ((-18, -26, 14, 26), (16, -30, 14, 28), (0, -48, 12, 26)):
        sk.ellipse(x + dx, y + dy, rx, ry, OLIVE, 3, fill=(226, 234, 214))


def cup(sk, x, y):
    sk.rect(x - 24, y, 48, 44, INK, 3, fill=WHITE)
    sk.curve([(x + 24, y + 10), (x + 40, y + 16), (x + 24, y + 32)], INK, 3)
    for dx in (-10, 8):
        sk.curve([(x + dx, y - 8), (x + dx - 8, y - 24), (x + dx + 4, y - 40)], GRAY, 2)


def window(sk, x, y, w=150, h=170):
    sk.rect(x, y, w, h, INK, 3, fill=(232, 240, 246))
    sk.line(x + w / 2, y, x + w / 2, y + h, INK, 3)
    sk.line(x, y + h / 2, x + w, y + h / 2, INK, 3)


# ---------------------------------------------------------------- 問いを持つのは人
def fig_kanade():
    sk = SkT(W, 400, 901)
    person(sk, 230, 170, 1.4, INK, arms="chin")
    cloud(sk, 330, 70, 130, 100)
    sk.text(330, 70, "?", 64, ORANGE, "mm")
    sk.text(260, 360, "素朴な問いを持つ", L, ORANGE, "mm")
    sk.arrow(470, 190, 640, 190, GRAY, 4, 18)
    laptop(sk, 760, 250, 230)
    sparkle(sk, 1010, 90, 22)
    for i, (bx, by) in enumerate(((800, 190), (860, 190), (920, 190), (830, 150), (890, 150))):
        sk.rect(bx, by, 52, 36, INDIGO, 3, fill=PALE.get(INDIGO, WHITE))
    sk.text(880, 360, "形にするのを AI が助ける", L, INDIGO, "mm")
    sk.save(OUT + "fig_po_kanade.png")


# ---------------------------------------------------------------- 途中のまま置いて、身体のある場所へ離れ、作業に戻る
# （2026-12-02: 「問いを持って戻る」を、研究者の一文「AIとの作業から一度離れ、身体のある場所へ戻る。…自分のタイミングで作業に戻れる余白としおりをつくる。」に合わせた）
def bookmark(sk, x, y, h=70, w=26, col=ORANGE):
    sk._poly([(x, y), (x + w, y), (x + w, y + h), (x + w / 2, y + h - 14), (x, y + h), (x, y)], col, 4)


def fig_return():
    sk = SkT(W, 420, 902)
    laptop(sk, 60, 230, 220)
    bookmark(sk, 236, 60)
    sk.text(170, 370, "途中のまま置く", L, INK, "mm")
    sk.arrow(300, 150, 420, 90, GRAY, 4, 18, curved=-30)
    window(sk, 450, 40, 140, 150)
    plant(sk, 520, 250)
    stand(sk, 680, 120, 1.15)
    cup(sk, 770, 250)
    sk.text(620, 370, "身体のある場所", L, TEAL, "mm")
    sk.arrow(800, 90, 900, 130, GRAY, 4, 18, curved=-30)
    person(sk, 930, 150, 1.0, INK, arms="type")
    laptop(sk, 1000, 260, 170)
    bookmark(sk, 1128, 140, 56, 22)
    sk.text(1030, 370, "作業に戻る", L, ORANGE, "mm")
    sk.save(OUT + "fig_po_return.png")


# ---------------------------------------------------------------- 余白としおり（本の頁）
def fig_book():
    sk = SkT(W, 420, 903)
    x0, x1, y0, y1 = 250, 950, 30, 330
    mid = (x0 + x1) / 2
    for a, b in ((x0, mid), (mid, x1)):
        sk.rect(a, y0, b - a, y1 - y0, INK, 3, fill=(248, 240, 246))
        sk.rect(a + 60, y0 + 50, b - a - 120, y1 - y0 - 100, WHITE, 1, fill=WHITE, jit=0.4)
        for k in range(7):
            yy = y0 + 70 + k * 26
            sk.line(a + 72, yy, b - 72 - (80 if k == 6 else 0), yy, GRAY, 2, jit=0.6, passes=1)
    sk.line(mid, y0, mid, y1, INK, 3)
    sk._poly([(mid + 14, y0 - 10), (mid + 42, y0 - 10), (mid + 42, 390), (mid + 28, 372), (mid + 14, 390), (mid + 14, y0 - 10)], ORANGE, 4)
    sk.text(130, 180, "余白", L + 4, PLUM, "mm")
    sk.arrow(175, 180, 270, 180, PLUM, 3, 14)
    sk.text(mid + 140, 372, "しおり", L + 4, ORANGE, "mm")
    sk.save(OUT + "fig_po_book.png")


# ---------------------------------------------------------------- 呼びかけ（夜の窓）
def fig_call():
    sk = SkT(W, 330, 904)
    import random
    rnd = random.Random(7)
    sk.line(60, 270, 1140, 270, INK, 3)
    for _ in range(40):
        x, y = rnd.uniform(80, 1120), rnd.uniform(20, 220)
        if 520 < x < 680 and y > 90:
            continue
        r = rnd.choice((2.5, 3.5, 4.5))
        sk.d.ellipse([(x - r) * 2, (y - r) * 2, (x + r) * 2, (y + r) * 2], fill=INDIGO + (255,) if len(INDIGO) == 3 else INDIGO)
    stand(sk, 600, 140, 1.0)
    sk._poly([(700, 245), (722, 245), (722, 290), (711, 280), (700, 290), (700, 245)], ORANGE, 3)
    sk.save(OUT + "fig_po_call.png")


if __name__ == "__main__":
    for f in (fig_kanade, fig_return, fig_book, fig_call):
        f()
        print(f.__name__)
