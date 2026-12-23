# 投稿先の適合 v3（論文 3・MBR の desk reject の後・paper-write Step 0）

作成: 2026-12-23（G-GEAR）。きっかけは判断 30（MBR の desk reject・"not well suited to the MBR readership" ・ "a better outlet to consider may be a more specialized journal"）。研究者の指示は「一回具体的に調べて、かつ本当にそことの整合などが合うかなどを厳密にジャッジして」。
対象の版: MBR に出した版（`mbr.tex`・本文 43 頁（二重の行間）・補足 27 頁・図 4）。数値と主張は変えない。
規程は原文から逐語で取る。WebFetch の要約・第三者の転写は「未照合」。保存した原文は scratchpad の `venue4/`（repo の外・消えうる）。
手本と引き継ぎ: v2（`venue-fit-v2.md`）の第 0 節（目的）・第 1 節（条件）・第 3 節（1 次の篩い）・第 5.1 節（基準 C の式と数）。v2 の判定は消さない。

## 0. v2 から何が変わったか

- v2 の推奨（MBR）は、v2 の基準 B（読者）を「方法論の一般の読者が読むか」で当てていた。MBR の編集長は、範囲と読者が合わないこと、より専門の誌が合うことを理由に査読へ回さなかった。v2 の B は「読者の一部がこの問いを読む」ことは示したが、「誌の範囲がこの論文の主題を自分のものとして名指すか」は見ていなかった。
- 同じ形の外れを繰り返さないため、v3 では誌の範囲の文が論文の主題を名指すかを、独立した基準（B1）として当てる。
- 「主題」は論文を 1 段ずつ分けて書いておく（第 1 節）。当てる前に固定する。

## 1. 論文の主題（当てる前に固定・2026-12-23）

- 持ち帰りの 1 文（v2 第 0 節と同じ）: 行動の記録の本人ごとの系列モデルで、同じ構造の共有モデルに勝つ得の大半は比べの弱さから来ており、他の人で選んだ強い共有モデルの前では大きく縮み、本人の 1 次マルコフ連鎖にはすべての書き手で負ける。本人ごとのモデルの得を言う前に、この 2 つと比べる。
- 主題の 4 つの面（誌の範囲の文と照らす単位）:
  - T1 データ: 打鍵の記録（書く過程の記録・共同執筆の記録・プログラミングの記録）。公開データ 2 つ。
  - T2 手法: 行動の系列の確率モデル（HMM・マルコフ連鎖）。新しい手法は無い。
  - T3 問い: 本人ごと（個人化・idiographic）と共有（pooled・nomothetic）のモデルの比べ方・評価の作法。
  - T4 貢献の種類: 既存の手法の比べ方の点検（reality check）と、注意を促す否定寄りの知見。事後を含む探索。
- 読者（v2 第 0 節）: 行動の記録から本人ごとのモデルを作り、共有モデルとの比べで個人化を報告する研究者と、その査読者。

## 2. 条件（研究者の決まり）

- 登壇なし・著者の費用ゼロ（APC・投稿料・頁料が 0）。購読の枠で 0 の誌と、ダイヤモンド OA の誌は候補。APC のある OA は選ばない。有料の DB・有料の本文は使わない。
- これまで: UMUAI（11-25・"lack sufficient depth"）・MBR（12-23・範囲と読者）で査読に回らなかった。この 2 誌は外す。
- 同じ研究者の他の論文の投稿先（基準 G）: IME の論文＝BRM（審査中）・段 1 の論文＝BRM（12-19 投稿・BR-Org-26-1787）・照合の論文＝JEDM・P321＝JSS。

## 3. 母集団

v2 の 1 次を通った 15 誌から MBR を外した 14 誌と、v2 で未照合だった誌のうち主題（T1〜T3）に近い誌と、「専門の誌」の側から新しく足す誌。足す誌は当てる前にここに書く。

- (v2 の通過) TMLR・Machine Learning・DMLR・JAIR・Statistics and Computing・Journal of Data Science・ADAC・BRM・Psychological Methods・BJMSP・Meta-Psychology・Journal of Behavioral Data Science・JEDM・Journal of Writing Research。
- (v2 で未照合・主題に近い) Computers in Human Behavior・Journal of Writing Analytics・IEEE Transactions on Learning Technologies・IEEE Transactions on Affective Computing・IEEE Transactions on Biometrics, Behavior, and Identity Science・Interacting with Computers・Behaviour & Information Technology・Pervasive and Mobile Computing・Computers & Security・Journal of Educational and Behavioral Statistics。
- (新しく足す・専門の誌の側・2026-12-23 にメインが挙げた) 書く過程: Written Communication・Reading and Writing（v2 では範囲で外した。T1 の面で当て直す）。過程データと測定: Journal of Educational Measurement・Large-scale Assessments in Education・Behaviormetrika。行動の記録と学習: Journal of Learning Analytics（v2 では範囲で外した。T1〜T3 の面で当て直す）。人とコンピュータ: International Journal of Human-Computer Interaction・International Journal of Human-Computer Studies（v2 では範囲で外した。当て直す）。方法論の一般の誌の参考: Methodology（PsychOpen）。

