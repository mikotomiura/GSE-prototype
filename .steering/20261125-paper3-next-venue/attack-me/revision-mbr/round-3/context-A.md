# context-A（revision-mbr round 3・stage revision・投稿先 Multivariate Behavioral Research）

査読者役・編集者・監査役の全員に渡す。対象物は commit de0c25e9（枝 docs/gse-paper3-per-person-learning）。

## 対象物と、今回の読み方

- MBR の様式に移した版を、プレ査読の round 1・2 の指摘（どちらも major revision）で直した版。前の round の各役の指摘と対応は、役ごとの引き継ぎ（carryover）に書いた。
- 前の版（878b9a96）から変わった主な所: 抄録・序論の第 4・第 5 段落（比の言い方と、評価への貢献の書き方）・貢献 (1) を 1 文に・方法 3.3 の経験ベイズの文と 3.4 の分析の地位の段落（帳簿は補足 S8 へ）・結果 4.3 の末尾・4.4 に 1 段落（事後の分析: 同じ平滑どうしの比と、その区間）・4.6 と 4.7 の要約に留保の句・4.2 の 1 段落を表 3 の注へ・考察（経験ベイズの文を外した・順位の検査の 3 文を補足 S14 へ語を変えずに移した）・限界と結論の数か所・用語表の 1 行を外した。補足: S8（帳簿と数え方の規則）・S9（同じ平滑どうしの比の表）・S14（移した文）・S15（読みの規則と type の表）・S16（太字）・S17（事前分布の母数と目的関数の書き方）。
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

- 組み: apa7 の man（12pt・二重の行間・1 インチの余白）・biblatex-apa。`mbr.pdf` 36 頁: 題 1・抄録 1・本文 3〜25 頁（宣言の節を含む）・参考文献 26〜31 頁・表 32〜35 頁（4 表・各 1 頁）・キャプションの一覧 36 頁。図 4 枚は別のファイル（4 頁）で、図を数えても 40 頁。補足 27 頁。
- 抄録: 約 197 語（PDF の空白区切り。数式は前後の語とつながって数えられる）。生成の道具の数え方（数式を 1 語）で 200 語。鍵語 6 個。
- 本文の語数（`texcount -inc -sub=section mbr.tex` の序論〜結論の text+headers+captions の和）: 7,549（序論 1,113・関連研究 573・方法 1,817・結果 2,289・考察 861・限界 718・結論 178）。前の round の版（878b9a96）は同じ定義で 7,485。図のキャプションの一覧（約 320 語）は含めていない。

## 投稿先の一次（MBR）

2026-12-17（前の round と同じ日）にメインが Chrome で原文のページ本文を取得し、下の文が原文に逐語で在ることを確かめた（照合済み）。この round でも curl での取り直しを試みたが、出版社のサイトが 403 を返した（同じ日の照合の抜粋をそのまま使う）。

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
