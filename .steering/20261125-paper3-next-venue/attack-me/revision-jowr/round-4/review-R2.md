# R2 査読（revision-jowr round 4・対象 e6e9ef9a）

## 1. 接地
- G1 Dux Speltz 2026（duxspeltz.txt:723-726）"Varying task type would have made it impossible to separate out variation in writing process due to the individual writer and variation in writing process resulting from varying type of task."
- G2（:763-766）"has implications for writing instruction and support. Most fundamentally it means that interventions that target writing behavior have potential for making lasting change"
- G3 Conijn 2025（:32-33）"which resulted in mediocre accuracy ranging from 31% exact agreement to 49% agreement within 60 seconds"
- G4（:1097-1102）"it is unknown how well the algorithm generalizes to other datasets of the same genre or even other genres ... Future work should include additional datasets"
- G5（:1109）"The paper has several implications for writing research and practice"
- G6 Ulasik 2025（:1342-1344）"To support future research in this area, we make the SCM module publicly available in the GitHub repository"

## 2. 引き継ぎ
M1 解消（抄録の "stayed" と比べ方に新しい問題＝m1・m2）・M2 解消・M3 記述の訂正は解消（意味が伝わらない＝m3）・m1 解消・m2 一部（抄録に課題の性質が無い＝m5）・m3 解消・m4 S18 と S8 は入ったが post hoc の規則と食い違う（M1）・m5 解消（表 5 の 8 セルの語を規則どおり計算して確かめた）・m6 解消・n1 判定できない（S15 を読んでいない）・n2 解消（337 の主語が分かりにくい＝nit）。

## 3. 評価表
a 4・b 3（UB の post hoc の位置づけ・開始点の差の意味と事前に決めた値か）・c 3・d 3（"What was established" が 1 文で 10 行超・training objective の語が説明なし）・e 4・f 4（Conijn 2025 の置き所＝m4）。

## 4. 指摘
- [major] M1 UB が自分の post hoc の規則と変更の数え方の外にある。210「analyses added after seeing results are marked \emph{post hoc} where they are reported」・337「After the results above were known, we repeated the comparison on the UB keystroke dataset」（post hoc の語が無い）・S8 736「Nine changes were made after seeing results ... Counting rule: the changes are the two extensions (a) and (b) and the additions marked post hoc, with one exception: the comparison of steps (14)」・62「the analyses on CoAuthor and CS1 are exploratory」。UB が確認的と読める。抄録 "under conditions fixed in advance" も同じ。結論は確認の検査が残ると書く。解消: (i) 4.5 に "(post hoc)"、S8 の変更を (j) として 10 件に、または (ii) S8 の数え方に (14) と同じ理由の例外として UB。どちらでも 62 を "all analyses are exploratory" に。自信 高。
- [minor] m1 抄録「the loss to the own chain recurred; the gain stayed small.」の "stayed" が誤読を招く。"the gain was small with one or two training sessions" に、"under conditions fixed in advance" を削って相殺。自信 高。
- [minor] m2 考察 384「the same-structure gain is small with one or two training sessions, as in CoAuthor at $k=1$」は k = 1 だけ。CoAuthor k = 2 は 0.066 で UB の最大 0.043 を上回る。"as in CoAuthor at $k=1$" を消すか "smaller than in CoAuthor at $k=2$"。自信 高。
- [minor] m3 開始点の差の意味が伝わらない・事前に決めた値か示されていない。61・339・S18 1283「Their difference is a property of the fit on short records」。(i) 訓練の目的の差と評価の得を並べる意味は S4 578「local optima of EM were not separated」と結ばないと分からない。(ii) S18 の「短い記録の性質」は S18 の数（k = 2 で 0.014、k = 15 で 0.079）と合わない。(iii) 3.4 の "not prespecified" の印が無い。解消: 序論の句を "it could depend on where the per-writer fit started" に、4.5 に "not prespecified" と S4 の局所解への参照、S18 の "short records" の文を消す。自信 中。
- [minor] m4 関連研究 68 の Conijn 2025（31%・49%）を「Baselines matter」の例に使うのは筋違い（妥当性の数）。限界 398 の "not checked against human annotation of writing processes" へ移す。自信 中。
- [minor] m5 抄録に UB の課題の性質が無い。"In transcription and free typing about 28 days apart" に。自信 高。
- [minor] m6 考察 388 の含意がヒントの時機の例に寄っている。「書き手の安定を問う研究は、同じジャンルの課題で訓練と取り置きをそろえたうえで、この 2 つの比べを報告できる」の 1 文に置き換え。自信 中。
- [nit] 337「Whether the sessions above are days apart is not known.」の主語。"In CoAuthor and CS1, ..." にするか消す。
- [nit] 68「cluster membership was not related to text quality」は原文（duxspeltz.txt:756 "We found no reliable differences in holistic rating of text quality ratings among clusters"）より強い。"was not reliably related"。
- [nit] 384 "What was established" が 1 文でセミコロン 6 つ。UB を別の文に。

## 5. 推奨: minor
round 3 の 11 件中 9 件解消。新しい穴は UB の post hoc の位置づけと要約の片寄り。消すか移すかで直せる。

## 6. 読めなかった範囲・注入
付録の S1・S2・S5 の表の後〜S7・S9〜S17・references.bib・figdata は読んでいない。接地は duxspeltz 1〜150・695〜789、conijn 1〜150・1095〜1129、ulasik 1〜150 と数行。注入なし。