## 4. 基準（当てる前に書く・2026-12-23）

各誌に順に当てる。逐語で引けないものは「未照合」。

- **S 費用と登壇**: 著者の費用が 0 か（逐語）。0 でなければここで外し、以下を当てない。
- **A 種類を受けるか**: 範囲・記事種別の文が、新しい手法なしで既存の手法の比べ方を実データで点検する研究（T4）を受けるか。逐語。拒む文（例: Psychometrika の「既存の道具の比べは優先が低い」・JMLR の「応用は載せない」）があれば外す。
- **B1 範囲が主題を名指すか（新）**: Aims & Scope の文が、T1〜T3 のどれを誌の対象として名指すか。逐語で引き、面ごとに「名指す／一般の語に含まれるだけ／無い」の 3 段で書く。T1 か T3 のどちらかを名指すことを通過の条件にする（T2 だけでは方法論の一般の誌と同じで、MBR の外れを繰り返す）。
- **B2 読者の証拠**: その誌の 2022〜2026 年の論文で、主題に近いものの数（OpenAlex・v2 の C1・C2 に C3 を足す）と、題を読み直した数。
  - C1（同じ問い）・C2（同じ手法の読者）は v2 第 4 節の式のまま。
  - C3（同じデータの読者・新）: `("keystroke" OR "keystroke logging" OR "keylogging" OR "typing behavior" OR "typing behaviour" OR "writing process" OR "writing processes")`。
  - 検索語は一般の語だけ。原稿の文と数値は入れない。
- **R 最近の近い論文を読む（paper-write Step 0）**: B1 を通った誌のうち上位の誌で、主題に近い最近の論文を 3〜10 本（無料で読める版だけ）読み、本文の長さ・節の並び・貢献の種類（新しい手法・新しい測定・反証・資源・再現・点検）を記録する。点検や否定寄りの知見の論文が載っているか。
- **D 優先の明言**: 新しさより正しさ、控えめな貢献・否定の結果・点検を受けると原文で明言しているか（逐語）。
- **E 査読に回さない理由の文**: 原文が desk reject の理由として挙げる文（範囲・新しさ・単一のデータ・応用の誌への誘導）。
- **F 分量**: 本文と補足の扱い。今の本文（二重の行間で 43 頁・約 7,500 語）が収まるか、縮めが要るか。
- **G 重なり**: 同じ研究者の他の論文の投稿先と同じか（BRM は 2 本が審査中）。同じなら、同じ誌に単著 3 本が並ぶ危険を書く。
- **H 査読の形と期間**: 単盲・二重盲・公開。受付から初回判定の日数（あれば）。

## 5. 決め方（当てる前に書く・2026-12-23）

1. S・A・B1 をすべて通る誌を候補にする。
2. 候補を B2 と R の証拠で並べる。数より、R で読んだ論文が T3 か T4 に当たるか（この誌がこの種類の論文を実際に載せているか）を重く見る。
3. 同じ順位なら E の危険が小さい方、次に D を明言する方、次に G の重なりが無い方を上に置く。
4. 推奨 1 誌と次点 1 誌を出し、それぞれについて「この論文をその誌の読者に向けて出すとき、何を書き直す必要があるか」（題・抄録・序論の枠・関連研究）を書く。書き直しが主張や数値を変えるなら、その誌は推奨しない。
5. S・A・B1 を通る誌が 1 つも無ければ、そう書き、B1 を T2 まで緩めた場合の候補を参考として別に並べる（推奨はしない）。

## 6. 1 次の篩い（S・A・B1）

取得（2026-12-23）: サブエージェント 2 本（general-purpose・sonnet・curl で原文を保存・scratchpad `venue4/a`・`venue4/b`）が 22 誌の頁を取り、判定に使う逐語 31 件をメインが保存した原文に grep で当てて 31 件とも在った（3 件は HTML の強調のタグで分かれていたので、文脈を出して確かめた）。curl が止められた誌（SAGE・Wiley・Elsevier・IEEE の Cloudflare・Incapsula・418）はメインが Chrome で（IEEE の 3 誌は IEEE Xplore の About。人間確認は出なかった）範囲の頁を開き、`innerText` から切り出した（Written Communication・JEM・Computers and Composition・CHB・IJHCS・Computers & Security・Pervasive and Mobile Computing・JSLW・IEEE TBIOM・IEEE TLT）。Psychological Methods は v2 の 12-17 の Chrome の原文を使う。

B1 の書き方: T1（打鍵の記録・書く過程の記録）か T3（本人ごとと共有の比べ）を「名指す」か、「一般の語に含まれるだけ」か、「無い」か。

