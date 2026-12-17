# 投稿先の適合 v2（論文 3・厳密な判定のやり直し・paper-write Step 0）

作成: 2026-12-16（G-GEAR）。引き継ぎ `.steering/_handoff/next-session-paper3-venue-judgment.md`。手本は段 1 の論文の `venue-fit.md`（枝 `docs/per-person-power-paper`・2026-12-15）。
対象の版: 12-03 の版（本文 8,177 語・25 頁、付録 22 頁。TMLR の様式の `tmlr.tex` は 39 頁）。数値はこの版から変えない。
規程は原文から逐語で取る。WebFetch の要約・第三者の転写で得た文には「未照合」と付ける。保存した原文は scratchpad の `venue3/`（repo の外・消えうる）。

旧版（`venue-fit.md`・11-25、12-03 に当て直し）の弱い所（引き継ぎの 1〜5）: 母集団 11 誌の出どころが無い・順を決める基準を当てる前に書いていない・同じ種類の論文の数を数えていない・読者の揺れ・他の論文との重なりを一緒に見ていない。この版はそれを順に埋める。

## 0. 目的（格や通りやすさより先に）

- **持ち帰りの 1 文**: 行動の記録の本人ごとの系列モデルで、同じ構造の共有モデルに勝つ得の大半は比べの弱さから来ており、他の人で選んだ強い共有モデルの前では 30 倍以上縮み、本人の 1 次マルコフ連鎖にはすべての書き手で負ける。本人ごとのモデルの得を言う前に、この 2 つと比べる。
- **誰に読ませるか**: 行動の記録（打鍵・端末の操作・センサー・経験抽出法の記録・学習の記録）から本人ごとのモデルを作り、共有モデルとの比べで「個人化は効く」と報告する研究者と、その報告を査読し採否を決める人。分野は一つに定まらない（機械学習の個人化・ユビキタスと情動の計算・学習の分析・心理学の個人内のモデル・打鍵と書く過程）。原稿の参考文献の掲載誌もこの散らばりを映している（統計 9・心理と精神医学 3・ユビキタスと情動とモバイル健康 4・教育 3・音声と信号 3・ほか。`references.bib` の journal と booktitle 欄・2026-12-16 に数えた）。
- **何を変えたいか**: 同じ構造の共有モデルに勝つことを個人化の根拠として読まない。本人の 1 次マルコフ連鎖と、他の人で選んだ強い共有モデルを並べる。残った差には、その手順で見分けられる限界を添える。
- **論文の種類**: 新しい手法の提案ではない（原稿 "assembled from established parts"）。評価の作法についての実証の研究で、公開の打鍵の記録 1 つ（＋境界の例 1 つ）で、事後を含む探索として、比べを強くすると得が消えることを示す。種類の名で言えば「比べ方の点検（reality check）」と「注意を促す否定寄りの知見」。
- **問いの本体はどの読者のものか（引き継ぎの 4）**: 問いは「本人ごとのモデルの評価の作法」で、手法の読者（系列モデルを行動に当てる人）と応用の読者（個人化を報告する人）の両方にまたがる。ここでは読者の候補を 2 つの共同体に絞ってから基準 B・C で決める。
  - (i) 機械学習の評価の読者（個人化・ベースラインの強さ・再現の報告）。
  - (ii) 行動科学の量的な方法論の読者（本人ごとと全体のモデル・個人内の系列モデル・HMM を行動に当てる人）。原稿の関連研究（Aalbers 2023・Leenaerts 2024・Aarts と Haslbeck 2025・Altman 2007）はこちらの文献である。
- **誌を替えても残る弱さ**（判断 2 の 1〜3）: 答えが「分からない」・実質 1 データ・事後の解析。だから、新しさや大きな効果より「主張と根拠の一致」や「控えめな貢献」を受け入れると明言する誌が合う（基準 D）。

## 1. 条件（研究者の決まり・記録）

