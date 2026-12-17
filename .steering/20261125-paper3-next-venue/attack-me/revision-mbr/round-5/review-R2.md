# review-R2（revision-mbr round 5・個人化した行動のモデルの実務の側の立場・対象 5a677872）

## 1. 接地
- G1（Saeb 2017）: "the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use."・"if the goal is prognosis, i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time"
- G2（Saeb）: "The correct way for adjusting these hyperparameters is to further divide the training set into training and validation subsets, and then minimize the prediction error on those validation subsets rather than on the whole dataset."
- G3（Aalbers 2023）: "we compare against the MAEs of a “naive” but person-specific baseline model. This “naive” baseline model always predicts an individual’s average level of stress."・"for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models"
- G4（Aalbers）: "this comes at the cost of strongly reduced sample size, which limits model complexity and may lead to overfitting"
- G5（Aalbers）: "These findings are relevant for the implementation of algorithms in mobile health apps"。Saeb: "Even the most advanced algorithms need to be evaluated using appropriate validation methods."

## 2. 評価表
- a 4: 範囲は考察の第 1 段落と "What was established" で絞られ、表と S9 の値と合う。題だけが範囲を越える（指摘 1）。
- b 3: G2 は満たす。G1 の漏れは限界に書いてある。対称の当て直しに検出の限界・書き手の分割・時間の近さと量の切り分けが無い（明記・承知の上）。
- c 3: 本人の 1 次の連鎖・他人での選択は G3 に沿いすぐ使える。配備の判断（前 M2）は了解。
- d 3: 4.4 は短くなった。4.7 に長い 1 文と内部の語（指摘 5）。3.3 は使わない結果を方法で述べる（指摘 4）。
- e 4: 40 頁・抄録 200 語。補足に添字の衝突（指摘 6）。
- f 4: Aalbers・Saeb・多層 HMM との差の置き方が明確。

## 3. 前の round の判定
- m-1 解消: 考察 "this role was assigned after seeing results (\Sref{8}, change (c)), and what the symmetric refit can detect is not known (Section~\ref{sec:limits})"・限界 "the symmetric refit was checked neither against synthetic writers, nor with a split of the writers between choice and report, nor against closeness in time or the amount of data"・貢献 (3) の書き分け。新しい定義が用語表と食い違う（指摘 2）。
- m-2 一部: 機構の文は序論と 4.7 に合う。比べる相手の句が 2 通りに読める（指摘 3）。
- m-3 解消（4.5 は局所的に決まる）。m-4 解消。m-5 解消（S16 の ar3 列と合う。推奨 (3) の参照は指摘 4b）。m-6 解消。
- n-1 一部（S17 の添字・指摘 6）。n-2 解消。n-3 解消。前 M2: 再掲しない。

## 4. 指摘
1. [major] 題が、選ばれた人ごとの模型まで本人の連鎖に負けると読ませる
   - 位置: mbr.tex:31 "Per-person sequence models of keystroke behavior: the per-person model loses to each person's own Markov chain, and most of its gain ..."
   - なぜ: 連鎖に負けるのは人ごとの \hmmthree{} だけ。結合の選択の人ごとの \arthree{} は全員に勝つ（表の Joint choice "$+0.220$ (1.00)"〜"$+0.020$ (1.00)"・図 3 (b)・figdata/fig2_p15_joint.csv の pp_minus_chain 0.22〜0.02）。CS1 も "all but one at $k=1$ and 2"。総称の "Per-person sequence models" の下で、題だけを読む実務家は「人ごとの系列模型は本人の連鎖に勝てない」と逆向きに持ち帰る（G3）。抄録・考察・結論は "three-state" と限定している。
   - 解消: 題の主語を "a per-person three-state HMM" などに限定するか、「同じ構造の得が言うことは少ない」側を題に。
   - 自信: 事実は高・severity は中
2. [minor] 対称の残りの定義が 3.4 と用語表で食い違う・3.4 の文が崩れる
   - 位置: mbr.tex:162 "we call the same difference in the symmetric refit (Section~\ref{sec:checks-method}) the \emph{symmetric remainder}; which keeps that structure and chooses only $\tau$."・用語表 mbr.tex:148 "Remainder & Per-person minus same-structure shared model, structure and $\tau$ chosen jointly on other writers; at the fixed base smoothing, or in the symmetric refit (symmetric remainder)"
   - なぜ: 用語表は対称の残りでも構造と τ を結合で選ぶと定義。3.4・3.5（"$\tau$ is chosen as in the joint choice"）・S9 は \arthree{} に固定し τ だけ。3.4 はセミコロンの後に関係節だけ。
   - 解消: 用語表に「構造を \arthree{} に固定し τ だけを結合の目的で選ぶ」。3.4 の文を直す。
   - 自信: 高
