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

（1 次の篩いの結果が戻ってから埋める）

出どころ:
- (a) 段 1 の論文の 41 誌（その venue-fit の第 2〜3 節・2026-12-15 に原文で費用を取った。行動の記録と心理学の方法論・打鍵と書く過程・教育データ・個人化とユーザーモデル・HCI・生体認証・機械学習の評価と統計のシミュレーション）。費用の逐語はそこから引き継ぐ（1 日前の取得）。
- (b) 論文 3 の旧版の 11 誌（11-25）。(a) とほぼ重なる。
- (c) 論文 3 の参考文献の掲載誌（`references.bib`・雑誌 21・会議 8）。(a) に無いもの: Psychometrika・JABES・Annals of Applied Statistics・Statistical Science・JASA・Canadian Journal of Statistics・Psychological Medicine・JMIR mHealth and uHealth・PLoS ONE・GigaScience・BMC Bioinformatics・IEEE TSAP・Digital Signal Processing・Annual Review of Statistics・JCGS。
- (d) 読者 (i)(ii) の側から 2026-12-16 に足した誌（費用ゼロの見込みのある順に、メインが挙げた）: DMLR・JAIR・Meta-Psychology・Journal of Behavioral Data Science・JEBS・CSDA・Statistical Analysis and Data Mining・ADAC・Journal of Classification・Stat・Personal and Ubiquitous Computing・Pervasive and Mobile Computing・Computers & Security・Computer Speech & Language・Information Sciences。
- (e) 同じ問いの論文が集まる誌（OpenAlex の group_by・第 5.1 節の式 C1 を全誌で引く）: OpenAlex の枠が戻った後に引き、(a)〜(d) に無い誌があれば足す。

## 3. 1 次の篩い（費用・登壇・記事種別）

（結果が戻ってから埋める）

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

（基準を当ててから埋める）

## 6. 表と推奨

（同上）

## 7. 段 1 の論文の判断への波及

（同上）
