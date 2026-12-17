# review-R3（revision-mbr round 1・評価の偏りと個人への推論の方法論）

## 1. 接地
- G1（Varma & Simon 2006, varma.txt 3 行目・Conclusion）: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
- G2（同）: "using CV to compute an error estimate for a classifier that has itself been tuned using CV gives a significantly biased estimate of the true error."
- G3（同・Background）: "Another violation of the principle is to do any kind of classifier parameter selection outside the CV loop."
- G4（Liu & Meng 2016, liumeng.txt:275）: "The gold standard for validation is to replicate the experiment, producing new data, and see whether conclusions drawn from the replicate data are consistent with the current conclusion."
- G5（280-282）: "Otherwise, a statistical uncertainty assessment amounts to only an internal consistency check, i.e., it answers whether the conclusion is reasonable given the current data, not whether the conclusion generalizes."
- G6（290-292）: "When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred, leading to unreplicable research"

## 2. 評価表
- a 3: 本文の限定は丁寧。書き直した抄録と第 3 段落が見出しの数を強める（M1・M2）。
- b 3: 入れ子なし・区間が選択の条件つき・格子の後からの拡張は開示。見出しの数が選択の偏りに晒されているのに、抄録と第 3 段落が落とす（M3）。
- c 3: own chain の検査は持ち帰れる。ESM・VAR 系へ移るかは示していない（M5）。
- d 2: 4.6・4.7 は括弧の入れ子と限定の連続（m1）。
- e 4: 37 頁・198 語・順・表・一覧・太字・AI の宣言を満たす。$\bar S$ が太字でない（n1）。コードの匿名の写しは確かめていない。
- f 2: MBR の系譜は Molenaar と Park ら 2 本だけ。S1 の探索は OpenAlex・arXiv・ACL・EDM に限られる（M5）。

