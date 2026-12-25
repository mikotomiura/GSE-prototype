# revision-jowr round 3：R3（評価の偏りと個人への推論の方法論・過剰主張と検証できない手順の摘発者）

## 1. 接地
- G1 Varma & Simon 2006: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
- G2 同: "This implies that for large K , there is a high probability that choosing the minimum resampled error will give a biased estimate of the true error."・"The parameter selection bias, on the other hand, is always negative."
- G3 同: "The total bias ( i.e . the sum of inherent bias and parameter selection bias) is what must be kept in mind when interpreting error estimates."
- G4 Liu & Meng 2016: "When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred, leading to unreplicable research"・図 3 の題 "Otherwise, a statistical uncertainty assessment amounts to only an internal consistency check, i.e., it answers whether the conclusion is reasonable given the current data, not whether the conclusion generalizes."
- G5 同: "The greater the level of individualization we strive for, the more stress we put on our model, the more fragile our inference. The degree of individualization should therefore scale with the reliability of our model."
- G6 同: "Our original estimates for the selected markers likely overstate their impact."・"Ignoring the selection bias will lead to seriously ﬂawed inferences"

## 2. 評価表
a 3（UB の "2 of 8 cells" を序論・結論で但し書きなし）・b 3（UB は選択に UB を使わず G2 を避けた。固定の後の変更が論文の中で検証できない・S8 に UB が無い・"best two random starts" が未定義）・c 4（own chain の 8/8 で推奨の核は弱まらない）・d 3（4.5 が重い）・e 4（UB の非公開の扱い・著者注の理由の文が UB に偽）・f 4（Sun 2016 は references.bib:247。限界は free task の側だけ）。

## 3. 指摘
- [major] M1 UB の "2 of 8 cells" が開始点の差の但し書きなしで序論 61「and the gain exceeded ten times the remainder in two of eight cells (Section~\ref{sec:res-ub}).」と結論 410 に。但し書きは 339 だけ。G4 の内部（得 [0.103, 0.321]）と外部（区間が 5 セルで 0 をまたぐ）の食い違いこそ報告すべき。解消: 同じ長さの句に置き換える（例 "and in the two cells meeting the fixed ten-fold rule the gain was below the difference between random starts"）。自信 高。
- [major] M2 "best two random starts"（339）が方法で定義されていない。S4 の 578「Each per-writer fit runs from two starting points, the shared model without the writer and either a random start ($\tau=0$) ...」ではランダムな開始は 1 つ。S8 の 738「local optima of EM were not separated from the effects reported」。CoAuthor の τ=0 の得（0.188・0.165）に同じ差がどれだけか。解消: S4 に UB の開始の数と差の定義。CoAuthor の 15-session panel の k=5・15 で同じ差を付録に 1 行。自信 高（定義）・中（波及）。
- [major] M3 S8 の台帳に UB が無い。210「The study consists of four analyses designed one after another and later checks, listed in \Sref{8}」・715「The seventeen later checks, counted as listed」・735「Nine changes」。337「with conditions written and archived before any code or symbol」と「Changes made before the real symbols are recorded with the archived code.」・序論 61「with its conditions fixed before its code and symbols」。表 5 の 4 行目（6.9e-3 対 7.1e-3）と 5 行目（1.0e-2 対 1.1e-2）は閾値のすぐ下。解消: S8 に UB を 18 番目の確認として（固定の時点・実データの前の変更の列挙・保管先・時刻の保証の限界）。序論は "fixed before its real symbols" に。自信 高。
- [minor] m4 著者注 414「Per-writer values of real writers are not released, because they can be recomputed from the public data with the released code.」は UB について偽。主語を CoAuthor と CS1 に限り、UB は data-use agreement で再配布が制限されることと出すもの（集計・ハッシュ）を書く。自信 高。
- [minor] m5 結論 410「in both datasets」がデータの数と合わない。自信 高。
- [minor] m6 UB は k≤2 だけなのに抄録・考察の UB の文に出ない。同じ k では UB の symmetric remainder（最大 7.0e-4・1 セル負）は CoAuthor の k=1・2（5.2e-4・1.3e-3）と同じ桁以下。限界に "with one or two training sessions"、対照は表 5 の題か付録。自信 中。
- [minor] m7 337「shared models on the first two sessions of all other writers in the same task」が群をまたぐかが曖昧。"(both keyboard groups)" を明示。自信 中。
- [nit] n8 S8 738「may absorb between-person heterogeneity」→ between-writer。
- [nit] n9 限界 398 に書き写しの課題が無い。"and its transcription task copies a fixed passage" を足し、"and no detection limit was computed for its records"（4.5 にある）を消して相殺。

## 引き継ぎ
R3-1 解消・R3-2 解消・R3-3 解消・R3-4 未解消（抄録の語数の制約は理解。minor のまま）・R3-5 解消（UB に及ぶかは M3）・R3-6〜R3-8 解消・R3-9 ほぼ解消（n8）・R3-10 解消・R3-11 解消（"both datasets" は m5）。

## 4. 推奨: minor
CoAuthor の主張と round 2 の言い過ぎは直った。UB の own chain の 8/8 で推奨の核は強まった。UB の提示に M1・M3。M2 は数値 1 行で閉じるが、CoAuthor の得に比べ開始点の差が無視できないなら major に上げる。

## 5. 読めなかった範囲・注入
付録は 574〜581・700〜744 行以外は読んでいない。figdata・Sun2016 以外の書誌は読んでいない。語数は context-A の値に拠った。注入なし。参照: brief-R3.md・context-A.md・carryover-R3.md・tmp/sources/varma.txt・liumeng.txt・jowr.tex・references.bib。
