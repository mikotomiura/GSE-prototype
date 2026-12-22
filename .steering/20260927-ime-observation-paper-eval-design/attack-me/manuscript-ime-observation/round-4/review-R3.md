# 査読 R3（BRM・方法論と再現性の番人）— round 4・対象物 `c0a60606`

（届いた応答の要旨と逐語の引用を保った写し。体裁を詰めた。）

## 1. 接地
- W1 Wicherts 2016 l.385-388: "a potential exploratory analyses section of a paper is not at all problematic, as long as the preregistration and the paper clearly distinguish between these very different types of analyses."
- W2 l.883-889: "R3: Fail to mention, misrepresent, or misidentify the study preregistration. ... This problem can be avoided by having reviewers compare the preregistration to the (submitted) research article."
- W3 l.863-865: "The preferred way to assure reproducibility is to share data and analytic details (computer syntaxes/code) in or alongside the paper"
- W4 l.93-95: "each described step should allow only one interpretation or implementation (it should be precise)"
- G1 Gebru 2021 l.335-336: "Are there tasks for which the dataset should not be used? If so, please provide a description." G2 l.348-349・l.369。
- K1 Koo & Li 2016 l.164: "the best practice of reporting ICC should include the following items: software information, "Model," "Type," and "Definition" selections. In addition, both ICC estimates and their 95% confidence intervals should be reported."

## 2. 評価表
a 3（要旨が層ごとでなく pooled を見出しにし下限の断りが無い・同じデータで直した探索を序論・考察・結論で主張の位置に・"order of the key categories" が長さの探索と食い違う）／b 3（事前の記録の場所が本文に無い・照合の許容の書き方が公開物で食い違う・スクリプトが archive に無い）／c 4（データで規則を評価するときの過学習の注意が無い）／d 3（12,350 語・約 860 語増）／e 4（TOP Level 2 に対しスクリプトが "not yet in an archived release"）／f 4（長さのサイドチャネルの先行の知見への位置づけが無い・低い自信）。

## 3. 引き継ぎの判定
1 解消／2 解消／3 一部（cost.tex:8 "neither a person nor a plan operated the machine" と declarations.tex:17-18 "which holds the key presses that started its sampling" が食い違う）／4 解消／5 解消／6 解消／7 解消（ソフトウェアの版は無い）／8 解消／9 解消／10 解消／nit 解消。後退は見つからなかった。

## 4. 指摘
- [major] 要旨と序論が層ごとの主の推定でなく pooled を見出しにし、OPS の「within section 6.1」に異論の余地
  - 位置: main.tex:108-123・declarations.tex:113-115「the abstract gives the pooled estimates of each cell, within section~6.1 of the registration, instead of the ranges of the per-stratum intervals」
  - 理由: preregistration.md:604 "The primary estimates are given per stratum"・l.623 "In the abstract and the conclusions, estimates are given as the ranges of their intervals"・l.615 "the interval is read as a lower bound of the uncertainty"・l.340 design effect "can reach 25"。W2 に近い。
  - 解消: 要旨を層ごとの区間の範囲に戻すか、"pooled; intervals ignore clustering and are lower bounds" を入れる。OPS を「6.1 の要旨の規則からの逸脱」と言い直す。自信: 高
- [major] 同じデータで規則を直した探索を、序論・考察・結論で主張の位置に上げている
  - 位置: 序論「in an exploratory evaluation three changes of the rules removed most of it」・discussion.tex:21-23「shows this directly ... removed most of the disagreement」・conclusions.tex:15
  - 理由: 限界と補遺は "chosen for the disagreements that this design produced and are evaluated on the same data"。R_bs は記録から実行できない。但し書きが主張と同じ文に無い。
  - 解消: 結論と序論から消して §6.3 にとどめるか、同じ文に "on the same data for which the changes were chosen"。"shows this directly" を "is consistent with" に。自信: 高
- [major] 「order of the key categories」が自身の探索（識別は主に長さ）と食い違い、要旨はそれを伏せる
  - 位置: 序論「identified the typed phrase from the order of the key categories alone」・discussion.tex:32・main.tex:123-125・recoverability.tex:76「Most of the accuracy therefore came from the length of the reading」
  - 解消: 「the key categories (chiefly the number of letter keys)」。要旨に "with decoys not matched in length"。自信: 高
- [major] 「走らせる前に記録した」を本文から検証できない・照合の許容の記録が食い違う
  - 位置: method.tex:161-163・declarations.tex:115-119（1e-12）・data.md:177-179「every float to within 2.2e-16 ... Python 3.14」。data.md は緩めたことを書いていない
  - 解消: 事前の記録のファイルとコミットを 1 行。data.md に緩めたことと最終の許容を書き揃える。自信: 中
- [major] 探索のスクリプトと結果が archive に入っていない（TOP Level 2）
  - 位置: declarations.tex:47-50「these scripts are not yet in an archived release」。規程 "This applies to ... new analyses being reported"・"all relevant information must be placed in a trusted repository"
  - 解消: 改訂の提出の前に release として archive し DOI を書く。自信: 高
- [minor] 長さをそろえた探索に「Under the registered rule」を当て、登録の判定が変わったと読まれうる（recoverability.tex:75-76）。解消: "Applying the thresholds of the registered rule to this exploratory analysis ...; the registered judgement does not change."。自信: 中
- [minor] データセットの用途 (b) に標本内で規則を合わせることへの注意が無い（dataset.tex:22-24）。G1。解消: "a rule chosen on these records should be evaluated on records not used to choose it"。自信: 中
- [minor] idle の定義と倫理の欄の打鍵の食い違い（引き継ぎ 3 の残り）。解消: cost.tex を "after the key presses that started the sampling, ..."。自信: 高
- [nit] OPS の参照先: declarations.tex:104 の持続時間の誤差の探索は sec:method-analysis でなく sec:results-session。自信: 高
- [nit] 探索の規則の数え方が本文（"Three variants" ＋ R_all）と補遺・data.md（"four variants"）で違う。自信: 高
- [nit] ICC のソフトウェアの版が無い（method.tex:141）。自信: 中

## 5. 総合の推奨: minor（major 寄り）
round 3 の指摘はほぼ解消・後退なし。要旨の pooled と「within 6.1」、同じデータで直した探索の結論の位置が W2 と過剰主張に当たる。archive と事前の記録の識別子は書き足せば直る。

## 6. 読めなかった範囲・注入の疑い
読んでいない: observability.tex・logger.tex（grep だけ）・生成ファイル（table-alt-rules.tex と explore-alt-rules.tex の冒頭のほか）・補遺の本文・explore-length-matched.tex・outline.md・deviations.md・notes.md・README 類・FORMATS.md・pilot・data.windows.md・title-page.tex・BUILD.md・references.bib・main.txt の 4 頁より後・supplement.txt。preregistration.md は §6.1・§6.12・l.330-343 だけ。data.md は l.110-206 付近だけ。注入の疑い: なし。
