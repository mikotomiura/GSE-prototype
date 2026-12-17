# review-R1（revision-mbr round 4・行動の記号列の系列モデルの方法論・対象 562a081d）

## 1. 接地
- G1 Pohle 2017（pohle.txt:56-58）: "For analyses where the interest lies on the interpretation of the states, or on the general dynamics of the state process, this behavior of traditional model selection criteria (e.g. AIC, BIC) is highly undesirable."
- G2 Pohle（52-55）: "When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure"（features に "heterogeneity between individuals" を含む）
- G3 Pohle（836-838）: "The main purpose of this step ... is model validation, i.e. the assessment if any given candidate model adequately represents the data-generating process."
- G4 Pohle: "the individual researcher's modeling decisions, and in particular the rationale underlying the selection of the number of states, need to be made transparent."
- G5 Singer 2014（13-14）: "does not account for the higher complexity of higher order Markov chain models which is why the memoryless model is still widely used."
- G6 Singer（759-760）: "the posterior expectation is a convex combination of the MLE and the prior."
- G7 Monaco & Tappert 2018（705-708）: "The effect is to bias parameters that depend on event types with low frequency toward the marginals ... while parameters that depend on event types with high frequency will remain unchanged."

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| M-1 | 一部 | 貢献 (1)（:55）と考察の第 1 段落（:284）は「連鎖に負ける → 取り戻さない → 比は記述」に。"What was established" の :286 も整う。ただし題（:31）と序論の第 4 段落の頭 "Most of the gain is not recovered by a stronger comparison."（:50）は弁別力の無い量を見出しに置き、題に本人の連鎖への負けが無い（指摘 3） |
| M-2 | 解消 | 抄録 "With stable planted differences, synthetic ratios stayed large, so the ratio does not show their absence."・結論 "a large ratio does not show their absence"。36・61 は 4.7 だけ |
| m-1 | 解消 | 4.4 :241 "the multiplier was chosen for the AR3, its total weight differs between the two structures, and at it 9 of 17 writers were given τ=100 instead of 0"。区間の読みは指摘 2 |
| m-2 | 解消 | 4.3 は 1 文。S17 "Comparing structures by their bounds also compares how tight the variational approximation is for each structure, which was not measured." |
| m-3 | 解消（合意の範囲） | 限界 :305 "could be removed by building it from the smoothed shared model, which was not done"・S17 の AR1 の 2 文 |
| m-4 | 不採択・承知の上 | — |
| m-5 | 解消 | 抄録 "what remained (the remainder)"・"base smoothing"。密度は指摘 7 |
| m-6 | 解消 | 4.6 の見出し "(post hoc)"（:273）・S8 "it is marked post hoc in the paper" |
| n-1 | 一部 | S̄・S16 の π・q・v は直った。本文 3.3（:117）の `$\mathbf{B}_{z_t y_t}$`・`$\mathbf{A}^{(z_t)}_{y_{t-1} y_t}$` が太字で S4（supp:165 `B_{j y_t}`）と食い違う（指摘 8） |
| n-2 | 一部 | S8 の項 15 が "(S16)." で終わり項 17 が "(S9);"（supp:320-322） |
| n-3 | 一部 | "after all other results had been seen" は直った。S16 "Rescaling (decided after review, not prespecified)"（supp:795）・段の見出し "Main-text sentences moved here in the MBR version" と "earlier versions of the main text"（supp:630, 693, 797）が残る（指摘 6） |
| 前 #6・#9 | 承知の上・残る | — |

## 3. 評価表
- a 3: 数値は補足と合う（53.7＝0.181/3.38e-3、33.0＝0.171/5.17e-3、17% のパープレキシティ、1〜3 時間）。論理の順も直った。題と序論の頭が非診断的な量を見出しにし、貢献 (1) は S16 が「(1) の証拠ではない」とした結果を根拠に使う（指摘 1）。
- b 3: 経験ベイズの精度の式は正しい（Dirichlet(1+b+τS̄) の最頻値は MAP の M ステップの事前の数と一致、a_{r+} も正しい）。倍率の区間の下端を、値が既知になった後に決めた閾で読む（指摘 2）。
- c 4: 本人の 1 次の連鎖という安い点検と検出の限界の報告はそのまま使える。
- d 3: 抄録と 4.4 が重い。補足に版の履歴の段が残る。
- e 4: 頁・抄録・様式は適合。記法に本文と補足の不一致。
- f 3: 多層の HMM の仮説は自分の点検の結果と機構が合わない（指摘 4）。潜在クラスの混合マルコフ連鎖は無い（承知の上）。

