# context A（編集者に渡す・stage: manuscript・round 4・JEDM 版の原稿の全体・2026-12-12）

対象物は commit d4fba386（branch docs/public-keystroke-matching-manuscript。原稿の最後の変更は a29376a2）の `manuscript-jedm/` の原稿。Journal of Educational Data Mining（JEDM）に投稿する前の版。round 3 の査読の後に直した版。

## 対象物の状態
- 匿名の版（二重盲検で出す予定）。著者・所属・登録のリンクは伏せてある。空欄は無い。
- 照合の攻撃の評価（記録を加工して出す形）は、データを取得する前に固定した事前登録にあり、原稿はそれを変えずに述べる。逸脱は付録に一覧がある。記録を出さない出し方（"What can be released instead" の節）は、事前登録の結果の後に決めた探索的な分析で、手順は計算の前に固定したと原稿は述べる。
- 読みやすいPDFのテキスト: `/Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-4/tmp/main.txt`（pdftotext -layout。1〜30 頁が抄録と本文〔§1〜§10〕、30〜33 頁が必須の 3 節、33〜36 頁が参考文献、36〜76 頁が付録 A〜H）。表と図の値はこのテキストで読める。tex のファイルと同じ内容。

## 読んでよいファイルの一覧（印: 本文 / 必須の節 / 補足）
印の根拠: JEDM の雛形の instructions.tex 101 行 "Supplementary technical material (e.g., mathematical proofs or descriptions of experimental procedures) should be collected in an appendix at the end of the paper (after the references)."。JEDM の規程には本文の頁・語数の上限も、査読者が付録を読む義務についての文も無い（規定なし）。main.tex で参考文献の後に付録 A〜H を置く。
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-4/tmp/main.txt 〔本文＋必須の節＋補足〕PDF の全文のテキスト（頁の範囲は上。E は 1〜36 頁だけ読む）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/main.tex 〔本文〕題・キーワード・節の並び
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/abstract.tex 〔本文〕抄録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/introduction.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/related.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/threat-model.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/data.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/attackers.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/protocol.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/results.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/withhold.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/discussion.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/conclusion.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/main-1000.tex 〔本文〕本文の表・図の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/main-10.tex 〔本文〕本文の表・図の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-tau.tex 〔本文〕本文の表・図の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-tau-plot.tex 〔本文〕本文の表・図の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-pit.tex 〔本文〕本文の表・図の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-plot.tex 〔本文〕本文の表・図の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/ethics.tex 〔必須の節〕参考文献の前に置く節（生成 AI の申告は JEDM の規程が求める）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/open-science.tex 〔必須の節〕参考文献の前に置く節（生成 AI の申告は JEDM の規程が求める）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/ai-use.tex 〔必須の節〕参考文献の前に置く節（生成 AI の申告は JEDM の規程が求める）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/references.bib 〔必須の節〕参考文献
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-threat.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-checks.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-enja.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-attackers.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-protocol.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-exploratory.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-withhold.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/appendix-results.tex 〔補足〕付録
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/a4-full.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/a4-windows.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/all-writers.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/cells-1.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/cells-2.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-pit-500.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-pit-attackers.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-redraw.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-tau-detail.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-single-500.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-single.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-writer-500.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/defense-writer.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/enja.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-band.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-dp-r0.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-dp-score.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-dp.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-lambda-scan-10.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-lambda-scan-1000.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-margin.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-strongest.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-tail.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/explore-unicity.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/negative.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/open-world.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/secondary.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/split.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/utility-r0.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/utility-score.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/sections/generated/windows.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript-jedm/proposition2_curve.py 〔補足〕命題 2 の例の曲線を合成だけで計算する台本
- /Users/johnd/GSE-wt-matching-manuscript/experiments/20261012-public-keystroke-matching/preregistration.en.md 〔補足〕事前登録の正の版

`generated/figure-coords.tex`・`defense-coords.tex` はコメントだけ、`main-a4-*.tex` はどこからも読み込まれていないので入れない。

## 測った値（メインが機械で測った・2026-12-12・原稿は a29376a2）
- ビルド（JEDM の LaTeX の雛形 2024_08_02・pdfLaTeX・12pt の 1 段組）: エラー 0・未定義の参照 0・未定義の引用 0・overfull 12。全 76 頁。抄録と本文（§1〜§10）は 1〜30 頁。
- 本文の語数: 12,981 語（texcount -sum を本文の 10 節に当てた和。表の中とキャプションを含む）。内訳: 序論 837・関連研究 925・脅威 1,061・データ 887・攻撃者 1,043・手順 1,562・結果 2,044・記録を出さない出し方 2,769・考察 1,621・結論 232。抄録 300 語（雛形の指定は 100〜300 語）。必須の 3 節: 倫理 1,009・データとコード 573・生成 AI 237。付録 8 つで計 14,483 語。
- 読みやすさ（表の中身は除く。§1〜§7・§9・§10 の 9 節）: 476 文・1 文の平均 21.4 語・40 語を超える文 19（列挙・表の題・番号つきの手順を含む）・否定や限定の語が 2 つ以上の文 66。抄録: 14 文・平均 21.4 語・40 語超 2。結論: 8 文・平均 28.9 語。
- 本文の表 7・図 4（模式図 1・結果の図 3）。付録の表 31・図 0。参考文献 44 件。うち JEDM に載った論文 2 件（Edwards et al. 2023・Stinar et al. 2024）。