- 登壇なし・著者の費用ゼロ（APC・投稿料・頁料が 0）。購読の枠で 0 の誌と、ダイヤモンド OA の誌は候補に入れる。APC のある OA は選ばない（memory `feedback_venue_no_talk_zero_cost`）。有料の DB・有料の本文は使わない。
- これまでの経験: UMUAI は 2026-11-25 に査読に回さず不採録（"lack sufficient depth"・コメントなし・判断 1）。別の論文（P321）は EMSE で 11-21 に査読の手不足で査読されず不採択（memory）。
- 同じ研究者の他の論文の投稿先（基準 G で使う）: IME の論文は BRM で審査中（BR-Org-26-1306・10-10 投稿・12-16 時点で受付と補足の受領の 3 通だけ）。段 1 の論文は BRM を予定（段 1 の venue-fit の推奨・次点は MBR・TMLR は論文 3 との重なりで外した）。照合の論文は JEDM に投稿（memory 12-15）。P321 は EMSE で不採択の後。
- 論文 3 の投稿先を変えると、段 1 の論文の判断（その基準 G）も動く。両方を一緒に見る（第 7 節）。

## 2. 母集団（列挙の出どころ）

母集団は (a) 41 誌 ＋ (c) の新しい 15 誌 ＋ (d) の 14 誌（(d) の Stat は (a) と重なる）で、計 70 誌（第 3 節）。サブエージェントには (a) の未照合の 5 誌（IwC・BIT・IEEE TAC・THMS・Pattern Recognition）と (c) の Psychometrika・JABES も一緒に渡した。(e) は OpenAlex の枠が戻った後に足す。

出どころ:
- (a) 段 1 の論文の 41 誌（その venue-fit の第 2〜3 節・2026-12-15 に原文で費用を取った。行動の記録と心理学の方法論・打鍵と書く過程・教育データ・個人化とユーザーモデル・HCI・生体認証・機械学習の評価と統計のシミュレーション）。費用の逐語はそこから引き継ぐ（1 日前の取得）。
- (b) 論文 3 の旧版の 11 誌（11-25）。(a) とほぼ重なる。
- (c) 論文 3 の参考文献の掲載誌（`references.bib`・雑誌 21・会議 8）。(a) に無いもの: Psychometrika・JABES・Annals of Applied Statistics・Statistical Science・JASA・Canadian Journal of Statistics・Psychological Medicine・JMIR mHealth and uHealth・PLoS ONE・GigaScience・BMC Bioinformatics・IEEE TSAP・Digital Signal Processing・Annual Review of Statistics・JCGS。
- (d) 読者 (i)(ii) の側から 2026-12-16 に足した誌（費用ゼロの見込みのある順に、メインが挙げた）: DMLR・JAIR・Meta-Psychology・Journal of Behavioral Data Science・JEBS・CSDA・Statistical Analysis and Data Mining・ADAC・Journal of Classification・Stat・Personal and Ubiquitous Computing・Pervasive and Mobile Computing・Computers & Security・Computer Speech & Language・Information Sciences。
- (e) 同じ問いの論文が集まる誌（OpenAlex の group_by・第 5.1 節の式 C1 を全誌で引く）: OpenAlex の枠が戻った後に引き、(a)〜(d) に無い誌があれば足す。

## 3. 1 次の篩い（費用・登壇・記事種別）

取得: (a) の 41 誌は段 1 の venue-fit の第 3 節の逐語を引き継ぐ（12-15 取得）。(d) の 24 誌は 2026-12-16 にサブエージェント 2 本（general-purpose・sonnet・curl で原文を保存）が取り、メインが判定に使う逐語 19 件を保存した原文に grep で当て、19 件とも在った。TMLR と Machine Learning はメインが curl で取り直した（12-16 00:25〜）。保存先は scratchpad の `venue3/a1`・`a2`・`main`。
登壇を条件にする誌は、取れた原文の中には無かった。

