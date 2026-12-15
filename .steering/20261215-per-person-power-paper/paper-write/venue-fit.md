# 投稿先の適合（段 1 の論文・paper-write Step 0）

作成: 2026-12-15（G-GEAR）。規程は原文から逐語で取る。WebFetch の要約・第三者の転写で得た文には「未照合」と付ける。

## 0. 目的（格や通りやすさより先に）

> 注（2026-12-15・attack-me round 2 の監査 C1）: この節の「用量の数字を渡す」は、round 1 の後の研究者の答え（長さの数は書かない・自分のデータと規則で地図を作り直す手順を渡す）で置き換わった。原稿は後者に従う。

- **誰に読ませるか**: 行動の記録（打鍵・書く過程・集中的な縦断の記録）から人ごとのモデルを考える研究者と、その計画を立てる方法論の研究者。
- **何を変えたいか**: 「書き手を見分けられる」ことを「人ごとのモデルが予測で得をする」ことの根拠に読まないための、用量の数字（記録の長さ × 差の大きさ × 差の種類ごとに、2 つの検定がどこで分かれるか）を渡す。人ごとのモデルの計画を、見分けの検定の結果だけで立てないようにする。
- **論文の種類**: 新しい手法の提案ではない。既存の 2 つの検定の検出力と偽陽性率の、事前登録したシミュレーションの地図（合成の土台 1 つと、実際のセッションの名札を混ぜた土台 1 つ）。

## 1. 条件（研究者の決まり）

- 登壇なし・著者の費用ゼロ（APC・投稿料・頁料が 0）。費用ゼロの OA は候補に入れる（判断 1・2026-12-15）。
- EMSE は 11-21 に別の論文を査読の手不足で査読せず不採択にした（memory）。BRM は ScholarOne（memory `reference_brm_scholarone`）。
- 論文 3 は TMLR に年明けに投稿する（判断 2）。同じ物差しの論文を同じ雑誌に並べない。

## 2. 母集団（列挙の出どころ）

（1 次の篩いの結果が戻ってから埋める）

出どころ:
- (a) 分野ごとの列挙: 行動の記録と心理学の方法論・打鍵と書く過程・教育データ／個人化とユーザーモデル・HCI・生体認証／機械学習の評価と統計のシミュレーションの方法論（2026-12-15 のサブエージェント 3 本・各 12 誌＋追加）。
- (b) 先行の掲載誌: [V559] Communications Biology・[V560] NeuroImage・[V582] arXiv・[V583] Zenodo（査読なし）。
- (c) 論文 3 の参考文献の掲載誌（`papers/per-person-learning/manuscript/references.bib` の journal 欄・21 誌）と、論文 3 の venue-fit の 11 誌（2026-11-25）。
- (d) 同じ種類の論文の掲載誌（2026-12-15 に OpenAlex で引いた、人ごとのモデルの標本の大きさ・検出力のシミュレーション）: Behavior Research Methods（Revol ら 2024）・Advances in Methods and Practices in Psychological Science（Zhang ら 2025）・Psychological Methods（Mansueto ら 2023）・British Journal of Mathematical and Statistical Psychology（Liu 2017）・Multivariate Behavioral Research（2018・2026）。

母集団は 41 誌（下の表の行）。取得はサブエージェント 3 本（curl・一部 Chrome）とメイン（Chrome で MBR・AMPPS・Psychological Methods・BJMSP、curl で BRM の "How to publish with us"）。保存した頁は scratchpad の `venue-a`・`venue-b`・`venue-c`・`venue-main`（repo の外）。サブエージェントの逐語は保存した頁と抜き打ちで 5 件照らし、5 件とも一致した。

## 3. 1 次の篩い（費用・登壇・記事種別）

登壇を条件にする誌は、取れた原文の中には無かった（TMLR の会議の枠は任意・JLA の会議論文の拡張は別枠）。

