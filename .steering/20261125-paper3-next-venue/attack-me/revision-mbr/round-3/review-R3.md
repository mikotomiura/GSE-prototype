# review-R3（revision-mbr round 3・評価の偏りと個人への推論の方法論・対象 de0c25e9）

## 1. 接地
- V1 Varma & Simon 2006: "CV methods are proven to be unbiased only if all the various aspects of classifier training takes place inside the CV loop."
- V2 Varma & Simon 2006: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
- V3 Varma & Simon 2006: "Since the bias is caused by the variability in the estimates of prediction error for different values of the tuning parameters it is a general phenomenon."・"for large K , there is a high probability that choosing the minimum resampled error will give a biased estimate of the true error."
- V4 Varma & Simon 2006: "The total bias ( i.e . the sum of inherent bias and parameter selection bias) is what must be kept in mind when interpreting error estimates."
- L1 Liu & Meng 2016: "The degree of individualization should therefore scale with the reliability of our model."
- L2 Liu & Meng 2016: "if we exercise too much judgement in determining which controls are relevant, our inferences will not be robust."

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消（tex） | 抄録 "$3.4\times10^{-3}$ and $5.2\times10^{-3}$" |
| 2 | 解消・新しい穴は 2・4・5 | 4.4 "53.7 [30.9, 74.0] and 33.0 [12.2, 50.0] times the symmetric remainder"・S9 "Gain at equal smoothing" |
| 3 | 解消 | 4.3 "we do not use the check as support for the main result"・限界 "at the fixed base smoothing only" |
| 4 | 解消 | 4.6 "In the median it did not"・"at $k=15$ the interval is wider than the shrinkage"・4.7 "bootstrap intervals of this ratio include zero; 65\% and 59\% of writers favored the tilt"・図 4 |
| 5 | 解消（体裁は 9） | 3.4・S8 "Counting rule: ..."・(h)・(i) |
| 6 | 一部 | "only" は外れた。抄録と結論の "also gave a ratio over thirty" が新しい食い違い（2） |
| 7 | 解消 | "before investing in per-person models" |
| 8 | 一部（採否どおり） | 抄録の範囲の句。最後の推奨の文は同じ |
| 9 | 未解消 | S16 の $q$・$\pi$・$v$ が太字でない |

## 3. 評価表
- a 3: 見出しの残りが対称の当て直し（事後）の値になり、合成の検査と検出の限界（固定の平滑）と結び付かない（1）。比の並べ方が禁じた比べを誘う（2）。
- b 3: 同じ平滑の比の区間は選択を固定。k=15 の下端 12.2 は閾 10 に近い（4）。読みの規則は α=1 の比（31.9・55.6）が分かる状態で決めた（5）。対称の当て直しに分割も合成も無い（V1・V3）。
- c 4: 本人の 1 次の連鎖と検出の限界を添える作法は持ち帰れる。
- d 2: 抄録が留保を詰め込む（"in the median over an order of magnitude below the gain, also at equal smoothing, though against another shared model"）。序論の第 4 段落も重い。
- e 4: ベクトルの太字。
- f 4: L1 は推奨の最後の段落で触れるだけ。