### 3.1 (a) から引き継ぐ判定（段 1 の venue-fit の表）

- 通る: TMLR・Machine Learning・Statistics and Computing・Journal of Data Science・BRM・MBR・Psychological Methods・BJMSP（費用は条件つき）・JEDM・Journal of Writing Research。
- 論文 3 の事情で外す: UMUAI（11-25 に不採録・判断 1）。
- 外す（費用）: AMPPS・IET Biometrics・ACM TiiS（と ACM の誌）。外す（範囲・種別）: JLA・Reading and Writing・IJAIED・IJHCS・Pattern Recognition Letters・JMLR（"does not publish applications of machine learning to other domains"）・DMKD・IJDSA・Communications Biology・NeuroImage。
- 未照合（原文が取れていない）: Computers in Human Behavior・JWA・IEEE TLT・IMWUT・TOCHI・Interacting with Computers・Behaviour & Information Technology・IEEE TAC・IEEE TBIOM・Pattern Recognition・JSCS・Comm. Stat. Simul. Comput.・Stat・Royal Society Open Science。

### 3.2 (c)(d) の新しい誌（2026-12-16 取得）

| 誌 | 費用（逐語） | 記事種別・範囲の要点 | 査読 | 判定 |
|---|---|---|---|---|
| DMLR | "DMLR also does not require any fees or payments from authors, reviewers, action editors, or editors-in-chief." | 頁の上限なし。範囲に "Experimental design, registered experiments, methodology of empirical evaluations" ・ "Systematic analyses of existing systems on novel datasets or benchmarks that yield important new insight." ただし "Submissions should primarily emphasize the data-related aspects of machine learning research" | "single-blind review process with open reviewing" ・ "Submissions will be public on OpenReview only when they are accepted" | 通る（範囲は条件つき: データの側の論文として言えるか） |
| JAIR | "no publication fees are charged to authors" | 上限の数なし（"We encourage authors to be concise"）。"Papers should report on what was learned in doing the work, rather than merely what was done." ・ "articles with little similarity in content or structure to published JAIR articles have a high chance of rejection without review" | 査読者は匿名・著者の匿名は記述なし（語の検索: anonym・blind・double・single） | 通る |
| Meta-Psychology | "Meta-Psychology is a completely free Open Access journal. There is no fee for publishing" | "Novelty is not considered a criterium, and we welcome studies with null results or negative findings." ・ 隣の分野も受けるが "it is always important that authors are able to explain why their work is important for psychological science." ・ 公開のデータとコードが必須・統計の再現を誌が行う | "open non-anonymous peer review" ・ "There is no blinding of either authors or reviewers." ・ プレプリント必須 | 通る（範囲は条件つき: 心理学の科学にとっての意味を言えるか） |
| Journal of Behavioral Data Science | "There are NO submission fees or page charges for this journal in the electric format."（LaTeX への変換・重い校閲だけ有料で任意。最終稿は LaTeX） | 節: Theory and Methods・Application and Case Studies・Tutorials ほか。"should ideally not exceed 20 single-spaced pages"（長短は内容しだい） | "open review process"（匿名かは記述なし） | 通る |
| Psychometrika（CUP） | 全 OA で APC。資金の無い著者は採録の後に減免を申請できる（"can request a discount or full waiver of their APC"） | 優先が低い種類として "Manuscripts with a focus on illustration or comparison of existing psychometric tools using simulated or real data" | 二重盲 | 外す（範囲: 既存の道具の比べは優先が低いと明言。費用も採録後の申請しだい） |
| JABES（Springer） | 購読の枠で "no APC charges apply" | 農学・生物・環境の統計。"does not normally publish papers that have a primary focus on human genetics, human health" ・ 25 頁を超えると査読なしで返す | 二重盲 | 外す（範囲） |
| ADAC（Springer） | 購読の枠で "no APC charges apply" | "research and applications concerning the extraction of knowable aspects from whatever types of data" ・ 応用を強く勧める | 二重盲 | 通る（範囲は広い） |
| Journal of Classification（Springer） | 購読の枠で "no APC charges apply" | 分類（教師あり・なし）の誌。50 頁まで | 二重盲 | 外す（範囲: 分類の論文でない） |
| Personal and Ubiquitous Computing（Springer） | 購読の枠で "no APC charges apply" | "all articles should have a strong human-centred, user and/or design perspective" ・ "Articles not in scope will be desk-rejected by the Editor in Chief." | 記述なし | 外す（範囲） |
| IEEE THMS | 従来の枠は OA 料なし。ただし "A mandatory overlength page charge of $220 is required for each page in excess of ... the maximum 10 pages for a regular paper" | 人と機械の系 | 単盲 | 外す（費用: 本文 25 頁の論文は 10 頁に入らない） |
| Interacting with Computers（OUP） | 未照合（WebFetch の要約だけ） | 未照合 | 未照合 | 未照合 |
| AOAS・JEBS・CSDA・SAM・CJS・Stat・Pervasive and Mobile Computing・IEEE TAC・Computers & Security・Computer Speech & Language・Pattern Recognition・Information Sciences・BIT | 取れず（IMS の bot 検査・SAGE・Wiley・Elsevier・T&F の 403・IEEE の JavaScript だけの頁） | — | — | 未照合 |
| 参考文献の誌のうち PLoS ONE・GigaScience・JMIR mHealth・BMC Bioinformatics | 原文を取っていない（全 OA の誌で APC があると知られる） | — | — | 未照合（費用の条件で外れる見込み。取りには行かない） |
| 参考文献の誌のうち Statistical Science・Annual Review of Statistics・JASA・JCGS・Psychological Medicine・IEEE TSAP・Digital Signal Processing | 取っていない | 総説・新しい統計手法・臨床・信号処理の誌で、第 0 節の種類（評価の作法の実証）を載せる誌として挙げる理由が無い | — | 未照合（範囲の見込みで取りに行かない） |

