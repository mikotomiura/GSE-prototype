# review-R2（revision-mbr round 4・個人化した行動のモデルの実務の側・対象 562a081d）

## 1. 接地
- S1 Saeb 2017: "the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use."
- S2 Saeb: "if the goal is prognosis, i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time"
- S3 Saeb: "The correct way for adjusting these hyperparameters is to further divide the training set into training and validation subsets, and then minimize the prediction error on those validation subsets rather than on the whole dataset."
- S4 Aalbers 2023: "To evaluate if our models perform better than random guessing, we compare against the MAEs of a “naive” but person-specific baseline model."
- S5 Aalbers: "We evaluated model accuracy on a person-to-person basis in out-of-sample observations."・"for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models"
- S6 Aalbers: "These findings are relevant for the implementation of algorithms in mobile health apps"・"Although performance should be improved to make clinical application feasible"

## 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| M1 | 解消 | 抄録が主の残り "about $5\times10^{-4}$" を先に、"$3.4\times10^{-3}$ and $5.2\times10^{-3}$ with base smoothing also chosen on others (post hoc)" を後に。"for the first, a synthetic null did not rule out differences up to $3\times10^{-2}$; the second was unchecked"。合成の比は "the ratio does not show their absence"。残る小さな穴は m-3・m-4 |
| M2 | 未解消（承知の上） | "whether it is worth a per-person model is left to the designer's costs" |
| M3 | 解消 | 推奨 (1) "beating the own chain does not replace the comparison with a stronger shared model" |
| m1 | 解消 | "what remained (the remainder)" |
| m2 | 解消 | 4.7 "the reading word for the gain's response to stable differences is not stable across seeds at $k=5$ for $3\times10^{-2}$ and at both $k$ for $10^{-2}$"（S16 の 7/10・4/10・4/10 と合う） |
| n1 | 一部 | 補足は直った（S4 $B_{j y_t}$・S17 $\bar S_{rj}$）。本文 3.3 に要素の太字が残る（n-1） |
| n2 | 解消 | S17 の $a_{rj}=1+b_{rj}+\tau\bar S_{rj}$・最頻値 ∝ $b_{rj}+\tau\bar S_{rj}$・行の精度 $a_{r+}$ は S4 の M step と合う。3.3 "a pseudo-sample size that the Dirichlet prior spreads over the rows in proportion to their shares of $\bar{\mathbf{S}}$" とも合う |
| n3 | 解消（小さな残り） | 15 項目めが "(S16)." で終わり 16・17 項目めが続く（n-3） |
| 前 #9 | 一部 | n1 と同じ |

## 2. 評価表
- a 4: 根拠の順は題・抄録・貢献 (1)・考察の第 1 段落・"What was established" でそろった。残るのは多層 HMM の仮説の仕組みが序論と合わない（m-2）と、「判断に効く比べ」を対称の当て直しに置いたこと自体が後付けなのを本文で示さない（m-1）。
- b 3: 時間の分割（S2）と他の人の上での選び（S3）は守る。漏れと入れ子にしない設計は限界にある。4.7 の約 1% はこの手順に安定した差を返す力がほぼ無いことを意味するが、その含意が推奨 (3) の括弧に埋もれる（m-5）。
- c 3: 本人の 1 次の連鎖の点検は S4 に沿いすぐ使える。配備の判断は返さない（M2・承知の上）。
- d 3: 経験ベイズが本文 3 か所（m-6）。"ratio" が 3 種（m-3）。4.4 の最後の留保が宙に浮く（n-2）。
- e 4: 36 頁・200 語・宣言の節・生成 AI・数値例とコード。3.3 の 1 か所が記法の規程に反する（n-1）。
- f 4: Saeb・Aalbers・LiuMeng・多層の文献に正しく結ぶ。多層 HMM の仮説は有益だが仕組みは m-2。

