# review-R3（revision-mbr round 4・評価の偏りと個人への推論の方法論・対象 562a081d）

## 1. 接地
- V1 Varma & Simon 2006（varma.txt:3）: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
- V2: "using CV to compute an error estimate for a classifier that has itself been tuned using CV gives a significantly biased estimate of the true error."
- V3: "Another violation of the principle is to do any kind of classifier parameter selection outside the CV loop."
- V4: "Over-optimistic estimates of error close to zero are obtained, even for data where there is no real difference between the two classes."
- L1 Liu & Meng 2016（liumeng.txt:19-21）: "how to make the right relevance robustness trade-off: if we exercise too much judgement in determining which controls are relevant, our inferences will not be robust."
- L2（280-282）: "Otherwise, a statistical uncertainty assessment amounts to only an internal consistency check, i.e., it answers whether the conclusion is reasonable given the current data, not whether the conclusion generalizes."
- L3（290-292）: "When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred"

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消 | 抄録 :35 "about 5×10^-4, or 3.4×10^-3 and 5.2×10^-3 with base smoothing also chosen on others (post hoc)"・"for the first, a synthetic null did not rule out ...; the second was unchecked"・貢献 (3) :57 "at the fixed base smoothing" |
| 2 | 解消 | 抄録 "With stable planted differences, synthetic ratios stayed large, so the ratio does not show their absence."・結論 :314。貢献 (1) の一般化が新しい穴（指摘 1） |
| 3 | 解消 | 4.4 :241 "same smoothing multiplier"・"its total weight differs between the two structures, and at it 9 of 17 writers were given τ=100" |
| 4 | 一部 | 区間の読みの留保は 4.4 と S9（supp:385）に入った。対称の当て直しに書き手の分割が無いことは限界の節（:302-307）で確かめられなかった（引き継ぎの「限界に書いてある」は当たらない）。暗に示すのは考察 :286 "at the fixed base smoothing, survives a split" だけ（指摘 4） |
| 5 | 解消（本文に一部残る） | S9（supp:385）"could have been known before the rule was fixed"。本文 4.4 は "by a rule fixed before computation" だけ（指摘 6） |
| 6 | 解消 | 4.3（:201）は 1 文。S17（supp:829）"These secondary rows were not part of the reading rules" |
| 7 | 解消 | S17 の a_rj・最頻値と平均の区別・a_r+ は S4（supp:167）の M step と合う。3.3 "spreads over the rows in proportion to their shares" も合う |
| 8 | 解消 | supp:630 "the main text now refers here instead" |
| 9 | 一部 | S16 は直った。S8 の 15 項目めが "(S16)." で終わる（supp:320）。記法の残りは指摘 8 |

## 3. 評価表
- a 4: 題・抄録・結論は事前に決めた値を主にした形に揃った。貢献 (1) の合成の根拠が 1 つの生成器を一般化（指摘 1）。図 3 のキャプションの倍率が k=1 で成り立たない（指摘 3）。
- b 3: 選択が対象の書き手の外で行われていないこと（V1・V3）は開示。対称の当て直しには分割・合成の帰無・入れ子が無く、限界の節に列挙されていない所がある。
- c 4: 本人の 1 次の連鎖と他者で選んだ強い共有モデルの 2 本立ては持ち帰れる。推奨 (3) の約 1% の例は推奨の要点をぼかす。
- d 3: 4.4 と 4.7 は留保が詰まる。first/second の remainder と first/second の null の衝突。
- e 4: 頁数・抄録・宣言の節は満たす。本文の要素の太字が記法の規程に反する（指摘 8）。
- f 4: Liu & Meng の引用（:71、:296）は L1 の趣旨に合う。多層の HMM の仮説は合成の結果と整合させる必要（指摘 2）。

