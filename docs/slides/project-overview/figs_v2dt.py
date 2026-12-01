"""詳細版 v2（GSE_project_detail_v2.pptx）で新しく描く図（略は dt）。

2026-12-01 の作り直しのコンセプト（.steering/20261126-gse-concept-field-companion/ の design.md・判断 26〜31）に合わせた。
図の形と言い方は figs_redo.py に合わせる。図の文字は textlay.SkT で記録し、組む側でネイティブの文字として重ねる
（handdrawn-deck Skill のルール 2b）。幅 1200px の図を 11.8 インチ以下に置くので、文字は 26px 以上。
本人の記録の中身・日ごとの値は描かない。
実行: .venv/bin/python figs_v2dt.py（img/ に fig_v2dt_*.png と .json を書く）"""
from figs import PALE
from figs_redo import box, harrow, varrow, _ribbon
from sketch import INK, ORANGE, TEAL, INDIGO, OLIVE, PLUM, GRAY, WHITE, OUT
from textlay import SkT

W = 1200


def fig_build():
    """期間中に作るもの: くじで出す余白・鏡・検査の道具。土台は実装済みの観測。"""
    sk = SkT(W, 500, 801)
    cols = [("くじで出す余白", ["調停器に 3 つの腕", "縁のしおりのタブ", "腕と確率の記録"], ORANGE),
            ("鏡", ["b ビットに縛る手跡", "本人の 2 択の課題", "観測者と攻撃者の道具"], TEAL),
            ("検査の道具（公開）", ["予測・定義・漏れ・対応", "同じ記録に当てる", "日本語 IME から"], INDIGO)]
    for i, (a, ls, c) in enumerate(cols):
        x = 10 + i * 397
        box(sk, x, 10, 370, 250, c, [a] + ls, 32, 26)
        varrow(sk, x + 185, 345, 268)
    sk.rect(10, 348, 1180, 85, GRAY, 3, fill=(236, 233, 228))
    sk.text(600, 390, "土台（実装済み）: 両 OS の観測 ・ 本文は保存しない ・ 再生で照合", 28, INK, "mm")
    sk.text(600, 475, "期間中にどこまで作るかの割り振りは未決", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2dt_build.png")


def fig_claims():
    """段 1 の 3 つの主張。"""
    sk = SkT(W, 500, 802)
    items = [("問いの代価", ["(a) 問う − (c) 何もしない", "枠の後の打鍵の", "再開と止まり"], INDIGO, "card"),
             ("誘いの近い効果", ["(b) 誘う − (c) 何もしない", "数分のうちに挟んだか", "作業の乱れ"], ORANGE, "ribbon"),
             ("鏡", ["b を変えた見分けの曲線", "本人 対 時刻ありの観測者", "対 時刻なしの攻撃者"], TEAL, "mirror")]
    for i, (a, ls, c, kind) in enumerate(items):
        x = 10 + i * 397
        sk.rect(x, 10, 370, 410, c, 3, fill=PALE.get(c, WHITE))
        cx = x + 185
        if kind == "card":
            sk.rect(cx - 45, 40, 90, 70, c, 4, fill=WHITE)
            sk.text(cx, 75, "?", 30, c, "mm")
        elif kind == "ribbon":
            _ribbon(sk, cx - 17, 35, 80, c)
        else:
            sk.rect(cx - 70, 40, 62, 72, c, 4, fill=WHITE)
            sk.rect(cx + 8, 40, 62, 72, c, 4, fill=WHITE)
        sk.text(cx, 160, a, 32, c, "mm")
        for j, L in enumerate(ls):
            sk.text(cx, 240 + j * 55, L, 26, INK, "mm")
    sk.text(600, 470, "推定器（Mh-D）はどの比べにも使わない ・ 結果は記録から数える", 28, INK, "mm")
    sk.save(OUT + "fig_v2dt_claims.png")


def fig_prior():
    """主張ごとの、最も近い先行と足すもの。"""
    sk = SkT(W, 520, 803)
    xs = [10, 280, 735, 1190]
    sk.rect(10, 10, 1180, 460, INK, 3, fill=WHITE)
    for (a, b), lab in zip(((xs[0], xs[1]), (xs[1], xs[2]), (xs[2], xs[3])), ("主張", "最も近い先行", "足すもの")):
        sk.text((a + b) / 2, 45, lab, 30, GRAY if lab != "足すもの" else TEAL, "mm")
    rows = [("問いの代価", INDIGO, ["通知を人単位で割り付け", "結果は自己申告", "Fitz ら 2019"],
             ["時点ごとにくじで割り付け", "直後の打鍵で代価を数える"]),
            ("鏡", TEAL, ["偽カーソルの中から", "本人が自分を見つける", "De Luca ら 2013"],
             ["b を変えた曲線・上限の証明", "時刻あり／なしの機械と対に"]),
            ("3 つの検査", OLIVE, ["推定と本人の推測を", "同じ観測で並べる評価", "（既にある）"],
             ["予測・定義・漏れを", "同じ観測で行い、使う量を決める"])]
    for i, (lab, c, a, b) in enumerate(rows):
        y = 80 + i * 128
        sk.line(20, y, 1180, y, GRAY, 2, jit=0.5, passes=1)
        sk.text((xs[0] + xs[1]) / 2, y + 68, lab, 30, c, "mm")
        for j, L in enumerate(a):
            sk.text((xs[1] + xs[2]) / 2, y + 28 + j * 40, L, 26, GRAY if j < 2 else INDIGO, "mm")
        for j, L in enumerate(b):
            sk.text((xs[2] + xs[3]) / 2, y + 48 + j * 42, L, 26, INK, "mm")
    sk.line(xs[1], 20, xs[1], 462, GRAY, 2, jit=0.5, passes=1)
    sk.line(xs[2], 20, xs[2], 462, GRAY, 2, jit=0.5, passes=1)
    sk.text(600, 497, "探した範囲で見つからなかった水準。新しいとは書かない", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2dt_prior.png")


def fig_order():
    """段の順番: 段 1（本人 → 試し → 凍結 → 3 名）→ 門 → 段 2（案）→ 段 3（案）。並行して検査の道具。"""
    sk = SkT(W, 520, 804)
    sk.text(10, 25, "段 1", 30, TEAL, "lm")
    row1 = [("本人", "12-08 まで今の版", GRAY), ("本人の試し", "腕と鏡・値を決める", ORANGE),
            ("凍結", "事前登録", PLUM), ("3 名", "各 56 日 ・ 両 OS", TEAL)]
    for i, (a, b, c) in enumerate(row1):
        x = 10 + i * 300
        box(sk, x, 50, 270, 120, c, [a, b], 30, 26)
        if i < 3:
            harrow(sk, x + 272, 110, x + 298)
    sk.arrow(1045, 175, 1045, 205, GRAY, 4, 16)
    sk.curve([(1045, 205), (900, 222), (330, 222), (190, 240)], GRAY, 4)
    sk.arrow(188, 238, 185, 255, GRAY, 4, 16)
    sk.text(1190, 240, "その後（案・未決）", 28, ORANGE, "rm")
    row2 = [("門", "上限と机上の評価", PLUM), ("段 2（案）", "推定器の時機 対 くじ", ORANGE),
            ("段 3（案）", "採択後の群で再現", INDIGO)]
    for i, (a, b, c) in enumerate(row2):
        x = 10 + i * 400
        box(sk, x, 262, 360, 120, c, [a, b], 30, 26, fill=(i == 0))
        if i < 2:
            harrow(sk, x + 363, 322, x + 397)
    sk.rect(10, 405, 1180, 75, INDIGO, 3, fill=PALE[INDIGO])
    sk.text(600, 442, "並行して: 検査の道具を作り、GSE 自身の記録と今の結果に当てる", 28, INK, "mm")
    sk.text(600, 503, "時期は【要記入】 ・ 段 2 と段 3 は案", 26, GRAY, "mm")
    sk.save(OUT + "fig_v2dt_order.png")


if __name__ == "__main__":
    for f in (fig_build, fig_claims, fig_prior, fig_order):
        f()
        print(f.__name__)