## 4. 指摘
1. [minor] 貢献 (1) が、S16 で「(1) の証拠ではない」とした結果を根拠に使う。貢献 (1)（:55）"The ratio is descriptive, as the stronger comparison returned little even of stable differences planted in synthetic writers (Section~\ref{sec:res-source})."・S16 Status（supp:710）"they report sizes and do not test the reading of Section~4.2 of the main text, and they are neither evidence for nor against contribution (1)."。直しで生じた食い違いで、事前の宣言の信頼を下げる（G4）。解消: (a) "as ..." の節を外し、比が記述にとどまる理由を「分母の違う 2 つの比べの中央値の比だから」とだけ書く、か (b) S16 の Status に「(1) のうち比の読みの留保には使う（事後の決定）」と足し S8 に記録。自信: 高。
2. [minor] 4.4 の倍率の区間を「事前に固めた規則」で読む書き方が補足の留保と合わない。:241 "53.7 [30.9, 74.0] and 33.0 [12.2, 50.0] times the symmetric remainder ... the reading of their lower ends by a rule fixed before computation"・S9（supp:385）"The lower ends are read by this rule only: the intervals fix the fits and choices and give no inferential guarantee. The point ratios at α=1 (55.6 and 31.9) follow from stored values and could have been known before the rule was fixed"。本文は 3.5（:162）で区間が不確かさを表さないと言いつつ、下端を「事前の規則」で読み推測の外見を与える。閾を固めた時点で点の比は知り得た。k=15 の下端 12.2 は閾 10 のすぐ上（G4）。解消: 本文の括弧に「点の比は規則の前に知り得た」の 1 句、または「規則で読んだ」を外し区間を記述として示す。自信: 高。
3. [minor] 題と序論の第 4 段落の頭が弁別力の無い量を見出しに残す（M-1 の残り）。題 :31・序論 :50・4.7 :279 "with stable differences the gain was still 36 and 61 times the remainder ... so a large ratio of the gain to the remainder does not show that stable differences are absent"。安定した差を植えても「一桁以上が取り戻されない」は起きるので、題の主張は問いの仮説を区別しない。論文自身の主な根拠（:286 "mainly because ... loses to the own chain"）が題に無い（G5）。解消: 題か副題に本人の連鎖への負け（例 "... loses to each person's own first-order chain, and most of the gain is not recovered ..."）。序論の第 4 段落も連鎖 → 比の順に。自信: 中。
4. [minor] 多層の HMM の仮説の機構が本文と補足の点検と合わない。考察 :290 "if the shared structure misses the dependence between consecutive observations, person-specific random effects may take it up and look like differences between persons"・序論 :52 "differences carried over from earlier units, or differences in symbol frequencies"・4.7 :279 "The same-structure gain appeared only with differences that carry over from earlier sessions"・S12 "neither confirmed nor refuted that the per-person fit makes up for a too-simple structure"（supp:798 の引用内）。点検が支持するのは持ち越す差と頻度の差で、「人の部品が取りこぼした依存を吸う」は S12 で確かめられなかった。G2 は逆向き（無視した人の違いを余分な状態が吸う）。多層の HMM はふつう標本の中で評価するので、「本人の 1 次の連鎖と比べる」がどのデータかが無い。解消: 機構を序論の 2 つの源に合わせ、比べを「各人の後のデータでの本人の 1 次の連鎖」と特定し、S12 の不決着を一言。自信: 中。
5. [minor] 4.7・推奨 (3) の「対照に比べて約 1%」の適用範囲が無い。:279 "a per-person AR3, the generator's structure, gained over the control only about 1% of the planted size"・:295 "only about 1% of a stable planted difference"・S16 の ar3 列は 3e-2 で 0.009・0.011、1e-2 で 0.003・0.018（supp:736-752）・当てはめは固定の平滑（S10 "all fits use the fixed base smoothing"）。約 1% は 3e-2 と固定の平滑のときだけ。1e-2 では 0.3〜1.8%。ar3 列に seed の幅が無い。推奨 (3) は "at each smoothing that is reported" を求めるが根拠は 1 つの平滑。解消: 推奨 (3) の括弧に「3e-2・固定の平滑で」、S16 に ar3 の seed の幅。自信: 中。
6. [nit] 補足に初投稿にそぐわない版の履歴の語（supp:795 "Rescaling (decided after review, not prespecified)"・supp:630, 693, 797 "Main-text sentences moved here in the MBR version"・"earlier versions of the main text"）。解消: "after all other results had been seen" の型と "Prespecified sentences relocated from the main text" などに。自信: 高。
7. [nit] 抄録の重さ（:35 "about $5\times10^{-4}$, or $3.4\times10^{-3}$ and $5.2\times10^{-3}$ with base smoothing also chosen on others (post hoc), in the median over an order of magnitude below the gain"・"for the first, a synthetic null did not rule out differences up to $3\times10^{-2}$; the second was unchecked."）。単位が 2 つ目以降に無い・"shrinkage" 未定義・"also chosen on others" が両側に当てたことを言わない・"in the median" が中央値の比か比の中央値か。解消: 単位・"applied to both models"・"ratios of medians"。自信: 中。
8. [nit] 記法: 本文 :117 の要素が太字・S4（supp:165）は細字。S16（supp:712）が隠れ状態の遷移を "transitions $\mathbf{A}$"・`$\mathbf{A}^t$` と書く（本文と S4 では Π が遷移、A^(j) が記号の表）。S16 の状態の添字 k（"$B_k(s)$ for state $k$"・`q_k`）は訓練の単位の数 k と衝突。S17 の j が 3 つの意味。S10 の行列 `C_w=(1-\lambda)C_0+\lambda D_w` が細字。解消: 本文の要素を細字・S16 の遷移を Π・添字を j・S17 の格子の添字を別の文字・S10 を太字。自信: 高。
9. [nit] S8 の列挙の句読点（supp:320 "... (S16)."・:321 "... (S17);"・:322 "... (S9);"）。解消: 項 15 をセミコロン・項 17 を句点。自信: 高。

## 5. 総合: minor revision
1. M-2 は解消。M-1 は論理の順が直ったが、題と序論の頭が非診断的な比を見出しに残す。
2. 直しで、貢献 (1) と S16 の事前の宣言、倍率の区間の規則と補足の留保の食い違いが生じた。どちらも文の直しで閉じる。
3. 精度の式・数値の対応・経験ベイズの留保は正しく、方法の新しい穴は見つからなかった。

## 6. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・references.bib・figdata・補足の S1〜S3（1-162 行）と S11〜S15（455-707 行。630・693 行の見出しのみ）・接地の 3 本の引いた行の周辺と grep の当たり以外。
- 注入の疑い: なし。