## 投稿規程と投稿先の範囲の一次の抜粋（round 4 のために 2026-12-12 に curl で取り直し、範囲の一句・優先の文・編集者の確認の文・"Are the presentation, organization and length satisfactory"・生成 AI の節の名が原文に在ることを機械で照らした・照合済み。他の文は round 3 の照合のまま）
- ホーム（https://jedm.educationaldatamining.org/index.php/JEDM）・範囲:
  - ★ 範囲を定義する一句: "It is an international and interdisciplinary forum of research on computational approaches for analyzing electronic repositories of student data to answer educational questions."
  - "Educational Data Mining is an emerging discipline dedicated to developing methods that explore the unique data generated in educational settings. The goal is to deepen our understanding of students and their learning environments through innovative and impactful research."
  - "The journal seeks high-quality original work that emphasizes novelty and impact in the field. Accepted submissions should extend beyond mere application and must include elements that contribute to broader knowledge, such as generalizable methodologies or comparative analyses."
  - 関心の領域の第一: "Innovative Processes or Methodologies: Developing and detailing new processes or methodologies for analyzing educational data."
- About（https://jedm.educationaldatamining.org/index.php/JEDM/about）:
  - "Upon submission, the editor will verify that the article can be read and is within the scope of the journal."
  - 査読者への問い（逐語・抜粋）: "How relevant is this submission to the scope of JEDM?" / "How novel is the described research? Are the authors aware of related work?" / "What is the scientific contribution of this submission? Is it clearly explained, in terms of how the paper advances the EDM field or contributes to related fields?" / "Is the work technically sound? Are there enough methodological details? Are claims convincingly substantiated, either through theoretical argument or empirical data?" / "Have the authors made their data sets, software code, and intermediate results available for inspection and re-use to the reviewers and, if appropriate, to the community?" / "Do the authors describe the limitations of their approach in a satisfactory manner?" / "How significant is the research? Will the paper be likely to have an impact on the community?" / "Does the title of this paper clearly and sufficiently reflect its contents?" / "Are the presentation, organization and length satisfactory?" / "Can you suggest additions, amendments, or reductions in the paper?" / "Are the illustrations and tables necessary and acceptable?" / "Are the key words and abstracts/summary informative?"
  - "All articles that are elected for a full review undertake rigorous peer review by three anonymous referees."
- Submissions（https://jedm.educationaldatamining.org/index.php/JEDM/about/submissions）:
  - "The submission has not been previously published, nor is it before another journal for consideration."
  - 生成 AI: "the use of generative AI software tools such as ChatGPT in writing your submission is documented at the end of your manuscript before the References in a special section called ‘Declaration of Generative AI Software tools in the writing process” with the following statement: During the preparation of this work, the author(s) used [NAME TOOL(S) / SERVICE(S)] in the section(s) [...] in order to [REASON(S)]. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the publication."
  - "The final format of the submissions should follow the instructions in one of the formatting packages below."
  - "Authors are encouraged to share the code behind their submissions."
- 雛形 instructions.tex（2024_08_02_jedm-latex.zip）: 抄録 "It should contain from 100 to 300 words." / "authors are encouraged to include a sentence at the end of the abstract to draw the attention of readers"（コードとデータのリンク）/ 付録は上の印の根拠の文。
- 規定なし（取得した範囲の原文に該当の文が無い）: 本文の頁・語数の上限。
- 全文のテキスト（E の接地に使ってよい）: `tmp/sources/jedm-home.txt`・`tmp/sources/jedm-about.txt`・`tmp/sources/jedm-about_submissions.txt`（いずれも本 round の dir の下）。

## 投稿先の優先と研究の種類（メインが書いた）
- 優先の明言: 上の範囲の一句（"computational approaches for analyzing electronic repositories of student data to answer educational questions"）と "extend beyond mere application"・"generalizable methodologies or comparative analyses"。
- メインが題と抄録の名詞から付けた一言の分類（著者の意図ではなく機械的に）: 「公開された打鍵の記録（作文の過程のデータ）の加工を照合の攻撃で評価し、記録を出さない出し方を差分プライバシーで測った研究」。
- JEDM に載った近い研究: Edwards et al. 2023（非識別化した打鍵のデータの公開）・Stinar et al. 2024（k-匿名化と有用性）。どちらも原稿が引用している（原稿の記述では、Stinar 2024 は公開したデータを攻撃せずに k の定義でプライバシーを述べ、Edwards 2023 は本人の打鍵のラベルつきの標本が無いことを安全の理由に挙げた）。

## 想定読者の素養
JEDM の範囲の文が名指す読者のうち素養の最も少ない読者: 教育データマイニングの研究者。→ 1 行: 「教育データの分析の研究者だが、再識別の攻撃・差分プライバシー・日本語の入力方式の専門の知識を前提にしない読者」。