## 4. 指摘
- [minor] 1 貢献 (1) の「強い比べは植えた安定差もほとんど返さない」が 1 つの生成器を一般化。:55 "The ratio is descriptive, as the stronger comparison returned little even of stable differences planted in synthetic writers (Section~\ref{sec:res-source})."。根拠は 2 つ目の帰無の生成器だけ（supp:736-752 の ar3 列 0.003〜0.018）。1 つ目の帰無（書き手ごとに安定した遷移の差）では残りが植えた差の "3 to 16% at k=5 and 14 to 40% at k=15" を返し 10^-2 を確実に検出（supp:409-422・:269）。推奨 (3) は "in one generator" と限定（:295）し、貢献と推奨で範囲の句が食い違う。L3。解消: 貢献 (1) にも "in one generator"、1 つ目の帰無では返った割合が大きかったことを 1 句（読みに使わない理由も）、または根拠を本人の連鎖への負けだけに絞る。自信: 高。
- [minor] 2 多層の HMM の仮説の機序が、差の無い群でゲインがほぼ 0 という合成の結果と噛み合わない。:290 "if the shared structure misses the dependence between consecutive observations, person-specific random effects may take it up and look like differences between persons"。2 つ目の帰無（真は AR-HMM3、当てるのは HMM3）では植えた差が無いと同じ構造のゲインは 5.8e-5・5.2e-5（supp:765・781、:279 "without planted differences it was about 6×10^-5"）。構造の誤りだけでは個人の差に見えるゲインは生じず、ゲインは持ち越す差があるときだけ。データが支えるのは「実在する（持ち越しや頻度の）差を大きく見せる」まで。序論の第 2 段落 :46 "because fitting to the person repairs a structure that is too simple for the data, and not because people differ" も同じ緊張（S12 は確証も反証もしていない）。解消: 「構造の誤りのもとでは、持ち越す差や頻度の差が安定した個人差より大きく見えうる」の形に、差の無い群でゲインがほぼ 0 だったことを 1 句。自信: 中〜高。
- [minor] 3 図 3 のキャプション :333 "against the stronger \arthree{} the margin over the shared model shrinks by over two orders of magnitude at the fixed base smoothing" が図に描かれた k=1 で成り立たない。figdata/fig2_p15.csv の k=1 は hmm3 0.012・joint 0.00048 で比は約 25（1.4 桁）。k=2 で約 132、k=5・15 で約 340・400。解消: "at k ≥ 2" か "by one to over two orders of magnitude"。自信: 高。
- [minor] 4 対称の当て直し（2 つ目の残り）に書き手の分割が無いことが限界に無い。貢献 (3) の検査の束が両方の残りに当てたように読める。:57 "checks that state what a remainder can and cannot be attributed to, namely a split of the writers between choice and report, smoothing chosen on other writers, a swap of the writer's data and synthetic writers with planted differences"・限界 :302 "the symmetric refit was checked neither against synthetic writers nor against closeness in time or the amount of data"（分割が無い）。分割と合成は 1 つ目の残りだけ、入れ替えは 2 つ目だけ。対称の当て直しは α も τ も他者で選ぶので選択の楽観（V2・V3）を確かめる分割こそ要る。:288 "The comparison that bears on the decision is the symmetric refit"。解消: 限界の第 1 項に "nor with a writer split"、貢献 (3) でどの検査をどちらの残りに当てたかを書き分ける。自信: 高。
- [minor] 5 S8 の数え方の規則が自分の例外と食い違い、「後の検査」と post hoc の境が無い。supp:324 "Counting rule: the changes are the two extensions (a) and (b) and the additions marked post hoc; ... the comparison of steps (14) [is] counted as [a] later check but not as [a change] ... (it is marked post hoc in the paper)"。規則に従えば段の比べは変更に入るが除外され、"nine" が規則から導けない。1 つ目の帰無や書き手の分割などの「後の検査」も主の結果を見た後に設計されたはずだが post hoc の印が無い。本文 3.5 "analyses added after seeing results are marked post hoc"（:164）との区別が分からない（V2）。解消: post hoc の定義を 1 文で置き 17 の検査を分類、段の比べの扱いを規則と合わせる。自信: 中。
- [minor] 6 4.4 は「計算前に固定した規則」とだけ書き、S9 の開示を本文で示さない。:241 "the reading of their lower ends by a rule fixed before computation; \Sref{9}"・supp:379-385。k=5 の下端 30.9、別の目的関数で 30.0、α=1 で 29.8 で段 30 の判定は際どい。本文は段 10 しか使わないので結論には影響しない。解消: 本文の括弧に "(the point ratios at α=1 were knowable beforehand; \Sref{9})" 程度。自信: 中。
- [nit] 7 4.7 と推奨 (3) の「約 1%」に seed の安定の記述が無い（:279 "gained over the control only about 1% of the planted size"・:295）。supp:729-752 は seed の帯を U の列にしか付けず ar3 列には無い（1e-2 の persisting は負）。約 1% は検出の限界ではなく植えた差のうち返った割合で、推奨 (3)（検出の限界と誤報の率の報告）の要点をぼかす。解消: S16 に ar3 列の seed の幅、推奨 (3) の括弧は 4.7 への参照だけ。自信: 中。
- [nit] 8 記法: :117 "$\mathbf{B}_{z_t y_t}$"・"$\mathbf{A}^{(z_t)}_{y_{t-1} y_t}$" は要素なので細字に（S4 supp:165 と同じ）。S10 supp:407 "$C_w=(1-\lambda)C_0+\lambda D_w$" は行列なので太字に。S16 の D も。S8 の 15 項目めの句点。自信: 高。
- [nit] 9 抄録 "for the first, a synthetic null" の "first" は 1 つ目の残りを指すが、使った帰無は本文の "second null"。解消: "for the first remainder" か、残りの呼び名を fixed-smoothing / symmetric remainder に。自信: 中。
- [nit] 10 "in the median over an order of magnitude below the gain" は中央値どうしの比なのに書き手ごとの比の中央値と読める（:35、:50、:55、:284、:314）。解消: 本文の先頭側でも "ratios of medians" と示す。自信: 中。

## 5. 総合: minor revision
- 前の主な 2 点は解消し、題・抄録・結論・用語表は事前に決めた値を主にする形に揃った。
- 新しい穴は範囲の句の食い違いだけで結論の向きは変わらない（貢献 (1) の一般化・多層の HMM の仮説と差の無い群・図 3 の k=1・対称の当て直しの分割の未列挙）。
- 対称の当て直し（判定の主とされる比べ）は分割・合成・入れ子のどれも経ていない。この開示を限界の節に明記することが受理の前に要る最小の直し。

## 6. 読めなかった範囲・注入
- 読んでいない: 補足の S1〜S7・S11〜S15（S4 の 163-189 行と S14 の 630 行は読んだ）・references.bib・mbr-figures.tex（Grep で 2 行）・figdata の fig2_p15_ar1/ar3・fig_step_paired の 2 件・接地の 2 本の通読（Grep と引いた行のみ）。
- 注入の疑い: なし。
