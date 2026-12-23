# context-A（revision-jowr round 2・stage revision・投稿先 Journal of Writing Research）

査読者役・編集者・監査役の全員に渡す。対象物は commit e4767740（枝 docs/gse-paper3-per-person-learning）の jowr.tex。

## 対象物と、今回の読み方

- 量的方法の雑誌の様式で 5 回のプレ査読を経た原稿を、Journal of Writing Research（JoWR）の "Research methods article" に組み替え、さらに JoWR 向けのプレ査読 round 1 の指摘で直した版。数値・結果・主張は前の版と同じ（本文と付録の数の集合が同じ）。変えたのは見せ方。
- round 1 の後に変わった主な所: 抄録と序論の言い切りを根拠の水準へ（"three-state" と "overlapping" を戻し、「人ごとの系列モデル一般の否定ではない」を序論に）・関連研究の先頭に書く研究の手続きの型を足し、書く研究の外の研究を付録 S1 へ・CoAuthor の書く条件（提案の挿入の扱い）を 3.1 と限界に・"burst" を "typing run" に・経験ベイズの留保を 3.3 に戻した・歩みの比べ（旧 4.5）と図 4 を付録 S15 へ・第 5 節の継ぎ目・考察の多層の HMM の仮説を付録 S4 へ・推奨を番号つきの手順に・限界の 2 項の細部を付録 S8・S10 へ・結論に推奨の全部・付録の表の脚注を表の注に・図 1 の太字を斜体に・語を per-writer にそろえ、CS1 の人を "students" と呼ぶ・題の "Per-person" を "Per-writer" に。
- `% @@UB-SLOT` で始まる LaTeX の注釈は、別のデータの分析を後で入れる位置の印で、PDF には出ない。対象物の欠陥として扱わない（中身の無い枠であることは承知している）。
- 本文は .tex で読む（`jowr.tex` は生成されたファイル。`\Sref{n}` は "Appendix~Sn" に展開される。付録の表は APA の付録の番号 A1, A2, … で出る）。

## 読んでよいファイルの一覧（これだけ・絶対パス）

| ファイル | 印 | 根拠 |
|---|---|---|
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/jowr.tex の 1〜399 行（題・抄録・キーワード・本文〔Introduction〜Conclusion・表・図〕） | 本文 | 規程 "Please restrict your paper to 8000 words in length, excluding tables, references, and abstract"。語数の上限に入るのは Introduction〜Conclusion |
| 同じファイルの 400〜413 行（Author note・参考文献の指定） | 必須の節 | 形式の PDF "Author note: This should be included at the end of the paper before the references. It should indicate data availability" |
| 同じファイルの 414 行以降（`\appendix` の後ろ・S1〜S17） | 補足 | 形式の PDF "Add appendices at the end of the paper ... We accept long appendices when these are justified"。読む義務は無い |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/references.bib | 本文 | jowr.tex が引く書誌（引かれたものだけが参考文献に出る） |
| C:/wt/gse-paper3/papers/per-person-learning/manuscript/figdata/ の 6 件（fig2_p15_hmm3.csv・fig2_p15_ar1.csv・fig2_p15_ar3.csv・fig2_p15_joint.csv・fig_step_paired_k5.csv・fig_step_paired_k15.csv） | 補足 | 図 3 と付録の図が読む集計の値 |

Grep を使うときは、上の表のファイル名を 1 つずつ指定する（dir や glob で Grep しない）。同じ dir に一覧の外のファイル（別の雑誌の版・題の頁など）がある。題の頁（著者・住所）は匿名の査読の外なので一覧に入れない。

## 測った値（メインが機械で測った・2026-12-24）

