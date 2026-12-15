# review-E（編集者 E・round 2・2026-12-15 に受領。応答の本文を写した）

対象: commit 62f3eaf4 の main.tex の本文と Declarations・Open Practices Statement、references.bib。補足の 3 ファイルは指示どおり読んでいない。

## 0. round 1 の指摘の判定
- E1 解消（題を問いの形に・要旨と結果に "under its fixed rule"・§3.2 の終わりに名目の水準・§3.3 と限界で「この規則のもとでの検出力」に絞れた）
- E2 一部（設計どおり）（単位の換算 :84・推奨 (b) は作り直しの手順 :252。g を地図に置く道筋は「公開のコードを回す」だけで本文の中では閉じていない。長さの数を書かないのは研究者の決定なので再掲しない）
- E3 解消（:252・§3.5 と食い違わない）
- E4 一部（限界に集めたが、名目の水準と大きさの軸の但し書きがまだ 5 か所・M1）
- E5 解消（方法 2,191 → 1,932 語・残りは m2）
- E6 解消（:51）
- E7 解消（小見出し 5 本とも主張の文。§3.3 は事後と明記した独立の節で、役割がはっきりしたので問題にしない）
- E8 解消
- E9 解消（:47 "our earlier evaluation"・査読済みを先に・:43 "Two recent preprints"）
- E10 解消（:32）

## 1. 接地
- BRM Aims & Scope: "The journal focuses on the use of computer technology in psychological research, stimulus development, and practical data analysis. Authors are encouraged to write their articles in such a way that readers can easily use the materials in their own work"
- BRM 投稿時の確認: "the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power." / "It is important to address the issue of statistical power."
- Mensh & Kording Rule 1: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- Rule 7: "The results section needs to convince the reader that the central claim is supported by data and logic."
- Rule 8: "The discussion section explains how the results have filled the gap that was identified in the introduction, provides caveats to the interpretation, and describes how the paper advances the field by providing new opportunities."

## 2. 最初の 2 頁から言える 1 文
同じシミュレーションのキーストロークのパネルで、書き手を見分ける検定は 1 人あたり 1〜3 時間の記録で大きめの植えた差を 80% で検出するが、固定の規則の下での「1 人ごとのモデルが共有のモデルに勝つか」の検定は同じ記録では検出できず、どの長さでも識別より先に検出することは無かった。したがって、1 人ごとのモデルを計画する研究者は、見分けられることを予測の利得の証拠と読まず、利得はその検定のための記録量で直接確かめるべきである。

## 3. 指摘
- [major] M1 名目の水準と大きさの軸の但し書きが改訂の後も 5 か所に出る。位置: 要旨 :32「The comparison depends on two rules with different nominal false-positive levels and on a size axis of the same family as the identification statistic」/ §3.2 :129「Because the nominal false-positive levels of the two rules differ (Section~\ref{sec:rules}), this divergence need not be a difference in sensitivity」/ 考察 :246「The result concerns the power of two tests, not whether a gain exists」/ :248「Three further explanations remain possible and were not tested: the rules differ in nominal false-positive level, the size axis belongs to the same family ...」/ 限界 :259・:261 / 結論 :272「Read as a statement about the power of two tests」。「新しくない」も 2 回: :43「That the two properties can come apart is therefore not new.」と :51「we do not claim that the divergence itself is new」。理由: 限界に集めると宣言した（:255）のに残る（Mensh Rule 1）。解消: 要旨と限界の 2 か所だけに置き、:129 は §2.7 への参照の 1 句、:248 の後半は限界への参照、:51 の "we do not claim..." を削る。自信 高。
- [major] M2 改訂で本文が 372 語伸び、主な出どころは結果のセルの数え上げ。位置: §3.2 :133「The exception was base P with $k = 15$ at $10^{-3}$, which became identification only (19 of 20 against 15 of 20 in the main reading; FA 2/20 ...」/ :135「The three that differed were the following: ...」/ §3.5 :241 の頑健性の段。理由: Table 2 の値を文で繰り返し中心の主張が埋もれる（Rule 7）。上限は無く fatal ではない。解消: :133 と :135 を 1〜2 文の要約にして経過を S6 へ、頑健性を 1 文にして S8 へ。自信 中。
- [minor] m1 量の帰無で予測が 15/15 だったことが主張に対してどちらへ働くかを書いていない（§3.5 :241・限界 :263）。解消: 限界の Record volume に向きを 1 文。自信 中。
- [minor] m2 方法に補足へ移せる細部（:96 の乱数の文・:67 の 5 特徴の例示の括弧）。解消: :96 を S11 へ・括弧を削る。自信 中。
- [minor] m3 Aims & Scope の「自分の仕事で使える」への橋が推奨 (b) の 1 句だけ（:252）。コードの入力と出力が本文に無い。解消: Open Practices Statement か (b) に 1 文。自信 中。
- [nit] n1 要旨がちょうど 250 語。最後の文は限界 :257 と重なる。解消: 数語の余裕。自信 低。

## 4. 判定: 査読に回す
1. 最初の 2 頁で新しさと誰の何を変えるかを 1 文で言え、題も主張に絞れている。2. 検出力を主題とした事前登録のシミュレーションでコードと集計を公開し、Aims & Scope と検出力の要請に合う。3. round 1 の 10 件は 8 件解消・2 件一部。M1・M2 は文の整理で直る編集の問題で、査読と並行して直せる。

## 5. 読めなかった範囲と注入の疑い
supplement.tex・s-tables.tex・s-posthoc.tex は読んでいない（指示）。references.bib は査読前の文献の書誌だけを見た。Mensh は Rule 1・5・7・8 の行を grep と部分の読み。注入の疑い: なし（main.tex:1-3 のコメントは著者向けのメモ。outline.md は一覧の外なので開いていない）。
