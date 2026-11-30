# R3（方法論・倫理・再現性の番人）round 6・commit 064afe5a

## 1. 接地
- 基準1 Arp arp.txt:600-605 "threat models should be defined precisely and systems evaluated with respect to them. In most cases, it is necessary to assume an adaptive adversary that specifically targets the proposed systems"
- 基準2 Arp P9 arp.txt:551-553 "A learning-based system is solely evaluated in a laboratory setting, without discussing its practical limitations." / arp.txt:569 "It is essential to move away from a laboratory setting and approximate a real-world setting as accurately as possible."
- 基準3 Arp P5 arp.txt:378-380 "The final parameters of a learning-based method are not entirely fixed at training time. Instead, they indirectly depend on the test set." / P6 arp.txt:458-459 "simple models should also be considered throughout the evaluation"
- 基準4 Kohno kohno.txt:374 "The report suggests transparency, ethics review, and careful ethical considerations." / kohno.txt:476-477 "the authors assumed that the IRB process was sufficient to cover all aspects of moral decisionmaking."
- 基準5 kohno.txt:132-134 "maximizes net benefits. Deontological ethics centers questions about duties (deon) and rights. Under deontological ethics, one might ask what rights different stakeholders have"
- 基準6 kohno.txt:801-803 "studying data that people might have technically made public but that they might not wish to be used in research or that might cause harms" / kohno.txt:295-297 "general best practices for coordinated vulnerability disclosure"

## 2. 評価表
- a 3: C1 は陰性対照つきで支えられる。見出しの 14.3% は登録の二次 λ=4 で 51.2%。§7.3 の「R7(0.25) が R3-u を支配」は λ=8 の時だけ成り立つと書いていない。
- b 3: λ=8 は earlier prototypes で固定。登録の二次で R4(1) 40.5→75.1%、R7(0.25) 14.3→51.2%。式は Inputlog と照合していない。設定 1 の閉じた世界の前提は確かめていない個人的な連絡に拠る。
- c 4: マスクで全員・キーの分類で 86.7%・半分の抑制で 2.2%/0.70 は公開する側が使える。§8.3 の整理も役に立つ。
- d 2: 記号と略語 47 種・否定/限定 2 つ以上の文 85・抄録 337 語で平均 30.5 語。抄録の "segment values coarsened to four to 48.2%" は一度で読めない。
- e 3: 12 頁に収まり必須の 3 節もある。抄録に privacy 等の語が無く、1 頁目は序論の第 4 段の 1 回だけ。R5・R6 の定義と値は付録にしかない。
- f 3: 攻撃と加工の先行は置かれているが、PoPETs の論文は 0 件。Hanisch et al. 2024・Powar & Beresford 2023 に触れていない。

## 3. 引き継ぎの判定
1. M1: 一部（理由の文は ethics.tex:50-52 に直ったが、最も当事者の公開側に知らせたかは無い・研究者の判断として記録済み）。
2. m2: 解消。
3. m3: 未解消。results.tex:71-76 の λ=4 の文の直後に λ を書かずに「On all 4,992 writers …, R4(4) reached 0.65\% [0.47, 0.87]」。generated/all-writers.tex:12 ではこれは主の A2（λ=8）。
4. m4: 解消（abstract.tex:4「and existed outside the release」）。
5. m5: 解消（protocol.tex:169-173）。ただし文の帰属が紛らわしい（指摘 7）。
6. m6: 解消（ethics.tex:80-82）。
- 共通の直し: 解消。

## 4. 指摘
- [major] 見出しの「四分の一の抑制で 14.3%」と §7.3 の支配が λ=8 の時にしか成り立たない
  - 位置: abstract.tex:11-13 / results.tex:152-154「R7(0.25) dominates R3-u, with a lower accuracy (14.3\% against 36.0\%) and a higher correlation (0.81 against 0.63); against the exploratory attackers R7(0.25) matched 62.3\%, and R3-u was not run.」/ attackers.tex:40「$\lambda = 8$, a value fixed in earlier prototypes and not tuned on these data」
  - 理由: 登録の二次 λ=4 で R7(0.25) は 51.2% で R3-u の 36.0% を上回る。本文は探索の 62.3% だけを挙げる。Arp P6。
  - 解消（文で直せる）: results.tex:154 を「with the registered λ = 4, R7(0.25) matched 51.2%, above R3-u at λ = 8; the dominance holds only for λ = 8」の趣旨に。抄録の 14.3% の前に "with the main penalty"。自信 高
