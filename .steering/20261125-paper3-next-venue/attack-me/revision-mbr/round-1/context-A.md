# context-A（revision-mbr round 1・stage revision・投稿先 Multivariate Behavioral Research）

査読者役・編集者・監査役の全員に渡す。対象物は commit eba72ddf（枝 docs/gse-paper3-per-person-learning）。

## 対象物と、今回の読み方

- 同じ原稿は、別の投稿先の様式で 4 round のプレ査読を受け、指摘は直し終えている。今回は投稿先を MBR に替え、MBR の様式に移した版を、MBR の担当編集者と査読者の目で読む。
- 前の版から変わったのは: 抄録（200 語に書き直した・数は変えていない）・序論の第 3 段落（新しく足した 1 段落。"The decision matters beyond keystrokes." で始まる）・題の頁と宣言の置き方（本文は blind review 用に匿名・著者の情報は別の title page）・図を別のファイルにし、本文の末尾にキャプションの一覧・表は参考文献の後に 1 頁に 1 つ・行列を太字・節に番号。それ以外の文と数は前の版と同じ。
- 本文は .tex で読む（`mbr.tex` は生成されたファイル。`\Sref{n}` は "Supplementary Material, Sn" に展開される）。

## 読んでよいファイルの一覧（これだけ・絶対パス）

| ファイル | 印 | 根拠 |
|---|---|---|
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr.tex | 本文 | MBR の 40 頁に入る部分（抄録・本文・参考文献・表・キャプション）。末尾の Supplementary material・Data and code・Ethics・Declaration of generative AI use は必須の節（規程の宣言）で、同じファイルにある |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr-figures.tex | 本文 | 規程 "Figures should be saved separately from the text"。図そのもの（キャプションは mbr.tex の末尾の一覧） |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/references.bib | 本文 | mbr.tex が引く書誌（引かれた 72 件だけが参考文献に出る） |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr-supplement.tex | 補足 | 規程 "Additional materials may be submitted as supplementary materials"。S1〜S16 |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/figdata/fig2_p15_hmm3.csv ほか同じ dir の 7 件（fig2_p15.csv・fig2_p15_ar1.csv・fig2_p15_ar3.csv・fig2_p15_joint.csv・fig_step_paired_k5.csv・fig_step_paired_k15.csv） | 補足 | 図 3・図 4 が読む集計の値 |

title page（著者・資金・利益相反・データの所在とリンク）は blind review の外なので一覧に入れない。コードは公開の repo と保存の版にあり、本文は匿名の写しを補足に付けると書いている（写しはこの一覧に無い）。

## 測った値（メインが機械で測った・2026-12-17）

- 組み: apa7 の man（12pt・二重の行間・1 インチの余白）・biblatex-apa。`mbr.pdf` 37 頁: 題 1・抄録 1・本文 3〜27 頁（25 頁）・参考文献 28〜32 頁（72 件）・表 33〜36 頁（4 表・各 1 頁）・キャプションの一覧 37 頁。図 4 枚は別のファイル（4 頁）。補足 22 頁。
- 抄録: 198 語（PDF の空白区切り）。鍵語 6 個。
- 本文の語数（`texcount -inc -sub=section mbr.tex` の序論〜結論の text+headers+captions の和）: 7,993（序論 1,098・関連研究 456・方法 1,755・結果 2,922・考察 971・限界 651・結論 140）。図のキャプションの一覧 315 語は含めていない。

## 投稿先の一次（MBR・2026-12-17 にメインが Chrome で原文のページ本文を取得し、下の文が原文に逐語で在ることを確かめた＝照合済み）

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
- 規定なし（取得した範囲の原文に該当の文が無い）: 本文の語数の上限・綴り（英国式か米国式か）・節の番号の有無。
