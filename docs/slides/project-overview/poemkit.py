"""研究者の言葉（詩の面）のページを組む部品。詩の一行と実の仕組みを 1 枚の中で対にする。

使う側: build_overview_v2.py・build_redo.py。図は figs_poem.py（img/fig_po_*.png）。
出どころ: .steering/20261126-gse-concept-field-companion/redo/K9-researcher-draft-20261201-v2.md §1.1・判断 32。"""
import json

from PIL import Image

from deckkit import IMG, INK, SUB, CENTER
from textlay import overlay

KYOTO = "https://www.kyotoprize.org/en/210526/"
SENTENCE = "GSE は、AI と作業する時代に、人が物理的な空間へ一旦帰り、自分の問いを持って戻れる余白としおりをつくる。"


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


def poem(d, title, lines, img, real, notes, color=None):
    """詩の行（大きく・中央）＋図＋実の一行（下・灰色）"""
    s = d.content(title, notes=notes)
    for i, L in enumerate(lines):
        d.text(s, 0.8, 1.35 + i * 0.62, 11.7, 0.6, L, size=28, align=CENTER, color=color if (color and i == len(lines) - 1) else INK)
    _fig(d, s, img, 1.45 + len(lines) * 0.62, 3.3)
    d.text(s, 0.9, 6.45, 11.5, 0.75, real, size=18, color=SUB, align=CENTER)
    return s


def call(d, line, img, foot, notes):
    """呼びかけの 1 枚（題なし・大きな一行・図・研究の一文）"""
    s = d.content("", notes=notes)
    d.text(s, 0.6, 1.0, 12.1, 1.1, line, size=46, bold=True, align=CENTER)
    _fig(d, s, img, 2.45, 3.0)
    d.text(s, 0.9, 6.1, 11.5, 0.9, foot, size=20, color=SUB, align=CENTER)
    return s
