"""図の文字を PNG に焼かず、pptx のネイティブの文字（Klee One）として重ねる（handdrawn-deck Skill のルール 2b）。

描く側: SkT は sketch.Sk と同じ使い方で、text() だけを記録にする。save() は <図>.png と <図>.png.json を書く。
組む側: overlay(deck, slide, png のパス, x, y, w) で、図を置いた位置と幅（インチ）に合わせて文字を重ねる。
pt(size_px, fig_w_px, slide_w_in) で、スライドに置いたときの大きさ（pt）を見積もる。"""
import json
import unicodedata

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from sketch import Sk, INK


def _hex(c):
    return "%02X%02X%02X" % tuple(c[:3])


class SkT(Sk):
    def __init__(self, w, h, seed=1):
        super().__init__(w, h, seed)
        self.texts = []

    def text(self, x, y, s, size=22, color=INK, anchor="la"):
        self.texts.append({"x": x, "y": y, "s": s, "size": size, "color": _hex(color), "anchor": anchor})

    def save(self, path):
        super().save(path)
        with open(path + ".json", "w") as f:
            json.dump({"w": self.w, "h": self.h, "texts": self.texts}, f, ensure_ascii=False)


def pt(size_px, fig_w_px, slide_w_in):
    return size_px * slide_w_in / fig_w_px * 72


def _tw(line, size_pt):
    em = sum(1.0 if unicodedata.east_asian_width(c) in "WFA" else 0.56 for c in line)
    return em * size_pt / 72.0


def overlay(deck, s, path, x, y, w):
    try:
        m = json.load(open(path + ".json"))
    except FileNotFoundError:
        return
    k = w / m["w"]
    from pptx.dml.color import RGBColor
    for t in m["texts"]:
        size = round(t["size"] * k * 72 * 2) / 2
        lines = t["s"].split("\n")
        tw = max(_tw(L, size) for L in lines) + 0.14
        lh = size / 72.0 * 1.3
        th = lh * len(lines) + 0.04
        cx = x + t["x"] * k
        cy = y + t["y"] * k
        ha, va = t["anchor"][0], t["anchor"][1]
        left = {"l": cx - 0.04, "m": cx - tw / 2, "r": cx - tw + 0.04}[ha]
        top = {"a": cy, "t": cy, "m": cy - th / 2, "s": cy - th * 0.8, "b": cy - th, "d": cy - th}[va]
        al = {"l": PP_ALIGN.LEFT, "m": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[ha]
        tb = s.shapes.add_textbox(Inches(left), Inches(top), Inches(tw), Inches(th))
        tf = tb.text_frame
        tf.word_wrap = False
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for i, L in enumerate(lines):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            para.alignment = al
            para.line_spacing = 1.0
            r = para.add_run()
            r.text = L
            deck._font(r, size, RGBColor.from_string(t["color"]))
