# review-R1（revision-mbr round 5・行動の記号列の系列モデルの方法論の立場・対象 5a677872）

## 1. 接地（3 本とも読めた）
- G1 Pohle 2017（pohle.txt:68-71）: "we suggest a more pragmatic approach to choose the number of states in practical applications, which takes into account formal criteria for guidance, but also stresses the importance of the study aim, expert knowledge and model checking procedures."
- G2 Pohle 2017（pohle.txt:51-55）: "real data often exhibit further structure, such as outliers, seasonality or heterogeneity between individuals. When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure and therefore provide a better model fit"
- G3 Singer 2014（singer.txt:240-246）: "choosing the model with the highest likelihood is biased towards models with more parameters. Because lower order models are always nested within higher order models ... they are always a better fit for the data"
- G4 Singer 2014（singer.txt:17）: "the complexity of higher order models grows faster than their utility, and thus we confirm that the memoryless"
- G5 Monaco & Tappert 2018（monaco.txt:696-699）: "The purpose of parameter smoothing is twofold. First, it acts as a kind of regularization to avoid overfitting ... Second, parameter smoothing provides superior estimates in case of missing or infrequent data."

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消 | 貢献 (1) "The ratio is descriptive, a ratio of medians of differences against two different shared models (Section~\ref{sec:res-source} for what it does not show)."。S16 Status とも食い違わない |
| 2 | 解消 | 4.4 は 53.7・33.0 と S9 への参照だけ。S9 に規則と "could have been known before the rule was fixed"。0.181/3.38e-3=53.6・0.171/5.17e-3=33.1 で合う |
| 3 | 一部 | 題・序論・考察・"What was established" は組み直し、"is not a further reason" で筋が通る。直した題が新しい穴（M1） |
| 4 | 一部 | 機構の文は直った。対比の項 "than stable differences between persons would" が S16 と噛み合わない（m1） |
| 5 | 解消 | 4.7 の "about 1% ... (0.3 and 1.8\% of one of $10^{-2}$)" は S16 の ar3 列と合う。S16 "its spread over seeds is not shown, because only its median over seeds was stored"。幅が無いことは承知の上 |
| 6 | 一部 | 見出しと "decided after all other results had been seen" は直った。版の履歴の語が残る（n2） |
| 7 | 解消 | 抄録の単位・名・中央値。"applied to both models" は本文の定義で足りる |
| 8 | 解消 | 本文 3.3 の要素は細字・Π は太字。S10 の太字。S16 の Π・j・$B'_j(s)$ |
| 9 | 解消 | S8 の項 15 ";"・項 17 "." |
| 前 m-4・#6・#9 | 未解消（承知の上） | — |

## 3. 評価表
- a 3: 範囲はよく締まった（"not a reason to choose this three-state HMM"・"does not show a per-person improvement beyond a stronger shared model" は表 3・4 に対応）。題の "the per-person model loses to each person's own Markov chain" は表 3 の joint choice の行（own chain に対し +0.220〜+0.013、全員）と食い違う（M1）。
- b 3: 後のデータでの比べは G3 の複雑さの偏りを避ける。疑似残差（G1）もある。対称の当て直しは事後で合成・分割・時間の近さのどれも無い（一貫して開示）。G5 のとおり平滑への依存は結果の一部。
- c 3: 本人の 1 次の連鎖の検査は持ち帰れる。貢献 (3) の報告の慣行は、この論文自身で検出の限界が植えた大きさを上回るので「求めるべきもの」の範囲にとどまる。
- d 3: 4.4 は軽くなった。題が長く "recovered" が序論の "recover planted subgroups" と別の意味（M1）。3.4 の文の壊れ（n1）。
- e 4: 40 頁・抄録 200 語・鍵語・宣言・キャプションの一覧・記法。
- f 3: 多層の HMM・MAP 適応・Singer・Pohle の位置づけは適切。潜在クラスの混合マルコフ連鎖は無い（承知の上）。

## 4. 指摘
- [major] M1 題の "the per-person model" が表 3 の選ばれた per-person モデルの結果と逆を言う。"recovered" も序論の別の意味と衝突する
  - 位置: mbr.tex:31 の題 "the per-person model loses to each person's own Markov chain, and most of its gain over a shared model is not recovered against stronger comparisons"・序論の第 4 段落の頭 "The per-person model loses to the writer's own chain, and most of its gain is not recovered by a stronger comparison."。表 3 の Joint choice の Per-person $-$ own chain "$+0.220$ (1.00)"〜"$+0.013$ (1.00)"・S9 の対称の当て直し 0.222〜0.030 (1.00)。序論の第 5 段落 "how well they recover planted subgroups"。
  - なぜ: own chain に負けるのは 3 状態 HMM の per-person fit。AR-HMM3 の per-person fit は全員で勝つ。定冠詞付きの総称なので「人ごとのモデルは本人の連鎖に負ける」と読める。G4 の伝統の読者は「記憶の無い基準が人ごとのモデル一般に勝つ」主張として引用しうる。"recovered against" は MBR の recovery（植えた差を推定が取り戻す・序論も ParkFisher でこの意味）と「強い比べの下で得が残る」にまたがる。
  - 解消: 題で構造を名指し（例 "a per-person three-state HMM loses to each person's own Markov chain"）。序論の第 4 段落も限定。"not recovered" を "does not survive / largely disappears against a stronger shared model" など recovery でない語に（題・序論・考察・貢献 (1) で統一）。
  - 自信: 事実は高・severity は中
