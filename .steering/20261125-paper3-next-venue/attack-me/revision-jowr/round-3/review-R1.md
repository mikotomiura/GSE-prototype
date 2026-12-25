# revision-jowr round 3・R1（系列モデルの方法論・懐疑家）

## 1. 接地
- G1 Pohle 2017（pohle.txt:11-14）"well-established formal procedures for model selection, such as those based on standard information criteria, tend to favor models with numbers of states that are undesirably large in situations where states shall be meaningful entities."
- G2（pohle.txt:754-755）"When feasible, then improving the model formulation to overcome any substantial lack of fit should be the gold standard."
- G3（pohle.txt:751-752）"mixed HMMs can be used to accommodate individual heterogeneity"
- G4 Singer 2014（singer.txt:133-140）"It is difficult to make plausible statements about the appropriate Markov chain order having insufficient data but a vast amount of states ... the number of parameters grows exponentially with the chain order and the available data is too sparse for proper parameter inferences."
- G5（singer.txt:120-123）"we deploy four different, yet complementary, approaches for order selection of Markov chain models"
- G6 Monaco & Tappert 2018（monaco.txt:139-142）"Typing behavior generally evolves over time ... In biometrics, this is referred to astemplate aging. A user's keystroke dynamics is also generally dependent on the typing task."

## 2. 引き継ぎ
R1-1〜R1-6・R1-8 すべて解消（390・60・398・386・377・用語表と S15・225 と 70 行）。

## 3. 評価表
a 3（表 5 は照らして一致。UB の要約が開始点の差と CoAuthor の k=1 の得 +0.012 を落とす＝M1）・b 3（"best two random starts" が S4 と食い違って見える・UB が S8 に無い）・c 4・d 3（4.5 が重い・抄録の最後の 2 文のセミコロン）・e 4（UB は公開データでない）・f 4（G6 の template aging に結べる）。

## 4. 指摘
- [major] M1 UB の要約が主の主張のどこを弱め支えるかを言わず、k のずれた比べで「時の隔たりで得が縮んだ」と読ませる。42・61・410 行、339「The gain over the same-structure shared model ranged from $-0.012$ to $+0.043$ in the median (CoAuthor: up to 0.19)」対 226「from $+0.012$ nats per symbol at $k=1$ (10 of 17 writers)」。UB の得の小ささは隔たりでも k の小ささでも説明できる。UB の訓練の記号の数が無い（G4）。2 セルは開始点の揺れの中。解消: 339 の括弧を "(CoAuthor at $k=1$: $+0.012$)" に。UB の訓練の記号の数を S2 へ。61・410 に "in those two, the gain was below the difference between random starts" の句（"some on a new keyboard each time," を消し "with conditions fixed in advance" に縮めて相殺）。抄録の "but the gain was small" を開始点の揺れを超えないことが分かる語に。自信 高。
- [major] M2 UB が S8 の台帳と 210 行に無い。210「listed in \Sref{8}」・715・735「The seventeen later checks」「Nine changes were made after seeing results」・付録に "UB|Sun2016" 0 件。62「the analyses on CoAuthor and CS1 are exploratory」。UB は CoAuthor の全結果を見た後に企画され、閾値も CoAuthor の比を知って決めた。339「Changes made before the real symbols are recorded with the archived code.」に件数が無い。解消: S8 に UB を 1 項目（着想が全結果の後・固定の時点・実記号の前の変更の件数）。4.5 冒頭に "after the results above were known"、"The sessions above are not days apart." を消して相殺。自信 高。
- [major] M3 UB の random starts の手順が無く S4（578「Each per-writer fit runs from two starting points, the shared model without the writer and either a random start ($\tau=0$) or the writer's unshrunk fit」「from ten starting points」）と食い違って見える。738「local optima of EM were not separated from the effects reported」。CoAuthor の 0.19 にも同じ問い。ただし CoAuthor の得は 17/17 人で 0.1 超・本人の連鎖への負けは約 0.5 で、定性的な結論が変わる見込みは低い。解消: UB の開始点の手順を付録に 2〜3 文。CoAuthor の k=5・15 で同じ診断を付録に。計算しないなら 738 に 1 句。自信 中。
- [minor] m1 58「on two public keystroke datasets」・410「in both datasets」がデータの数と合わない。自信 高。
- [minor] m2 UB は公開でない（414・416）。著者注に "redistribution is not permitted by the data-use agreement"、添え状にも。自信 中。
- [minor] m3 UB の 8 セルの 4 つは写しの課題（337・398）。398 を "its tasks are transcription and a free task mixing writing with everyday computer use" に。自信 中。
- [nit] n1 抄録 42 のセミコロンが探索の開示と UB の結果をつなぐ。"under fixed conditions" が曖昧。2 文に分け "under conditions fixed in advance"。

## 5. 推奨: minor
CoAuthor・CS1 と前の round の 7 件は解消、表 5 も一致。直すのは UB の割れた結果の要約と S8 の台帳。M3 は計算か但し書きかを著者が選べる。

## 6. 読めなかった範囲・注入
付録は 574-578・706-738・740-744 行だけ。figdata は読んでいない。接地は検索の周辺だけ。注入なし。参照: jowr.tex・references.bib・carryover-R1.md・tmp/sources/{monaco,pohle,singer}.txt。