| 誌 | S 費用 | A 種類 | B1 範囲の文（逐語の要所） | 判定 |
|---|---|---|---|---|
| **JoWR** | 0（"diamond open access with no fees for authors or for readers"） | 受ける（"Most papers published in JoWR report original research. We also welcome methods papers and literature reviews."） | T1 名指す: "scientific research exploring the mental and social processes underlying written production" ・ "Most papers in JoWR report behavioural data"。T3 無い | **通る** |
| **Reading and Writing** | 購読の枠は APC の対象外（"hybrid journal"・APC は OA を選んだときだけと書く。購読の枠が 0 と明言する文は無い。v2 の 1 次の篩いでは通過） | 受ける（"It publishes research articles, critical reviews, theoretical papers, and case studies."） | T1 名指す: "articles pertaining to the processes, acquisition, and loss of reading and writing skills" ・ "Coverage in Reading and Writing includes models of reading, writing and spelling at all age levels"。T3 無い | **通る**（費用は条件つき） |
| JWA | 未照合（JWA と出版元の頁に著者の費用の文が無い。出版元の原則は「助成金を取る出版社もある」という一般論） | 受ける（Research Articles・"New Quantitative Techniques"） | T1 名指す、ただし教育の場に限る: "investigating communication processes and genres as they occur in digital educational environments" | 未照合（S） |
| BRM | 購読の枠は APC の対象外（hybrid） | 受ける | T1・T3 とも一般の語だけ: "methods, techniques, and instrumentation of research in experimental psychology" ・ "the use of computer technology in psychological research, stimulus development, and practical data analysis" | 外す（B1：方法の一般の誌。MBR と同じ外れの形） |
| JEDM | 0 | 受ける（"generalizable methodologies or comparative analyses"）。ただし "emphasizes novelty and impact" | T1 は学生のデータに限る: "computational approaches for analyzing electronic repositories of student data to answer educational questions"。主のデータ（CoAuthor）は学生の記録でなく、問いも教育の問いではない | 外す（B1。G でも照合の論文と重なる） |
| JBDS | 0（LaTeX で整えれば） | 受ける | 一般の語だけ: "dissemination of innovative research in behavioral data science" | 外す（B1） |
| Written Communication | 0（"There are no fees payable to submit or publish in this journal."） | — | 一般の語だけ: "the nature of writing ability" ・ "cognition and writing" ・ "the interaction of writing with other technologies"（process・keystroke・behavio の語は範囲の文に 0） | 外す（B1）。加えて "Accepts preprints? No"（この論文は Zenodo にプレプリントがある） |
| JEM | — | 拒む: "Manuscripts that illustrate or compare existing psychometric tools using simulated or real data" を優先の低い種類に挙げる。範囲の外の例に "statistical methods that have no clear applications to educational measurement" | — | 外す（A） |
| Computers and Composition（漏れの確かめ） | — | — | 一般の語だけ: "devoted to exploring the use of computers in writing classes, writing programs, and writing research" | 外す（B1） |
| JSLW（漏れの確かめ） | — | — | 第二言語に限る: "L2 writers' composing processes"。この論文のデータは第二言語の書き手の記録ではない | 外す（B1） |
| JLA | 0 | 受ける（ただし "must make explicit their significance for the wider field of learning analytics"） | 学習に限る: "collecting, analysing and reporting data with the specific intent to improve learning" | 外す（B1） |
| IEEE TBIOM | 未照合 | 範囲の外: "recognizing people through their physiological or behavioral traits"（協議会の頁と IEEE Xplore の About で同じ文） | 打鍵は扱うが課題は本人の識別 | 外す（A） |
| IEEE TLT | 未照合 | — | 学習の道具に限る: "covers all advances in learning technologies and their applications" ・ 列挙に "personalized and adaptive learning systems"（12-23 に IEEE Xplore の About で確かめた。本人ごとと共有の比べ方の問いは名指さない） | 外す（B1） |
| CHB | — | — | 一般の語だけ: "examining the use of computers from a psychological perspective" | 外す（B1） |
| IJHCS | — | — | 一般の語だけ（研究領域の列挙に keystroke・typing・personali・user model の語は 0。近いのは "Empirical studies of user behaviour"・"Adaptive user interfaces"） | 外す（B1） |
| Computers & Security・Pervasive and Mobile Computing | — | — | 情報セキュリティ・常時接続の計算（keystroke の語は範囲の文に 0） | 外す（B1） |
| Psychological Methods | 購読の枠 0（v2） | 受ける（v2） | 方法の一般（v2）。"articles of interest to only a single subdiscipline of psychology may typically be more appropriate for a journal devoted to that specialty" | 外す（B1。MBR の勧めとも逆） |
| Meta-Psychology | 0 | 受ける（"Novelty is not considered a criterium"） | 心理学の科学一般: "advance psychology as a science through critical discourse" | 外す（B1） |
| Methodology | 0 | 拒む: "Applied or substantive papers (even if they use already existing sophisticated statistical methods)" | 方法の一般 | 外す（B1） |
| Behaviormetrika | 購読の枠は APC の対象外（hybrid） | 受ける | 一般の語だけ: "Research articles focusing on quantitative approaches to human behaviors" | 外す（B1） |
| LSAE | 0 | 範囲の外: "Empirical articles should use data from national or international large-scale assessment programs" | — | 外す（A） |
| Statistics and Computing | **外す**: "all submissions received from 1 July 2026 are subject to an article publication charge (APC)" | — | — | 外す（S） |
| Machine Learning・ADAC・JDS・JAIR・TMLR・DMLR | 0 か未照合 | JAIR は拒む（"Papers that are better suited for publication in a more specialised venue"） | 機械学習・データ解析の一般 | 外す（B1） |
| IEEE TAC | 未照合 | — | 感情に限る: "the design of systems that can recognize, interpret, and simulate human emotions and related affective phenomena"（IEEE Xplore の About） | 外す（B1） |
| IwC・BIT・IJHCI・JEBS・BJMSP | 未照合（curl も止められ、Chrome でも取りに行かなかった） | 未照合 | 未照合 | 未照合。B2 で主題に近い論文が 0〜1 本で、B1 を通っても第 5 節の 2 の順で上の 2 誌を越えない |