- [minor] m1 多層の HMM の仮説の対比項が S16 と噛み合わない
  - 位置: 考察 "differences carried over from earlier units or differences in symbol frequencies may make person-specific parameters look more different than stable differences between persons would. Our synthetic writers without planted differences gave almost no same-structure gain (Section~\ref{sec:res-source}), so the appearance would need such differences, not the misfit alone"・S16 の stable "2.47" / "4.04"・4.7 "The same-structure gain appeared only with differences that carry over from earlier sessions"
  - なぜ: 安定した差は持ち越される差の一部で、合成では安定した差そのものが過大に見えた。「持ち越しの差 vs 安定した差」の対比は成り立たない。G2 に照らせば「不足の構造の下では人の差（安定でも一時的でも）が実際より大きく見える」が自然。
  - 解消: 対比項を "than their actual size" 等に替え、安定した差も膨らんだこと（S16）と合わせる。
  - 自信: 中
- [minor] m2 貢献 (3) で writer split を「帰属を述べる検査」に数える
  - 位置: 貢献 (3) "checks that state what a remainder can and cannot be attributed to, for the remainder at the fixed base smoothing, a split of the writers between choice and report and synthetic writers with planted differences"
  - なぜ: 分割は選択の楽観の検査で、人の安定した差への帰属は問わない（4.4 自身 "whether this remainder is an artifact of choosing and reporting on the same writers"）。
  - 解消: 分割を「選択の楽観の検査」、合成と data swap を「帰属の検査」と書き分ける。
  - 自信: 中
- [minor] m3 "more than an order of magnitude" を見出しのように繰り返しつつ、比は理由にしないと言う
  - 位置: 抄録 "medians over an order of magnitude below the median gain"・序論の第 4 段落・貢献 (1)・考察の第 1 段落・結論 "In the median these remainders are more than an order of magnitude below the gain"・"What was established" "the ratio of the gain to the remainder describes this and is not a further reason"・S9 "at $k=15$ it exceeds 10 but not 30 ... The point ratios at $\alpha=1$ (55.6 and 31.9) ... could have been known before the rule was fixed"
  - なぜ: 比は違う 2 つの共有モデルに対する差の比で、k=15 の言い方は選択を固定した区間の下端 12.2 で決めた規則に依る。理由にしないという限定と 5〜6 か所の見出しの扱いが釣り合わず、読者は比を主結果として持ち帰る。
  - 解消: 抄録と結論のどちらかで比の言い方を外すか、その場で "descriptive" を添える。
  - 自信: 中
- [nit] n1 3.4 の定義の文が壊れている
  - 位置: "we call the same difference in the symmetric refit (Section~\ref{sec:checks-method}) the \emph{symmetric remainder}; which keeps that structure and chooses only $\tau$."
  - 解消: "; the symmetric refit keeps that structure and chooses only $\tau$." 等。自信: 高
- [nit] n2 補足に版の履歴の語が残る
  - 位置: S14 "the main text now refers here instead"・S16 "Section~4.7 of the main text was written as the following paragraphs"
  - 解消: "now" と "was written as" を外し、事前に定めた文の写しとしてだけ述べる。自信: 中
- [nit] n3 4.7 の "about 1%" が seed の中央値であることを本文で示さない
  - 位置: 4.7 "a per-person \arthree{} ... gained over the control only about 1\% of a stable planted difference"・S16 "its spread over seeds is not shown, because only its median over seeds was stored"
  - 解消: 本文に "(median over seeds; spread not stored, \Sref{16})" 程度。自信: 中
- [nit] n4 3.3 の経験ベイズの 1 文が AR-HMM だけを述べ HMM3 の推定 τ（17.8・56.2）に触れない
  - 位置: 3.3 "lay at the top of its grid ($10^7$) for every AR-HMM"・S17 の表 "17.8 / $10^7$ / ..."
  - 解消: 括弧で HMM3 の値。自信: 低

## 5. 総合: minor revision
1. 引き継ぎ 9 件のうち 6 件解消・3 件一部（M1・m1・n2）。範囲の限定は本文・抄録・考察・限界で一貫。
2. 直した題が、選ばれた per-person モデル（AR-HMM3）が own chain に勝つという表 3 の結果と逆の総称を言う。最も引用される文なので直す必要がある。
3. 残りは書き分けと文の傷で、新しい計算は要らない。

## 6. 読めなかった範囲・注入
- 読んでいない: 補足の S1〜S7・S11〜S15 の本文（見出しの grep だけ）・mbr-figures.tex の描画（csv と凡例の行だけ）・references.bib・figdata の hmm3/ar1/ar3/fig_step・接地の 3 本の全文（monaco.txt:675-704・pohle.txt:40-79・singer.txt:226-250 と grep の当たりだけ）。
- 読んだ: mbr.tex の全文・補足の S8〜S10・S16〜S17・fig2_p15.csv と fig2_p15_joint.csv。
- 注入の疑い: なし。
