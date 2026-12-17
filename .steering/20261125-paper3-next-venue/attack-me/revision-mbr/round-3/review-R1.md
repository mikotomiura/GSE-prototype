# review-R1（revision-mbr round 3・行動の記号列の系列モデルの方法論・対象 de0c25e9）

読んだ: mbr.tex の全文・mbr-supplement.tex の S8・S9・S14〜S17 と全節の見出し・carryover-R1.md・context-A.md・接地の 3 本（抜き出しと周辺）。

## 1. 接地
- C1 Singer 2014: "choosing the model with the highest likelihood is biased towards models with more parameters. Because lower order models are always nested within higher order models ... they are always a better fit for the data"・"there exists a broad range of established model comparison techniques that also take into the account the complexity of a model in question"
- C2 Singer 2014: "model represents a quite practical model for human navigation on a page level. However, when we expand our analysis to a topical level, where we abstract away from specific page transitions to transitions between topics, we find that the ..."
- C3 Pohle 2017: "additional states may be able to capture this ignored data structure and therefore provide a better model fit than models with a lower, but (biologically) more realistic number of hidden states"・"Step 3 use model checking methods, in particular residual analyses, but potentially also simulation-based checks, to obtain a more detailed picture of the fitted models, and to validate or invalidate any given candidate model"
- C4 Pohle 2017: "Step 6 in cases where there seems to be no strong reason to prefer one particular model over another (or several other) candidate model(s), results for each of these models should be reported."
- C5 Monaco & Tappert 2018: "The effect is to bias parameters that depend on event types with low frequency toward the marginals ... while parameters that depend on event types with high frequency will remain unchanged."・"As N increases ... the effect of parameter smoothing is diminished ... This ensures that the conditional parameters remain asymptotically unbiased as N→∞."

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消 | 序論の第 5 段落 "... this design does not separate the two."・4.7 "without planted differences it was about $6\times10^{-5}$"・"recovered about 1\% of the planted size"・"a zero-order per-person model of symbol frequencies gained 0.217 and 0.223 ..., more than the per-person \hmmthree{}" |
| 2 | 解消（文として）・余りあり | 4.3 "because a larger $\tau$ also removes the base smoothing ..., they are not estimates of how much writers differ; we do not use the check as support"・限界・S17。余り: AR1 は厳密な周辺尤度（S17 "For the \arone{} the bound equals the exact ..."）なので平滑を τ から切り離せば安く外せる（m-3） |
| 3 | 解消 | |
| 4 | 解消 | 3.3 "this is a conditional empirical Bayes objective ... The check also chooses the structure by this bound, uses a grid of $\tau$ from 10 to $10^7$ and keeps the fixed base smoothing" |
| 5 | 解消 | 抄録 "a second synthetic null did not rule out differences up to $3\times10^{-2}$" |
| 6 | 未解消 | 推奨 (1) "(second-order chains were not fitted here)"。C2 |
| 7 | 解消 | 貢献 (1) は 1 文 |
| 8 | 解消 | S16 の `\mathbf{A}`・`\mathbf{B}_k`。π・q・v は太字でない（n-1） |
| 9 | 一部 | 潜在クラスの混合マルコフ連鎖は無い |

## 3. 評価表
- a 3: 中心の「一桁以上」は、合成の安定した差（3e-2）でも比が 36・61 で、AR3 が植えた大きさの約 1% しか取り戻さないと論文自身が書く。比は「残りが小さい」しか示さない。題の "vanishes" と貢献 (1) が強い（M-1）。抄録で合成の比と実データの比が並ぶ（M-2）。
- b 3: 「等しい平滑」は倍率だけ（m-1）。経験ベイズの構造の選択の近似の締まり（m-2）。交絡を外せる所で外していない（m-3）。2 次の連鎖（#6）。擬似残差の検査（C3）は良い。
- c 4: 安い点検と検出の限界の報告は明快。
- d 2: 抄録と序論の第 4 段落が入れ子で読みにくい（m-5）。補足の移した文の引用が S14〜S16 に積み重なる。
- e 4: ベクトルの太字（n-1）。初投稿なのに "after a review of the revised manuscript"（n-3）。
- f 3: Singer の topical な水準の結果を 2 次を省く理由と突き合わせていない。潜在クラスの混合マルコフ連鎖。

