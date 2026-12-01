"""GSE の作り直しのコンセプトと設計（2026-12-01 案）のデッキの図。

出どころ: .steering/20261126-gse-concept-field-companion/（判断 26〜29・design.md・inventory-v2.md・redo/）。
本人の記録の中身・日ごとの値は描かない。数は一次で確かめたもの（inventory-v2.md の [確]）だけ。
図の文字は textlay.SkT で記録し、組む側でネイティブの文字として重ねる（handdrawn-deck Skill のルール 2b）。
幅 1200px の図を 11.8 インチに置くので、26px でおよそ 18pt。
実行: .venv/bin/python figs_redo.py（img/ に fig_rd_*.png と .json を書く）"""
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


def varrow(sk, x, y1, y2, col=GRAY):
    sk.arrow(x, y1, x, y2, col, 4, 16)


# ---------------------------------------------------------------- なぜ作り直すか
def fig_weak():
    sk = SkT(W, 470, 701)
    pw = 370
    xs = [10, 415, 820]
    for x, col, head in zip(xs, (ORANGE, INDIGO, PLUM), ("ラベルが取れない", "推定器が見分けない", "余白が体験できない")):
        sk.rect(x, 10, pw, 450, col, 3, fill=WHITE)
        sk.text(x + pw / 2, 55, head, 30, col, "mm")
    # 1: 1 / 143
    sk.text(xs[0] + pw / 2, 200, "1 / 143", 72, ORANGE, "mm")
    sk.text(xs[0] + pw / 2, 320, "無作為の問い 143 回で", 26, INK, "mm")
    sk.text(xs[0] + pw / 2, 362, "詰まりの申告は 1 回", 26, INK, "mm")
    # 2: AUC の棒
    x0 = xs[1] + 20
    base, top = 390, 140  # 0.40 → 400px, 0.60 → 110px
    def yv(v):
        return base - (v - 0.40) / 0.20 * (base - top)
    for i, (lab, v) in enumerate((("CS1", 0.489), ("KLiCKe", 0.512), ("CoAuthor", 0.503))):
        bx = x0 + 15 + i * 112
        sk.rect(bx, yv(v), 70, base - yv(v), INDIGO, 3, fill=PALE[INDIGO])
        sk.text(bx + 35, base - 30, f"{v:.2f}", 26, INK, "mm")
        sk.text(bx + 35, base + 30, lab, 26, GRAY, "mm")
    for xx in range(int(x0), int(x0 + 330), 22):
        sk.line(xx, yv(0.5), xx + 11, yv(0.5), ORANGE, 3, jit=0.6, passes=1)
    sk.text(x0 + 165, 105, "点線は当て推量 0.5", 26, ORANGE, "mm")
    # 3: 描かない余白
    cx = xs[2] + pw / 2
    for xx in range(int(cx - 120), int(cx + 120), 24):
        sk.line(xx, 130, xx + 12, 130, GRAY, 3, jit=0.5, passes=1)
        sk.line(xx, 280, xx + 12, 280, GRAY, 3, jit=0.5, passes=1)
    for yy in range(130, 280, 24):
        sk.line(cx - 120, yy, cx - 120, yy + 12, GRAY, 3, jit=0.5, passes=1)
        sk.line(cx + 120, yy, cx + 120, yy + 12, GRAY, 3, jit=0.5, passes=1)
    sk.text(cx, 205, "?", 72, PLUM, "mm")
    sk.text(cx, 330, "描かない約束なので", 26, INK, "mm")
    sk.text(cx, 372, "触れて分かる働きが無い", 26, INK, "mm")
    sk.save(OUT + "fig_rd_weak.png")


def fig_process():
    sk = SkT(W, 470, 702)
    row1 = [("基準を先に記録", "判断 26", ORANGE), ("資産の棚卸し", "初案を渡さない", TEAL),
            ("作り手 3 人", "6 案を作る", INDIGO), ("先行研究", "上位は 2 回", OLIVE)]
    for i, (a, b, c) in enumerate(row1):
        x = 10 + i * 300
        box(sk, x, 20, 260, 150, c, [a, b], 30, 26)
        if i < 3:
            harrow(sk, x + 263, 95, x + 297)
    sk.arrow(1050, 175, 1050, 230, GRAY, 4, 16)
    sk.curve([(1050, 230), (900, 262), (330, 262), (170, 285)], GRAY, 4)
    sk.arrow(165, 282, 160, 300, GRAY, 4, 16)
    row2 = [("作者を伏せて比べる", "Claude 2 人と Codex", PLUM), ("研究者の草案", "余白としおりの統合", ORANGE),
            ("組み方を決めた", "判断 27〜29", TEAL)]
    for i, (a, b, c) in enumerate(row2):
        x = 10 + i * 400
        box(sk, x, 305, 340, 150, c, [a, b], 30, 26)
        if i < 2:
            harrow(sk, x + 343, 380, x + 397)
    sk.save(OUT + "fig_rd_process.png")