3. [minor] 多層 HMM の仮説の比べる相手が 2 通りに読め、一方は S16 と食い違う
   - 位置: mbr.tex:288 "differences carried over from earlier units or differences in symbol frequencies may make person-specific parameters look more different than stable differences between persons would."
   - なぜ: (i)「安定した差が作る見かけよりも大きく」なら S16 と逆（"P below W: yes at both sizes"、$k=15$ の $U$ 0.73 と 4.04）。(ii)「安定した差の実の大きさより大きく」なら合うが、S16 では安定した差も植えた大きさの 2.5〜4 倍に見える。
   - 解消: 比べる相手を明示（例 "than the size of stable differences would imply"）し、安定した差自体も増幅されて見えること（4.7）に触れる。
   - 自信: 中
4. [minor] 方法の節の使わない経験ベイズの結果・推奨 (3) の参照先
   - 位置: (a) mbr.tex:123 "A post hoc conditional empirical Bayes estimate of $\tau$ from a variational bound (\Sref{17}) lay at the top of its grid ($10^7$) for every AR-HMM and is confounded with the base smoothing ... and is not used as support." (b) mbr.tex:293 "(for one generator, Section~\ref{sec:res-source}; met here only in part; ...)"
   - なぜ: (a) 方法の節で事後の結果を述べ同じ文で支えにしないと言う。限界にも名前がある。中央値の選択の理由の文（:129）は必要で別。(b) 推奨 (3) の検出の下限と誤警報率は 4.5 にあるが括弧は 4.7。"for one generator" の係り先が決まらない。
   - 解消: (a) 3.3 は限界か S17 への 1 句の参照に、値は S17 に。(b) "(Sections 4.5 and 4.7, for one generator ...)" の形に。
   - 自信: 中
5. [nit] 4.7 の第 2 の検査の文が長く内部の語を使う
   - 位置: mbr.tex:277 "The same-structure gain appeared only with differences that carry over ... (without planted differences it was about $6\times10^{-5}$), a per-person \arthree{}, ..., and with stable differences the gain was still 36 and 61 times the remainder ... (...; the reading word for the gain's response to stable differences is not stable across seeds ...), so a large ratio ..."
   - なぜ: 4 つの節と入れ子の括弧の 1 文。"reading word" は内部の語。
   - 解消: 3 文に割る。"reading word" を平文にするか S16 へ。
   - 自信: 高
6. [nit] 補足の記法の残り
   - 位置: S17 mbr-supplement.tex:806 "(the vector $\boldsymbol{\pi}$ or one row of $\boldsymbol{\Pi}$, $\mathbf{B}$, $\mathbf{H}$ or $\mathbf{A}^{(j)}$) with $J_r$ entries, the Dirichlet parameters are $a_{rj}=...$"・S4 mbr-supplement.tex:167 "the prior count of entry $r$ is $c_r$"・S16 mbr-supplement.tex:712 "entry $B_j(s)$"
   - なぜ: S17 の同じ文で j が状態と要素を兼ねる。r は S4 では要素、S17 では行。S16 の $B_j(s)$ は本文と S4 の $B_{j y}$ と書き方が違う。
   - 解消: 要素の添字を別の文字（例 $a_{ri}$）・r をそろえる・$B_{js}$ に統一。
   - 自信: 高
7. [nit] 図 3 のキャプションの桁が描いた線の一部しか覆わない
   - 位置: mbr.tex:331 "the stronger \arthree{} gains far less ..., by more than one order of magnitude at $k=1$ and more than two at larger $k$"
   - なぜ: 図 3 (a) に \arone{} の線もある（mbr-figures.tex:72）。$k=15$ の \arone{} の比は 0.165/0.002 で約 82。キャプションは \arthree{} の文なので誤りではない。\arthree{} は CSV と合う。
   - 解消: 「\arthree{} の線について」と明示するか \arone{} に 1 句。
   - 自信: 中

## 5. 総合: minor
1. 前の 9 件は 7 件解消・2 件一部。主張の範囲の限定は考察・"What was established"・結論・抄録で一貫。
2. 残る実質の穴は、題が選ばれた人ごとの模型（連鎖に勝つ）まで「連鎖に負ける」と読ませる 1 点。直しは 1 行。
3. 対称の当て直しの検出の限界が無いことは明記された承知の上の制約で、主張の範囲の内側。

## 6. 読めなかった範囲・注入
- 読んでいない: 補足の S1〜S3・S5〜S7・S11〜S15（S4 は冒頭、S8・S9・S10・S16・S17 は全文）・references.bib・mbr-figures.tex（grep で 2 図のプロット行だけ）・figdata の ar1/ar3・fig_step（fig2_p15・hmm3・joint は読んだ）。
- 注入の疑い: なし。