### 3.3 1 次を通った誌と、未照合の扱い

- 通った 15 誌: TMLR・Machine Learning・DMLR・JAIR・Statistics and Computing・Journal of Data Science・ADAC・BRM・MBR・Psychological Methods・BJMSP・Meta-Psychology・Journal of Behavioral Data Science・JEDM・Journal of Writing Research。
- 未照合の誌の扱い（当てる前に決めた）: 基準 C の数は未照合の誌にも引く。C1 の数が 1 次を通った誌の上位 5 誌に入る未照合の誌だけ、Chrome で原文を取りに行く（bot 対策は研究者に通してもらう）。それ以外は段 1 の論文と同じく、通るとも外すとも書かない。

## 4. 2 次の判定の基準（当てる前に書く・2026-12-16）

残った誌ごとに次の基準を当てる。逐語で引けないものは「未照合」。

- **A 範囲**: Aims & Scope の文が、既存の手法の比べ方を実データで点検する評価の研究（新しい手法なし）を受けるか。逐語で引く。
- **B 読者**: 第 0 節の読者 (i) か (ii) が読む誌か。原稿の参考文献や同じ問いの先行（第 5.1 節の C1 の当たり）が載っているか。
- **C 同じ種類の論文の数**（OpenAlex・2022〜2026 年・type article・題と抄録。検索語は一般の語だけで、原稿の文と数値は入れない）:
  - C1（同じ問い）: 本人ごとの語 `("personalized" OR "personalised" OR "person-specific" OR "individualized" OR "idiographic" OR "user-specific" OR "subject-specific" OR "per-user")` かつ 比べの語 `("pooled" OR "population model" OR "general model" OR "generic model" OR "shared model" OR "nomothetic" OR "one-size-fits-all")`。
  - C2（同じ手法の読者）: `("hidden Markov" OR "Markov chain")` かつ 行動の記録の語 `("keystroke" OR "typing" OR "log data" OR "clickstream" OR "behavioral sequence" OR "behavioural sequence" OR "intensive longitudinal" OR "experience sampling" OR "ecological momentary")`。
  - 数のほかに、C1 の当たりの題を読み、本当に「本人ごとと共有の比べ」の論文かを数え直す（語の一致だけで数えない）。
  - 2022〜2026 年としたのは、段 1 の論文（2024〜2026 年）より 1 本あたりの当たりが少ないと見込んだため（当てる前に決めた）。