## 4. 指摘
- [major] 1 抄録・結論の見出しの残りが、検出の限界と結び付かない値に替わった。抄録 "... the remainder at five and fifteen training sessions was $3.4\times10^{-3}$ and $5.2\times10^{-3}$ ... It could not be attributed to stable writer differences; a second synthetic null did not rule out differences up to $3\times10^{-2}$"・限界 "the symmetric refit was checked neither against synthetic writers nor against closeness in time or the amount of data"・"Detection was calibrated at the fixed base smoothing only."・貢献 (3) "authors and reviewers can ask for the detection limit a protocol actually reaches next to any reported remainder"。読者は 3e-2 がこの残りに対して測られたと読む。論文自身の見出しの値が勧める作法を満たさない。V4。解消: 検出の限界は固定の平滑の残り（約 5e-4）についてと明示するか、主の残りを抄録に戻し対称の値を従属させる。自信: 高。
- [major] 2 抄録・結論が実データの比と合成の比の比べを誘う。抄録 "... also at equal smoothing ... and stable differences planted at that size also gave a ratio over thirty."・結論 "... and in synthetic writers with stable differences planted at $3\times10^{-2}$ the gain also exceeded the remainder more than thirtyfold."・4.7 "the real ratio (about 340 and 400) is not compared with the synthetic ones"・S16 "Ratio of the median \hmmthree{} gain to the median two-stage remainder: W 36.4 / 60.8 ... (real panel about 340 and 400)"。合成の分母は固定の平滑の 2 段の残りで、対応する実の比は 340・400。"also" で 33〜54 の直後に置くと「33 ≒ 36」と読ませる。k=5 は "not stable across seeds"・1e-2 で 6・17 も抄録から落ちる。解消: 「大きな比は安定した差の不在を示さない（合成では安定した差でも 30 を超えた）」の論理の形に限るか、分母の違いを 1 句添え "also" を外す。自信: 高。
- [minor] 3 「equal smoothing」は同じ乗数で同じ平滑ではない。抄録・貢献 (1) "also at equal smoothing"・4.4 "with the base smoothing chosen for the symmetric refit"・限界 "The base smoothing adds the same count to every entry, so its total weight differs between structures"・S9 "at $\alpha=0.03$, 9 of 17 writers were given $\tau=100$, as if the smaller pseudo-counts were made up by shrinkage toward the shared model"。α=0.03 は共有 \arthree{} について選んだ値で \hmmthree{} では選んでいない（V2）。解消: "at the same smoothing multiplier"。構造ごとの実効の重みの違いと τ=100 への移り（9 人）を 4.4 に 1 句。自信: 高。
- [minor] 4 同じ平滑の比の区間は選択を固定し、k=15 は閾の際。4.4 "33.0 [12.2, 50.0] ... (intervals from resampling writers jointly, with the choices fixed)"・S9 "23.9 [14.7, 40.5]"・"at $k=15$ it exceeds 10 but not 30"・4.4 "at $k=12$ and 15 up to a quarter of the pairs leave no positive remainder"。V1・V3。解消: 対称の当て直しに分割をかけるか、「選択を固定した区間で」と添え、限界に「対称の当て直しの分割をしていない」。自信: 中。
- [minor] 5 読みの規則はほぼ同じ比が分かった後に決めた。S9 "with its conditions, including the reading rule, committed before its code"・"Gain at $\alpha=1$ / symmetric remainder & 55.6 [29.8, 70.6] & 31.9 [12.1, 57.1]"・S8 (i)。α=1 の得と対称の残りは保存済みの値で、点の比（約 56・32）は規則の前に分かっていた。新しく計算したのは分子だけで結果はほぼ同じ。解消: S9 の Reading に「α=1 の比は保存済みの値から規則の前に分かっていた」と開示。自信: 中〜高。
- [minor] 6 4.3 の経験ベイズの段落が、使わないと言う比を読みの形で出す。"stayed below one thirtieth of the gain (ratios 267 and 229)"・"we do not use the check as support for the main result"。解消: 比の文を S17 へ。4.3 には「推定は端にあり、得と own chain の向きは変わらない」程度。自信: 中。
- [nit] 7 3.3 "$\tau$, which with the base smoothing acts as the precision of Dirichlet random effects" と S17 "whose precision is $\tau$ plus the row's base smoothing and 1 per entry"。自信: 高。
- [nit] 8 S14 "the main text now refers here in one sentence" だが、本文は S14 を 3.4・考察 "What was established"・"Relation to earlier findings" の 3 か所で参照する。自信: 高。
- [nit] 9 S8 の項 13 が ")." で終わり項 15 が大文字。S16 の $q$・$\pi$・$v$ が太字でない（規程 "Vectors should be boldface type, lowercase Greek or English letters"）。自信: 高。

## 5. 総合: minor revision
1. 前の 9 件のうち 7 件は解消。#6・#8 は一部、#9 は未解消。
2. 新しい穴は主に抄録と結論（1・2）で、文の直しで閉じられる。
3. 同じ平滑の比は条件つきの区間と事後の規則に支えられる（4・5）。開示か分割で MBR の基準に届く。

## 6. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・references.bib・figdata・補足の S1〜S7 と S11〜S13・PDF・Liu & Meng の全文（Grep と部分読み）。
- 注入の疑い: なし。
