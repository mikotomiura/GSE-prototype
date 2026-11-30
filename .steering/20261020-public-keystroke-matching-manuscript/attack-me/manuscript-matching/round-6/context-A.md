# context A（査読者・編集者・監査役に渡す・stage: manuscript・round 6・原稿の全体・2026-11-30）

対象物は commit 064afe5a（branch docs/public-keystroke-matching-manuscript）の原稿。PoPETs 2027 Issue 3 に 2026-11-18 に投稿した版そのもの（締切 2026-11-30 AoE までは差し替えられる）。

## 対象物の状態
- round 5 の後に、round 5 の指摘への直し（引き継ぎ）と、匿名の複製のリンク（Open science の節）を入れて投稿した。空欄は無い。
- 脅威モデル・攻撃者・手順は、データを取得する前に固定した事前登録（OSF）にあり、原稿はそれを変えずに述べる。逸脱は §6 と付録に一覧がある。
- 二重盲検の投稿なので、著者・所属・登録のリンクは伏せてある。
- ★ この round の条件: 差し替えの締切まで約 20 時間。新しい計算はしない前提で、文の直し・移す・まとめるで閉じる指摘と、計算が要る指摘を分けて書いてほしい（各指摘の「解消の条件」に「締切前に文で直せる / 計算が要る」を添える）。本文は 12 頁の上限にちょうど収まっている（余白はほぼ無い）ので、足す案には削る箇所を添える。

## 読んでよいファイルの一覧（印: 本文 / 必須の節 / 補足）
印の根拠: authors-2027.php の "The main body excludes the three mandatory sections … as well as any acknowledgements, the bibliography, and any clearly-marked appendices" と "PC members are not required to read the appendices during review"。main.tex で `\appendix` の後に必須の 3 節、参考文献、付録 A〜E の順に置く（テンプレートの指定）。
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/main.tex 〔本文〕題・節の並び（抄録と節の \input を含む）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/abstract.tex 〔本文〕抄録（PoPETs の規程で抄録は本文の頁に入る・2026-11-12 に main.tex から切り出した）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/introduction.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/related.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/threat-model.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/data.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/attackers.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/protocol.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/results.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/discussion.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/conclusion.tex 〔本文〕
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/main-1000.tex 〔本文〕results.tex の表 4（主表）の中身（	abinput で読み込む・集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/main-10.tex 〔本文〕同上
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/ethics.tex 〔必須の節〕上限の外・テンプレートが必須とし、査読者が読む
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/open-science.tex 〔必須の節〕上限の外・テンプレートが必須とし、査読者が読む
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/ai-use.tex 〔必須の節〕上限の外・テンプレートが必須とし、査読者が読む
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/references.bib 〔必須の節〕参考文献（上限の外）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/appendix-checks.tex 〔補足〕付録（規程: 査読者に読む義務は無い）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/appendix-enja.tex 〔補足〕付録（規程: 査読者に読む義務は無い）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/appendix-attackers.tex 〔補足〕付録（規程: 査読者に読む義務は無い）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/appendix-exploratory.tex 〔補足〕付録（規程: 査読者に読む義務は無い）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/appendix-results.tex 〔補足〕付録（規程: 査読者に読む義務は無い）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/a4-full.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/a4-windows.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/all-writers.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/cells-1.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/cells-2.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/enja.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-band.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-dp-r0.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-dp-score.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-dp.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-lambda-scan-10.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-lambda-scan-1000.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-margin.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-strongest.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-tail.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/explore-unicity.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/negative.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/open-world.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/secondary.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/split.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/utility-r0.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/utility-score.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/papers/keystroke-log-release-matching/manuscript/sections/generated/windows.tex 〔補足〕付録の表の中身（集計から生成）
- /Users/johnd/GSE-wt-matching-manuscript/experiments/20261012-public-keystroke-matching/preregistration.en.md 〔補足〕事前登録の正の版（読者は OSF で読める）

節の順は main.tex の \input の順（抄録 → §1〜§9 → 必須の 3 節 → 参考文献 → 付録 A〜E）。`generated/figure-coords.tex` はコメントだけなので一覧に入れない（図 1 の座標は results.tex の中にある）。`generated/main-a4-*.tex` はどこからも読み込まれていないので入れない。


## 測った値（メインが機械で測った・2026-11-30・commit 064afe5a）
- ビルド（PoPETs 2027 テンプレート〔SHA-256 b1abbcc0… を 2026-11-30 に取り直した〕・pdfLaTeX）: エラー 0・未定義の参照 0・未定義の引用 0・overfull 2。全 31 頁。本文（§1〜§9）は 1 頁目から 12 頁目の右段まで。上限は本文 12 頁。
- 本文の語数: 11,054 語（texcount -sum を本文の 9 節に当てた和。表の中とキャプションを含む）。round 5 の版（b5493db2）は 10,975 語。抄録: 337 語（round 5 は 324 語）。
- 読みやすさ（paper-write Step 3b の数え方・表の中身は除く・スクリプトは作業記録にある）:
  - 本文: 433 文・1 文の平均 25.4 語・40 語を超える文 74・1 文に否定や限定の語（not・no・only・without・cannot・except・alone・apart・exploratory・preregistered・registered・after など）が 2 つ以上ある文 85。
  - 抄録: 11 文・平均 30.5 語・40 語超 2・否定/限定 2 つ以上 2。結論: 6 文・平均 25.8 語・40 語超 1・否定/限定 2 つ以上 3。
  - 本文に出る記号と略語の種類: 47（例: N・k・m・p・q・w・A0・A1・A1′・A2・A3・A4・C1・C2・C3・R0〜R7・R3-t・R3-u・R4(w)・R7(p)・ENJA15・KLiCKe・KeyTAR・Translog-II・DataShop・SAT ほか）。目安は本文で 5 個以下。