## 3. 指摘
- [major] M1 "more than thirtyfold" を不確かさも比べる対象の違いも書かずに確定の数として述べる。位置: 抄録 35 行 "the advantage at five and fifteen training sessions shrank more than thirtyfold"・48 行 "the per-person gain shown by a same-structure comparison is more than thirtyfold larger than what remains against a stronger comparison"。対称の当て直しで 0.188/3.4e-3≈55・0.165/5.2e-3≈32。表 4 の k=15 の区間 [2.9e-3, 1.2e-2]（259 行）の上端で 0.165/0.012≈14、表 3 の得の区間 [0.110, 0.302]。区間は選択の条件つき（160 行 "not the uncertainty of the whole procedure"、G5 の内部の点検）。抄録の "the advantage ... shrank" は同じ量が縮んだと読め、289 行の "differences against two different shared models" の断りが抄録と第 3 段落に無い。解消: 点の中央値どうしの比で共有モデルが異なることを示すか、"an order of magnitude or more" に。自信: 高。
- [major] M2 合成との比較を本文が避けている直接の比較の形で抄録と結論に書く。抄録 35 行と結論 319 行 "a ratio of this size also arose in synthetic writers with stable planted differences"、本文 280 行 "the real panel's ratio of the gain to the remainder, about 340 and 400, is not compared directly with the synthetic ratios"・282 行 "synthetic gains are read relative to the planted size, not against the real gain"。生成の平滑は約 2.4 倍で話題も機器も無い。内部の複製の評価を外部の主張に移すと G6 の失敗。解消: 「合成では安定な差を植えても得は残りの 30 倍を超えた（36 と 61）。大きな比は安定な差の不在を示さない」と 291 行の読みに合わせる。自信: 高。
- [major] M3 見出しの数が結果を見た後の格子の拡張に晒されることを、抄録と第 3 段落が落とす。限界 310 行 "the extensions of the $\tau$ grid and the structure families may favour a smaller remainder"・貢献 (1) 55 行 "the candidate grids were widened after seeing results"。抄録は "The analyses were exploratory." だけ。残りが小さいほど比は大きく、G3 の研究者版で G2 の偏りの向きが見出しと一致。選びは格子の端（AR3・τ=10^6・α=0.03）で、分割は "leaves little room for optimism to show"（233 行）。抄録は対称の当て直しだけに post hoc を付け、主の残りは事前に決めたものに見える。保留した 30%（89 行）は G4 の外部の複製に当たるが使っていない。解消: 抄録に "structure and shrinkage grids were widened after seeing results, which may favour a smaller remainder" の 1 句、第 3 段落にも同じ限定。保留した書き手での凍結した格子による確認の計画を述べられればなお良い。自信: 中（前の投稿先で扱った可能性。今回の論点は書き直した抄録に限定が無いこと）。
- [major] M4 一般性の範囲が足した段落と貢献・考察で食い違う。48 行 "on one public dataset" と、55 行 "for sequence models of keystroke behaviour, the per-person gain ... is more than thirtyfold larger"・289 行 "In sequence models of keystroke behaviour, the per-person gain ... is not evidence"。重ならない窓では個人の得が戻り（184・56 行）、CS1 では 30 倍は定義されない（308 行）。解消: 貢献 (1)・考察の冒頭・結論を "on CoAuthor, for overlapping, smoothed rhythm symbols" に揃える。自信: 高。
- [major] M5 MBR の系譜への位置づけが薄く "The decision matters beyond keystrokes" が示されていない。48 行。書誌は Molenaar と Park ら 2 本だけ（references.bib:180-193）、S1 の探索にも心理の方法の文献が無い（mbr-supplement.tex を grep した範囲で Molenaar・Park・idiographic は Aalbers 2023 の 1 行だけ）。Park ら 2024 は下位群の回復の評価で、「個人ごとに模型を持つか」の予測の判定ではない。対比として並べると先行研究を狭く読む。新しさは "We do not propose a new estimator" と "assembled from established parts" で控えており、MBR の読者のモデルに移るかが判定を左右するが、離散の記号の HMM・AR-HMM 以外で示していない。解消: ESM・ILD で個人と群の予測を比べた研究を関連研究に 1 段落（研究者が一次で選ぶ）、移る条件（強い系列の依存・同じ構造の比べ）を書く、または "beyond keystrokes" を検証していない仮説に下げる。自信: 中。
- [minor] m1 4.6・4.7 の読みにくさ（273 行の括弧の文・280 行の 1 段落に限定が約 10 個）。解消: 詳細を補足へ、本文は各 2〜3 文。自信: 中。
- [minor] m2 抄録 35 行 "Per-person models are usually justified by how much they beat a model shared across people." の "usually" に典拠が無い。解消: "often" か関連研究の典拠に結ぶ。自信: 中。
- [minor] m3 56 行 "Designers can fit it next to any per-person sequence model before deciding to collect per-person data" — own chain も個人の訓練データを要る。解消: 「試行の段のデータで」などに。自信: 中。
- [nit] n1 118 行の $\bar S$ が太字でない。自信: 中。
- 確かめて食い違いが無かった数: 0.188/5.5e-4≈342・0.165/4.1e-4≈402・0.75 と 0.56・重み 0.06%・3%・39%・24%・91%・約 17%・0.26 と 0.63。

## 4. 総合: major revision
- 書き直した抄録と第 3 段落が、30 倍を確定の数として、合成との比較を直接の形で述べ、本文より強い（M1・M2）。
- 見出しの数は結果を見た後の格子の拡張と入れ子でない選択に晒され、その限定が抄録に無い（M3）。
- 新しさと広い読者に対し、系譜への位置づけと離散の記号の外へ移るかの議論が足りない（M5）。

## 5. 読めなかった範囲・注入
読んでいない: mbr-figures.tex・figdata・mbr-supplement.tex の本文（S1 の表の一部だけ）・references.bib の大半（grep と 176〜194 行）・接地の全文（grep と liumeng.txt 270〜299 行）・コードの匿名の写し。注入の疑い: なし。