通った誌: **JoWR と Reading and Writing の 2 誌**（第 5 節の 1）。どちらも T1（書く過程の記録）を名指し、T3 は名指さない。T3 を名指す誌は母集団に 1 つも無かった（MBR の C1 の系譜は方法の一般の読者で、編集長はそれを読者が違うと判断した）。

## 7. B2（OpenAlex）

取得: 2026-12-23（`count_c3.py`・出力 `venue-c3/count_c3.json`・題の一覧 `venue-c3/titles.txt`）。34 誌とも先頭の候補が正しい誌だった（名前と ISSN-L を目で確かめた）。範囲は 2022〜2026 年・type article・題と抄録。
限界: OpenAlex に抄録が無い論文は題だけで当たる（JLA は総数 168 で C3 が 0。JLA の抄録の欠けによる見落としの可能性がある）。C3 の「writing process」は作文の教育の論文に、「typing」は材料科学の論文に当たり、生の数は雑音を含む。

| 誌 | 総数 | C1 | C2 | C3 | 題を読み直した数（主題に近いもの） |
|---|---|---|---|---|---|
| JoWR | 87 | 0 | 0 | 16 | C3 のうち打鍵の記録の分析 9（KLiCKe コーパス・打鍵からの局面の自動同定・文単位のモデル化・書き手の振る舞いの一貫性（"Writing traits: Examining the consistency of behavioral patterns in writers' composing processes"・2026）・休止の言語間比較ほか） |
| Reading and Writing | 655 | 0 | 0 | 19 | C3 のうち打鍵の記録の方法 7（多セッションの書く過程の非線形性の測り方・RQA による打鍵の時間のパターン・休止の長さの測り方の構成・打鍵と視線の同時記録の方法・書く過程のデータからの文の履歴の抽出ほか） |
| Written Communication | 151 | 0 | 0 | 15 | C3 のうち打鍵の記録 6（打鍵の記録による過程のフィードバック・書く過程のモデル化と出来の予測・ログの方法の統合ほか） |
| JEM | 181 | 0 | 2 | 4 | 打鍵の振る舞いで非真正の文章を検出（2 本・公平性の評価を含む）・ログの過程データの系列の分析 1 |
| JEDM | 47 | 1 | 1 | 1 | CS1 の公開打鍵データの紹介（この論文が使うデータの一次・Edwards 2023）・援助要請とコーディングの系列のモデル化 1 |
| JBDS | 47 | 1 | 1 | 1 | 打鍵のダイナミクスの基準データ（アムハラ語と英語・2026）1 |
| BRM | 1,421 | 3 | 3 | 1 | 打鍵のしやすさの指標（Typability Index）1・質問紙の不十分な回答の HMM 1・家庭教師の flow の潜在変数の追跡 1・本人内の臨床試験の検出力 1 |
| IEEE TLT | 460 | 3 | 1 | 2 | e ラーニングの学習の系列の HMM 1・個人化の推薦 2（本人ごとと共有の比べではない） |
| IEEE TBIOM | 329 | 0 | 0 | 5 | 打鍵のダイナミクスの認証と識別 4（課題は本人の識別で、予測の比べではない） |
| Computers & Security | 1,981 | 0 | 3 | 12 | 打鍵のダイナミクスの認証 7（同上） |
| UMUAI（外した） | 133 | 2 | 0 | 1 | 打鍵の分析で会話中の課題に無関係な思考を検出 1 |
| MBR（外した） | 333 | 3 | 2 | 0 | 下位群の VAR 3（v2 と同じ） |
| CHB | 1,543 | 2 | 1 | 2 | アプリの系列で習慣を予測 1・AI 支援の書く過程 1 |
| IJHCS | 707 | 2 | 0 | 2 | 打鍵の多重フラクタル性と疲労 1 |
| IJHCI | 3,591 | 4 | 0 | 3 | キーボード配置 1（主題に近い論文なし） |
| Psychological Methods | 490 | 0 | 6 | 0 | 集中的縦断データの HMM 3（v2 と同じ） |
| ほか（TMLR・Machine Learning・JAIR・Statistics and Computing・JDS・ADAC・BJMSP・Meta-Psychology・IEEE TAC・IwC・BIT・Pervasive and Mobile Computing・JEBS・LSAE・Behaviormetrika・JLA・JWA・Methodology） | — | 0〜2 | 0〜13 | 0〜2 | 主題に近いもの 0〜1（Statistics and Computing の C2 13 は MCMC の雑音・IEEE TAC の C1 は ECG の個人化 1・Meta-Psychology はメディアの効果の個人差 1） |