- 本文の表 4 つ・図 1。付録の表 21。参考文献 34 件。

## 投稿規程と投稿先の範囲の一次の抜粋（2026-11-30 に curl で取り直し、下の逐語が原文に在ることを機械で照らした・照合済み）
- cfp27.php（https://petsymposium.org/cfp27.php）:
  - ★ 範囲を定義する一句: "Papers must present novel research into privacy-enhancing technologies (PETs) and the social, cultural, legal, or situational contexts in which they are used."
  - "Papers must have strong ties to privacy in digital systems. The core contribution must be relevant to real-world privacy applications. The first page must clearly state how the work is relevant to real-world privacy applications."
  - "Relevance to real-world privacy applications must also be present throughout the entire paper by dedicating a substantial portion of the submission to work that is traditionally considered practical or applied."
  - "Papers with empirical evaluations must show a clear connection to privacy and to real-world applications."
  - "Papers that treat privacy as a superficial application domain (e.g., if the only relationship to privacy is a privacy-related dataset) do not demonstrate relevance to real-world privacy problems and are therefore out of scope."
  - "Issue 3 Paper submission deadline: November 30, 2026 (firm)"・"All deadlines are 23:59:59 Anywhere on Earth (UTC-12)"
- authors-2027.php（https://petsymposium.org/authors-2027.php）:
  - "The introduction should give some background and summarize the contributions of the paper at a level appropriate for a non-specialist reader."
  - "Submissions and resubmissions to PoPETs must consist of at most 12 typeset pages for the main body of the paper."
  - "appendices should only be used to provide supplementary information that falls outside of the stated contribution of the paper or to provide extended details that would not be of interest to most readers. The paper should be complete and self-contained without appendices. PC members are not required to read the appendices during review."
- 全文のテキスト: tmp/sources/popets-cfp27.txt・tmp/sources/popets-authors-2027.txt（E の接地に使ってよい）。

## 投稿先の優先と研究の種類（paper-write Step 0・メインが書いた）
- 優先の明言: 上の範囲の一句と "strong ties to privacy in digital systems"・"relevant to real-world privacy applications"・"superficial application domain … out of scope"。（"we do not consider" に当たる文はこれだけ。）
- メインが題と抄録の名詞から付けた一言の分類（著者の意図ではなく機械的に）: 「公開された打鍵の記録の加工（マスク）を、本文との照合の攻撃で評価した事前登録の研究」。
- 同じ種類の研究（公開・加工したデータへの照合や再識別の攻撃で、加工を評価する研究）が PoPETs 2025〜2026 に載った本数: 2026-10-24 に OpenAlex（source S4210183172）で "re-identification" "anonymization" "linkage attack" "de-identification" "data release" の語で引き、本文を見た 9 本のうち該当は 6 本以上（Pantomime〔動作データの匿名化〕・SilhouetteTell・Breaking BAD・Pseudonymity at Risk・Proteus〔機器のログの加工〕・合成ネットワークデータの membership inference）。→ 分類の型は投稿先に載っている。
- 注意（メインの見立て・判定は E に任せる）: 抄録には privacy・anonymization・linkage・re-identification のどの語も出ない。1 頁目で privacy の語は序論の第 4 段の 1 回だけ。

## 投稿先（PoPETs）の論文の引用（範囲の門 2）
- 原稿の参考文献 34 件のうち PoPETs に載った論文: 0 件（中心 0・周辺 0）。USENIX Security 3・IEEE S&P 3 はある。
- 引ける論文（メインが OpenAlex で探し、抄録を読んだもの・書誌だけ。E は本文を読まない）:
  - Hanisch, Todt, Patino et al. 2024. A False Sense of Privacy: Towards a Reliable Evaluation Methodology for the Anonymization of Biometric Data. PoPETs 2024(1). doi:10.56553/popets-2024-0008（匿名化の評価が攻撃者の仮定で過大評価になることを示す）
  - Powar & Beresford 2023. SoK: Managing risks of linkage attacks on data privacy. PoPETs 2023(2). doi:10.56553/popets-2023-0043（データの公開への攻撃を結び付け〔linkage〕として整理し、脅威モデルの分類を作る）
  - Hanisch, Todt, Strufe et al. 2026. Pantomime: Motion Data Anonymization Using Foundation Motion Models. PoPETs 2026. doi:10.56553/popets-2026-0053（行動の生体情報の匿名化と有用性）
  - Horlboge, Quiring, Meyer et al. 2024. I still know it's you! On Challenges in Anonymizing Source Code. PoPETs 2024. doi:10.56553/popets-2024-0102（書いた物の匿名化の限界）

## 想定読者の素養（paper-write Step 0）
authors-2027.php が名指す読者のうち素養の最も少ない読者: "a non-specialist reader"。→ 1 行: 「プライバシー技術の研究者だが、打鍵の記録・作文研究の過程の指標・日本語の入力方式の専門の知識を前提にしない読者」。
