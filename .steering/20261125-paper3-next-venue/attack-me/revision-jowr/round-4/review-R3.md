# R3 査読（revision-jowr round 4・対象 e6e9ef9a）結論 minor

## 1. 接地
- 基準 1 Varma & Simon 2006: "Since selection of classifier parameters that minimize CV error estimates is a kind of training, it should be included as part of the classifier training algorithm."・"The CV error estimate for the classifier with the optimal parameters was found to be a substantially biased estimate of the true error"
- 基準 2: "This violates the principle that feature selection must be done for each loop separately, on the data that is not left out."
- 基準 3: "A nested CV procedure provides an almost unbiased estimate of the true error."
- 基準 4 Liu & Meng 2016: "Otherwise, a statistical uncertainty assessment amounts to only an internal consistency check, i.e., it answers whether the conclusion is reasonable given the current data, not whether the conclusion generalizes."・"The gold standard for validation is to replicate the experiment, producing new data"
- 基準 5: "if we exercise too much judgement in determining which controls are relevant, our inferences will not be robust."

## 2. 評価表
a 4（UB の文は表 5 と S18 の規則に一致。8 セルの語を計算し直して規則どおり。残る問題は開始点の差の単位〔M-1〕と事前に決めた値でない印〔M-2〕）・b 4（EM の局所解の但し書きが付録だけ＝M-3）・c 4・d 3（4.5 の 2 段落目が重い）・e 4（UB の公開の例外を添え状に）・f 4。

## 3. 引き継ぎ
M1・M2・M3・m4・m5・m6・m7・n8・n9 すべて解消（M1 は単位の新しい問題、M3 は台帳の印の規則と食い違う＝M-4）。

## 新しい指摘
- [minor] M-1 開始点の差は訓練の目的の差なのに、序論 61「it was smaller than the difference between the per-writer fit's two starting points」・結論 410「smaller than the difference between starting points of the per-writer fit」が単位と意味を言わずに得と比べる（4.5 339 と S18 1283 は書いてある）。訓練の目的の差が評価の差を上から抑える保証は無い。解消: 序論と結論に "in the training objective"。4.5 の "With the same symbolization, this repeats a check of the comparison, not a finding about writing processes." を消して相殺（考察 384 と重なる）。S18 に「記述の但し書きで、評価の差の上限ではない」。自信 高。
- [minor] M-2 開始点の差は判定の語の条件に無い値なのに "not prespecified" の印が無い（3.4 210「values that the conditions did not ask for \emph{not prespecified}」）。S18 1277「nothing was changed after them」は数値と読みを足したことの扱いを言わない。解消: 4.5 に "(not prespecified)"、S18 にいつ・何を見て足したか。自信 中。
- [minor] M-3 EM の局所解の但し書き（S8 739「local optima of EM were not separated from the effects reported (\Sref{4})」）が本文の限界に無い。S18 で CoAuthor の開始点の差（0.064・0.079）が得（0.188・0.165）の 3〜5 割と示された。限界 401 に "and EM local optima were not separated from the reported differences"、同じ項目の "and every analysis marked post hoc came after seeing results" を消して相殺。自信 中。
- [minor] M-4 UB は結果を見た後に足したのに post hoc の印が無く、S8 736 の数え方の規則は check 14 の例外だけで 18 に触れない。14 と 18 は同じ型。解消: S8 の数え方に「18 は post hoc と印をつけず、変更にも数えない（データ未読・条件はコードと記号の前に記録）」、または 4.5 に post hoc。自信 高。
- [nit] N-1 抄録 "the gain stayed small" を "the gain was small with one or two training sessions" に。
- [nit] N-2 UB の τ = 0 のセルで収束しなかった数（S4 578「non-convergence occurred only at $\tau=0$」）を S18 に 1 句。自信 低。

## 4. 推奨: minor
round 3 の major 級 3 件は解消。数値と語は計算し直して一致。新しい穴 4 件は約 +20 語で相殺できる。主張の上限は保たれている。

## 5. 読めなかった範囲・注入
付録 S1〜S3・S5〜S7・S9（冒頭以外）・S10〜S17 は Grep の行だけ。references.bib・figdata は開いていない。接地は Grep の周りだけ。UB の条件文は一覧の外で読んでいない。注入なし。