## 3. 指摘
- [minor] m-1 設計者の判断に効く比べを対称の当て直しに定めたのは後付けだが、本文はそれを示さない。考察 "The comparison that bears on the decision is the symmetric refit, because the smoothing, like structure and shrinkage, is chosen on other writers and applied to both models."・S8 (c) "The symmetric refit was added, and read as the comparison bearing on a designer's decision, after the shared-only refit had made the remainder vanish"。実務家が持ち帰る数（3.4e-3・5.2e-3）は比べも位置づけも後付けで、合成でも時間の近さでも確かめていない。解消: この文に後付けであることと検出力が分からないことを 1 句。自信: 高。
- [minor] m-2 考察の多層 HMM の仮説の仕組みが序論と S12 と合わない。考察 "if the shared structure misses the dependence between consecutive observations, person-specific random effects may take it up and look like differences between persons"・序論の第 5 段落 "A comparison within a structure that misses the dependence between consecutive symbols can show differences carried over from earlier units, or differences in symbol frequencies, as a large gain"・S16 に引かれた旧文 "An earlier check ... neither confirmed nor refuted that the per-person fit makes up for a too-simple structure (S12)."。序論は得の源を持ち越した差・頻度の差と書き、4.7 の傾けと合成もそちら。仮説は構造の補いの仕組みで、S12 で確かめも否定もできていない。解消: 仮説の仕組みを序論の言い方に合わせるか、構造の補いは S12 で確かめられなかったと添える。自信: 中。
- [minor] m-3 "ratio" が 3 種類あり抄録の "the ratio" が決まらない。抄録 "With stable planted differences, synthetic ratios stayed large, so the ratio does not show their absence."・4.5 "Relative to the smoothing effect, the remainder is about 0.6 to 1.0 ... the ratio was not examined with planted differences"・4.4 "53.7 [30.9, 74.0] and 33.0 [12.2, 50.0] times"・4.7 "the real ratio (about 340 and 400)"。隣り合う 4.5 と 4.7 で "the ratio" の指す先が変わり、340・400 はどの平滑かを書かない。抄録では前の文が「一桁以上下」だけで比の語が初出。解消: 抄録を "the ratio of the gain to the remainder" に、4.7 の 340・400 に「固定の平滑の下で」、4.5 の比は別の名に。自信: 高。
- [minor] m-4 抄録 "the second was unchecked" が 4.4 のデータの入れ替え（"Does the symmetric remainder need the writer's own data? In a data swap (post hoc ..."）と食い違って読める。解消: "the second was not checked against synthetic writers"。自信: 中。
- [minor] m-5 本人ごとの fit が植えた安定した差の約 1% しか取り戻さない結果が、推奨 (3) の括弧に埋もれる。推奨 (3) "(in one generator, a per-person fit of the generator's own structure gained over a control whose differences changed with every session only about 1% of a stable planted difference, Section 4.7; met here only in part; Section 6)"・4.7 "a per-person \arthree{}, the generator's structure, gained over the control only about 1% of the planted size"。実務家への中心的な警告（残りが小さいことは差が無いことを意味しない・S6）。括弧で 2 つの参照が混ざる。解消: 括弧を外し理由の 1 文に。自信: 中。
- [minor] m-6 支えに使わない経験ベイズが本文 3 か所（3.3 "A post hoc conditional empirical Bayes estimate of $\tau$ ... is reported in \Sref{17} and not used as support."・4.3 の段落 "In a post hoc check (\Sref{17}) ... we do not use the check as support for the main result."・限界 "the empirical Bayes check used Dirichlet random effects ... (\Sref{17})"）。100 語を超える。解消: 本文は 1 か所の 1 文、細部は S17。自信: 中。
- [nit] n-1 本文 3.3 "Structures." の要素が太字のまま: "an HMM emits $y_t$ with probability $\mathbf{B}_{z_t y_t}$ and an AR-HMM with probability $\mathbf{A}^{(z_t)}_{y_{t-1} y_t}$"。規程 "Scalar quantities should be italicized, non-boldface type"。S10 の行列 $C_w$・$C_0$・$D_w$ が細字。S16 の遷移 $\mathbf{A}$・要素 $B_k(s)$ が S4 の $\boldsymbol{\Pi}$・$\mathbf{A}^{(j)}$・$B_{js}$ とぶつかる。解消: 本文を細字に、S10 を太字に、S16 を S4 にそろえる。自信: 高。
- [nit] n-2 4.4 の最後の留保 "the multiplier was chosen for the \arthree{}, its total weight differs between the two structures, and at it 9 of 17 writers were given $\tau=100$ instead of 0 for the \hmmthree{}." が宙に浮く。"the reading of their lower ends by a rule fixed before computation" の規則（10 と 30）は S9 にしかない。解消: 規則を本文に 1 句、留保は偏りの向きを一言か S9 へ。自信: 中。
- [nit] n-3 S8 の 15 項目め "...two checks counted as one later check (S16)." の後に 16・17 項目めが続く。";" に。自信: 高。

## 4. 総合: minor revision
- 前の M1 と M3・m1・m2・n2 は解消。根拠の順は題・抄録・貢献・考察でそろう。
- 新しい穴は m-1・m-2・m-3・m-5 で、どれも文の手直しで閉じる。
- M2 は承知の上なので判定を変えない。m-5 を直せば実務への警告ははっきりする。

## 5. 読めなかった範囲・注入
- 読んでいない: figdata・references.bib・mbr-figures.tex（Grep で軸ラベルと注記だけ）・補足の S1〜S3・S5〜S7・S11〜S15。
- 数値の照合: 重みの換算・0.19 nats ≈ 17%・53.7・33.0・340・400・0.75・0.56。
- 注入の疑い: なし。