- **D 優先の明言**: 新しさや効果の大きさより正しさを優先する、控えめな貢献・否定の結果・再現や点検の研究を受ける、と原文で明言しているか（逐語）。判断 2 の弱さが誌を替えても残るため。
- **E 査読の形と公開**: 単盲・二重盲・公開の査読。公開の場合、不採録の記録も公開に残るか。
- **F 分量**: 本文の上限と付録・補足の扱い（本文 8,177 語と付録 22 頁が収まるか、縮めが要るか）。
- **G 重なり**: 同じ研究者の他の論文（IME＝BRM 審査中・段 1＝BRM 予定・照合＝JEDM）と同じ誌でないか。同じなら切り分けと読まれる危険と、段 1 の論文の判断がどう動くかを書く。
- **H 期間**: 公表されている受付から初回判定までの日数（あれば）と、受付の時期（TMLR の年末の休みなど）。
- **I desk reject の文**: 査読に回さない理由として原文が挙げる文（範囲の外・査読者の専門の不足・新しさ）。UMUAI の "lack sufficient depth" に当たる文があるか。

推奨は、A〜D を満たす誌の中から、目的（第 0 節）に最も合う 1 誌を選ぶ。E〜I は次点との順を決めるときと、研究者に伝える注意に使う。格や通りやすさは基準に入れない。

## 5. 2 次の判定

### 5.1 基準 C（OpenAlex・2026-12-17 11:4x JST・研究者の無料の鍵で取得）

出力は `venue-c/count_c.json`（鍵なしの枠は 12-16・12-17 とも同じ IP の共有で使い切られていた。経緯は `venue-c/run.log` の旧版と b8e94800）。
誌の照合: 36 誌のうち 35 誌は先頭の候補が正しい誌だった（名前と ISSN-L で確かめた）。DMLR は OpenAlex に source が無い（候補 0 件）ので、C は数えられない（「0 本」ではなく「未計数」）。

C1 の生の数と、題を読み直した数（「本人ごとの模型と共有の模型を比べる」論文か。題で決めきれないものは △）:

| 誌 | 状態 | 論文の総数 | C1 生 | 読み直し |
|---|---|---|---|---|
| TMLR | 通過 | 4,868 | 1 | 0（連合学習の大域の模型） |
| Machine Learning | 通過 | 1,052 | 1 | 0 |
| JAIR・Statistics and Computing・JDS・ADAC・Psychological Methods・BJMSP・JoWR | 通過 | — | 0 | 0 |
| BRM | 通過 | 1,417 | 3 | △1（本人内の臨床試験の検出力） |
| MBR | 通過 | 330 | 3 | 3（個人ごと・下位群・群の VAR を比べる subgrouping の 3 本） |
| Meta-Psychology | 通過 | 105 | 1 | 1（メディアの効果の個人差） |
| JBDS | 通過 | 46 | 1 | 0（打鍵の基準データ） |
| JEDM | 通過 | 47 | 1 | 0 |
| UMUAI | 参考 | 132 | 2 | 1（"One size does not fit all"） |
| IMWUT | 未照合 | 1,135 | 5 | 2（個人差の移り・後悔の予測） |
| IEEE TAC | 未照合 | 999 | 2 | 1（ECG の個人化） |
| TOCHI | 未照合 | 368 | 1 | 1（通知の好みの個人と全体） |
| CHB・IEEE TLT・IwC・BIT・Pattern Recognition・Information Sciences | 未照合 | — | 1〜4 | 0 |