母集団の漏れの確かめ（C3 の全誌の group_by・7,684 本）: 主題の誌として上位に出たのは Computers and Composition（25）・Journal of Second Language Writing（21）・Reading and Writing（19）・JoWR（16）・Written Communication（15）。母集団に無かった Computers and Composition と Journal of Second Language Writing を、漏れの確かめで出た誌として第 6 節の S・A・B1 に当てる（当てる前の第 3 節には無かったと記録する）。C3 かつ本人ごとの語（234 本）は 1 誌あたり 6 本以下で、まとまって出る誌は無い。

読み取れること:
- 打鍵の記録（T1）の読者がまとまっているのは書く過程の 3 誌（JoWR・Reading and Writing・Written Communication）で、そこでは打鍵の記録の測り方・モデル化の方法の論文が毎年載っている。JoWR には、書き手ごとの振る舞いの一貫性（T3 に近い問い）を扱う 2026 年の論文がある。
- 本人ごとと共有の比べ（T3）の論文が 2 本以上ある誌は、外した MBR を除くと無い。T3 の読者は特定の誌にまとまっていない。
- この論文の 2 つのデータの一次は CHI 2022（CoAuthor）と JEDM 2023（CS1）。
- 打鍵のダイナミクスの認証の誌（IEEE TBIOM・Computers & Security）は打鍵を扱うが、課題が本人の識別で、予測の比べの読者ではない。

## 8. R・D〜H（上位の誌）

取得（2026-12-23）: サブエージェント 1 本（general-purpose・sonnet）が 2 誌の最近の近い論文 5 本ずつの無料の全文（JoWR は誌の PDF、Reading and Writing は Springer の OA の PDF）と規程の頁を `venue4/r/` に保存し、pypdf で読んだ。判定に使う逐語 13 件をメインが保存した本文に当て、13 件とも在った（4 件は PDF の改行・字の間の空白・HTML のタグで分かれていたので文脈を出して確かめた）。語数は抄録の後から References の前まで（表・キャプション・柱・宣言を含む・±5%）。

### 8.1 JoWR

R（5 本・どれも 2025〜2026 年）:

| 本 | 語数 | 貢献の種類 | 方法 | 書き手の中の安定 | 否定・注意の知見 |
|---|---|---|---|---|---|
| J1 Writing traits（2026） | 約 8,370 | 実証（行動の安定の仮説の検定） | 打鍵＋視線・確認的因子分析・階層クラスタ・ベイズの混合モデル（brms・ベイズ因子） | **中心の問い**（30 人×3 課題の間でクラスタが保たれるか） | 出来の差は無し（"We found no evidence that these differed in effectiveness"）・同じジャンルの課題に限る |
| J2 Phase to phase（2025） | 約 11,320 | 新しい手法と、その正直な評価 | 打鍵の 5 特徴量のベイズの変化点検出・手の注釈と照合 | なし | **あり**（抄録 "mediocre accuracy ranging from 31% exact agreement to 49% agreement within 60 seconds"） |
| J3 Sentence-centric modeling（2025） | 約 12,090 | 新しいモデルと道具 | 規則と NLP・正解との照合 | なし | 限界の節だけ |
| J4 KLiCKe corpus（2025） | 約 9,300 | コーパス（資源）と例示の研究 | 線形回帰（書き手をまとめる） | なし（今後の使い道に個人差を挙げる） | なし |
| J5 Pauses in two languages（2025） | 約 9,120 | 実証 | 順序の混合ロジスティック回帰（書き手は変量切片 "to control for any idiosyncratic behaviour"） | なし（書き手は撹乱の変量） | 一部（語の間の休止は熟達の指標にならない） |

- 読み取り: 打鍵の記録の測り方・モデルの評価・資源の論文が並び、手法の評価で否定寄りの結果を抄録に書く論文（J2）がある。統計は混合モデル・ベイズ・変化点まで。本人ごとの系列モデル（HMM・マルコフ連鎖）の予測の比べは無い。J1 は「書き手ごとの振る舞いが課題をまたいで保たれるか」を問い、この論文が開いたまま残す問い（残りが書き手の安定した差を映すか・第 1 節 T3）と同じ方向にある。この論文はその問いに、予測の比べを強くすると書き手ごとのモデルの得の大半が消えるという、比べ方の側の注意を足す位置に立てる。
- D: 新しさを問わないとの明言は無い。"We also welcome methods papers"（手法の論文は "Findings must be unpublished, but could be new analysis of already-reported data, and do not necessarily need to test strong hypotheses"）。
- E（逐語）: "We desk-reject a very high proportion of submissions because they lie outside our scope, including all papers where the main focus is analysis of published text and /or where findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected." ・ "double-blind peer reviewed with a high rejection rate (above 90%)"。機械学習の評価の論文として読まれると「範囲の外」に当たる危険がある。書く過程の研究への含意（書き手の特性・書き手ごとの支援）を序論の問いに置く必要がある。
- F: "Please restrict your paper to 8000 words in length, excluding tables, references, and abstract." 今の本文 7,656 語（キャプションを含む）は縮めずに収まる。抄録 "max. 200 words"（今 200）・キーワード "max. 5"（今 6 → 1 つ外す）。
- プレプリント: 規程の頁に preprint の文は無い（about・submissions・aims・access・privacy で確かめた。policies の頁は中身が返らなかった）。投稿の条件は "Papers must be submitted on the understanding that they have not been published elsewhere (except in the form of an abstract or as part of a published lecture, review, or thesis)"。プレプリントがこれに当たるかは定義されていない → 未照合。投稿の前に編集室に問い合わせるか、カバーレターで開示する。
- データ: "we require that authors make data publicly available when papers are accepted for publication"。この論文は公開データ 2 つとコード（Zenodo）なので満たす。
- G: 重なりなし。H: 二重盲。初回判定の日数の記載なし。

