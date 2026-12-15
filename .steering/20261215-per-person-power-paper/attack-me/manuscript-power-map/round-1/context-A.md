# context-A（査読者役・編集者・監査役に渡すもの）

- 対象物: 原稿の全体（stage `manuscript`・round 1）。版: commit 5aae56be（枝 `docs/per-person-power-paper`）。
- 投稿先: Behavior Research Methods（original research article）。

## 読んでよいファイルの一覧（これだけ・絶対パス）

| ファイル | 印 | 根拠 |
|---|---|---|
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\main.tex` | 本文（`\section{Introduction}` から `\section{Conclusion}` の終わりまで）・必須の節（`\backmatter` の後の Open Practices Statement と Declarations） | BRM の規程が Declarations と Open Practices Statement を求める（下の抜粋） |
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\references.bib` | 本文（参考文献） | 本文が引く書誌 |
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\supplement.tex` | 補足 | 本文と別のファイル。BRM の規程に補足資料の査読の義務の規定は無い |
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\generated\s-tables.tex` | 補足 | supplement.tex が `\input` する表（集計の値から機械で生成） |

原稿の中の「\tbd{...}」（URL・DOI・所属・資金）は投稿の前に埋める空欄で、それ自体を欠陥にしない。事前登録・コード・集計の公開の置き場は、まだ公開していない。

## 測った値（メインが機械で測った・2026-12-15）

- 本文の語数: 5,423（texcount で、序論の最初から結論の最後まで。本文 5,131・見出し 64・キャプション 228。表と図の中身・数式は含めない）。節ごと（本文＋見出し＋キャプション）: 序論 865・方法 2,191・結果 1,325・考察（限界を含む）954・結論 88。
- 要旨: 246 語（上限 250）。
- 表 3・図 1（本文）。補足は表 S1〜S10 程度（supplement.pdf で 14 頁）。本文の PDF は 16 頁（雛形の版面・要旨と参考文献を含む）。
- 参考文献: 20 件。
- ビルド: エラー・未定義の参照・はみ出しとも 0。

## 投稿先の Aims & Scope と規程の一次の抜粋

出どころ: `https://link.springer.com/journal/13428/submission-guidelines`（2026-12-15 12:30 JST に `curl -sL`〔cookie つき〕で取得・HTTP 200）。下の文は取得した原文に逐語で在ることを確かめた（照合済み）。

- Aims & Scope（照合済み）: "Behavior Research Methods publishes articles concerned with the methods, techniques, and instrumentation of research in experimental psychology. The journal focuses on the use of computer technology in psychological research, stimulus development, and practical data analysis. Authors are encouraged to write their articles in such a way that readers can easily use the materials in their own work (e.g., by making stimuli and programming code available)."
- 記事種別（照合済み）: "Behavior Research  Methods accepts original research articles, as well as tutorials."
- 要旨（照合済み）: "Abstract: There must be an abstract of no more than 250 words."
- 節（照合済み）: "Sections: Manuscript should be divided into sections (and perhaps subsections) appropriate for their content (e.g., introduction/background, Method, Results, etc.), as per APA style."
- 書式（照合済み）: "Manuscripts are to adhere to the conventions described in the Publication Manual of the American Psychological Association (7th ed.)." / "All manuscripts are to be double spaced and have 1” margins with page numbers in the upper right corner of each page."（この版は雛形の版面で、投稿用の二重行送りの版は投稿の段で作る）
- Declarations（照合済み）: "All manuscripts must contain the following sections under the heading 'Declarations'. If any of the sections are not relevant to your manuscript, please include the heading and write 'Not applicable' for that section." 見出し: Funding / Conflicts of interest/Competing interests / Ethics approval / Consent to participate / Consent for publication / Availability of data and materials / Code availability / Authors' contributions。
- Open Practices（照合済み）: "All submitted manuscripts must include an Open Practices Statement immediately prior to the References section of the paper." / "the journal follows the Open Science Initiative’s Level 2 Transparency and Openness Guidelines. This means that all relevant information must be placed in a trusted repository."
- 投稿時の確認（照合済み）: "(d) the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power."
- 統計の指針（照合済み）: "It is important to address the issue of statistical power." / "Statistically significant findings are not a prerequisite for publication in Psychonomic Society journals."
- データ（照合済み）: "This journal operates a type 4 research data policy." / "All original research must include a data availability statement."
- 本文の分量の上限: 規定なし（取得した原文に該当の文が無い）。
- 査読の形（単盲か二重盲か）: 規定なし（取得した原文に明記が無い。タイトル頁に著者名を求める文がある: "The title page must include the authors’ names and affiliations and the corresponding author’s address, telephone number, and e-mail address."）。
- 補足資料の扱い: 規定なし（取得した原文に置き場・査読の義務の文が無い）。