| 誌 | 費用（逐語） | 記事種別・範囲の要点 | 判定 |
|---|---|---|---|
| Behavior Research Methods（Springer） | "Authors can also choose to publish under the subscription publishing model (no APC charges apply)"（OA の APC は £2690） | "accepts original research articles, as well as tutorials" | 通る |
| Multivariate Behavioral Research（T&F） | "There are no submission fees, publication fees or page charges for this journal." | 通常の論文は 40 頁まで | 通る |
| Psychological Methods（APA） | "Submitting a manuscript for peer review is free of charge."・OA は任意の APC の枠（掲載料の文は無い） | 50 頁まで | 通る |
| British Journal of Mathematical and Statistical Psychology（Wiley/BPS） | "You may choose to publish under the terms of the journal's standard copyright agreement, or Open Access"（標準の契約の費用の文は無い） | "Papers should normally be no more than 5000 words" | 通る（費用は条件つき） |
| Advances in Methods and Practices in Psychological Science（SAGE） | "The article processing charge (APC) is $1500." | — | 外す（費用） |
| Journal of Educational Data Mining | "There are no article processing charges, submissions fees, or any other costs" | 種別・上限は取れた頁に無し | 通る |
| Journal of Learning Analytics | "does not charge authors submission or processing charges" | Research Paper に "Notes for Practice"（学習の改善との関係）が必須 | 外す（範囲: 学習の改善の問いでない） |
| Journal of Writing Research | "is diamond open access with no fees for authors or for readers." | 8,000 語まで | 通る |
| Reading and Writing（Springer） | 購読の枠（Open Choice は任意） | "processes, acquisition, and loss of reading and writing skills" | 外す（範囲） |
| Int. J. of AI in Education（Springer） | Open Choice の共通文だけ | "the application of AI to education" | 外す（範囲） |
| Computers in Human Behavior（Elsevier） | OA の節が取れず | "psychological perspective"・種別に研究報告 | 未照合 |
| Journal of Writing Analytics | 接続できず | — | 未照合 |
| IEEE Trans. Learning Technologies | 本文の抽出に失敗 | — | 未照合 |
| User Modeling and User-Adapted Interaction（Springer） | Hybrid・購読の枠の費用の文は取れず | "mainly publishes empirical research papers"・適応する系の範囲 | 通る（条件つき） |
| Int. J. Human-Computer Studies（Elsevier） | "Subscription: No publication fee charged to authors"（OA は USD 3,000） | "expected to focus on concrete solutions for concrete user audiences" | 外す（範囲） |
| Pattern Recognition Letters（Elsevier） | "Subscription: No publication fee charged to authors" | "concise summaries of methodological inventions and findings" | 外す（範囲: 手法の発明の短報） |
| IET Biometrics（Wiley） | "IET Biometrics is a Gold Open Access journal"・APC | — | 外す（費用） |
| ACM TiiS | 取れず（論文 3 の venue-fit〔2026-11-25〕では ACM Open で APC $1300〜1800） | — | 外す（費用・前回の照合） |
| IMWUT・TOCHI（ACM）・Interacting with Computers（OUP）・Behaviour & Information Technology（T&F）・IEEE TAC・IEEE THMS・IEEE TBIOM | bot 対策で取れず・未試行 | — | 未照合（7 誌） |
| TMLR | "TMLR imposes no fees or payments to authors" | 任意の長さ・公開の二重盲 | 外す（基準 G: 論文 3 が年明けに投稿。規程 "There should not be any reuse of written text, figures or results between the submitted paper and any paper which has been ... submitted in parallel"） |
| Machine Learning（Springer） | "The journal does not charge a submission fee or publication fee." | "MLJ Contribution Information Sheet" で機械学習の文献への貢献を問う | 通る |
| Statistics and Computing（Springer） | 同上の文 | 範囲の頁は未取得 | 通る |
| Journal of Machine Learning Research | "There are no publication fees" | "does not publish applications of machine learning to other domains" | 外す（範囲） |
| Data Mining and Knowledge Discovery（Springer） | 費用の文は取れず | Regular Papers は新しい手法の研究の空白を問う | 外す（種別） |
| Int. J. Data Science and Analytics（Springer） | 費用の文は取れず | "Original research involving new theories, methods, and technologies" | 外す（種別） |
| Journal of Data Science | "there are no Article Processing Charges." | "statistical methods that are motivated by real-world applications" | 通る |
| Pattern Recognition・J. Stat. Comput. Simul.・Comm. Stat. Simul. Comput.・Stat・Royal Society Open Science | 403 で取れず | — | 未照合（5 誌） |
| Communications Biology・NeuroImage（先行 [V559][V560] の掲載誌） | 費用を調べていない | 神経科学の誌で、打鍵の記録の読者がいない | 外す（範囲・目的の読者でない） |