### 8.2 Reading and Writing

R（5 本・2022〜2023 年）:

| 本 | 語数 | 貢献の種類 | 方法 | 書き手の中の安定 | 否定・注意の知見 |
|---|---|---|---|---|---|
| R1 Non-linearity of multi-session writing（2023） | 約 10,480 | 新しい測度と手法 | 1 人の小説家の約 400 セッションの記述と探索のクラスタ（"an exploratory cluster analysis rather than a statistical testing of hypotheses"） | 1 人のセッション間の変動を記述だけ | 限界の節だけ |
| R2 RQA of typing（2022） | 約 12,750 | 新しい測度（手引きつき）と実証 | 再帰定量化分析・混合の分散分析・回帰 | なし | 「RQA の見込みと限界」の節 |
| R3 Measures of pause duration（Hall, Baaijen & Galbraith・2022 online／2024 号。12-23 夜に本文の表紙で訂正: 旧記は「Torrance・2022」と誤っていた） | 約 12,600 | **既存の作法の批判**と新しい測度 | 参加者ごとの混合分布のあてはめと比べ | 参加者ごとにあてはめるが、セッション間は見ない | **あり**（閾値で休止を切る従来の作法は "fail to capture the complexity of the cognitive processes"） |
| R4 Typing while visually attending（2023） | 約 10,330 | 手法（道具と手順） | 記述・混合モデル | なし | なし |
| R5 Transforming sequences（2022） | 約 12,055 | 新しい手法と道具 | 規則と NLP | なし | 誤りの分析 |

- 読み取り: 打鍵の記録の方法の論文が載り、既存の作法を批判して代わりを示す論文（R3）がある。R3 は参加者ごとにモデルをあてはめる点でもこの論文に近い。本人ごとと共有の予測の比べは無い。
- D: 明言なし。E: 査読に回さない理由の文は見つからなかった。範囲は読み書きの技能の過程・習得・喪失で、読者は教育・心理・言語の広い層（"one of the most highly cited journals in Education, Educational Research, and Educational Psychology"）。
- F: "The manuscript should be no longer than 9000 words or ca. 35 double spaced A-4 pages, including references, tables, etcetera." 今は本文 7,656 語＋参考文献 約 2,150 語（MBR に出した PDF の References 以降を pypdf で数えた）＋表で 1 万語を超え、約 1,000 語以上を補足へ移す必要がある。ただし R の 5 本は表と宣言を含めて 1 万〜1.3 万語で、上限がどこまで厳しく当てられているかは分からない。抄録 150〜250 語。
- プレプリント: 認める（Springer Nature の方針・逐語 "Posting of preprints is not considered prior publication and will not jeopardize consideration at Springer Nature journals."・開示を求める "Authors should disclose details of preprint posting, including DOI and licensing terms, upon submission"）。誌の投稿規程の頁は Springer の共通の型で、誌に固有の文は確かめていない。
- G: 重なりなし（BRM とは別の誌）。H: 二重盲（"This journal follows a double-blind reviewing procedure."）。初回判定の日数の記載なし。

## 9. 表と推奨

| 誌 | S | A | B1 | B2（打鍵の記録の論文・題の読み直し） | R（T3・T4 に当たる最近の論文） | D | E | F | プレプリント | G |
|---|---|---|---|---|---|---|---|---|---|---|
| JoWR | 0（ダイヤモンド OA） | 受ける（手法の論文を明記） | T1 名指す | 87 本中 9 | J1（書き手の中の安定）・J2（手法の評価の否定寄りの結果） | 明言なし | 範囲の外の desk reject が多いと明言・棄却率 90% 超 | 8,000 語で縮めずに収まる | 文なし（未照合） | なし |
| Reading and Writing | 購読の枠で 0（hybrid） | 受ける | T1 名指す | 655 本中 7 | R3（既存の作法の批判・参加者ごとのあてはめ） | 明言なし | 文なし | 参考文献込み 9,000 語で約 1,000 語以上を移す | 認める（明記） | なし |

第 5 節の決め方の当てはめ:
1. S・A・B1 を通る誌は JoWR と Reading and Writing（第 6 節）。
2. R の証拠: 両誌とも T4 に当たる論文がある（JoWR は J2・Reading and Writing は R3）。T3 に近い論文は JoWR にだけある（J1 は、この論文が開いたまま残す「書き手の安定した差」の問いを、書く過程の研究の中で直接問うている）。B2 の密度も JoWR が高い（87 本中 9・Reading and Writing は 655 本中 7）。→ JoWR を上に置く。
3. E の危険は JoWR の方が大きい（範囲の外の desk reject を明言）。ただし第 5 節の 3 は 2 で同じ順位のときに使う規則で、2 で順が付いたので推奨は変わらない。危険は書き直し（下）で下げる。

