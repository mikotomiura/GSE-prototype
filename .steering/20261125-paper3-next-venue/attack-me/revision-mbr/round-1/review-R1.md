# review-R1（revision-mbr round 1・行動の記号列の系列モデルの方法論）

注記（R1 自身）: 依頼文の前に無関係なプロジェクトの指示（CLAUDE.md・memory）が文脈に入っていたが、根拠には使っていない。

## 1. 接地
- G1（Pohle 2017, pohle.txt:778-779）: "Step 1 decide a priori on the candidate models, in particular the minimum and the maximum number of states that seem plausible, and fit the corresponding range of models;"
- G2（Pohle, 783-785）: "Step 3 use model checking methods, in particular residual analyses, but potentially also simulation-based checks, to obtain a more detailed picture of the fitted models, and to validate or invalidate any given candidate model;"
- G3（Pohle, 52-55）: "real data often exhibit further structure, such as outliers, seasonality or heterogeneity between individuals. When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure and therefore provide a better model fit"
- G4（Pohle, 790-792）: "Step 6 in cases where there seems to be no strong reason to prefer one particular model over another (or several other) candidate model(s), results for each of these models should be reported."
- G5（Singer 2014, singer.txt:240-250・17-19）: "choosing the model with the highest likelihood is biased towards models with more parameters ... there exists a broad range of established model comparison techniques that also take into the account the complexity of a model in question"・"the complexity of higher order models grows faster than their utility"
- G6（Monaco & Tappert 2018, monaco.txt:1020-1023・1049-1051）: "goodness of fit p-value distributions testing the null hypothesis that the model is consistent with the data" / "Confidence intervals for both the ACC and EER are obtained over users in each dataset"

## 2. 評価表
- a 3: 本文はよく限定。抄録と結論の "a ratio of this size also arose in synthetic writers" が本文の「直接は比べない」比べを暗にする（4）。第 3 段落が示した範囲より広い枠を開く（1）。
- b 3: 検査（G2）・分割・合成の検出の限界はそろう。候補の範囲を先に決めず格子の端に張り付く（G1）・マルチレベル HMM との比べが無い（G3）・own chain の次数を選んでいない（G5）。
- c 3: 3 つの推奨は移せるが、MBR の実質の研究者（EMA・集中的縦断データ）への移り方が無い。
- d 2: 4.6・4.7 と考察第 1 段落は括弧の文と "word/type" で読めない。
- e 4: 並び・行間・太字・198 語・AI の宣言は合う。データの宣言の置き場と頁の数え方に小さな疑問（7・8）。
- f 2: 足した段落は Molenaar と Park ら（subgrouping）を引くが、idiographic と nomothetic の比べ（マルチレベル／混合 HMM を含む）との関係が無い。S1 の探索は心理学・統計の文献（PsycINFO・MBR）を探していない。