未照合は 15 誌（CHB・JWA・IEEE TLT・HCI と生体認証の 7 誌・統計と PR の 5 誌）。原文が取れていないので、通るとも外すとも書かない。第 5 節の推奨は、原文を取れた誌の中での判定である。推奨の誌で不採択になり次の誌を選ぶときに、この 15 誌を取り直す（ACM・OUP・T&F の bot 対策は研究者の Chrome で通してもらう）。

## 4. 2 次の判定の基準（当てる前に書く・2026-12-15）

残った雑誌ごとに、Aims & Scope の全文と最近の論文 5〜10 本（無料で読める版だけ）を読み、次の基準を当てる。

- **A 範囲**: Aims & Scope の文が、既存の検定の検出力のシミュレーション（新しい手法でない方法論の研究）を受けるか。逐語で引く。
- **B 読者**: 第 0 節の読者（行動の記録から人ごとのモデルを考える研究者・その計画の方法論の研究者）が読む雑誌か。先行（第 2 節の (b)(d)）が載っているか。
- **C 同じ種類の論文**: 最近の論文に、合成の検出力・標本の大きさの地図、事前登録したシミュレーション、識別と予測の比べのどれかが載っているか（題と、無料の版で読んだ範囲を書く）。
- **D 分量と補足資料**: 本文の上限・補足資料の置き場と査読の扱い。地図の全セルを補足に出せるか。
- **E 事前登録と再現**: 事前登録・コードとデータの公開の扱い（求める・勧める・言及なし）。
- **F 査読の期間**: 公表されている受付から初回判定までの日数（あれば）。
- **G 重なり**: 同じ研究者の別の論文（論文 3〔TMLR に年明け投稿〕・照合の論文〔JEDM に投稿〕）と同じ雑誌でないか。同じなら切り分けと読まれる危険を書く。
- **H 二重盲**: 二重盲なら、論文 3 を第三者として引けるか（プレプリントの扱い）。

推奨は、A〜C を満たす雑誌の中から、目的（第 0 節）に最も合う 1 誌を選ぶ。D〜H は次点との順を決めるときに使う。格や通りやすさは基準に入れない。

## 5. 2 次の判定

### 5.1 基準 C の件数（1 次を通った 12 誌・OpenAlex・2024〜2026 年の article）

題と抄録に「シミュレーション・検出力・標本の大きさ」の語（`"simulation study" OR "Monte Carlo" OR "power analysis" OR "statistical power" OR "sample size"`）と「人ごと・個人差」の語（`"person-specific" OR idiographic OR "individual differences" OR personalized OR personalization OR "N = 1" OR "single-subject"`）の両方を持つ論文の数。検索語は一般の語だけで、原稿の文と数値は入れていない。