C2 の読み直し（"Markov chain" は MCMC に、"typing" は語幹で "type" に当たり、生の数は雑音が多い）:
Psychological Methods 3（集中的縦断データの連続時間 HMM・多層 HMM の手引き・動的潜在クラス）、BRM 2（不十分な回答の HMM・家庭教師での flow の追跡）、Statistics and Computing 1（パネルの HMM）、ADAC 1、JEDM 1、IEEE TLT 1、CHB 1。TMLR・Machine Learning・JAIR は 0。

C1 の全体の group_by（4,281 本）の上位は Zenodo・Scientific Reports・医学誌で、本人ごとの医療の語に引かれている。この論文の読者の誌はまとまって出てこないので、(e) として母集団に足す誌は無い。

読み取れること:
- 同じ問いの論文が 2 本以上ある 1 次通過の誌は MBR だけ（個人ごとと群の模型の比べは、この誌で続いている系譜）。
- 同じ手法（行動の記録の HMM）の読者は Psychological Methods と BRM にいる。
- TMLR と機械学習の側の誌には、C1 も C2 も当たりが無い。TMLR の受理の基準（「その分野の研究者が学べることがある」）は満たせても、その「分野」の研究者が TMLR に居る証拠は C からは出ない。
- 未照合の誌で C1 の上位 5 に入るのは IMWUT（2）・IEEE TAC（1）・TOCHI（1）。第 3.3 節の規則どおり、これらは Chrome で原文を取る候補。ただし IMWUT・TOCHI は ACM の OA の費用、IEEE TAC は頁の費用を先に確かめる（費用で落ちれば原文の範囲は読まない）。

### 5.2 A・B・D〜I（C の上位と TMLR・2026-12-17 に Chrome で原文を読んだ）

curl で UA を装う取得は止められたので（memory「Chrome for unfetchable papers」）、MBR・Psychological Methods・Meta-Psychology は Chrome で開き、本文から逐語を切り出した。TMLR は 12-16 に curl で取った原文（scratchpad `venue3/main`）を使う。

**MBR**（T&F の About と Instructions）
- A: "devoted to the dissemination, evaluation, and application of quantitative methods to the behavioral sciences" ・ Regular contributions は "research articles that advance or evaluate current quantitative methods"。
- B: "a wide audience of quantitative methodologists and substantive researchers who wish to use advanced methods in their work"。C1 の 3 本（個人・下位群・群の模型の比べ）がこの誌の系譜。
- D: 満たさない。Regular は "judged by their accessibility to a wide audience, potential to change the field, and innovativeness" と、新しさを判定の基準に挙げている。
- E: "single anonymous peer reviewed by one independent, anonymous expert"。
- F: "no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions"・"double-spaced"・抄録 200 語・"Additional materials may be submitted as supplementary materials"・"must include a numerical example and software code to replicate the results reported"。本文 8,177 語は二重の行間で 40 頁を超える見込みで、縮めが要る（付録は補足へ）。
- 費用: 購読の経路は 0（OA は "Open Select" で APC を払う選択肢。選ばない）。
- G: 段 1 の論文の次点。IME・照合とは重ならない。
- I: 原文に desk reject の理由を並べた文は無い（Instructions の全文で "reject" を検索して 0 件）。

**Psychological Methods**（APA の誌のページと Submission guidelines）
- A: "solicits original theoretical, quantitative, empirical, and methodological articles" ・ "The journal welcomes submissions that show the relevance to psychology of procedures developed in other fields."
- B: C2 の 3 本（集中的縦断データの HMM）が読者の証拠。C1 は 0。
- D: 明言は無い。判定の基準は "relevance to understanding psychological data, methodological correctness, and accessibility to a wide audience" で、新しさは挙げていない（一方で目的の文に "dissemination of innovations" がある）。
- E: "Masked reviews are optional"。
- F: "should generally not exceed 50 double-spaced pages ... including references, tables, figures, and appendixes"。
- I: "articles of interest to only a single subdiscipline of psychology may typically be more appropriate for a journal devoted to that specialty unless they make an exceptional contribution"。打鍵と書くことの研究と読まれると、これに当たる危険がある。
- 費用: 購読の経路は 0（OA は任意）。G: 重なりなし。