def fig_results():
    sk = SkT(W, 520, 703)
    items = [("問いの代価", "新しさ 強い", "主", TEAL),
             ("鏡", "中（強い形で）", "主", TEAL),
             ("誘い（研究者の草案）", "中", "主に組む", TEAL),
             ("上限の証明", "中", "鏡の支え", INDIGO),
             ("手の調子の紙", "中〜弱い", "鏡に含める", INDIGO),
             ("機械学習の上限", "中", "別の実験", INDIGO),
             ("置いた跡に戻る", "中", "外す", GRAY),
             ("窓の明かり", "中", "外す", GRAY),
             ("余白としおり（今の形）", "致命的な穴", "看板から外す", ORANGE)]
    for i, (a, b, v, c) in enumerate(items):
        x = 10 + (i % 3) * 397
        y = 8 + (i // 3) * 170
        sk.rect(x, y, 370, 156, c, 3, fill=PALE.get(c, WHITE))
        sk.text(x + 185, y + 36, a, 30, INK, "mm")
        sk.text(x + 185, y + 80, b, 26, GRAY, "mm")
        sk.text(x + 185, y + 122, v, 30, c, "mm")
    sk.save(OUT + "fig_rd_results.png")


# ---------------------------------------------------------------- 新しいコンセプト
def fig_oneline():
    sk = SkT(W, 500, 704)
    sk.ellipse(430, 230, 410, 210, GRAY, 3, fill=WHITE)
    sk.text(430, 70, "余白（描かない約束）", 30, GRAY, "mm")
    # くじ
    sk.rect(380, 120, 100, 100, INK, 3, fill=WHITE)
    for dx, dy in ((-25, -25), (0, 0), (25, 25)):
        sk.d.ellipse([(430 + dx - 7) * 2, (170 + dy - 7) * 2, (430 + dx + 7) * 2, (170 + dy + 7) * 2], fill=INK)
    sk.text(430, 245, "くじ", 28, INK, "mm")
    for i, (lab, sub, c) in enumerate((("問う", "カード", INDIGO), ("誘う", "入口が開く", ORANGE), ("何もしない", "枠だけ記録", GRAY))):
        x = 120 + i * 210
        sk.arrow(430, 270, x + 90, 305, GRAY, 3, 12)
        box(sk, x, 310, 180, 110, c, [lab, sub], 30, 26)
    # 鏡
    sk.rect(900, 120, 130, 180, TEAL, 3, fill=PALE[TEAL])
    sk.rect(1050, 120, 130, 180, TEAL, 3, fill=WHITE)
    sk.curve([(915, 240), (945, 190), (975, 230), (1010, 170)], TEAL, 4)
    sk.curve([(1065, 200), (1095, 250), (1130, 180), (1165, 220)], GRAY, 4)
    sk.text(1040, 70, "鏡", 30, TEAL, "mm")
    sk.text(1040, 350, "どちらが今の", 26, INK, "mm")
    sk.text(1040, 390, "自分の手？", 26, INK, "mm")
    sk.save(OUT + "fig_rd_oneline.png")


def fig_arms():
    sk = SkT(W, 430, 705)
    y = 200
    sk.line(40, y, 1160, y, INK, 4)
    sk.text(40, y + 40, "朝", 26, GRAY, "mm")
    sk.text(1160, y + 40, "夕", 26, GRAY, "mm")
    # しおりの間
    sk.blob_rect(640, y - 60, 170, 120, (236, 233, 228), 255)
    sk.text(725, y + 95, "しおりの間", 26, GRAY, "mm")
    sk.text(725, y + 135, "出さずに記録", 26, GRAY, "mm")
    frames = [(130, "a"), (260, "c"), (390, "b"), (520, "a"), (900, "c"), (1030, "b")]
    col = {"a": INDIGO, "b": ORANGE, "c": GRAY}
    for x, a in frames:
        sk.rect(x, y - 22, 70, 44, col[a], 3, fill=PALE.get(col[a], WHITE))
        sk.text(x + 35, y, a, 28, INK, "mm")
        sk.rect(x + 74, y - 10, 46, 20, col[a], 2, fill=None)
    for i, (a, lab) in enumerate((("a", "問う"), ("b", "誘う（入口が開く）"), ("c", "何もしない"))):
        x = 60 + i * 380
        sk.rect(x, 40, 56, 40, col[a], 3, fill=PALE.get(col[a], WHITE))
        sk.text(x + 28, 60, a, 26, INK, "mm")
        sk.text(x + 70, 60, lab, 26, INK, "lm")
    sk.text(600, 380, "それぞれ 1/3 ・ 枠の後の小さな箱は結果を数える窓", 26, GRAY, "mm")
    sk.save(OUT + "fig_rd_arms.png")


def _ticks(sk, x1, x2, y, gap, col=INK):
    x = x1
    while x < x2:
        sk.line(x, y - 14, x, y + 14, col, 3, jit=0.5, passes=1)
        x += gap


def fig_cost():
    sk = SkT(W, 480, 706)
    for row, (lab, y, c) in enumerate((("(a) 問う", 130, INDIGO), ("(c) 何もしない", 340, GRAY))):
        sk.text(20, y - 70, lab, 30, c, "lm")
        sk.line(20, y, 1180, y, GRAY, 2, jit=0.4, passes=1)
        _ticks(sk, 30, 300, y, 26)
        sk.rect(300, y - 34, 40, 68, c, 3, fill=PALE.get(c, WHITE))
        if row == 0:
            sk.blob_rect(345, y - 24, 150, 48, PALE[INDIGO], 255)
            sk.text(420, y + 55, "答える時間", 26, INDIGO, "mm")
            _ticks(sk, 700, 1180, y, 30)
            sk.arrow(345, y - 52, 700, y - 52, ORANGE, 3, 12)
            sk.text(620, y - 80, "最初の打鍵まで（答える時間は分けて数える）", 26, ORANGE, "mm")
        else:
            _ticks(sk, 420, 1180, y, 30)
            sk.arrow(345, y - 52, 420, y - 52, ORANGE, 3, 12)
    sk.text(600, 455, "差 ＝ 問うことの代価（打鍵の記録から機械で数える）", 30, INK, "mm")
    sk.save(OUT + "fig_rd_cost.png")


def fig_invite():
    sk = SkT(W, 520, 707)
    box(sk, 10, 40, 220, 150, GRAY, ["普段", "入口は同じ所"], 30, 26)
    harrow(sk, 235, 115, 285)
    box(sk, 290, 40, 220, 150, ORANGE, ["誘い", "入口が少し開く"], 30, 26)
    sk.arrow(515, 90, 590, 60, GRAY, 4, 16)
    sk.arrow(515, 150, 590, 230, GRAY, 4, 16)
    box(sk, 595, 10, 260, 120, GRAY, ["見送る", "静かに閉じる"], 30, 26, fill=False)
    box(sk, 595, 170, 260, 150, TEAL, ["挟む", "問わない", "手跡は淡く"], 30, 26)
    harrow(sk, 860, 245, 905)
    box(sk, 910, 170, 280, 150, INDIGO, ["戻る", "本人が決めた時"], 30, 26)
    sk.text(1050, 360, "on の日: 止めた 1 枚 → 今へ", 26, INK, "mm")
    sk.text(1050, 400, "off の日: 印が消えるだけ", 26, INK, "mm")
    sk.text(380, 260, "損も催促も無い", 26, GRAY, "mm")
    sk.text(600, 480, "(b) と (c) の差: 数分のうちに挟んだか ・ 作業の乱れ", 30, INK, "mm")
    sk.save(OUT + "fig_rd_invite.png")


def fig_mirror():
    sk = SkT(W, 500, 708)
    person(sk, 120, 220, 1.3)
    laptop(sk, 215, 330, 190)
    for i, (x, live) in enumerate(((470, True), (820, False))):
        c = TEAL if live else GRAY
        sk.rect(x, 80, 300, 220, c, 3, fill=WHITE)
        pts = [(x + 20 + j * 26, 190 + 50 * math.sin(j * (0.9 if live else 1.4) + i)) for j in range(11)]
        sk.curve(pts, c, 5)
        sk.text(x + 150, 340, "今の自分の打鍵で動く" if live else "別の日の自分の再生", 26, c, "mm")
    sk.text(780, 40, "左右は毎回くじで入れ替える", 26, GRAY, "mm")
    sk.text(780, 420, "どちらが今の自分？ → 1 日 1 回 ・ 約 1 分", 30, INK, "mm")
    sk.text(780, 465, "表示に許す情報の量 b を毎回変える", 26, GRAY, "mm")
    sk.save(OUT + "fig_rd_mirror.png")


def fig_mirror_curve():
    sk = SkT(W, 520, 709)
    ox, oy, ex, ey = 140, 440, 1120, 120
    sk.line(ox, oy, ex, oy, INK, 3)
    sk.line(ox, oy, ox, ey, INK, 3)
    sk.text(ox + 260, oy + 50, "表示に許す情報の量 b（小 → 大）", 26, INK, "mm")
    sk.text(ox - 20, ey + 10, "当たる", 26, INK, "rm")
    sk.text(ox - 20, oy, "低", 26, GRAY, "rm")
    def curve(mid, k, col, lift=0.0):
        pts = []
        for j in range(41):
            t = j / 40
            v = lift + (1 - lift) / (1 + math.exp(-(t - mid) * k))
            pts.append((ox + t * (ex - ox), oy - v * (oy - ey - 30)))
        sk.curve(pts, col, 5)
        return pts
    sk.blob_rect(ox + 0.25 * (ex - ox), ey + 10, 0.3 * (ex - ox), oy - ey - 20, PALE[TEAL], 200)
    p1 = curve(0.18, 14, INDIGO, 0.5)
    p2 = curve(0.3, 12, TEAL, 0.5)
    p3 = curve(0.75, 10, ORANGE, 0.0)
    for lx, lab, col in ((40, "理想の観測者（時刻あり）", INDIGO), (470, "本人", TEAL), (690, "攻撃者（時刻なし）の上限", ORANGE)):
        sk.line(lx, 40, lx + 50, 40, col, 5)
        sk.text(lx + 62, 40, lab, 26, col, "lm")
    sk.text(ox + 0.4 * (ex - ox), oy - 120, "本人には分かり", 26, INK, "mm")
    sk.text(ox + 0.4 * (ex - ox), oy - 82, "攻撃者には漏れない幅", 26, INK, "mm")
    sk.text(ex - 10, oy + 50, "形は仮（測る前の見込み）", 26, GRAY, "rm")
    sk.save(OUT + "fig_rd_mirror_curve.png")


# ---------------------------------------------------------------- 裏と計画
def fig_back():
    sk = SkT(W, 520, 710)
    box(sk, 10, 30, 330, 170, TEAL, ["観測", "キーの種類と時刻・IME", "フォーカス・離席の候補"], 30, 26)
    harrow(sk, 345, 115, 395)
    box(sk, 400, 30, 330, 170, TEAL, ["記録", "本文は保存しない", "腕と確率も残す"], 30, 26)
    harrow(sk, 735, 115, 785)
    box(sk, 790, 30, 400, 170, OLIVE, ["解析", "腕ごとの差を", "人ごとに推定"], 30, 26)
    box(sk, 400, 260, 330, 110, ORANGE, ["くじ", "種から・確率を記録"], 30, 26)
    sk.arrow(565, 255, 565, 205, GRAY, 4, 16)
    box(sk, 790, 260, 400, 110, PLUM, ["推定器（Mh-D）", "割付にも結果にも使わない"], 30, 26)
    sk.cross(1160, 280, 26, PLUM, 5)
    gates = ["観測が成立", "Mh-D が検証済み", "出してよい場面", "しおりの外", "頻度と設定"]
    for i, g in enumerate(gates):
        x = 10 + i * 238
        box(sk, x, 432, 210, 80, GRAY, [g], 26, 26, fill=False)
        if i < 4:
            harrow(sk, x + 212, 472, x + 236)
    sk.text(600, 403, "後の段で Mh-D の時機に誘う前の門（研究者の草案 §4）", 26, GRAY, "mm")
    sk.save(OUT + "fig_rd_back.png")


def fig_stages():
    sk = SkT(W, 520, 711)
    steps = [("本人", "12-08 まで", GRAY), ("本人の試し", "腕と鏡・値を決める", ORANGE),
             ("凍結", "事前登録", PLUM), ("3 名", "各 56 日 ・ 両 OS", TEAL)]
    for i, (a, b, c) in enumerate(steps):
        x = 10 + i * 300
        box(sk, x, 10, 270, 120, c, [a, b], 30, 26)
        if i < 3:
            harrow(sk, x + 272, 70, x + 298)
    x0, x1, xm = 260, 1180, 720
    sk.text(x0 + (xm - x0) / 2, 175, "前期", 28, INK, "mm")
    sk.text(xm + (x1 - xm) / 2, 175, "後期", 28, INK, "mm")
    sk.line(xm, 155, xm, 470, GRAY, 2, jit=0.5, passes=1)
    rows = [("しおりと 3 つの腕", [(x0, x1, ORANGE, "全日")]),
            ("手跡", [(x0, xm, GRAY, "無し"), (xm, x1, TEAL, "日ごとに on / off")]),
            ("鏡", [(x0, x1, INDIGO, "1 日 1 回（出す日は未決）")])]
    for i, (lab, segs) in enumerate(rows):
        y = 205 + i * 92
        sk.text(20, y + 35, lab, 28, INK, "lm")
        for a, b, c, t in segs:
            sk.rect(a + 4, y, b - a - 8, 70, c, 3, fill=PALE.get(c, WHITE))
            sk.text((a + b) / 2, y + 35, t, 26, INK, "mm")
    sk.text(720, 495, "1 人あたり各腕およそ 100 枠の見込み（本人の段で数え直す）", 26, GRAY, "mm")
    sk.save(OUT + "fig_rd_stages.png")


def fig_changes():
    sk = SkT(W, 500, 712)
    items = [("実装", "腕の割付・入口が開く形", "鏡の課題・b に縛る描画", ORANGE),
             ("記録の形", "腕と確率・誘いの開閉", "鏡の試行（本文なし）", TEAL),
             ("事前登録", "主の問いを置き換える", "H1〜H3 は記述か副へ", INDIGO),
             ("同意文書", "問われない時がある", "入口が開く・鏡の課題", PLUM),
             ("ADR", "段の設計を新しい ADR で", "ADR-043・047・059 の一部", OLIVE),
             ("変えない", "本文を保存しない", "本人に量を返さない", GRAY)]
    for i, (a, b, c2, col) in enumerate(items):
        x = 10 + (i % 3) * 397
        y = 10 + (i // 3) * 245
        box(sk, x, y, 370, 225, col, [a, b, c2], 30, 26)
    sk.save(OUT + "fig_rd_changes.png")


def fig_dropped():
    sk = SkT(W, 470, 713)
    items = [("置いた跡に戻る", "職場で再開を支える", "研究が既にある", "Williams ら 2018"),
             ("窓の明かり", "光で立たせる比べと", "枠組みが重なる", "Yoshida ら 2025"),
             ("強化学習", "報酬が足りない", "人数が少なすぎる", "HeartSteps は 37 人"),
             ("余白を看板に", "段 1 の主の問いが", "弱い 2 つに依る", "しおりは部品で残す")]
    for i, (a, b, c2, d) in enumerate(items):
        x = 10 + i * 297
        sk.rect(x, 10, 275, 450, GRAY, 3, fill=WHITE)
        sk.cross(x + 137, 75, 44, ORANGE, 6)
        sk.text(x + 137, 160, a, 30, INK, "mm")
        sk.text(x + 137, 240, b, 26, GRAY, "mm")
        sk.text(x + 137, 282, c2, 26, GRAY, "mm")
        sk.text(x + 137, 380, d, 26, INDIGO, "mm")
    sk.save(OUT + "fig_rd_dropped.png")


if __name__ == "__main__":
    for f in (fig_weak, fig_process, fig_results, fig_oneline, fig_arms, fig_cost, fig_invite, fig_mirror,
              fig_mirror_curve, fig_back, fig_stages, fig_changes, fig_dropped):
        f()
        print(f.__name__)
