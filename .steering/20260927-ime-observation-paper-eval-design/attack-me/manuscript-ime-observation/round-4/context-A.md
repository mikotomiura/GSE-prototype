# context-A — 査読者役・編集者・監査役に渡すもの（attack-me・stage `manuscript`・round 4）

作成: 2026-12-22（G-GEAR・メイン）。対象物は commit `c0a60606`（枝 `docs/ime-brm-shorten`・worktree `C:\wt\ime-brm-shorten`）。round 3 の対象物は `f2abb0bf` だった。

## 対象物

Behavior Research Methods（BRM）に 2026-10-10 に投稿し、査読に回すかの判断を待っている original research article の、**縮めて組み直した版**。原稿の dir は `C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\`。`main.tex` が `\input` する節・図・表が本文で、補遺は `supplement\supplement.tex`。

- 提出した版（本文 84 頁）から、本文を大きく縮め、論の立て方と節の構成を組み直した版。round 3 の後に、round 3 の指摘への直しを入れ、さらに**結果を見た後の探索の分析を 2 つ足した**（macOS で別のセッションの規則を同じ参照で評価したもの・閉じた集合の攻撃を候補の長さをそろえて繰り返したもの）。この版は、査読の後に修正を求められたときの改訂の土台として扱う。
- 補遺の Sections S1〜S12（`supplement\full-*.tex`）は、提出した版の本文の節を、参照の接頭辞のほかは変えずに写したもの。縮めた本文はそれを要約し、`\ref{S-<label>}`（補遺の番号）で参照する。補遺は `\ref{M-<label>}` で本文の番号を参照する（package xr）。S12 の後に、生成した表の節が並ぶ（探索の分析 2 つの節が最後の 2 つ）。

★ 読み方:

- 本文の値は `\rv{<key>}` で、`generated\values.tex` の `\expandafter\def\csname rv:<key>\endcsname{<値>}` の行から読む。表と図は `generated\` の `table-*.tex`・`fig-*.tex`。
- ★ **読む補助**: 組んだ PDF のテキスト（値が埋まった状態）を `C:\wt\ime-brm-shorten\.steering\20260927-ime-observation-paper-eval-design\attack-me\manuscript-ime-observation\round-4\tmp\rendered\main.txt`（本文・41 頁）と同じ dir の `supplement.txt`（補遺・242 頁）に置いた。頁の区切りは `===== page N =====`。表の体裁は崩れ、改行が語の途中に入る。**指摘の位置と逐語は `.tex` のファイルと行で示す**こと（補助のテキストの頁は添えてよい）。
- `%` で始まる行は LaTeX のコメントで、読者には見えない。指摘の根拠にしてよいが、読者に見える本文と区別すること。
- 投稿用の組版（`main-submission`）は、同じ本文を雛形の `referee` の設定（二重行送り・1 インチの余白・右上の頁番号）で組んだもの（`BUILD.md`）。タイトル頁は別のファイル（`submission\title-page.tex`・住所と電話の欄は repo の外で記入する）。

## 読んでよいファイルの一覧（これだけ・絶対パス）

印: 【本文】は頁や語数に入る部分、【必須】は分量の外だが投稿先が求め査読者が読む節、【補足】は査読者に読む義務の無いもの。根拠: BRM の規程は本文の分量の上限を定めず（下の表）、Declarations と Open Practices Statement を必須とする。補足資料の扱いの規定は無い。編集者の役は【本文】と【必須】だけを読む。

### 対象物（原稿）

- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\main.tex（題・抄録・キーワード・節の並び）
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\introduction.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\related.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\observability.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\logger.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\method.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\results-agreement.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\recoverability.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\cost.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\dataset.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\discussion.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\limitations.tex
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\conclusions.tex
- 【必須】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\sections\declarations.tex（Declarations と Open Practices Statement）
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\figures\components.tex（図 1）
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\generated\values.tex（本文の値）
- 【本文】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\generated\ の本文の図表: `table-detection.tex`・`fig-detection.tex`・`table-alt-rules.tex`（この round で新しい）・`table-session.tex`・`fig-dwell.tex`・`table-closed-set.tex`・`fig-closed-set.tex`・`table-cost.tex`
- 【本文】読む補助: C:\wt\ime-brm-shorten\.steering\20260927-ime-observation-paper-eval-design\attack-me\manuscript-ime-observation\round-4\tmp\rendered\main.txt
- 【必須】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\references.bib
- 【補足】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\supplement\supplement.tex
- 【補足】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\supplement\ の `full-observability.tex`・`full-related.tex`・`full-logger.tex`・`full-method.tex`・`full-results-agreement.tex`・`full-results-text.tex`・`full-recoverability.tex`・`full-cost.tex`・`full-dataset.tex`・`full-discussion.tex`・`full-recommendations.tex`・`full-limitations.tex`・`observability-documents.tex`・`provenance.tex`
- 【補足】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\generated\ の補遺の図表: `explore-alt-rules.tex`・`explore-length-matched.tex`（この round で新しい・探索の分析 2 つの手順と全部の表）・`table-reference.tex`・`table-key-timing.tex`・`table-open-set.tex`・`table-text-agreement.tex`・`fig-text-agreement.tex`、〔任意・大きい〕層ごとの表 `detection-strata.tex`・`detection-definitions.tex`・`detection-layers.tex`・`session-strata.tex`・`reference-strata.tex`・`dwell-explore.tex`・`text-agreement.tex`・`closed-set-all.tex`・`closed-set-posthoc.tex`
- 【補足】読む補助: C:\wt\ime-brm-shorten\.steering\20260927-ime-observation-paper-eval-design\attack-me\manuscript-ime-observation\round-4\tmp\rendered\supplement.txt
- 【補足】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\submission\title-page.tex
- 【補足】C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\BUILD.md

### 原稿が名指す公開物（すべて【補足】）

- C:\wt\ime-brm-shorten\papers\ime-observation\manuscript\outline.md（Open Practices Statement が「結果を解析する前に報告の規則を固定した外枠」として名指す。縮めた版でも書き換えていない）
- C:\wt\ime-brm-shorten\papers\ime-observation\README.md
- C:\wt\ime-brm-shorten\papers\ime-observation\experiment\preregistration.md（凍結した事前登録・macOS の本体と §10 の Windows の追補）
- C:\wt\ime-brm-shorten\papers\ime-observation\experiment\deviations.md（逸脱 D1〜D13）
- C:\wt\ime-brm-shorten\papers\ime-observation\experiment\notes.md
- C:\wt\ime-brm-shorten\papers\ime-observation\experiment\data.md（探索の分析 2 つの実行の記録を含む）
- C:\wt\ime-brm-shorten\papers\ime-observation\experiment\data.windows.md
- C:\wt\ime-brm-shorten\papers\ime-observation\experiment\pilot-macos.md
- C:\wt\ime-brm-shorten\papers\ime-observation\experiment\pilot-windows.md
- C:\wt\ime-brm-shorten\papers\ime-observation\kit\formats\FORMATS.md
- C:\wt\ime-brm-shorten\papers\ime-observation\kit\logger\README.md
- C:\wt\ime-brm-shorten\papers\ime-observation\kit\run\README.windows.md
- C:\wt\ime-brm-shorten\papers\ime-observation\kit\e3\README.md

一覧に入れていないもの: 解析のコード（探索の分析 2 つのスクリプトを含む）・結果の JSON・表を生成する道具・生ログ・封印物・計測の run（`experiment\runs\`）。読んでいないことを前提に評価してよい（「確かめられない」と書いてよい）。

## 測った値（メインが機械で測った・2026-12-22・commit `c0a60606`）

| 項目 | 値（提出した版 → round 3 の版 `f2abb0bf` → この版） |
|---|---|
| 要旨の語数 | 250 → 244 → **248**（`\rv` を値に置き換えてソースから数えた。規程の上限は 250） |
| 本文の語数 | 31,566 → 11,492 → **12,350**（組んだ PDF〔雑誌の体裁〕から pypdf で抜き出し、最初の "Keywords" の後から Declarations の見出しの前まで。図表の見出しと中身を含む）。round 3 の直しの版（`71d0d8f1`）は 11,854 |
| 比べ: BRM の道具の検証の論文 6 本（2023〜2026） | 同じ測り方で中央値 8,815 語（最大 15,176 語）・中央値 16 頁 |
| 組んだ PDF | 雑誌の体裁 84 → 39 → **41 頁**、投稿の体裁（二重行送り）90 → 42 → **44 頁** |
| 節 | 序論・関連研究・観測できるもの・ロガー・方法・結果（照合）・復元・コスト・データセット・考察・限界・結論（12）＋ Declarations ＋ Open Practices Statement ＋ References |
| 本文の図 | 4（図 1 構成・図 2 検出・図 3 持続時間・図 4 閉じた集合） |
| 本文の表 | 8（表 1 口・表 2 行と定義・表 3 場面・表 4 検出・表 5 別の規則〔新しい・探索〕・表 6 セッションごとの一致・表 7 閉じた集合・表 8 コスト。`main.aux` の番号から数えた） |
| 参考文献 | 59 件（`main.bbl` の項目の数） |
| 補遺 | 174 → 235 → **242 頁** |
| 組版 | `main`・`main-submission`・補遺ともエラー 0・未定義の参照 0・未定義の引用 0・生成されていない値 0・頁からのはみ出し 0（`build.sh --submission`） |
| 書式 | `\documentclass[pdflatex,sn-apa]{sn-jnl}`（Springer Nature の雛形・APA の参照の様式） |

## 投稿先の Aims & Scope（一次・照合済み）

- URL: https://link.springer.com/journal/13428/aims-and-scope ・取得 2026-12-22（`curl -sL` cookie つき・HTTP 200・175,156 バイト）。
- 逐語: "Behavior Research Methods publishes articles concerned with the methods, techniques, and instrumentation of research in experimental psychology. The journal focuses particularly on the use of computer technology in psychological research. An annual special issue is devoted to this field."（最初の 2 文を今日の取得の原文で照らした）

## 投稿規程の一次の抜粋（Behavior Research Methods）

- URL: https://link.springer.com/journal/13428/submission-guidelines
- 取得: 2026-12-22（この round で取り直した・`curl -sL -A "Mozilla/5.0"` cookie つき・HTTP 200・286,115 バイト）。下の 25 文は、この取得の原文に逐語で在ることを機械で確かめた（**照合済み**・空白と引用符を正規化して照らした）。

| 要件 | 逐語 | 状態 |
|---|---|---|
| 記事の種別 | "Behavior Research Methods accepts original research articles, as well as tutorials." | 照合済み |
| 誌の範囲 | "Behavior Research Methods publishes articles concerned with the methods, techniques, and instrumentation of research in experimental psychology." / "Authors are encouraged to write their articles in such a way that readers can easily use the materials in their own work (e.g., by making stimuli and programming code available)." | 照合済み |
| 書式 | "Manuscripts are to adhere to the conventions described in the Publication Manual of the American Psychological Association (7th ed.)." / "All manuscripts are to be double spaced and have 1" margins with page numbers in the upper right corner of each page." | 照合済み |
| 図と表 | "Figures and tables are to be designed as per APA style." / "In submitted manuscripts, figures and tables can be embedded in the body of the text" | 照合済み |
| タイトル頁 | "The title page must include the authors' names and affiliations and the corresponding author's address, telephone number, and e-mail address." | 照合済み |
| 要旨 | "There must be an abstract of no more than 250 words." | 照合済み |
| 節 | "Manuscript should be divided into sections (and perhaps subsections) appropriate for their content (e.g., introduction/background, Method, Results, etc.), as per APA style." | 照合済み |
| Declarations | "All manuscripts must contain the following sections under the heading 'Declarations'." / "If any of the sections are not relevant to your manuscript, please include the heading and write 'Not applicable' for that section." | 照合済み（見出しの一覧の適用範囲は未照合（適用範囲）） |
| Open Practices | "All submitted manuscripts must include an Open Practices Statement immediately prior to the References section of the paper." | 照合済み |
| TOP Level 2 | "In 2020, the Editorial Board of Behavior Research Methods decided that the journal follows the Open Science Initiative's Level 2 Transparency and Openness Guidelines." / "This means that all relevant information must be placed in a trusted repository." / "This applies to stimuli and methods being validated, new analyses being reported, and new equipment being described." / "BRM readers want practical solutions." / "There is little point in describing new materials that cannot be applied easily and correctly." | 照合済み |
| データの方針 | "This journal operates a type 4 research data policy" / "All original research must include a data availability statement." | 照合済み |
| データの引用 | "Data citations should include a persistent identifier (such as a DOI), should be included in the reference list using the minimum information recommended by DataCite" | 照合済み |
| 統計 | 投稿時の確認の一つ: "the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power." / "Alternatively an analysis might focus on estimation of an effect size rather than on a hypothesis test." / "In any case, the Method section should make clear what criteria were used to determine the sample size." | 照合済み |
| 投稿 | "Manuscripts are to be submitted electronically via ScholarOne" | 照合済み |
| 本文の分量の上限 | — | 規定なし（取得した原文に "word limit"・"maximum length"・"word count" の語が無い） |
| 補足資料の扱い | — | 規定なし（補足資料の置き場・査読者の義務・分量の扱いの文が無い） |
| AI の使用 | — | BRM の規程のページには無い（"Large Language"・"artificial intelligence" の語が無い） |