| 誌 | 全数 | シミュレーションの語 | 両方 |
|---|---|---|---|
| Behavior Research Methods | 879 | 165 | 10（Revol ら 2024 を含む） |
| Psychological Methods | 366 | 153 | 15 |
| Multivariate Behavioral Research | 226 | 86 | 9 |
| BJMSP | 135 | 79 | 6 |
| Statistics and Computing | 665 | 295 | 4（題はどれも計算の手法で人ごとのモデルではない） |
| TMLR | 4,095 | 86 | 1 |
| Journal of Data Science | 142 | 27 | 0 |
| Machine Learning | 694 | 27 | 0 |
| UMUAI | 64 | 2 | 0 |
| Journal of Writing Research | 54 | 0 | 0 |
| JEDM | 28 | 0 | 0 |
| JLA | 105 | 0 | 0 |

心理の方法論の 4 誌のほかは、同じ種類の論文が 0〜1 本（Statistics and Computing の 4 本は題で見て別の種類）。基準 C を満たさないので、この 8 誌は深い読みに進めない。JoWR と JEDM は読者（打鍵と書く過程）が近いが、合成の検出力の論文が 2024〜2026 年に 0 本で、JEDM は照合の論文の投稿先でもある（基準 G）。

### 5.2 4 誌の Aims & Scope（全文・逐語）

- **BRM**（Springer の Aims and scope の頁の全文。2 文だけ）: "Behavior Research Methods publishes articles concerned with the methods, techniques, and instrumentation of research in experimental psychology. The journal focuses particularly on the use of computer technology in psychological research."
- **MBR**（T&F の About の頁）: "It is a journal devoted to the dissemination, evaluation, and application of quantitative methods to the behavioral sciences. It aims to publish articles intended to cater to a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work." 種別: "Regular contributions are research articles that advance or evaluate current quantitative methods. They are judged by their accessibility to a wide audience, potential to change the field, and innovativeness. Regardless of content, they are to include a numerical analysis to showcase the relevance of their contribution."（ほかに Software contributions・Tutorials・Reviews・Quantitative applications）
- **Psychological Methods**（APA の誌の頁）: "Psychological Methods® is devoted to the development and dissemination of methods for collecting, analyzing, understanding, and interpreting psychological data. Its purpose is the dissemination of innovations in research design, measurement, methodology, and quantitative and qualitative analysis to the psychological community"
- **BJMSP**（Author Guidelines の AIMS AND SCOPE）: "publishes articles relating to areas of psychology which have a greater mathematical or statistical aspect of their argument than is usually acceptable to other journals" ... "New models for psychological processes, new approaches to existing data, critiques of existing models and improved algorithms for estimating the parameters of a model are examples of articles which may be favoured."

### 5.3 最近の論文（無料の版・サブエージェント 2 本が本文を読んだ）

| 誌 | 読んだ本数 | 本文の語数の中央値（見積もり） | 新しい手法なしの評価のシミュレーション | 事前登録 | 受付〜採録 |
|---|---|---|---|---|---|
| BRM | 6/6（出版社の版） | 約 9,200 | 純粋 1・一部 3（ほかは計画の道具 1〔Revol ら 2024〕・概念 1） | 0（2 本は "not preregistered" と明記） | 91・189・368 日（3 本） |
| MBR | 6/6（出版社の版 1・著者稿 2・プレプリント 3） | 約 11,500 | 2（ほかは新しい手法か計画の道具） | 0 | 印字なし |
| Psychological Methods | 5/6（出版社の版 1・プレプリント 4。1 本は画像で読めず） | 約 10,300 | 2（Mansueto ら 2023・事前登録した 1 本） | 1（OSF） | 320 日（1 本） |
| BJMSP | 1/6（ほかは画像か Cloudflare） | 1 本で約 9,200 | 一部 1 | 0 | 印字なし |

方法の細部の出し方はどの誌も同じ型だった: 設計と主の結果は本文、全条件の表・追加のシミュレーション・導出は付録か補足資料、コードは OSF・GitHub・GitLab。語数は pypdf の抽出で見積もり、図表の見出しを含むので数百語多め。

