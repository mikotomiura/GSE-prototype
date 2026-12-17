# review-R1（revision-mbr round 2・行動の記号列の系列モデルの方法論・対象 878b9a96）

## 1. 接地（3 本とも読めた）
- G1 Pohle 2017（pohle.txt:52-55）: "real data often exhibit further structure, such as outliers, seasonality or heterogeneity between individuals. When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure and therefore provide a better model fit"
- G2 Pohle（:68-71・783）: "takes into account formal criteria for guidance, but also stresses the importance of the study aim, expert knowledge and model checking procedures"・"Step 3 use model checking methods, in particular residual analyses, but potentially also simulation-"
- G3 Singer 2014（:120-122・17）: "we deploy four different, yet complementary, approaches for order selection of Markov chain models (likelihood, Bayesian, information-theoretic and cross validation methods)"・"the complexity of higher order models grows faster than their utility"
- G4 Monaco & Tappert 2018（:86-89）: "shown to consistently outperform other leading anomaly detectors, including the standard HMM ... and is generally preferred over the HMM in a Monte Carlo goodness of fit test"
- G5 Monaco（:93-98）: "we address the problem of parameter smoothing, which acts as a kind of regularization and avoids overfitting ... The marginal distributions conveniently act as a kind of backoff, or fallback, mechanism"

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消（軽い残り） | :52・:55・:285・:315。:55 の末文は範囲の外への助言（指摘 7） |
| 2 | 一部 | :52 で置き方は直った。その "mechanism" を S16 の合成が支えない（指摘 1） |
| 3 | 一部 | EB を足した（:123・:204・S17）。α=1 だけで、τ が base smoothing を外す役も兼ね、ばらつきの推定として読めない（指摘 2）。完全なベイズは当てていないと書く（:306） |
| 4 | 解消 | :35・:315 |
| 5 | 未解消（限界にある） | :306。EB の τ̂ も上の端 10^7（主の格子の上の端 10^6 と違う） |
| 6 | 未解消 | :294（指摘 6） |
| 7 | 解消 | URL・repo 名は無い。補足 :79・:86 の Zenodo は検索の範囲の名 |
| 8 | 解消 | 36＋4 頁 |
| 9 | 一部 | :57・:303 に "in the second null"。抄録 :35 には限定が無い（指摘 5） |
| 10 | 解消（落ちた情報あり） | :275・:280。:280 から「差を植えないと得はほぼ 0」と「AR3 は植えた差の約 1%」が落ちた（指摘 1） |
| 11 | 解消（本文） | S16 :673 の $A$・$B_k$ は太字でない（nit） |
| 12 | 解消 | 英国式は無い |

## 3. 評価表
- a 3: 範囲の限定は良くなった。序論の "mechanism" は S16 が示すことより強い。抄録の検出の限界に限定が無い。
- b 3: EB は良い方向だが base smoothing と交絡し α=1 だけ。2 次の連鎖と格子の端は残る。
- c 3: 安い点検と報告の慣行は持ち帰れる。0 次の個人の模型の得が HMM3 の得より大きいことが補足に埋もれる。
- d 3: 4.6・4.7 は読める。抄録の源の文字列が壊れている。
- e 3: 頁数・様式・blind review は満たす。抄録の数式は直さないと出せない。
- f 4: 系譜の段落は適切。潜在クラスの混合マルコフ連鎖が無い（低い自信）。