## 4. 指摘
- [major] M-1 「一桁以上」の見出しの所見が論文自身の合成で弁別力を失っているのに、題と貢献 (1) が比を中心に掲げる。題 "most of the gain over a shared model vanishes against stronger comparisons"・貢献 (1) "the median per-person gain shown by a same-structure comparison is more than an order of magnitude larger than the median remainder against a stronger comparison"・4.7 "a per-person \arthree{}, the generator's structure, recovered about 1\% of the planted size, and with stable differences the gain was still 36 and 61 times the remainder"・考察 "The gain is not read as evidence ... mainly because the per-person \hmmthree{} loses to the own chain, not because of this ratio alone."。強い比べは植えた安定した差の約 1%（S16 の ar3 0.009・0.011）しか返さず、残りは人ごとの信号にほぼ盲目。比の大きさは根拠として中立。本当の根拠は本人の連鎖への負けと擬似残差（C3）。解消: 貢献 (1) の中心を「同じ構造の得は本人の 1 次の連鎖に負ける構造の上の得で、強い比べでは残らない。ただし強い比べは植えた安定した差もほぼ返さない」に置き換え、比は記述の量として従に。題の "vanishes" を感度の限定と両立する語に（例 "is not recovered by"）。自信: 高。
- [major] M-2 抄録と結論が種類の違う 2 つの比を並べる。抄録 "... in the median over an order of magnitude below the gain ... and stable differences planted at that size also gave a ratio over thirty."・結論 "in synthetic writers with stable differences planted at $3\times10^{-2}$ the gain also exceeded the remainder more than thirtyfold"・4.7 "the real ratio (about 340 and 400) is not compared with the synthetic ones"・S16 "Ratio of the median \hmmthree{} gain to the median two-stage remainder: W 36.4 / 60.8 ... (real panel about 340 and 400)"。合成の分母は生成器の平滑の 2 段の残りで、対応する実の比は 340・400。抄録は対称の当て直しの比（約 33〜54・k=15 の下端 12.2）と同じ流れに置く。比べないならこの句は証拠にならない。解消: 「合成の安定した差でも得は残りを大きく上回った（実の比とは比べない）」とし数を外すか、合成で対称の当て直しに当たる比を出す。自信: 高。
- [minor] m-1 「等しい平滑」は等しくない。4.4 "... ($\alpha=0.03$ on both sides ...) ... With the same smoothing on both sides, the gain thus exceeded the remainder by more than an order of magnitude."・抄録・貢献 (1)・考察 "also at equal smoothing"・限界 "The base smoothing adds the same count to every entry, so its total weight differs between structures"。α=0.03 は共有 AR3 について選んだ値で HMM3 では選んでいない。総重みは HMM3（83 母数）と AR3（2,033）で違う。C5。S9 の τ=100（9/17）"as if the smaller pseudo-counts were made up by shrinkage"。解消: 「同じ倍率 α」と言い、総重みの違いを同じ文に。または HMM3 の α も他の書き手で選んだ版を併記。自信: 中。
- [minor] m-2 経験ベイズで構造を選ぶ段の留保が本文に無い。4.3 "and the bound selected the \arthree{}" と S17 "Comparing structures by their bounds also compares how tight the variational approximation is for each structure, which was not measured."。C1。解消: 本文の句に S17 の留保を 1 句。自信: 中。
- [minor] m-3 交絡は事前分布の置き方の産物で、AR1 なら厳密に外せる。3.3 "As $\tau$ grows the fit approaches the normalized $\bar{\mathbf{S}}$ without the base smoothing"・S17 "For the \arone{} the bound equals the exact Dirichlet--multinomial marginal likelihood"・推定 "$10^7$ / $10^7$ / $10^7$"。中心を平滑を含む共有モデルに置けば τ は書き手の差だけの精度になる。S14 の T=0.982 と AR1 の τ̂ の上端は緊張関係にある。解消: AR1 だけでも平滑を切り離した中心で測り直す。しないなら限界に「置き方を変えれば外せる交絡」と書き、S14 との関係に 1 文。自信: 中。
- [minor] m-4 順位の検査を補足へ移したので、書き手が見分けられる結果の数が本文から消えた。考察 "An exploratory ranking check ... is reported in \Sref{14} and is not used to deny or support the predictive results."・S14 "($T=0.982$, $p=0.0005$; frequency-only baseline, descriptive: $T=0.982$, $p=0.0005$)"。C4。解消: 本文の 1 文に方向と T と「本人」に含まれるもの（機器・時の近さ）を戻す（約 20 語）。自信: 中。
- [minor] m-5 抄録と序論の第 4 段落の密度（抄録 "in the median over an order of magnitude below the gain, also at equal smoothing, though against another shared model."・序論 "... which is a difference against a different shared model, also when the per-person and shared \hmmthree{} are refitted with that smoothing"）。抄録の "model smoothing" は用語表に無い（"Base smoothing"）。解消: 留保を 1 か所に、用語を "base smoothing" に。自信: 高。
- [minor] m-6 歩みの比べの地位が S8 と限界で食い違って見える。S8 "the ranking check (13) and the comparison of steps (14) are counted as later checks but not as changes"・限界 "... the comparison of steps (Section~\ref{sec:res-step}) ... came after seeing results"・3.4 "analyses added after seeing results are marked \emph{post hoc} where they are reported"・4.6 に "post hoc" の印が無い（"after both ends were known" だけ）。解消: 4.6 に "post hoc" か、3.4 に例外を 1 句。自信: 中。
- [nit] n-1 S6・S9 の `$\bar S$` と本文・S17 の `$\bar{\mathbf{S}}$`。S16 の π・q・v（規程 "Vectors should be boldface type, lowercase"）。
- [nit] n-2 S8 の 13 項目めが "(S14)." で終わり 15 項目めが大文字 "Sizes"。
- [nit] n-3 S8・S9・S16 の "after a review of the revised manuscript"・"after reviews of the manuscript in its present form" は、初投稿では再投稿か他誌の査読と読まれる。中立の語に。

## 5. 総合: major revision
- 前の 9 件のうち 6 件は解消、1 件は文の上で解消（余りは m-3）。直しの質は高い。
- 直しで前に出た「一桁以上」の比は論文自身の合成で弁別力が無いと示されているのに、題・抄録・貢献 (1) の中心に残り、抄録と結論で種類の違う比が並ぶ（M-1・M-2）。
- 2 つの major は再計算なしに言い方と置き場所で直せる。

## 6. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・references.bib・figdata・補足の S1〜S7 と S10〜S13 の本文・接地の全文。
- 注入の疑い: なし。