### 5.4 基準ごとの判定（A〜C で絞り、D〜H で順を決める）

| 基準 | BRM | MBR | Psychological Methods | BJMSP |
|---|---|---|---|---|
| A 範囲 | 合う（記録の方法と計算機を使う研究。打鍵の記録はその典型） | 合う（"evaluate current quantitative methods" を明記） | 条件つき（"innovations" を掲げる。評価だけの論文は 5 本中 2 本） | 合いにくい（新しいモデル・手法を好むと明記） |
| B 読者（第 0 節） | 行動の記録を使う研究者と方法論の研究者の両方。打鍵の記録の道具の論文が載る誌 | 量的な方法論の研究者が中心 | 方法論の研究者が中心 | 数理・統計の心理学者 |
| C 同じ種類の論文 | あり（Revol ら 2024 は 2 つの物差しで長さの推奨が分かれることを示した最も近い先行） | あり（集中的な縦断の評価のシミュレーション） | あり（Mansueto ら 2023） | あり（件数 6）だが読めたのは 1 本 |
| D 分量 | 上限の文は取れていない。最近の本文は中央値約 9,200 語・補足資料あり | 40 頁 | 50 頁 | 5,000 語（地図の論文には短い） |
| E 事前登録と再現 | Open Practices の節あり（"Open Practices" の要求の文面は投稿の前に取る） | Open Science Badges・Data Sharing Policy | Open science badges・TOP | データとコードの公開を期待 |
| F 期間 | 91〜368 日（3 本） | 不明 | 320 日（1 本） | 不明 |
| G 重なり | IME の論文（BR-Org-26-1306）が 2026-10-10 から査読中（12-15 に研究者の指摘で追記。規程上の制限は無い・判断 3 の追記） | なし | なし | なし |
| H 査読の形 | 取れていない（ScholarOne・memory） | 単盲・"one independent, anonymous expert" | 取れていない | 二重盲（著者情報を別頁に） |

## 6. 表と推奨

**推奨: Behavior Research Methods。次点: Multivariate Behavioral Research。**

推奨の理由:

1. 目的（第 0 節）に最も合う。読ませたいのは、行動の記録から人ごとのモデルを考える研究者とその計画の方法論の研究者で、BRM はこの両方が読む。Aims & Scope が記録の方法と計算機の使用を掲げ、打鍵の記録の道具や反応時間の計測の論文が載る（2025 年の "The keyboards are (still) all right in response time experiments" ほか）。
2. 最も近い先行（Revol ら 2024・[V636]）が BRM に載っている。この論文は、それが 1 人の中で示した「検出力と予測で長さの推奨が分かれる」を、人と人の間の見分けと共有のモデルに対する得に移し、打鍵の記録で用量の地図にする。読者と査読者に比べの相手がそのまま見える。
3. 費用は購読の枠で 0 と原文で確かめた。最近の本文は中央値で約 9,200 語で、全条件の表を補足資料に出す型が普通であり、地図の全セルを補足に置ける。

推奨の弱い所:

- 純粋な評価のシミュレーションは 6 本中 1 本（一部は 3 本）で、MBR ほど「評価」を明記していない。新しい手法を出さないことを、序論で「既存の 2 つの検定を記録の長さの上で比べる計画の情報」として位置づける必要がある。
- 本文の上限・査読の形・Open Practices の要求の文面は取れていない（投稿の前に ScholarOne の規程と Submission guidelines の全文で取る）。

次点を MBR にした理由: "evaluate current quantitative methods" を明記し、費用 0 も原文で確かめた。ただし読者は量的な方法論の研究者が中心で、打鍵の記録を使う研究者には届きにくい。"innovativeness" で判断するとも書く。Psychological Methods は "innovations" を掲げ、評価だけの論文が 5 本中 2 本で、MBR より目的から遠い。BJMSP は 5,000 語の上限と新しいモデルの重視で外す。