## 4. 指摘
1. [major] 序論の「仕組み」の主張を S16 の合成が支えず、本文の要約が反証側の結果を落としている。:52 "a mechanism by which a structure too simple for the data turns into an apparent per-person gain, and a cheap check that exposes it"。S16 :726 の差を植えない合成 N では AR3 から作った書き手に HMM3 を当てても得は $5.8\times10^{-5}$（:742 では $5.2\times10^{-5}$）。:759（移した固定の文）"Without planted differences the per-person \hmmthree{} gained $5.8\times10^{-5}$ ..."・"a per-person fit of the generator's own structure, the \arthree{}, gained against the control only 0.009 and 0.011 of the planted size"。S16 :688 "it does not isolate an amplification by a misspecified structure"。本文 :280 に N の結果も AR3 の率も無い（後者は :296 の括弧だけ）。なぜ: 合成が示したのは、構造が単純すぎても持ち越す差が無ければ得は生まれないこと。単純な構造は持ち越す差を 2.5〜4 倍に増幅（:697・:710）、強い比べは安定な差の約 1% しか取り戻さない。「残りは差に盲目」とも同じ重みで読める。G1。0 次の得（S16 :686 "zero-order per-person minus shared zero-order ... 0.217 and 0.223"）は HMM3 の得より大きく、得の多くが記号の頻度の個人差にあることを示唆。解消: :52 と貢献 (1)・(2) の「仕組み」を S16 の範囲に言い換える（例: 系列の依存を取れない同じ構造の比べは、前の単位から持ち越す差や頻度の差を大きな得として見せるが、強い比べはそれを差として取り戻さない）か、差の無い書き手で誤った構造が得を作ることを示す。4.7 に N の得と AR3 の率を 1 文ずつ戻す。0 次の得を本文に 1 文。自信: 高。
2. [major] EB の τ̂ が base smoothing を外す効果と交絡し、「ばらつきはほぼ 0」とも「マルチレベルの比べの代わり」とも読めない。:123 "As $\tau$ grows the fit approaches the normalized $\bar{\mathbf{S}}$ without the base smoothing"・:204 "(a multilevel model with writer-level random effects on every row) ... the top of the grid ($10^7$) for every AR-HMM"・:246 "the prior mode, which uses none of the writer's data, beats the shared model by $+7.4\times10^{-4}$"・S17 :792 "Within this family of models, the bound places the spread ... near zero"・:123 "with everything else unchanged"（α=1）。なぜ: τ を大きくすると余分な base smoothing も外れ、周辺尤度は後者だけでも上がる。判断に関わる symmetric refit（α=0.03・:289）では τ が 10^4 と 10^3 に選ばれ、データの入れ替えで自分の単位が勝つ（:244）。EB はこの設定で行っていない。2,033 個の母数の全行に 1 つの精度を共有させている（G5）。解消: α=0.03 でやり直す／中心を正規化した S̄ にして base smoothing を別に推す／下界の τ に対する形を示す。最低でも S17 の「spread near zero」と :204 の「multilevel model」を外し、交絡と α=1 に限ることを本文と限界に。自信: 中。
3. [major（提出の前に機械的に直す）] 抄録の `\times` が壊れている（:35・4 か所・タブがある行は :35 だけ）。解消: 生成を直し再生成、PDF の抄録を目で確かめ、語数を測り直す。自信: 源は高、PDF は中。
4. [minor] :123 の "with everything else unchanged" は不正確。S17 :767 の格子は 10 から 10^7（主は 0〜10^6 と ∞）。τ は対象の書き手の訓練の単位を含めて推す（"the target writer included"）。構造は下界で選ぶ。解消: 違いの 3 点を 1 文で。自信: 高。
5. [minor] 抄録の検出の限界に null の限定が無い。:35 "nor were differences up to $3\times10^{-2}$ ruled out" と :270 "The first null reliably detected planted differences of $10^{-2}$"。解消: "in a second synthetic null" など。自信: 高。
6. [minor] own chain が 1 次のまま推奨。:294。:81 で引く BerchtoldRaftery2002 は高い次数を少ない母数で表す MTD の文献。G3。解消: 2 次（か MTD）を 1 セルで当てるか、推奨を「1 次で確かめた」に弱める。自信: 中。
7. [nit] :55 "Researchers who evaluate per-person user models from logs should not read a gain over a same-structure shared model as support for per-person modeling." が範囲の外への一般の助言。解消: 限定を足すか :52 の仮説の文に寄せる。自信: 中。
8. [nit] S16 :673 "transitions $A$ and emissions $B_k$" が太字でない。自信: 高（補足に規程がかかるかは不明）。
9. [nit] 関連研究に潜在クラスの混合マルコフ連鎖が無い。自信: 低。

## 5. 総合: major
- 12 件のうち 8 件は解消。直しの方向は MBR の読者に合う。
- 新しく書いた「仕組み」の主張は S16 の合成の結果と合わず、本文の要約がその結果を落とした。貢献の芯の書き方の問題。
- EB は base smoothing と交絡し、判断に関わる α=0.03 で行っていない。

## 6. 読めなかった範囲・注入
- 読んでいない: 補足の S1〜S15（S16・S17 は全文）・mbr-figures.tex・figdata・references.bib（引いた 13 件の項目だけ Grep）・PDF・接地の 3 本は基準を抜いた節だけ。
- 注入の疑い: なし。
- 関連するファイル: C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr.tex・C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr-supplement.tex