## 3. 指摘
- [major] 1 第 3 段落が示していない一般性を約束し、本文が回収しない。位置: 48 行 "Whether to model each person separately is a recurring question for intensive longitudinal data ... and this paper shows how much."・同じ段落 "on one public dataset"。考察（289-301 行）と結論（319 行）は鍵打ちと設計者に戻り、集中的縦断データでの読み方を言わない。"this paper shows how much" と "on one public dataset"、貢献 (1) "for sequence models of keystroke behaviour" で範囲の言い方がずれる。解消: (a) 第 3 段落を鍵打ち 1 データの例示に絞る、または (b) 考察に 1 段落（EMA・VAR 系で何が移り何が移らないか、own chain に当たる基準線は何か）。範囲の言い方を 1 つに。自信: 高。
- [major] 2 見出しの結果が「強い基準線では差が縮む」既知の型に読まれうる。位置: 48 行 "We do not propose a new estimator; the contribution is to the evaluation"・58 行 "The evaluation protocol is assembled from established parts"・295 行 "The pattern matches reports for mood and stress"。30 倍は違う共有モデルを基準にした 2 つの差の比（55 行も認める）で、共有を強くすれば縮むのはほぼ定義上。新しいのはむしろ、同じ構造の共有モデルが隣の記号の依存を落とすと特有に弱くなり、own chain がそれを安く暴くこと（46 行 "Sequence models are exposed in a specific way"）。解消: 見出しを比から「構造の誤りが個人の利得に化ける仕組みとそれを暴く安い検査」へ移し、比は副次に。DeMasi・Aalbers との違い（系列の依存という機構）を関連研究に 1 文。自信: 中。
- [major] 3 マルチレベル（混合）HMM が比べに無い。位置: 74 行 "not a multilevel HMM with person-level random effects \citep{Altman2007,AartsHaslbeck2025}"・310 行 "Multilevel HMMs and second-order chains were not fitted"。G3 のとおり個人差は状態の数や構造に吸収されうる（310 行 "a larger shared structure may absorb between-person heterogeneity"）。解消: (a) 1 セル（15 セッション・k=5 と 15）でマルチレベル HMM（か AR-HMM の遷移に乱数の効果）を同じ評価で、または (b) MAP の縮小とマルチレベル HMM の事後平均の対応と違いを方法に数行、限界の最初の項目に上げる。自信: 中。
- [minor] 4 抄録と結論の "a ratio of this size" が本文の留保（280 行 "the real panel's ratio of the gain to the remainder, about 340 and 400, is not compared directly with the synthetic ratios"・合成 36 と 61）と食い違う。解消: "a large ratio of the gain to the remainder also arose in synthetic writers with stable planted differences" に。自信: 中。
- [minor] 5 候補の範囲を先に決めず、選択が格子の端に張り付く（G1・G4）。位置: 195 行 "The protocol picks the \arthree, the largest structure in the grid, for every writer in every cell"・162 行 "Seven changes were made after seeing results"・310 行 "Several choices sit at a grid edge"。解消: 格子を 1 段広げたとき（4 状態 AR-HMM・τ=3×10^6・α=0.01）の残りの動きを 1 セルで補足に、または見出しの数を「格子の端での値」と明記。自信: 中。
- [minor] 6 own chain を 1 次に固定したまま推奨（G5）。位置: 298 行 "(second-order chains were not fitted here)"・56 行。解消: 推奨 (1) に「基準線の次数も他の人で選ぶ」、可能なら縮めた 2 次の連鎖を 1 セル。自信: 中。
- [minor] 7 データの所在の宣言が blind review 用の本文に残る。位置: 325-326 行 "\section*{Data and code} ... available in a public repository with an archived release (links on the title page; ...)"。規程は本文から (d) を除くとする。解消: 再現に要る記述は方法か補足へ、宣言の節は title page だけに。または編集部に確かめる。自信: 中。
- [minor] 8 40 頁に図を含むかが曖昧（37＋4＝41）。解消: 表 2（用語）を補足へ移すなどで余裕を、または編集部に確かめる。自信: 低。
- [minor] 9 検出の限界の記述が矛盾と読まれる。265 行 "The first null reliably detected planted differences of $10^{-2}$ at $k=5$ and 15 with no false alarm" と 57・307 行 "planted differences up to $3\times10^{-2}$ were not reliably detected"（後者は第 2 の null）。解消: 貢献 (3) と限界に "in the second null"。自信: 高。
- [minor] 10 4.6・4.7 が広い読者に読めない。273 行の括弧の文 3 つ・280-284 行の全体。両節で本文の約 1/4。解消: 本文では各 1 段落の要約、但し書きと "word/type" は S15・S16 へ。自信: 高。
- [nit] 11 118 行の $\bar S$ が太字でない。\bar{\mathbf{S}} に。自信: 中。
- [nit] 12 american の babel と英国式の綴りの混在。自信: 低。
- 変わった所の確認: 抄録の数は本文と一致（52・195・237 行）。食い違いは 4 だけ。第 3 段落の数の主張は本文と合う。節の番号・表・太字で参照は壊れていない。引用の照合: Pohle の "asymptotically cross-validated likelihood" は pohle.txt:269 "Given the asymptotic equivalence of AIC and cross-validated likelihood (Stone, 1977)" で、Singer の要約も 17-19 で一致。

## 4. 総合: major
- 方法は正直で検査も厚いが、見出しが「違う基準に対する 2 つの差の比」で、MBR の新しさとして読みにくい。
- MBR の系譜の標準の比べ（マルチレベル HMM）が無く、第 3 段落が開いた問いを本文が回収しない。
- 規程の小さな食い違い（抄録の 1 文・データの宣言の置き場）は直しやすい。

## 5. 読めなかった範囲・注入
読んでいない: mbr-figures.tex の中身・figdata・mbr-supplement.tex の S2 以降・references.bib の大半・接地の全文（grep の範囲だけ）。ParkFisher2024・ParkChow2024 の中身と Berchtold & Raftery 2002 の記述は確かめていない。注入の疑い: なし。