結論の 3 行（paper-write Step 0）:
- 種類: 既存の 2 つの検定の検出力と偽陽性率の事前登録したシミュレーション（BRM の original research article）。
- 読者: 行動の記録（打鍵・書く過程・集中的な縦断の記録）から人ごとのモデルを考える研究者と、その計画の方法論の研究者。
- 分量: 上限は未照合。最近の論文の中央値から本文 7,000〜9,000 語を目安にし、全条件の表・検証の手順・逸脱の詳細は補足資料へ（Step 5 で length-log に決める）。

## 7. 規程の残りの照合（2026-12-15・Step 2 のセッション）

`curl -sL -c/-b`（cookie つき・UA `Mozilla/5.0`）で `https://link.springer.com/journal/13428/submission-guidelines` を取得した（2026-12-15 12:30 JST・HTTP 200・HTML 286,113 バイト・SHA-256 fdc692ee…）。HTML をテキストにして逐語で照らした。写しは会話の scratchpad（repo の外）。

| 項目 | 今の頁の逐語（あれば） | 判定 |
|---|---|---|
| 記事種別 | "Behavior Research  Methods accepts original research articles, as well as tutorials." | 10 月の記録と同じ |
| 投稿の場 | "Manuscripts are to be submitted electronically via ScholarOne" | 同じ（memory `reference_brm_scholarone`） |
| 本文の上限 | 語数・頁の上限の文は無い（原文を取れたうえで該当の文が無い） | 規定なし |
| 要旨 | "There must be an abstract of no more than 250 words." | 同じ |
| 査読の形 | 単盲・二重盲の明記は無い。データの節に "If the journal that you're submitting to uses double-blind peer review ..." という共通の条件文があるだけ。"The title page must include the authors' names and affiliations ..." | 規定なし（タイトル頁に著者名を求めるので二重盲ではないと読める。読みで、確かめていない。IME の論文の decisions.md〔1937 行〕も同じ読み） |
| Open Practices | "All submitted manuscripts must include an Open Practices Statement immediately prior to the References section of the paper." 例文 "Stimuli, validation data and analysis code are available at (url ...). Validation study 1 was preregistered (url for the preregistration)." | 同じ。事前登録したと書くなら URL を載せる形 |
| TOP | "the journal follows the Open Science Initiative's Level 2 Transparency and Openness Guidelines. This means that all relevant information must be placed in a trusted repository." | 同じ |
| データの方針 | "This journal operates a type 4 research data policy." | 同じ |
| Declarations | "All manuscripts must contain the following sections under the heading 'Declarations'. If any of the sections are not relevant to your manuscript, please include the heading and write 'Not applicable' for that section." 見出しは Funding / Conflicts of interest/Competing interests / Ethics approval / Consent to participate / Consent for publication / Availability of data and materials / Code availability / Authors' contributions | 同じ |
| 投稿時の確認 | "(d) the manuscript includes appropriate measures of variability, effect size, and (when relevant) statistical power." | 新しく記録（この論文は検出の区間と MCSE を本文に置くので合う） |
| 補足資料 | 頁に "supplementary" の語は 1 回だけ（データの節の共通の文）。補足資料の置き場・査読者の義務・分量の扱いの文は無い | 規定なし（IME の論文は ScholarOne で本文と補足を別のファイルで出した。判断 236 の記録） |
| 統計の指針 | "It is important to address the issue of statistical power." ・ "Statistically significant findings are not a prerequisite for publication" | 新しく記録（序論と考察で引ける） |

結論: 10 月に取った記録（IME の論文の判断 147 の追記・2026-10-04）と今の頁で、変わった所は見つからなかった。本文の上限は規定なしなので、分量は最近の論文の中央値（約 9,200 語）を目安にし、本文 7,000〜9,000 語の予算を `length-log.md` に書く。補足資料は本文と別のファイルにし、本文だけで主張の評価が閉じるようにする（補足の査読の義務の規定が無いため）。
