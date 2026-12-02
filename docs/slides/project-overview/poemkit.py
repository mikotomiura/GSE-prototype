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


# ---------------------------------------------------------------- 一文 → 三層の表 → ビジョン（2026-12-02 研究者が決めた冒頭の順）
ARMS_HANDOFF = ".steering/_handoff/_used/next-session-gse-stage1-arms-impl.md"
K9 = ".steering/20261126-gse-concept-field-companion/redo/K9-researcher-draft-20261201-v2.md"
LAYERS = [("なぜ", "AIとの作業が続く中で、画面から離れ、身体の感覚に立ち戻る時間が必要ではないか"),
          ("何をつくるか", "しおりで途中の作業を置き、余白ではシステムが問いかけず、戻る時刻も決めない"),
          ("どう確かめるか", "誘いが邪魔にならずしおりを使えるかに加え、実際に離れたか、戻る時の感覚がどう変わったかを確かめる")]
VISION_1 = ("AI エージェントは、大まかな発想を具体的な成果へ落とす作業を助ける。その時代にも、人が「何を問うか」「何を確かめるか」「どこから始めるか」を"
            "自分の経験と感覚から選ぶ仕事は残る。金出武雄氏の「素人のように考え、玄人として実行する」を、AI が実行を助ける時代に読み直すなら、"
            "素朴な問いを持つ力と、現実の物や身体に触れて得る感覚をどう保つかが GSE の背景になる。")
VISION_2 = [("GSE は、作業や AI とのやり取りから", {}), ("物理的な空間へ一旦帰り、自分の時機で戻る", {"bold": True}),
            ("ための余白としおりをつくる。ここでいう「帰る」は、決められた休憩・歩行・回復の達成ではない。本人が画面から視線や身体を離し、"
             "自分の周囲へ注意を向け直すことを含む。何をするか、どれだけ離れるか、離れないかは本人が選ぶ。", {})]
VISION_3 = ("AI 疲労はこの背景の一つである。AI との作業には、入力の調整、出力の確認、判断の責任など別の負担が生じうる。"
            "ただし AI 疲労の構成概念と測定はまだ揃っておらず、GSE が疲労を診断・推定・治療するとは主張しない。"
            "また「AI が人の直感を弱める」「物理的な世界へ帰れば直感が鍛えられる」も現時点では仮説である。")


def layers(d, colors):
    """三層の表（研究者の言葉のまま）。題の下に 3 行の表"""
    notes = ("研究者の案（2026-12-01）の三層の表を、研究者の言葉のまま載せた（" + ARMS_HANDOFF + " 59〜63 行）。"
             "冒頭の一文（前の 1 枚）を、なぜ・何をつくるか・どう確かめるかの 3 つの層に分けたもの。表をそのまま読ませるページなので図を置かない。\n"
             "読み方の注意（decisions.md 判断 33）: 記録は AI の作業かどうかを区別しない（判断 33 の 2）。AI は「なぜ」の層の背景。"
             "「戻る時の感覚」は戻った瞬間には聞かず、しおりを使った日だけ日の終わりの問いで一手で聞く。比べの相手が無いので記述にとどめる（判断 33 の 3）。"
             "「実際に離れたか」は入力の途切れの区間の有無で記述し、長さは採点しない（ADR-060 D8）。どれも効果の主張ではない。")
    s = d.content("三つの層", notes=notes)
    d.rows(s, [(a, b, c) for (a, b), c in zip(LAYERS, colors)], y=1.75, h=4.6, label_w=3.0, size=24)
    return s


def vision(d):
    """ビジョン（長文・K9 §1.1 の最初の 2 段落を逐語で）。読める大きさと行間で組む"""
    notes = ("研究者の言葉から起こしたビジョン（" + K9 + " §1.1 の 1・2 段落を逐語）。研究上の決定・実装の仕様ではない。\n"
             "3 段落目（逐語）: " + VISION_3 + "\n"
             "金出武雄氏の言葉の出どころ: " + KYOTO + "。AI が玄人の実行を助けるという読みは研究者による現代への拡張。"
             "記録は AI の作業かどうかを区別しない（判断 33 の 2）。長文を読ませるページなので図を置かない。")
    s = d.content("ビジョン", notes=notes)
    tb = d.text(s, 1.1, 1.45, 11.1, 5.6, [VISION_1, VISION_2], size=20, spacing=18)
    for p in tb.text_frame.paragraphs:
        p.line_spacing = 1.45
    return s
