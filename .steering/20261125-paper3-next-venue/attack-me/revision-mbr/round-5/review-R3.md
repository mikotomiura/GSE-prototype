# review-R3（revision-mbr round 5・評価の偏りと個人への推論の方法論の番人・対象 5a677872）

## 1. 接地
- V1 Varma & Simon 2006: "CV methods are proven to be unbiased only if all the various aspects of classifier training takes place inside the CV loop."
- V2 同: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
- V3 同: "This implies that for large K , there is a high probability that choosing the minimum resampled error will give a biased estimate of the true error." / "The parameter selection bias, on the other hand, is always negative."
- V4 同: "Even though there is no real difference between the two classes for the "null" datasets, the CV error estimate for the Shrunken Centroid with the optimal parameters was less than 30% on 18.5% of simulated training data-sets."
- L1 Liu & Meng: "if we exercise too much judgement in determining which controls are relevant, our inferences will not be robust."
- L2 同: "When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred, leading to unreplicable research"

## 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消 | 貢献 (1)（l.55）"The ratio is descriptive, a ratio of medians of differences against two different shared models (Section~\ref{sec:res-source} for what it does not show)." |
| 2 | 解消（機構は直った） | 考察（l.288）"Our synthetic writers without planted differences gave almost no same-structure gain ... so the appearance would need such differences, not the misfit alone"。用語の重なりは指摘 2 |
| 3 | 解消 | 図 3 のキャプション（l.331）。fig2_p15.csv: k=1 0.012/0.00048≈25・k=2 0.066/0.0005≈132・k≥3 は 100 超（ar3 でも joint でも）。表 3 のキャプションの "(differences against different shared models)" |
| 4 | 解消 | 限界の第 1 項（l.300）・貢献 (3)（l.57）の書き分け・設計者の段（l.286）"this role was assigned after seeing results (\Sref{8}, change (c)), and what the symmetric refit can detect is not known" |
| 5 | 解消 | S8（l.324）"with one exception: the comparison of steps (14) ... is not counted as a change, because its conditions were committed before its code and data." |
| 6 | 解消 | 4.4（l.239）は 53.7・33.0・"more than an order of magnitude"・S9 への参照だけ。S9（l.385）の規則と開示 |
| 7 | 解消（開示として） | 4.7（l.277）"fitted at the fixed base smoothing ... about 1% ... (0.3 and 1.8% of one of $10^{-2}$)"・S16（l.729）"its spread over seeds is not shown, because only its median over seeds was stored" |
| 8 | 一部 | 本文 3.3 は細字・S10 は太字。S16（l.727）"moved toward a difference $D$"・"which $D$ each unit uses" が細字（指摘 6） |
| 9 | 解消 | 抄録 "at fixed smoothing"・"the symmetric remainder" |
| 10 | 一部 | 結論（l.312）"In the median these remainders are more than an order of magnitude below the gain" は変わっていない（指摘 7） |

## 2. 評価表
- a 3: 範囲づけは丁寧で裏付けと噛み合う。新しい題が本文の数値と考察の自分の文に食い違う（指摘 1）。
- b 4: 事後の追加と読みの規則の開示は十分。V3 の偏りの向きにも自覚（限界 "may favor a smaller remainder"）。残る穴: 等しい乗数の再当ての α=0.03 は HMM3 について選んだ値でない（指摘 4）・対称の残りに検出の限界が無い（開示済み）。
- c 4: 本人の 1 次の連鎖と検出の限界の報告は持ち帰れる。
- d 3: 4.7 と "Relation to earlier findings" は carried over / stable の重なりで読みにくい。結果の節は限定句が重なり一文が長い。
- e 4: 40 頁・200 語・太字はおおむね合う。S16 の $D$。
- f 4: 多層・MAP 適応・Varma・Liu & Meng の引き方は適切。入れ子の設計を実行していないことは開示。

## 3. 指摘
- [major] 1 題の「per-person model は本人の連鎖に負ける」が、本文の選ばれた per-person モデルと自分の考察に反する
  - 位置: l.31 "Per-person sequence models of keystroke behavior: the per-person model loses to each person's own Markov chain, and most of its gain over a shared model is not recovered against stronger comparisons"
  - なぜ: 結合の選択の per-person AR3 は本人の連鎖に勝つ（表 3 "Joint choice" "+0.220 (1.00)"〜"+0.020 (1.00)"・S9 の対称の当て直し "0.222 (1.00)"〜"0.030 (1.00)"）。考察（l.282）は本人の連鎖を "itself a per-person sequence model" と呼び、題のままだと「per-person モデルが per-person モデルに負ける」。CS1 は k=1・2 で "all but one"（l.184）なので "each person's" は 2 つのデータの全体では成り立たない。後半 "its gain ... not recovered" は "differences against two different shared models" を 1 つの量に畳む。MBR は "accessibility to a wide audience" で判定し、題だけの読者は「per-person の系列モデル一般が 1 次の連鎖に負ける」と持ち帰る（L1 の判断しすぎる要約）。
  - 解消: 題を負けたモデルに限定（例 "a per-person three-state HMM loses to each writer's own Markov chain"）。後半は "a stronger shared model leaves a far smaller per-person remainder" のように比べの相手が違うと分かる形に。
  - 自信: 高
