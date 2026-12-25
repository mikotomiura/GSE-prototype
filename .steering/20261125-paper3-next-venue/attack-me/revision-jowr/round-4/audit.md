# 意図の監査（revision-jowr round 4・対象 e6e9ef9a）

UB の数値は本文・表 5・S18 で notes.md の集計と合う（G・R・Rs・C・割合・区間が 0 をまたぐ 5 セル・開始点の差 0.045/0.071・訓練の記号の数・0.3%）。判定の語の規則は conditions U4 と逐語の水準で合う。round 3 で採った 10 件はすべて解消。

## 0. 引き継ぎ
1-1 解消・1-2 解消（序論・結論の「開始点の差」は何の差かを言わない＝1-c）・1-3 4.5 と考察では解消、抄録・序論・結論・S8 に残る（2-a・3-a）・1-4 直さない・1-5 解消・2-1 解消・2-2 解消（337 の "above" がやや分かりにくい）・2-3 解消・2-4 解消・2-5 解消・2-6 序論と S18 では解消、抄録・結論は "under conditions fixed in advance"（2-a）・3-1 解消・3-2・D1・D3 直さない。

## 1. 意図にあって対象物に無いもの
- 1-a（重め）抄録 42「In records about 28 days apart, under conditions fixed in advance, the loss to the own chain recurred; the gain stayed small.」に持ち帰り 6 の k の限定と CoAuthor との比べが無い。前の "about 17% lower perplexity" と並べて "stayed small" は矛盾か、日を隔てると得が消えたという読みに漂う。序論 61「the median same-structure gain was at most 0.043」も同じ。考察 384 と結論 410 には限定がある。
- 1-b 「格子は探索の段で広げたもの」が UB の文の近くに無い（337「Rows, grids and choices are those of the main analysis」・S18 1277「None changed the rows, the grids or the thresholds」）。
- 1-c 序論 61 と結論 410 の「開始点の差」が何の差か（訓練の目的）・何を意味するかの 1 句が無い。
- 1-d（軽微）判断 40 で本文に戻した「書き手の違いの大きさの推定ではない」が、155「a post hoc empirical Bayes estimate of $\tau$, which is not used as support, are in \Sref{4} and \Sref{17}」で半分になった（S4 599・S17 1274 にだけ残る）。

## 2. 対象物にあって意図に無いもの
- 2-a（重め）UB を確かめの試験のように読ませる並び。抄録 42「Analyses were exploratory, with grids widened after seeing results. In records about 28 days apart, under conditions fixed in advance, ...」・序論 62「the analyses on CoAuthor and CS1 are exploratory」・結論 410「under conditions fixed in advance」。案: "in advance" を "before its symbols" に、62 を "the analyses are exploratory" に。
- 2-b S18 1283「Their difference is a property of the fit on short records: in the CoAuthor 15-session panel its median was 0.126, 0.014, 0.064 and 0.079 nats per symbol at $k=1$, 2, 5 and 15 ... in UB it was 0.024 to 0.079」は数で支えられない（k = 2 の 0.014 < k = 15 の 0.079、UB の k = 2 は記号が長いのに 0.045・0.071）。notes の追記 2 の読みの言い過ぎ。案: 「UB に固有ではない（CoAuthor でも k = 1 で得を上回る）」まで下げる。
- 2-c（軽微）339「in CoAuthor this difference was below the gain at $k=5$ and 15」は同じ k の原則（2-5）とずれる（同じ k の値は S18 だけ）。
- 2-d（軽微）reproduced の 2 セルの得の区間はどちらも 0 をまたぐ（表 5 352・356）。339 の「five cells」に 2 セルが入ることが書かれていない。

## 3. 矛盾
- 3-a UB は結果を見た後の解析なのに post hoc の印が無く変更の数え方から外れる（210「analyses added after seeing results are marked \emph{post hoc} where they are reported」・S8 734「(18) the check on records about 28 days apart, planned after the results were known」・736 "Nine changes"）。
- 3-b notes 追記 2 の読み（86 行）と同じ追記の数（86〜87 行）が食い違い、その読みが S18 に移った。
- 3-c（軽微）339「No detection limit was computed for these records, so by the rule of Section~\ref{sec:procedure} the UB remainders are not read as evidence」は規則の条件を満たしたのでなく前提が欠けた場合。「規則が求める検出の限界が無いので」と言い換え。考察 384 は別の理由で対象を "UB" 全体に広げている。

## 4. 持ち帰り 1〜5 と組み替え: 問題なし（消えた意図は 1-d だけ）。持ち帰り 6 の各項目は本文にある。

## 5. 読めなかった範囲・注入
付録は S8 と S18 以外を読んでいない（S4 578・599、S17 1274 は Grep の行だけ）。references.bib・figdata・notes.md 1〜36・outline 29〜52・decisions の判断 25〜47 以外は読んでいない。注入なし。