**推奨: Journal of Writing Research。** 次点: Reading and Writing。

推奨の理由: 打鍵の記録の測り方とモデルの評価を毎号載せる読者がまとまっていて、書き手ごとの振る舞いが保たれるかを問う論文（J1）が同じ誌で 2026 年に出ている。この論文の持ち帰り（書き手ごとのモデルの得を言う前に、本人の 1 次マルコフ連鎖と、他の人で選んだ強い共有モデルと比べる）は、その問いを打鍵の予測で調べる人への作法の注意として読ませられる。分量は今のまま収まり、費用は 0、他の論文との重なりも無い。

JoWR に出すときに書き直すもの（主張と数値は変えない）:
- 序論の問いの置き方: 「行動の記録の個人化の評価の作法」から、「打鍵の記録で書き手ごとの振る舞いや書き手ごとのモデルを主張するとき、比べ方で何が変わるか」へ。J1（書き手の特性）・R3（参加者ごとの休止の混合分布）・J2（局面の自動同定）を関連研究に入れ、書く過程の研究で書き手ごとのモデルが使われる場面を示す（引く前に citation-ssot で登録する）。
- 考察: 書く過程の研究者への含意（書き手の特性を予測の得で示すときの比べの相手・残りが書き手の安定した差を映すかは開いたまま）。
- 心理の方法論の読者向けの段（MBR 用に足した経験ベイズの比べなど）は残すが、書く過程の読者に要らない説明は補足へ移す。キーワードを 5 つに、APA 7 で二重盲の版を作る（to_mbr.py と同じく変換で作り、main.tex は変えない）。
- プレプリント: 投稿の前に、Zenodo のプレプリント（10.5281/zenodo.24402361）があることを開示して扱いを編集室に問い合わせる（問い合わせの送信は研究者）。認められなければ次点へ。

次点（Reading and Writing）の理由と条件: プレプリントを明記して認め、既存の作法を批判する方法の論文（R3）が載っている。ただし読者は読み書きの技能の広い層で、打鍵の記録の読者の密度は JoWR より低い。参考文献込み 9,000 語に収めるため、約 1,000 語以上を補足へ移す必要がある。

判定の限界（研究者に伝える）:
- 本人ごとと共有の比べ（T3）を範囲に名指す誌は、母集団 35 誌（第 3 節の 33 誌＋漏れの確かめの 2 誌）に 1 つも無かった。どの誌に出しても、この論文の問いは誌の中心ではなく、読者の主題（書く過程の記録）に寄せて見せる形になる。MBR の外れは、問いの側（方法論の一般）に寄せて外れた。v3 はデータの側（書く過程の記録）に寄せる判断である。
- R は各誌 5 本で、近い論文から選んだ（無作為ではない）。JoWR に HMM やマルコフ連鎖の系列モデルの論文が載っているかは、5 本の中には無かったことしか言えない。
- 原文を取れていない誌が 5 誌ある（IwC・BIT・IJHCI・JEBS・BJMSP・第 6 節）。

## 10. これまでの不採録の原因と、JoWR の考え直し（2026-12-23）

研究者の指示（「デスクリジェクトの原因や理由を把握したうえで、ここで本当に良いかをもう一回考えて」）で、研究者の受信箱にある判定のメール 22 通（2026-09-13〜12-22）を原文で読んだ。この記録には、編集者の個人名とメールの長い逐語を残さない。誌名・日付・理由の要旨と、ごく短い語句だけを書く。原文は受信箱にある。

### 10.1 v3 の見落とし（基準 G の穴）

- JoWR は、同じ研究者の休止の論文 2 本を、11-17 と 12-03 に査読に回さず返していた。第 2 節の G は memory と記録から書いたので、この 2 本と Reading and Writing の 1 本が抜けていた。第 9 節の推奨は、この事実を知らずに出したもの。
  - 11-17 の判定: 範囲の内だと認めている（手法の論文、とくに過程の指標を歓迎すると明記）。返した理由は、抄録と序論から方法の目的が曖昧にしか分からないこと。打鍵の記録を自分で扱ってきた編集者が書いている。プログラミングの背景の無い書く研究者に分かるように目的と方法を書き直せば、検討しうるとも書いている。
  - 12-03 の判定: 読みにくい。人工的に作った休止は実際の書く実践を映さないので、関心を引きにくい。勧めは二つ。記録の中にある自然な逸脱の例を探して標準的な例と比べること、そして書く出来の点数と結びつけること（共同体の関心になる、と書いている）。中身は既存のコーパスの二次分析にあたる。
- Reading and Writing（v3 の次点）も 12-08 に、休止の別の論文を「別の誌の方が題材に合う」の一文で返していた。この論文は題から見て 12-03 の勧め（自然な逸脱と出来）に沿って作り直したものに見える（推測・原稿で未照合）。勧めに沿っても、誌の範囲とずれれば通らない例である。

