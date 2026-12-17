# audit（revision-mbr round 2・意図の監査役）

## 0. 最初に
- (a) 依頼文が名指しした "The decision matters beyond keystrokes." の段落が見つからない（mbr.tex・mbr-supplement.tex に 0 件）。同じ役目の段落は序論の第 5 段落（52 行 "Whether to model each person separately is a recurring question..."）で、これを監査した。作業ツリーと commit 878b9a96 が同じかは道具の制約で確かめられない。
- (b) 抄録の数式が壊れている（35 行・4 か所。`\t` がタブ。本文の他の `\times` 24 件は正しい）。

## 1. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| A1 | 一部解消 | 抄録に "over overlapping 30-second windows"。「記号化を添えて報告する」は結論 315 行だけ（既知） |
| A2 | 解消（限定 1 つ欠け） | 抄録 "nor were differences up to $3\times10^{-2}$ ruled out"。貢献 (3)・限界の "in the second null" は抄録に無い。向きは控えめ |
| A3 | 解消 | 74 行・291 行 |
| A4 | 未解消（既知） | 貢献 (1)・4.6 にはある |
| B1 | 解消 | "shows how much" は 0 件 |
| B2 | 形は解消、中身に新しい食い違い | 52 行の "only" が 4.5・4.7 の合成の使い方と合わない（3-1） |
| B3 | 解消 | 52 行 |
| B4 | 解消 | 55 行・抄録 |
| B5 | 解消（残りは既知） | 123・204・S17・306 行 |
| C1 | 解消 | outline.md 7 行 |
| C2 | 解消 | 判断 15 |
| C3 | 解消 | 0 件 |
| C4 | 未解消（既知） | 44 行・289 行の見出し・56 行 |

## 2. 意図にあって対象物に無いもの
- 2-1 抄録に、本人の連鎖による点検が効く条件が無い（持ち帰り 2・貢献 (2)）。抄録は "yet lost to every writer's own first-order Markov chain" と一般の推奨で結ぶ。本文 56 行 "it exposes the weak comparison when consecutive symbols are strongly dependent, as here, whereas with non-overlapping windows or, in unsmoothed symbols, steps of 15 s or longer the per-person \hmmthree{} beat the chain"・187 行 "The strength of this baseline depends on the symbolization"。抄録の "overlapping 30-second windows" は方法の記述で、結果が依る条件として読めない。抄録が本文より強く読めるのは主にこの点。
- 2-2 抄録の範囲の句が outline の「同じ語で」の約束に合っていない（outline 13 行 "Strongest claim, worded the same in the abstract, introduction, discussion and conclusion: on CoAuthor, for overlapping, smoothed rhythm symbols"）。抄録は "On public keystroke logs, this argument depended on the comparison."（複数のデータに広げて読める）と "In co-writing data" で、記号の平滑を範囲として述べない。"when the smoothing was also chosen so" は模型の base smoothing で別物。
- 2-3 持ち帰り 6 の「新しい推定量は出さない」は 52 行にあるが抄録に無い（軽い）。
- 2-4 結論の推奨の後半と推奨 (3) は抄録に無い（既知・A1）。

## 3. 対象物にあって意図に無いもの・対象物の中の矛盾
- 3-1 52 行 "synthetic writers serve only to state what the protocol can detect" が、272 行 "so a remainder of the real relative size can arise without per-person differences" と 280 行 "The same-structure gain appeared only with differences that carry over from earlier sessions" と矛盾する。"only" を外すか、使い方を数え上げる。
- 3-2 52 行 "The contribution is to the evaluation: a mechanism by which a structure too simple for the data turns into an apparent per-person gain, and a cheap check that exposes it" が、本文と補足の証拠を越えて断定する。S16 の差を植えない合成 N（生成は AR3・当てたのは HMM3）で得は 5.8e-5 / 5.2e-5（補足 726・742 行・759 行の移した固定の文）。得は持ち越す差があるときだけ出た（本文 280 行）。S16 671 行 "they ... do not test the reading of Section 4.2 ..., and they are neither evidence for nor against contribution (1)"・759 行 "neither confirmed nor refuted that the per-person fit makes up for a too-simple structure (S12)"。意図の側も同じ張り合い（持ち帰り 6 と 4・5）。46 行の "can look strong because ... or because fitting to the person repairs a structure that is too simple" は可能性として書いており問題ない。52 行だけが貢献として断定する。
- 3-3 4.7 の要約（280 行 "0.26 and 0.63 times the per-person gain"）が固定の文の留保を落とした: 補足 759 行 "the bootstrap interval of its ratio to the per-person gain ... spans zero"・"The tilt beat the shared model for 65% and 59% of writers"・"only the word for stable differences at $k=15$ is stable across seeds"。686 行の φ の区間 [−0.32, 0.59]・[−0.23, 0.81]。4.6 の要約は留保を残しているので扱いがそろわない。
- 3-4 結論 315 行 "... a difference against another shared model; it is similar when the shrinkage is estimated by empirical Bayes (post hoc)." の "it" の指す先が曖昧（EB の残り 7.0e-4 / 7.2e-4 が近いのは 5e-4 だけ）。
- 3-5 204 行の括弧 "(a multilevel model with writer-level random effects on every row)" が言い切る。123・306 行は完全なベイズとの違いを書く。204 行だけ読むと「マルチレベル HMM を当てた」と受け取りうる（軽い）。

## 4. 意図どうしの矛盾
- 4-1 持ち帰り 6 と 4・5 の「仕組み」の地位（3-2 と同じ根）。仕組みを「点検の対象として想定した説明」と見るか「示した知見」と見るかを決める必要がある。
- 4-2 outline.md 13 行の「抄録も同じ語」が抄録と合わない（2-2）。9 行の "37 pages ... No move to the supplement was needed" は日付つきの記録として正しいが、13 行と並ぶと読み違えやすい。

## 5. まとめ
- 持ち帰り 1・2・5 は抄録に届く。3・4・6・7 は無い（4・7 は既知）。
- 抄録が本文より強く読める所: 本人の連鎖が勝つ条件が無い（2-1・2-2）・"On public keystroke logs" が CoAuthor を越えて読める。
- 序論の新しい段落: "only"（3-1）と "a mechanism by which ..."（3-2）を直す。条件つきの仮説と系譜との対比は持ち帰り 6 に沿う。

## 6. 読めなかった範囲・注入
- 読んだ: mbr.tex 30〜337 行・mbr-supplement.tex 650〜797 行と見出しの Grep。読んでいない: 補足の 1〜649 行・mbr-figures.tex・references.bib・figdata・context-B の範囲の一部・commit との照合。
- 注入の疑い: なし。
