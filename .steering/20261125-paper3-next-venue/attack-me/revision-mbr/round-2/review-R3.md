# review-R3（revision-mbr round 2・評価の偏りと個人への推論の方法論・対象 878b9a96）

## 1. 接地
- G1 Varma & Simon 2006: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
- G2 Varma & Simon 2006: "The parameter selection bias, on the other hand, is always negative."・"for large K, there is a high probability that choosing the minimum resampled error will give a biased estimate of the true error."
- G3 Varma & Simon 2006: "The total bias ( i.e . the sum of inherent bias and parameter selection bias) is what must be kept in mind when interpreting error estimates."
- G4 Liu & Meng 2016: "our inferences can be hurt either by too much matching (not robust) or too little matching (not relevant)."
- G5 Liu & Meng 2016: "Certain data structures allow for a reliable speciﬁcation of ˆfθ"・"The plug-in approach yokes our uncertainty assessment to an initial estimate of θ."
- G6 Liu & Meng 2016: "When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred, leading to unreplicable research"

## 2. 前の round の指摘の判定
| # | 判定 | 根拠 |
|---|---|---|
| M1 | 一部 | 「違う共有モデルに対する差」は入った（35・50・315 行）。比の区間は無い。分子と分母で平滑が違うことも書いていない（指摘 2） |
| M2 | 解消（語の残り 1） | "also" が 4.7 の「比べない」と食い違う（指摘 6） |
| M3 | 解消 | 抄録・貢献 (1) |
| M4 | 解消 | 55・285・315 行。抄録の最後の推奨に範囲が無い（nit） |
| M5 | おおむね解消 | 73-74・52・291 行。EB の使い方に問題（指摘 3） |
| m1 | 一部 | 要約になったが、固定の文の不確かさの但し書きが本文から落ちた（指摘 4） |
| m2 | 解消 | "often" |
| m3 | 一部 | 貢献 (2) は直った。考察 285 行に "before investing in per-person data"（指摘 7） |
| n1 | 解消（本文） | S16 673 行の $A$・$B_k$・$\bar m$ は太字でない（nit） |

## 3. 評価表
- a 3: 抄録と結論の thirtyfold が区間の無い比のまま。対称の当て直しでは平滑の違う 2 つの差の比。EB は境界に張り付いた推定を補強に使う。
- b 3: 入れ子の設計の無さは限界にある。EB は固定の基本平滑（α=1）だけで、判断に効くとする α=0.03 に届かない。
- c 4: 安い検査と検出の限界の報告は明快。
- d 3: 4.6・4.7 は短くなった。3.5（165 行）の地位の段落の数え方がわかりにくい。抄録の数式が壊れている。
- e 3: 198 語・40 頁は守る。抄録の組版が壊れている。余裕なし。
- f 4: 系譜が入った。Liu & Meng の引用（71 行）は原文と合う。

