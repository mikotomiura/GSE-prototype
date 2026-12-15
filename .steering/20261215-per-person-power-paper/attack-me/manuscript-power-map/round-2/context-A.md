# context-A（査読者役・編集者・監査役に渡すもの）

- 対象物: 原稿の全体（stage `manuscript`・round 2・round 1 の指摘を受けて改訂した版）。版: commit 62f3eaf4（枝 `docs/per-person-power-paper`）。
- 投稿先: Behavior Research Methods（original research article）。

## 読んでよいファイルの一覧（これだけ・絶対パス）

| ファイル | 印 | 根拠 |
|---|---|---|
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\main.tex` | 本文（`\section{Introduction}` から `\section{Conclusion}` の終わりまで）・必須の節（`\backmatter` の後の Declarations と Open Practices Statement） | BRM の規程が Declarations と Open Practices Statement を求める（下の抜粋） |
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\references.bib` | 本文（参考文献） | 本文が引く書誌 |
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\supplement.tex` | 補足 | 本文と別のファイル。BRM の規程に補足資料の査読の義務の規定は無い |
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\generated\s-tables.tex` | 補足 | supplement.tex が `\input` する表（集計の値から機械で生成） |
| `C:\wt\per-person-power-paper\papers\per-person-power-map\manuscript\generated\s-posthoc.tex` | 補足 | supplement.tex が `\input` する事後の読みの表（凍結した複製の集計から機械で生成） |

原稿の中の「\tbd{...}」（URL・DOI・所属・資金・先行の版の差し替え）は投稿の前に埋める空欄で、それ自体を欠陥にしない。事前登録・コード・集計の公開の置き場は、まだ公開していない。

## 測った値（メインが機械で測った・2026-12-15・commit 62f3eaf4）

- 本文の語数: 5,795（texcount で、序論の最初から結論の最後まで。本文 5,402・見出し 119・キャプション 274。表と図の中身・数式は含めない）。節ごと（本文＋見出し＋キャプション）: 序論 957・方法 1,932・結果 1,686・考察（限界を含む）1,143・結論 77。前の round の版（commit 5aae56be）は 5,423。
- 要旨: 250 語（上限 250・LaTeX の命令を含む行を空白で区切って数えた）。
- 表 3・図 1（本文）。補足は表 13 枚（S1〜S11 の節）。本文の PDF は 17 頁・補足の PDF は 17 頁（雛形の版面・要旨と参考文献を含む）。
- 参考文献: 23 件。
- ビルド: エラー・未定義の参照・はみ出しとも 0。

## 投稿先の Aims & Scope と規程の一次の抜粋

出どころ: `https://link.springer.com/journal/13428/submission-guidelines`（2026-12-15 に `curl -sL`〔cookie つき〕で取り直した・HTTP 200）。下の文は取得した原文に逐語で在ることをこの round で確かめた（照合済み）。

- Aims & Scope（照合済み）: "Behavior Research Methods publishes articles concerned with the methods, techniques, and instrumentation of research in experimental psychology. The journal focuses on the use of computer technology in psychological research, stimulus development, and practical data analysis. Authors are encouraged to write their articles in such a way that readers can easily use the materials in their own work (e.g., by making stimuli and programming code available)."
- 記事種別（照合済み）: "Behavior Research Methods accepts original research articles, as well as tutorials."
- 要旨（照合済み）: "Abstract: There must be an abstract of no more than 250 words."
- 節（照合済み）: "Sections: Manuscript should be divided into sections (and perhaps subsections) appropriate for their content (e.g., introduction/background, Method, Results, etc.), as per APA style."
- 書式（照合済み）: "Manuscripts are to adhere to the conventions described in the Publication Manual of the American Psychological Association (7th ed.)."（この版は雛形の版面で、投稿用の二重行送りの版は投稿の段で作る）
- Declarations（照合済み）: "All manuscripts must contain the following sections under the heading 'Declarations'. If any of the sections are not relevant to your manuscript, please include the heading and write 'Not applicable' for that section." 見出し: Funding / Conflicts of interest/Competing interests / Ethics approval / Consent to participate / Consent for publication / Availability of data and materials / Code availability / Authors' contributions。
- Open Practices（照合済み）: "All submitted manuscripts must include an Open Practices Statement immediately prior to the References section of the paper."
- 投稿時の確認（照合済み）: "(d) the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power."
- 統計の指針（照合済み）: "It is important to address the issue of statistical power."
- データ（照合済み）: "This journal operates a type 4 research data policy."
- 本文の分量の上限: 規定なし（取得した原文に該当の文が無い）。
- 補足資料の扱い: 規定なし（取得した原文に置き場・査読の義務の文が無い）。
