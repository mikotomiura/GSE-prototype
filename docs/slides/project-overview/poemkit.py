"""研究者の言葉（詩の面）のページを組む部品。詩の一行と実の仕組みを 1 枚の中で対にする。

使う側: build_overview_v2.py・build_redo.py。図は figs_poem.py（img/fig_po_*.png）。
出どころ: .steering/20261126-gse-concept-field-companion/redo/K9-researcher-draft-20261201-v2.md §1.1・判断 32。
2026-12-02 に研究者が決めた対: 詩の面（冒頭・終わり・呼びかけ）は POEM（研究者の一文・逐語。
decisions.md 判断 33 の背景・_handoff/_used/next-session-gse-stage1-arms-impl.md の研究者の案）、実の面は SENTENCE（ADR-060 D1 の一言）。
詩の一文の「AIとの作業」は研究者の言葉として残す。記録は AI の作業かを区別しない（判断 33 の 2）。
「力みをほどき」は測っていない。詩の言葉は仮説・呼びかけであり、効果の主張ではない。"""
import json

from PIL import Image

from deckkit import IMG, INK, SUB, CENTER
from textlay import overlay

KYOTO = "https://www.kyotoprize.org/en/210526/"
POEM = "AIとの作業から一度離れ、身体のある場所へ戻る。感覚と思考の力みをほどき、自分のタイミングで作業に戻れる余白としおりをつくる。"
POEM_2 = ["AIとの作業から一度離れ、身体のある場所へ戻る。", "感覚と思考の力みをほどき、自分のタイミングで作業に戻れる余白としおりをつくる。"]
POEM_LINES = ["AIとの作業から一度離れ、身体のある場所へ戻る。", "感覚と思考の力みをほどき、", "自分のタイミングで作業に戻れる余白としおりをつくる。"]
SENTENCE = ("GSE は、作業のそばで、研究の問いも区切りの誘いも、出すか出さないかをくじで決める余白である。"
            "問わなかった時と比べて、問うことがどれだけ手を止めるか、誘うことが区切りを選ぶ行動を変えるかを、打鍵の記録から数える。")


def _fig(d, s, name, y, maxh, maxw=11.0):
    w0, h0 = Image.open(IMG + name).size
    w = min(maxw, maxh * w0 / h0)
    x = (13.333 - w) / 2
    d.pic(s, name, x, y, w=w, alt="")
    overlay(d, s, IMG + name, x, y, w)
    k = w / w0 * 72
    small = [t["s"] for t in json.load(open(IMG + name + ".json"))["texts"] if t["size"] * k < 18]
    if small:
        print("18pt 未満:", name, small[:3])


def poem(d, title, lines, img, real, notes, color=None, figh=None):
    """詩の行（大きく・中央）＋図＋実の一行（下・灰色）。3 行のときは図を低くする（figh）"""
    s = d.content(title, notes=notes)
    for i, L in enumerate(lines):
        d.text(s, 0.8, 1.35 + i * 0.62, 11.7, 0.6, L, size=28, align=CENTER, color=color if (color and i == len(lines) - 1) else INK)
    _fig(d, s, img, 1.45 + len(lines) * 0.62, figh or (3.3 if len(lines) <= 2 else 2.95))
    d.text(s, 0.9, 6.45, 11.5, 0.75, real, size=18, color=SUB, align=CENTER)
    return s


def call(d, line, img, foot, notes, real=None):
    """呼びかけの 1 枚（題なし・大きな一行・図・詩の一行 foot）。real を渡すと、その下に実の一文を灰色で添える（詩の面と実の面の対）"""
    s = d.content("", notes=notes)
    d.text(s, 0.6, 1.0, 12.1, 1.1, line, size=46, bold=True, align=CENTER)
    if real is None:
        _fig(d, s, img, 2.45, 3.0)
        d.text(s, 0.9, 6.1, 11.5, 0.9, foot, size=20, color=SUB, align=CENTER)
    else:
        _fig(d, s, img, 2.25, 2.55)
        lines = foot if isinstance(foot, list) else [foot]
        d.text(s, 0.6, 4.95, 12.1, 0.85, lines, size=21, align=CENTER)
        d.text(s, 0.9, 5.98, 11.5, 1.3, real, size=18, color=SUB, align=CENTER)
    return s
