# context-A（revision-mbr round 5・stage revision・投稿先 Multivariate Behavioral Research）

査読者役・編集者・監査役の全員に渡す。対象物は commit 5a677872（枝 docs/gse-paper3-per-person-learning）。

## 対象物と、今回の読み方

- MBR の様式に移した版を、プレ査読の round 1〜4 の指摘（どれも major revision）で直した版。前の round の各役の指摘と対応は、役ごとの引き継ぎ（carryover）に書いた。
- 前の版（562a081d）から変わった主な所: 題（本人の連鎖への負けを入れた）・抄録（2 つの残りを番号でなく名で呼ぶ・単位・中央値どうしの比・対称の残りは合成で確かめていない・合成の比の言い方）・序論の第 4 段落の頭と比の句・序論の第 5 段落の機構の文を 2 文に・貢献 (1) の比の文・貢献 (3) の検査とどちらの残りかの書き分け・方法 3.3 の中央値の選択の理由と経験ベイズの 1 文（4.3 の経験ベイズの段落は外した）・3.4 と用語表の "symmetric remainder"・4.4 の比の段落（区間と読みの規則と開示は補足 S9 へ）・4.5 の第 2 の null の平滑・4.7 の見出しと「約 1%」の範囲・考察の第 1 段落（主張の範囲）・"What was established" の 2 文・設計者の段の対称の当て直しの地位・多層の HMM の仮説の文・推奨 (3) の括弧・限界の第 1 項と経験ベイズの句・図 3 と表 3 のキャプション・記法（本文 3.3 の要素を細字）。補足: S3（生データの検査と取っておいた書き手）・S8（数え方の規則の例外・列挙の句読点）・S10（共通の表の作り方・行列の太字・第 2 の null の λ と較正）・S14〜S16 の移した文の見出しと前書き・S16（記法・ar3 列の seed の幅・事後の割り直しの語）・S17（読みの規則の位置づけ・平滑の文・S14 の句を外した・格子の添字）。
- 本文は .tex で読む（`mbr.tex` は生成されたファイル。`\Sref{n}` は "Supplementary Material, Sn" に展開される）。

## 読んでよいファイルの一覧（これだけ・絶対パス）

| ファイル | 印 | 根拠 |
|---|---|---|
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr.tex | 本文 | MBR の 40 頁に入る部分（抄録・本文・参考文献・表・キャプション）。末尾の Supplementary material・Ethics・Declaration of generative AI use は必須の節（規程の宣言）で、同じファイルにある |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr-figures.tex | 本文 | 規程 "Figures should be saved separately from the text"。図そのもの（キャプションは mbr.tex の末尾の一覧） |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/references.bib | 本文 | mbr.tex が引く書誌（引かれたものだけが参考文献に出る） |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr-supplement.tex | 補足 | 規程 "Additional materials may be submitted as supplementary materials"。S1〜S17 |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/figdata/ の 7 件（fig2_p15.csv・fig2_p15_hmm3.csv・fig2_p15_ar1.csv・fig2_p15_ar3.csv・fig2_p15_joint.csv・fig_step_paired_k5.csv・fig_step_paired_k15.csv） | 補足 | 図 3・図 4 が読む集計の値 |

Grep を使うときは、上の表のファイル名を 1 つずつ指定する（dir や glob で Grep しない）。同じ dir に一覧の外のファイル（title page など）がある。

title page（著者・資金・利益相反・データの所在とリンク）は blind review の外なので一覧に入れない。

## 測った値（メインが機械で測った・2026-12-17）

- 組み: apa7 の man（12pt・二重の行間・1 インチの余白）・biblatex-apa。`mbr.pdf` 36 頁（この round でメインが組み直して数えた。未定義の参照なし）: 題 1・抄録 1・本文 3〜25 頁・宣言の節 26 頁・参考文献 27〜31 頁・表 32〜35 頁（4 表・各 1 頁）・キャプションの一覧 36 頁。図 4 枚は別のファイル（4 頁）で、図を数えても 40 頁。補足 27 頁。
- 抄録: 生成の道具の数え方（数式を 1 語）で 200 語。鍵語 6 個。
- 本文の語数（`texcount -inc -sub=section mbr.tex` の序論〜結論の text+headers+captions の和）: 7,629（序論 1,180・関連研究 573・方法 1,831・結果 2,164・考察 1,017・限界 707・結論 157）。前の round の版（562a081d）は同じ定義で 7,560。図のキャプションの一覧（約 330 語）は含めていない。

## 投稿先の一次（MBR）

2026-12-17（round 2〜4 と同じ日）にメインが Chrome で原文のページ本文を取得し、下の文が原文に逐語で在ることを確かめた（照合済み）。round 3 では curl での取り直しが 403 だった。この round は同じ日の照合の抜粋をそのまま使う（取り直していない）。

Aims & Scope と記事種別（T&F の About と Instructions）:
- "devoted to the dissemination, evaluation, and application of quantitative methods to the behavioral sciences"
- Regular contributions: "research articles that advance or evaluate current quantitative methods"
- "judged by their accessibility to a wide audience, potential to change the field, and innovativeness"
- 読者: "a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work"

様式（Instructions for Authors・Quantitative methods articles, tutorials, reviews）:
- "Should be written with the following elements in the following order: title page; abstract; keywords; main text introduction, methods, results, discussion; acknowledgments; declaration of interest statement; references; appendices (as appropriate); table(s) with caption(s) (on individual pages); figures; figure captions (as a list)"
- "Should be no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions"
- "Should contain an unstructured abstract of 200 words. Should contain any number of keywords."
- "Additional materials may be submitted as supplementary materials"
- "Quantitative method articles must include a numerical example and software code to replicate the results reported"
- "Title page including (a) author details, (b) funding details. (c) disclosure statement, and (d) data availability statement" / "Main document suitable for blind review, i.e., excluding a) to d) above, but including title and an abstract of 200 words."
- "The main document should be double-spaced, with one-inch margins on all sides, and all pages should be numbered consecutively. Text should appear in 12-point Times New Roman or other common 12-point font."
- "Matrices should be boldface type, uppercase Greek or English letters" / "Vectors should be boldface type, lowercase Greek or English letters" / "Scalar quantities should be italicized, non-boldface type Greek or English letters"
- "Please use this T&F standard APA reference style when preparing your paper."
- "Declaration of generative AI use. Please include a statement disclosing whether and how generative AI has been used in the research and manuscript preparation process."
- 査読: "single anonymous peer reviewed by one independent, anonymous expert"
- 規定なし（取得した範囲の原文に該当の文が無い）: 本文の語数の上限・綴り（英国式か米国式か）・節の番号の有無・40 頁に図を含むか（列挙に図は無い）。
