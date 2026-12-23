# JoWR の様式（2026-12-23 夜に一次で取り直した・paper-write Step 0）

取得: `curl -sL` で jowr.org の about・about/submissions・aims・access・submit・themes と、submissions の頁が名指す
「paper format guidelines pdf」（`/pkp/ojs/index.php/jowr/libraryFiles/downloadPublic/17`・3 頁・pypdf で全文）。
保存は scratchpad（`C:/Users/johnd/AppData/Local/Temp/claude/s/100235449496/scratchpad/jowr/`・消えうる）。12-23 昼の保存（venue4）と submissions の頁の大きさは同じ（27,951 B）。

## 投稿の材料（submissions の頁・逐語）

- 別のファイルで出す: "A title page, giving the title of your paper, names, professional affiliations, and email addresses for all authors, an abstract (max. 200 words), keywords (max. 5), a suggested running head, and full mailing address for the corresponding author and other authors." ／ "The submitted article, with title and abstract, but without author details and with author identification removed. Please restrict your paper to 8000 words in length, excluding tables, references, and abstract." ／ "A zip file containing print-quality versions of all figures, if any." ／ "A covering letter to the editor."
- 添え状に要るもの: 所属（確かめられる形・例: 名前の載る大学の頁へのリンク）／ "For quantitative work, details of how we can access to your anonymised raw data (by, for example, linking to a private https://osf.io/ project)" ／ 既に報告されたデータの再分析ならその文献 ／ 他所で出版・審査中でない旨 ／ 出版の権利と共著者の承認。
- 形式: "Papers must be submitted as PDF (.pdf) or MS Word (.doc, .docx, .rtf) files."
- 匿名化: "When citing your own papers please give the full reference, including your names, but anonymise by referring to yourself in the third person." ・ "please avoid 'Author, date'"。
- データ: "we require that authors make data publicly available when papers are accepted for publication" ・ "Your final paper, if accepted, must include a link to these data in an author note." ・ "this requirement applies to datasets that were submitted to the statistical analyses reported in your paper"。
- 事前登録: "We do not have a formal pre-registration route to publication. We will however look favourably on studies where authors have pre-registered their design and, particularly, statistical analyses."
- 投稿の条件: "not been published elsewhere (except in the form of an abstract or as part of a published lecture, review, or thesis)"（プレプリントの文は無い。問い合わせの下書きは `jowr-preprint-inquiry.md`）。
- 範囲の外の desk reject（チェックリスト）: "... and /or where findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected."
- 英語: "Papers that do not meet this standard will not be sent out for review."
- 参考文献: "formatted in the most recent version of the APA style. DOIs, in web-address format"。図表: "included at the appropriate place in the article, and are formatted according to APA guidelines" ・図は高解像度で別に zip。

## paper format guidelines（PDF・逐語の要点）

- 原稿の節: "Paper title / Abstract / Keywords / Body / References (APA-formatted, incl. DOI-numbers) / Appendices (if any)"（題の頁の情報を 2 頁目に繰り返し、著者の情報を除く）。
- 長さ: "We adopt a flexible approach to manuscript length. However it is rarely that case that authors need more than 8,000 words, excluding references, to communicate their research. If your paper substantially exceeds this, please provide a rationale in your covering letter."
- 題: "Use sentence case." ・ "Separate title and subtitle with a colon." ・ "Start the subtitle with a capital letter."
- 抄録: "interpretable without reference to the body of the paper, should not include citations, and should not exceed 200 words"。キーワード 5 つまで。
- 本文: "Use single line spacing." ・ "Use no more than three hierarchical levels for section headings." ・ "Only use italics to emphasize or mark items in your text (not bold or underlined)." ・ "Indent the start of a new paragraph 1 cm (tab); do not indent after a heading, table, figure, or bulleted list."
- 注: "Only use end notes in your text (not footnotes) and limit the number of notes to a strict minimum."
- Author note: "This should be included at the end of the paper before the references. It should indicate data availability, and may include acknowledgement of funding sources and non-author contributors to your research."
- 参考文献は別の頁から・本文で引いたものだけ・英語以外の題には英訳を [ ] で。
- 表: 近くに置く・番号つきの題（本文なしで読める長い題を歓迎）・APA・縦線なし・数字は右か小数点で揃える。
- 図: 該当の所に置く・"Add a numbered caption and a descriptive title below each figure."・高解像度の別ファイルを zip に。
- 付録: "Add appendices at the end of the paper, referencing them (Appendix A, Appendix B) in the body of the text. We accept long appendices when these are justified"。

## 論文の種類（aims の頁・逐語）

- "Research methods articles introduce emerging or new writing-research methods, including approaches to data collection, coding, scoring, and analysis. ... Articles typically have three parts. (1) Evidence for the contribution of the method, making clear what kinds of writing-research questions it will help answer. Authors should provide a detailed summary of previous approaches and make clear the gap that the new method will fill. (2) A precise description of the method giving sufficient detail to allow readers to use it in their own research. (3) Illustrative findings from research using the method. Findings must be unpublished, but could be new analysis of already-reported data, and do not necessarily need to test strong hypotheses."
- "Most papers in JoWR report behavioural data."

## 最近の論文の付録の使い方（J1〜J5 の本文）

- J1 は Appendix A〜E、J4 は Appendix A〜E を本文の後ろに置く。補足資料の別ファイルを使う論文は 5 本の中に無い。データは OSF のリンクを著者注に（J1・J5）。