- [major] 実在の場面でのプライバシーの害が、評価した設定では弱い（範囲の門）
  - 位置: introduction.tex:38-42 / threat-model.tex:113 / 抄録に privacy の語が無い
  - 理由: 評価が直接対応する設定 1 で新しく分かるのは名前の無い作文の「どう書いたか」。名前の付いた人への害は実例が無いと本文自身が書く。threat-model.tex:111-112 の書く道具（Grammarly・Turnitin Clarity）が最も強い材料なのに 1 頁目に無い。cfp27 "superficial application domain"・Arp P9。
  - 解消（文で直せる）: 抄録の第 1〜2 文に privacy と linkage（または re-identification）の語。序論の第 4 段で書く道具を 1 文で挙げ §3 を参照。削る候補は序論第 2 段の "we did not check whether ..." の括弧。自信 中
- [major] 名指しした公開の出どころを公表するのに、競技の主催へ知らせたかが無い（引き継ぎ 1 の残り）
  - 位置: ethics.tex:46-53 / ethics.tex:30-32
  - 理由: Kohno "coordinated vulnerability disclosure"・基準 5。
  - 解消（文で直せる）: 知らせなかった理由を 1 文、または採択後・camera-ready の前に知らせると書く。自信 中
- [minor] 引き継ぎ m3 が直っていない（λ=8 の 0.65% が λ=4 の段落の中）results.tex:75-77。解消: "With the main penalty ($\lambda = 8$), on all 4,992 writers ..." とし、λ=4 の文の前へ移す。自信 高
- [minor] 設定 1 の閉じた世界と競技のデータの出どころが確かめていない個人的な連絡だけに拠る introduction.tex:19-21 / threat-model.tex:99-102。解消: 序論では公開の根拠を先に、個人的な連絡は §3.3 だけに。自信 中
- [minor] 倫理審査の代わりの連絡の書き方 ethics.tex:3-6 "As a safeguard"。解消: "In place of a review, which this does not replace," に。why を事実で（研究機関に属していないため）。自信 中
- [minor] 抄録の ENJA15 の値に件数と幅が無い abstract.tex:16-17（76 セッション・39 人・[39.3, 63.5]）。解消: "in 51.6\% of 76 logs"。自信 中
- [minor] 5 件目の逸脱の文が再開のせいで R7 が抜けたように読める protocol.tex:170-172（付録 appendix-checks.tex:58-59 では別の件）。解消: "; separately, ..." と区切る。自信 高
- [minor] PoPETs に載った近い研究を引いていない related.tex:24-27。解消: "Auxiliary information" の段に 1 文と 2 件の引用。相殺は related.tex:33-34 の borgman2018open の文。自信 中
- [nit] 抄録 "segment values coarsened to four to 48.2\%" の to の重なり。
- [nit] results.tex:44-45 "as did R5 and R6" の定義が付録だけ。

## 5. 総合の推奨: major
- C1 は陰性対照つきで頑健。事前登録・逸脱・探索の書き分けはこの分野の水準を超える。
- 見出しの値と前線の読みが調整していない λ=8 に懸かり、登録の二次で逆転するところを書いていない。プライバシーとの結び付きが 1 頁目の 1 文と実例の無い設定に依る。
- major 3 件は計算をせず文の直しで閉じられる。

## 6. 読めなかった範囲・注入
- 読んでいない: references.bib、appendix-enja/attackers/results の本文、generated の付録の表の大半、preregistration.en.md の大半、PoPETs の規程の全文。
- 注入の疑い: 無し。