### 10.2 22 通の理由の型

| 型 | 判定（誌・月日） |
|---|---|
| (a) 読者や範囲が違う | MBR（12-22・論文 3）・Human Factors（12-15・設計の原則を出していない）・IwC（12-12・HCI の外の枠組み）・Reading and Writing（12-08）・Information Visualization（11-07）・JAMIA（11-23）・Journal of Mathematics and the Arts（12-21） |
| (b) 貢献が見えない・深さや新しさが足りない | UMUAI（11-24・論文 3・深さが足りない）・JEDM ×2（11-26・確立した方法で新しい貢献をはっきり言っていない・1 つのデータに限る）・PoPETs ×2（12-10・貢献・方法・明快さ・深さが評価しにくい）・JSS（12-17・まだ準備ができていない・ワークショップなどで意見をもらってから）・IwC（もっと実質のある貢献を）・PCI RR（09-13）・TMLR ×3（09-30・10-02・11-14） |
| (c) 読みにくい・目的が伝わらない | JoWR ×2・PoPETs ×2 |
| (d) 人工や合成の点検だけで、実践への含意が無い | JoWR（12-03）・JAMIA（合成のコホート）・Journal of Mathematics and the Arts（作品が無い）・Human Factors |
| (e) AI の関与 | JOTE（12-18・依頼した査読者が、研究と執筆への AI の関与を理由に断った） |
| (f) 誌の側の事情 | EMSE（11-20・査読の手不足）・TMLR（投稿の量） |

- 22 通のうち、査読に回った論文は 0 本（JOTE は回そうとして査読者が見つからなかった）。
- 3 か月で約 20 本を多くの誌へ並行に出している。JoWR では、同じ編集者たちの所へ 5 週間で 3 本目が届くことになる。

### 10.3 論文 3 に当てる

論文 3 の 2 回（UMUAI・MBR）は (b) と (a)。判断 2 で挙げた弱さ（答えが「分からない」・実質 1 データ・事後・新しい手法なし・抄録が但し書きと数で埋まる）は、他の論文で編集者が名指した理由と重なる。
- JEDM の「確立した方法」「1 つのデータ」は、論文 3 の確立した部品の組み合わせと、CoAuthor が実質 1 つであることに当たる。
- 11-17 の「目的が曖昧・プログラミングの背景の無い読み手に」は、論文 3 の抄録（nats per symbol・平滑・合成の帰無）にいっそう強く当たる。論文 3 は休止の 2 本より技術の語が多い。
- 12-03 の「人工的」は、論文 3 の合成の書き手の節に触れうる。論文 3 の主の結果は実際の記録（CoAuthor・CS1）なので、本文では合成の節を後ろに置く。「出来と結びつける」は、論文 3 に無い。
- 誌を替えて直るのは (a) だけ。(b)(c)(d) は原稿の側の理由で、誌を替えても残る。v3 は (a) だけを直す判断だった。

### 10.4 JoWR は本当に良いか

- 範囲の合い方（第 9 節）は変わらない。打鍵の記録の手法の論文を受け、11-17 の判定でも範囲の内とされた。範囲の点では今も最も合う。
- しかし今の原稿のまま出せば、同じ編集者たちが同じ理由（目的が伝わらない・読みにくい・書く実践への含意が薄い）で査読に回さない見込みが高い。3 本目の desk reject は、同じ誌への以後の投稿にも響きうる。
- 出す前に満たす条件:
  1. 書く研究者への問いと答えを、1 段落で平易に言える。例: 「打鍵の記録から書き手ごとの癖をモデルにしたとき、その癖は本当に書き手のものか。比べ方を強くすると大半が消える」。nats・平滑などの語は方法と補足へ移す。
  2. 書く過程の研究の実践とつなぐ（J1 の書き手の特性・書き手ごとの支援）。
  3. 書く出来との結びつき: (A) 新しい計算として足す、または (B) 無いことを限界として明記する。研究として強いのは (A)。ただし、CoAuthor と CS1 に出来の点数があるかは未照合で、まずデータの文書で一次に確かめる。点数つきの別のコーパスへ広げるなら、計算の条件を先に凍結した新しい探索になる。
  4. 分野の人間の読み手（プログラミングの背景の無い書く研究者）に読ませ、目的が伝わるかを確かめる。attack-me の編集者の役は AI なので、この代わりにならない。
  5. 投稿の前に、平易な抄録をつけて編集室へ関心を問い合わせる（プレプリントの問い合わせと 1 通にまとめる）。
- 次点の Reading and Writing は、12-08 の判定で次点としての根拠が弱まった。

### 10.5 推奨（改める）

- 誌は JoWR のまま（研究者の「一旦 JoWR」とも一致）。ただし、すぐには出さない。10.4 の 1〜4 を原稿で満たし、5 の問い合わせで関心を確かめてから出す。
- 論文 3 を超える含意（研究者が決める）: 22 通の大半は原稿の側の理由で、誌選びだけでは直らない。並行の投稿を減らし、1 本ずつ、その分野の人間の読み手の目を通してから出す方が効く（JSS の助言と同じ向き）。AI の関与の開示は、誌によって受け止めが違う（JOTE）。
