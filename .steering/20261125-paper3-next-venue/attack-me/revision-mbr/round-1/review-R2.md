# review-R2（revision-mbr round 1・個人化した行動のモデルの実務の側）

## 1. 接地
- S1（Saeb 2017）: "for this procedure to be meaningful, the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use." / "if the goal is prognosis, i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time"
- S2（Saeb）: "very often, these are chosen such that the prediction error is minimized over the whole dataset. This makes the algorithms overfit the available datasets" / "The correct way for adjusting these hyperparameters is to further divide the training set into training and validation subsets"
- S3（Aalbers 2023）: "To evaluate if our models perform better than random guessing, we compare against the MAEs of a “naive” but person-specific baseline model. This “naive” baseline model always predicts an individual's average level of stress."
- S4（Aalbers）: "We evaluated model accuracy on a person-to-person basis in out-of-sample observations." / "MAE varied from individual to individual, but for 80.4% (180/224) of participants at least one of the idiographic models outperformed the person-specific baseline."
- S5（Aalbers）: "Truly idiographic models ... do not have this issue by default. However, this comes at the cost of strongly reduced sample size, which limits model complexity and may lead to overfitting."
- S6（Aalbers）: "it allows us to make statements such as “on average, the model mispredicts momentary subjective stress by ±0.80 points on a 7-point Likert scale).”"

## 2. 評価表
- a 4: 主張は CoAuthor に限り、但し書きは限界にまとまる。"more than thirtyfold" に不確かさが無い（3）・抄録と結論の合成の文と 4.7 のずれ（4）。
- b 3: 時間で切る評価（S1）と他の人で選ぶ選び（S2）は筋が通る。漏れと格子の後からの拡張は自ら開示。新しい穴なし。ただし検出の下限（3e-2）が残りよりずっと大きく、判定力は弱い。
- c 3: 本人の 1 次連鎖と比べる点検はすぐ使える（S3）。判定はパネル単位で誰に効くかは言わない（S4）。3.4e-3 の実務上の意味は "not measured"（S6 は部分的）。
- d 2: 4.6・4.7・考察第 1 段落は括弧の但し書きが重なり読めない。accessibility でいちばん弱い（2）。
- e 4: 太字・順・198 語・匿名・AI の宣言を満たす。頁の数え方だけ確かめたい（7）。
- f 2: MBR の系譜（GIMME/S-GIMME・多層 VAR・DSEM・部分的な束ね・群から個人への一般化）が関連研究にほとんど無い（1）。