**Meta-Psychology**（LnuOpen の About）
- A: "publishes theoretical and empirical contributions that advance psychology as a science through critical discourse related to individual articles, research lines, research areas, or psychological science as a field" ・ "Meta-Psychology welcomes contributions from neighboring fields"。
- D: 満たす。"Novelty is not considered a criterium, and we welcome studies with null results or negative findings. However, every manuscript should make a unique contribution"。
- B: 弱い。C1 は 1 本（105 本中）、C2 は 0。
- E: AE の選別の後に "traditional review by a minimum of two expert peers"。加えて "Manuscripts are also posted on social media in a round of open peer review"。査読の経過は "Peer-review Report" として DOI つきで公表される。投稿中の原稿が公開になる（12-03 に TMLR で論点になった「不採録の記録が公開に残る」とは形が違うが、投稿の事実は公開になる）。
- 費用: ダイヤモンド OA（0）。G: 重なりなし。

**TMLR**（12-16 の原文）
- A・D: 満たす（"accounts of applications of existing techniques that shed light on the strengths and weaknesses of the methods"・関心の基準は「その分野の研究者が学べることがある」と示せば満たす）。
- B・C: 満たさない。C1・C2 とも 0。
- I: "TMLR having insufficient reviewer expertise to adequately handle" が desk reject の理由にある。B・C が 0 であることと合わせると、この文に当たる危険がいちばん大きい。
- H: 新規の受付は 2027-01-04 から。

### 5.3 MBR の Instructions for Authors を様式のために全文で読み直した（2026-12-17・Chrome・判断 14）

5.2 は範囲と判定の基準を読むための抜き出しだった。様式へ移す前に、同じページの全文（約 28,000 字）を `javascript_tool` で取り、様式に関わる文を逐語で切り出した。

- 並び（Quantitative methods articles, tutorials, reviews）: "title page; abstract; keywords; main text introduction, methods, results, discussion; acknowledgments; declaration of interest statement; references; appendices (as appropriate); table(s) with caption(s) (on individual pages); figures; figure captions (as a list)"。
- 分量: "Should be no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions" と "Are limited to 40 pages including abstract, tables, references, and figure or table captions"。図そのものは数える物に挙がっていない。下の "Figures should be saved separately from the text" と合わせ、図は別のファイルにする（安全側に、図の 4 頁を足しても 41 頁で、本文側 37 頁は図なしで 40 頁の内）。
- 抄録と鍵語: "Should contain an unstructured abstract of 200 words. Should contain any number of keywords."
- 補足と数値の例: "Additional materials may be submitted as supplementary materials"・"Quantitative method articles must include a numerical example and software code to replicate the results reported"。
- 提出するファイル: "Title page including (a) author details, (b) funding details. (c) disclosure statement, and (d) data availability statement" と "Main document suitable for blind review, i.e., excluding a) to d) above, but including title and an abstract of 200 words." と "(optional) Supplemental online material"。査読は単盲（5.2 の E）でも、本文のファイルは匿名にする。引き継ぎの「匿名化は要らない」はここで改めた。
- 書式: "LaTex users may consider using the LaTeX class/package “apa6”"・"double-spaced, with one-inch margins on all sides, and all pages should be numbered consecutively. Text should appear in 12-point Times New Roman or other common 12-point font."・参照は "T&F standard APA reference style"。
- 記号: "Matrices should be boldface type, uppercase Greek or English letters"・"Vectors should be boldface type, lowercase"・"Scalar quantities should be italicized, non-boldface type"。
- 宣言: Funding details（無ければ無いと書く）・Disclosure statement（例文 "The authors report there are no competing interests to declare."）・"Declaration of generative AI use. Please include a statement disclosing whether and how generative AI has been used in the research and manuscript preparation process."・Data availability statement。
- 投稿の画面: "This journal uses Routledge's Submission Portal to manage the submission process."（ScholarOne ではない）。Crossref で剽窃の検査がある。
- プレプリント: "If you have shared an earlier version of your Author’s Original Manuscript on a preprint server, please be aware that anonymity cannot be guaranteed."（共有は禁じていない）。

