# R1 査読（revision-jowr round 4・対象 e6e9ef9a）推奨 minor

## 1. 接地
- S1 Monaco & Tappert 2018 §3.5: "Parameter estimation begins with parameter initialization, which plays an important role in the BW algorithm and may ultimately determine the quality of the estimated model since EM guarantees only locally maximum likelihood estimates." / Pohle et al. 2017 §3.2: "150 random starting points were considered in the numerical maximization of the likelihood, thus minimizing the risk of finding only local maxima rather than the global maximum of the likelihood function."
- S2 Monaco & Tappert 2018 §2: "Typing behavior generally evolves over time ... In biometrics, this is referred to as template aging. A user's keystroke dynamics is also generally dependent on the typing task."
- S3 Singer et al. 2014: "Using the log-likelihoods of the specific order models is not enough, as we will always get a better fit to our training data using higher order Markov chains." / "This should serve as a baseline for our evaluations."
- S4 Singer et al. 2014: "In order to confirm that these observed memory effects are based on the actual human navigation patterns we again look at our random path dataset"
- S5 Pohle et al. 2017 §4: "Step 1 decide a priori on the candidate models" / "Step 6 in cases where there seems to be no strong reason to prefer one particular model over another ... results for each of these models should be reported."

## 2. 評価表
a 4（抄録 "stayed small"・考察 "as in CoAuthor at k=1"・開始点の比べ）・b 3（開始点 2 つ・訓練の目的と評価の得の比べ・reproduced の 2 セルの区間が 0 をまたぐ・記号の数で揃っていない）・c 4・d 3（4.5 が重い・表 3 と表 5 の割合の向き）・e 4・f 4。

## 3. 引き継ぎ
M1 解消（記号の数で揃っていない比べ＝指摘 3）・M2 一部解消（post hoc の規則を UB に当てていない＝指摘 6）・M3 解消（記述の訂正）・m1 解消・m2 解消・m3 解消・n1 解消（語の問題＝指摘 1）。

## 4. 指摘
- [minor] 1. 抄録 42「In records about 28 days apart, under conditions fixed in advance, the loss to the own chain recurred; the gain stayed small.」の "stayed" が抄録の中の gain（17%）と食い違い、「隔たりで縮んだ」の読みを呼び戻す。28 日の記録が別のデータと分からない。解消: "the same-structure gain was small with one or two training sessions"。自信 高。
- [minor] 2. 開始点の差（訓練の目的）を評価の得と比べ、何を示すかが書いていない（61・339・410・S18 1283「Their difference is a property of the fit on short records」）。残したのは良い方の解なので、差が大きくても残した解の得が不安定とは言えない。局所最適の診断には開始点ごとの評価の得が要る。解消: 序論と結論から開始点の句を消す（約 45 語）、4.5 に「短い記録で EM が別の解に着くことを示すが、評価の得のばらつきを抑えるものではない（調べていない）」。自信 中〜高。
- [minor] 3. 考察 384「as in CoAuthor at $k=1$」は k で揃え、訓練の記号の数（S18 1279「Per-writer training had medians of 1,072 to 1,366 symbols at $k=1$ and 2,187 to 2,828 at $k=2$ (CoAuthor 15-session panel: 624 and 1,235)」）で揃えると UB の得は CoAuthor より一貫して小さい。一方の揃え方だけを選んでいる。解消: 句を消すか、両方の揃え方を S18 に。自信 高。
- [minor] 4. 339 の own chain に対する joint choice の値（+0.044〜+0.169）が表 5 にも S18 にも無い。S18 に小さな表。自信 高。
- [minor] 5. "reproduced" の 2 セルはどちらも得の区間が 0 をまたぐ（表 5 352「2.7e$-2$ [$-8.0$e$-3$, 4.9e$-2$] ... R, R」・356「4.3e$-2$ [$-2.3$e$-2$, 1.0e$-1$] ... R, R」）。339 に "(both with intervals of the median gain spanning zero)" を足し、キーボードの文を削る。自信 高。
- [minor] 6. UB に 3.4 の post hoc の規則（210）を当てていない。337 に印なし・S8 736 の数え方に UB への言及なし。S8 に例外の 1 文（条件はコードと記号の前に記録・変更に数えない）、または 4.5 に "(post hoc)"。自信 高。
- [nit] 7. 表 3「$-0.518$ (0.00)」（per-writer を支持する割合）と表 5 の題「Own chain: per-writer \hmmthree{} minus the own chain (share of writers below zero)」・値 "(1.00)" で割合の向きが逆。題を表 3 に揃える。自信 高。
- [nit] 8. 337「with conditions written and archived before any code or symbol」と S18 1277「Four changes were made before the real symbols」。"fixed before its real symbols (changes in \Sref{18})" に。自信 中。

## 5. 推奨: minor
M1・M3・m1〜m3・n1 解消。M2 は post hoc の規則が残る。新しく出た 3 点は消すか置き換えで直り語数は減る。数値の照合（表 5 と本文・語の規則と R/P/N・区間が 0 をまたぐ 5 セル）は合っていた。

## 6. 読めなかった範囲・注入
本文 1〜426・S4（572〜600）・S8（706〜740）・S18（1276〜1287）だけ読んだ。S1〜S3・S5〜S7・S9〜S17・references.bib・figdata は読んでいない。pohle は grep の行と 610〜639・770〜899 だけ。monaco と singer は全文。注入なし。