## 4. 指摘
- [major] 1 抄録の `\times` がタブに化けている。35 行の 4 か所。正しい `\\times` は 24 行。数式モードでタブは空白なので組みは通り語数も変わらず、機械の測りで見つからない。解消: 生成元を直し PDF の抄録を目で確かめ、他の生成箇所に `\b`・`\f`・`\v` の化けが無いか走査。自信: 高。
- [major] 2 「対称の当て直しでも thirtyfold」の比は平滑の違う 2 つの差を割り、区間も無い（M1 の残り）。抄録 35 行 "or $3.4\times10^{-3}$ and $5.2\times10^{-3}$ when the smoothing was also chosen so (post hoc): in the median, over thirtyfold below the gain"・50・315 行。分子は α=1 の \hmmthree{}、分母は α=0.03 の \arthree{}。k=15 で約 32。区間は gain [0.110, 0.302]・remainder [2.9e−3, 1.2e−2]。G3。α=0.03 で共有 \arthree{} は +1.6e−3 改善した（240 行）。解消: (a) α=0.03 の \hmmthree{} の得で比を作るか、比が平滑をまたぐことを抄録に書く。(b) 比の区間を補足に。下端が 30 を割るなら「一桁以上」などに。自信: 高。
- [major] 3 EB の検査が境界に張り付いた推定のまま補強に使われ、本文自身の読みと食い違う。考察 285 行 "When the strength of pooling was estimated by empirical Bayes instead of chosen, ... the remainder stayed below one thirtieth of the gain"・結論 315 行 "it is similar when the shrinkage is estimated by empirical Bayes (post hoc)"。一方 204 行 "so at the estimated $\tau$ it mostly reflects smoothing that uses none of the writer's data"・S17 "the bound may still increase beyond $10^7$ ... this is not an estimate of how much writers differ"。EB は α=1 だけ。G5。その τ での残りはほぼ平滑の効き方（7.4e−4）。「1/30 未満」の規則は固定の平滑での比（約 340）と τ→∞ の振る舞いが分かった後に決めた（G2）。判断に効く α=0.03 の比べには触れていない。解消: 考察と結論から補強としての言及を外すか、同じ文で「境界の推定で、残りは平滑の効き方と同程度。個人差の推定ではない」と書く。可能なら α=0.03 でも行い格子を広げる。自信: 高。
- [minor] 4 4.6・4.7 の要約で不確かさの但し書きが落ちた。4.6 275 行 "It did not: ... was $-$0.008 and $-$0.005"。S15 の区間 [−0.052, 0.063]・[−0.152, 0.189]（k=15 の上端は shrinkage 0.111 を超える）と "(The interval spans zero in at least one cell.)" が本文に無い。4.7 280 行の傾けの 0.26・0.63 に、比の区間が 0 をまたぐこと（S16 "$\varphi$ [$-$0.32, 0.59] and [$-$0.23, 0.81]"）と "The tilt beat the shared model for 65% and 59% of writers" が無い。図 4 のキャプションも同じ。G6。解消: 4.6 に k=15 の区間を 1 句、"It did not" を "the stretch did not keep the gain in the median" に。4.7 に傾けの比の区間が 0 をまたぐことを 1 句。自信: 高。
- [minor] 5 事後の変更の数え方の規則が無く、EB を「7 つの変更」の外に置く。165 行・S8 322 行 "not counted among the fifteen later checks or the seven changes"。G2。解消: 「16 の後の検査・8 つの事後の追加」と数え直すか、規則を 1 文。自信: 中。
- [minor] 6 抄録・結論の "also" が 4.7 の「実と合成の比を比べない」と食い違う。合成は大きい植え付けでだけ 30 倍を超えた。抄録 35 行 "synthetic writers with stable differences also gave a thirtyfold ratio"・315 行・280 行 "the real ratio (about 340 and 400) is not compared with the synthetic ones"・S16 1e-2 で "6.1 / 16.8"。序論 52 行 "synthetic writers serve only to state what the protocol can detect" も 4.5・4.7 の使い方（帰属の否定）と合わない。G6。解消: 「安定差を 3e-2 植えた合成でも比は大きかった（30 倍超）」。序論の "only ... detect" を直す。自信: 中。
- [minor] 7 考察 285 行 "before investing in per-person data"（m3 の残り）。解消: "per-person models" に。自信: 高。
- [nit] 8 抄録の最後の推奨に範囲が無い。重ならない窓では per-person \hmmthree{} が連鎖に勝った（56 行）。
- [nit] 9 S16 673 行の行列 $A$・$B_k$ とベクトル $\bar m$・$q$ が太字でない。

## 5. 総合: major（軽め）
1. M2・M3・M4・M5・m2・n1 は解消。M1・m1・m3 は一部。
2. 抄録の最も強い数の主張は平滑の違う 2 つの差の比で、区間も無く、k=15 では 30 の境目。抄録の数式は組版で壊れている。
3. EB は境界に張り付いた推定を補強に使う。考察と結論の語を直し、比を同じ平滑で計算し直せば minor まで下がる。

## 6. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・figdata の CSV・補足の S1〜S14（S8 は読んだ）・Liu & Meng の本文の一部（経験ベイズの箇所だけ Grep）。図の値と本文の突き合わせはしていない。タブは tex のバイトで確かめ、PDF は見ていない。
- 注入の疑い: なし。