- 組み: apa7 の doc モード（11pt・単一の行間・段落の字下げ 1 cm・見出しの直後は字下げなし）・biblatex-apa。`jowr.pdf` 49 頁: 題と抄録 1 頁・本文 2〜16 頁・著者注 16 頁・参考文献 17〜23 頁・付録 24〜49 頁（付録は元の補足資料の版面〔余白 0.9 in・10 pt〕）。エラーと未定義の参照なし。
- 抄録: 200 語（空白で区切った語の数）。引用なし。キーワード 5 個。
- 本文の語数（Introduction から Author note の前まで、表〔table 環境〕と図の描画の命令を除き、texcount の text+headers+captions の和。図の題を含む）: 7,427（序論 1,121・関連研究 610・方法 1,793・結果 1,321・第 5 節 705・考察 1,155・限界 536・結論 186。各節は見出しと図の題を含む）。round 1 の版（54d76886）は同じ定義で 7,977。
- 表: 本文 4（用語表を含む）・付録 7。図: 本文 3・付録 1。参考文献: 96 件。見出し: 本文は 2 段（節・小節）、段落の頭の斜体の語を 3 段目の代わりに使う。

## 投稿先の一次（JoWR）

2026-12-24 にメインが `curl -sL` で原文を取り直し（https://www.jowr.org/jowr/about/submissions ・ https://www.jowr.org/jowr/aims と、submissions の頁が名指す "paper format guidelines" の PDF 3 頁 https://www.jowr.org/pkp/ojs/index.php/jowr/libraryFiles/downloadPublic/17 ）、下の文が原文に逐語で在ることを照らした（照合済み・29 文すべて。形式の PDF は round 1 と同じ SHA-256）。

Aims と記事種別（aims の頁）:
- "Research methods articles introduce emerging or new writing-research methods, including approaches to data collection, coding, scoring, and analysis."
- "Articles typically have three parts. (1) Evidence for the contribution of the method, making clear what kinds of writing-research questions it will help answer. Authors should provide a detailed summary of previous approaches and make clear the gap that the new method will fill. (2) A precise description of the method giving sufficient detail to allow readers to use it in their own research. (3) Illustrative findings from research using the method. Findings must be unpublished, but could be new analysis of already-reported data, and do not necessarily need to test strong hypotheses."
- "Most papers in JoWR report behavioural data."

投稿の材料と条件（about/submissions）:
- "The submitted article, with title and abstract, but without author details and with author identification removed. Please restrict your paper to 8000 words in length, excluding tables, references, and abstract."
- 題の頁（別のファイル）に "an abstract (max. 200 words), keywords (max. 5), a suggested running head"。
- "Papers must be submitted as PDF (.pdf) or MS Word (.doc, .docx, .rtf) files."
- 参考文献は "formatted in the most recent version of the APA style. DOIs, in web-address format"。
- データ: "we require that authors make data publicly available when papers are accepted for publication" ・ "Your final paper, if accepted, must include a link to these data in an author note." 添え状に "details of how we can access to your anonymised raw data"。
- 範囲の外の desk reject: "... where findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected."
- 英語: "Papers that do not meet this standard will not be sent out for review."
- 事前登録: "We do not have a formal pre-registration route to publication. We will however look favourably on studies where authors have pre-registered their design and, particularly, statistical analyses."

形式（paper format guidelines の PDF）:
- "We adopt a flexible approach to manuscript length. However it is rarely that case that authors need more than 8,000 words, excluding references, to communicate their research. If your paper substantially exceeds this, please provide a rationale in your covering letter."
- 題: "Use sentence case." "Separate title and subtitle with a colon." "Start the subtitle with a capital letter."
- 抄録: "interpretable without reference to the body of the paper, should not include citations, and should not exceed 200 words"。キーワードは 5 つまで。
- "Use single line spacing." "Use no more than three hierarchical levels for section headings." "Only use italics to emphasize or mark items in your text (not bold or underlined)." "Indent the start of a new paragraph 1 cm (tab); do not indent after a heading, table, figure, or bulleted list."
- "Only use end notes in your text (not footnotes) and limit the number of notes to a strict minimum."
- 表は近くに置き、番号と題（本文なしで読める長い題を歓迎）・縦線なし。図: "Add a numbered caption and a descriptive title below each figure."
- 付録: "Add appendices at the end of the paper, referencing them (Appendix A, Appendix B) in the body of the text. We accept long appendices when these are justified"。
- 規定なし（取得した範囲の原文に該当の文が無い）: 綴り（英国式か米国式か）・節の番号の有無・付録の版面・プレプリントの扱い。