## 6. 表と推奨

| 誌 | A 範囲 | B 読者 | C 同じ種類（C1/C2） | D 優先の明言 | E 査読 | F 分量 | G 重なり | I desk reject |
|---|---|---|---|---|---|---|---|---|
| MBR | 満たす（評価の論文を明記） | 強い | 3 / 0 | 満たさない（新しさが基準） | 単盲・1 人 | 40 頁（縮めが要る） | 段 1 の次点 | 文なし |
| Psychological Methods | 満たす | 中（HMM の読者） | 0 / 3 | 明言なし（基準は正しさと読者の広さ） | 選べる | 50 頁 | なし | 単一の下位分野の文 |
| Meta-Psychology | 満たす | 弱い | 1 / 0 | 満たす | 2 人以上＋公開の査読 | 未照合 | なし | 範囲の外・質 |
| TMLR | 満たす | 証拠なし | 0 / 0 | 満たす | 公開（OpenReview） | 様式で 39 頁 | なし | 査読者の専門の不足 |

第 4 節の規則（A〜D を満たす誌から選ぶ）をそのまま当てると、A〜D をすべて満たす誌は無い。
- D を満たすのは Meta-Psychology と TMLR で、どちらも B が弱いか証拠が無い。
- B・C が強いのは MBR と Psychological Methods で、どちらも D を明言していない。

規則で決まらないので、第 0 節の目的（本人ごとの模型を作る研究者とその査読者に、比べの相手の選び方を変えてもらう）に戻って順を決める。

- **推奨: MBR。** 同じ問い（個人の模型と群の模型の比べ）の論文が続いている唯一の誌で、範囲の文が「今ある手法を評価する論文」を名指しで受けている。弱さは D（新しさが判定の基準）で、判断 2 の弱さ（新しい手法が無い）はここで問われる。そのため序論で「比べの相手の選び方がこの分野の結論を変える」こと（"potential to change the field"）を前に出す必要がある。分量は 40 頁に縮め、付録は補足に移す。
- **次点: Psychological Methods。** 判定の基準に新しさが無く、HMM を集中的縦断データに使う読者がいる。危険は「単一の下位分野」の文で、打鍵の研究ではなく行動の記録一般の評価の問題として書く必要がある。
- Meta-Psychology は D が最も強いが、この論文の読者が居る証拠が薄い。投稿中の原稿が公開の査読に出る点も、研究者に確かめる必要がある。第 3 の候補として残す。
- **TMLR は推奨から外す。** 受理の基準は合うが、同じ種類の論文が 0 本で、desk reject の理由にある「査読者の専門の不足」に当たる危険が最も大きい。12-16 に研究者が持った疑いは、数で裏づけられた。

## 7. 段 1 の論文の判断への波及

- 段 1 の論文の推奨は BRM、次点は MBR（段 1 の venue-fit）。論文 3 を MBR に出しても段 1 の推奨とは重ならないが、段 1 が BRM で不採択になった場合の次点と重なる。
- 2 本が同じ誌に並ぶと、同じ研究の切り分けと読まれる危険がある。段 1 が次点に回る時期は論文 3 の審査より後になる見込みなので、そのときに段 1 の次点を Psychological Methods などに替える判断を、段 1 の側で改めて行う（今は決めない）。
- 論文 3 を Psychological Methods に出す場合、段 1 への波及は無い。