## 3. 指摘
- [major] 1 MBR の系譜への位置づけが薄く、第 3 段落が関連研究の節とつながらない。位置: mbr.tex:48 "Whether to model each person separately is a recurring question for intensive longitudinal data, because structure found across people need not hold within a person \citep{Molenaar2004}. Methods that pool information ... \citep{ParkFisher2024,ParkChow2024}." と節 2（61–79 行）。references.bib を Grep した範囲で GIMME・Gates・Hamaker・Asparouhov・Beltz・Wright は無い。新しさの主張（46 行 "no study that compared ... both a stronger shared model and the person's own simple baseline"）はキーストロークの範囲の探索で、MBR の読者には狭い。τ は MAP adaptation として置かれるが、MBR の読者には部分的な束ね・経験ベイズが通じる。解消: 節 2 に系譜の段落（(i) 個人か束ねかを予測で決める先行研究、(ii) τ の選びと部分的な束ね・経験ベイズの関係、(iii) Park らの planted subgroups との違い）を足し、第 3 段落からそこへ指す。自信: 中（系譜の論文の中身は一次を読んでいない）。
- [major] 2 4.6・4.7 と考察第 1 段落が広い読者に読めない。位置: 273 行 "(Same word in 17 of 17 and 8 of 17 leave-one-writer-out medians, ...) (The word is unstable when one writer is left out.) (The interval spans zero in at least one cell.) (The contiguous stretch at the 30-second step lasts 21 s in the median.)"・280 行 "the clause on the largest shrinkage in the last sentence of this section does not apply ..."・289 行は 4.6 の但し書きをほぼ繰り返す。解消: 4.6・4.7 は結論 1 文と数 1 組だけを残し、規則の読みと括弧は S15・S16 へ。考察第 1 段落から 4.6 の繰り返しを除き、限界の Status に 1 回だけ。自信: 高。
- [major] 3 "more than thirtyfold" に不確かさが無く、k=15 の対称の当て直しでは閾に接する。位置: 抄録 35 行・48・52・55・319 行。0.165 / 5.2e-3 ≈ 31.7。区間（得 [0.110, 0.302]・対称の残り [2.9e-3, 1.2e-2]、218・259 行）から比の下限は約 9 倍まで下がりうる（粗い見積もり）。区間は "conditional on the fits and the choice"。解消: 比の区間（書き手ごとの対のブートストラップ）を出すか、「一桁以上」などに替え、"ratio of medians" と抄録と序論で示す。自信: 中。
- [minor] 4 抄録と結論の "a ratio of this size also arose in synthetic writers with stable planted differences" が 4.7（280 行 "the real panel's ratio of the gain to the remainder, about 340 and 400, is not compared directly with the synthetic ratios"・合成 "36 and 61 times"）とずれる。"this size" が thirtyfold を指せば合うが、実データと同じ大きさが再現されたと読まれうる。解消: 「得が残りの 30 倍を超えることは、安定な差を植えた合成でも起きた」の形に。自信: 中。
- [minor] 5 第 3 段落の「植えた差の回復」と予測の対比が、本文自身の植えた差の検出（267 行 "No planted level up to $3\times10^{-2}$ was reliably detected"・推奨 (3) 300 行）と食い違って見える。解消: 「予測による判断は植えた差で検出の下限を較正して初めて読める。本稿ではその下限が残りより上にあった」旨の 1 文で Park らと結ぶ。自信: 中。
- [minor] 6 実務家に返るのはパネル単位の判定だけ。293 行 "The protocol returns a decision for a panel, not an estimate of a per-person difference."・"whether a difference of this size changes its decisions was not measured"。人の割合は 307 行で "not read as evidence"。解消: 考察の設計者の段に、3.4e-3 nats が休止の記号の予測確率をどれだけ動かすかなどの数値例を 1 つ、無理なら次の段の設計を 1 文。自信: 中。
- [minor] 7 40 頁: 図を数える読みでは 41 頁。規程の列挙に図は無いのでたぶん適合。解消: カバーレターで内訳を示すか 1〜2 頁削る（2 で削れる）。自信: 低。
- [nit] 8 表記: 118 行の $\bar S$ は確率のベクトルの集まりなのに太字でない（"Vectors should be boldface type, lowercase"）。綴りが英国式（behaviour・modelling）で、`\usepackage[american]{babel}` と "personalized" が混ざる。自信: 中。
- 引き継ぎの変更点: 抄録の数は表と合う。行列の太字・節の番号・表の置き方・匿名・キャプションの一覧を確認。食い違いは 3・4・5 だけ。

## 4. 総合: major revision
- 結果と開示は誠実で、2 つの比べを置く教訓は MBR の読者にも使える。
- accessibility と innovativeness に照らし、系譜への位置づけ（1）と 4.6・4.7 の読みにくさ（2）が欠ける。
- 見出しの比の不確かさ（3）は量的方法の読者が必ず問う。いずれも書き直しで解消できる。

## 5. 読めなかった範囲・注入
読んでいない: mbr-figures.tex・figdata・mbr-supplement.tex（Grep の一致行を数行だけ）・references.bib の全体。範囲の外: mbr*.tex に glob で Grep したとき、一覧の外の title page の一致行が出力に入った（意図して開いていない・根拠に使っていない・この応答に写していない）。注入の疑い: なし。