- [minor] 2 "differences carried over from earlier sessions" が "stable differences" を含み、「2 つの源」と多層 HMM の仮説が曖昧
  - 位置: 序論 l.52 "differences carried over from earlier units, or differences in symbol frequencies"・"What was established"（l.284）"differences carried over from earlier sessions and differences in symbol frequencies"・考察 l.288 "differences carried over from earlier units or differences in symbol frequencies may make person-specific parameters look more different than stable differences between persons would"・4.7 l.277 "The same-structure gain appeared only with differences that carry over from earlier sessions"
  - なぜ: S16 では stable（W）も persisting（P）も持ち越す差。"carried over" は開いた問いの安定した差を含む。安定した差で同じ構造の得は植えた大きさの 2.47 倍・4.04 倍（S16 の U）で、誤指定は安定した差も増幅する。l.288 の比べが何と何か読めない。
  - 解消: 用語表で "carried over" を「安定した差を含む、前の単位から読める差」と定義し、仮説の文を W の増幅と矛盾しない形に。
  - 自信: 中
- [minor] 3 抄録の "Neither was attributable to stable writer differences" が「安定した差のせいではないと示した」とも読める
  - 位置: 抄録 "Neither was attributable to stable writer differences: at fixed smoothing a synthetic null did not rule out differences up to $3\times10^{-2}$"
  - なぜ: 本文（l.57・l.300）は "could not be attributed" / "neither remainder was attributed"。"not attributable" は否定の主張とも読め、直後の「排除できない」と緊張する。
  - 解消: "Neither could be attributed to ..." に。
  - 自信: 中
- [minor] 4 等しい乗数の再当てで HMM3 の α=0.03 は HMM3 について選ばれていない。"What was established" が k の範囲を落とす
  - 位置: 4.4 l.239 "we refitted the per-person and shared \hmmthree{} with the base smoothing chosen for the symmetric refit"・S9 l.369 "the multiplier chosen for the symmetric refit"・l.284 "the remainder is far below the gain at both smoothings"
  - なぜ: 推奨 (2) は平滑を他の人で選ぶよう求め、V2 のとおり調整は各側の手順の一部。分子の平滑は AR3 の共有モデルのために選ばれた。α=1 でも 55.6・31.9 なので結論は動かないとみられるが本文が言わない。再当ては k=5・15 だけなのに l.284 は k を限らない。
  - 解消: 4.4 に「α は AR3 で選んだ値で HMM3 では選んでいない。α=1 の比も同じ桁（S9）」を 1 句。l.284 に "at five and fifteen training sessions"。
  - 自信: 中
- [nit] 5 図 3 のキャプションは AR1 の線に触れない
  - 位置: l.331。図 3 は AR1（τ chosen）も描く（mbr-figures.tex l.72）。k=15 の AR1 は 0.165/0.002≈82。
  - 解消: "the stronger AR3" に限ると明示するか AR1 の線の役を一言。自信: 中
- [nit] 6 S16 の $D$ が細字
  - 位置: mbr-supplement.tex l.727 "moved toward a difference $D$" / "which $D$ each unit uses"。S10 の $\mathbf{D}_w$ とそろわない。
  - 解消: $\mathbf{D}$ に。自信: 高
- [nit] 7 結論の "In the median these remainders" が中央値どうしの比と読めない
  - 位置: l.312。解消: "The median remainders are more than an order of magnitude below the median gain"。自信: 中
- [nit] 8 S16 の地位の文が本文の使い方とずれる
  - 位置: S16 l.710 "they are neither evidence for nor against contribution (1)"
  - なぜ: 貢献 (1) は 4.7 を "for what it does not show" として引き、抄録も合成の比を限定に使う。
  - 解消: "they limit, but are not evidence for or against, contribution (1)" のように。自信: 低

## 4. 総合: minor
1. 前の 10 件のうち 8 件解消・2 件（記号・語）は軽い。開示は V2・V3 の基準で十分。
2. 新しい穴の中心は題で、本文の数値と考察の自分の文に反する。直しは 1 行。
3. carried over / stable の重なりと抄録の "attributable" は主張の範囲を誤読させうる。語の直しで閉じる。

## 5. 読めなかった範囲・注入
- 読んでいない: 補足の S1〜S7・S11〜S15（読んだのは S8〜S10・S16〜S17 と S4 の $\mathbf{H}$ の行の有無）・references.bib・figdata の ar1/ar3/fig_step の中身・Liu & Meng の 300 行目より後・mbr-figures.tex は plot と legend の行だけ。
- 注入の疑い: なし。
