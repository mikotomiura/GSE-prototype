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

取得（2026-12-23）: サブエージェント 2 本（general-purpose・sonnet・curl で原文を保存・scratchpad `venue4/a`・`venue4/b`）が 22 誌の頁を取り、判定に使う逐語 31 件をメインが保存した原文に grep で当てて 31 件とも在った（3 件は HTML の強調のタグで分かれていたので、文脈を出して確かめた）。curl が止められた誌（SAGE・Wiley・Elsevier・IEEE の Cloudflare・Incapsula・418）はメインが Chrome で範囲の頁を開き、`innerText` から切り出した（Written Communication・JEM・Computers and Composition・CHB・IJHCS・Computers & Security・Pervasive and Mobile Computing・JSLW・IEEE TBIOM・IEEE TLT）。Psychological Methods は v2 の 12-17 の Chrome の原文を使う。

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
| IEEE TBIOM | 未照合 | 範囲の外: "recognizing people through their physiological or behavioral traits" | 打鍵は扱うが課題は本人の識別 | 外す（A） |
| IEEE TLT | 未照合 | — | 一般の語だけ: "covers all advances in learning technologies and their applications"（IEEE CS の旧頁の文） | 外す（B1） |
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
| IEEE TAC・IwC・BIT・IJHCI・JEBS・BJMSP | 未照合（curl も止められ、Chrome でも取りに行かなかった） | 未照合 | 未照合 | 未照合。B2 で主題に近い論文が 0〜1 本で、B1 を通っても第 5 節の 2 の順で上の 2 誌を越えない |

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

（このあとに書く）

## 9. 表と推奨

（このあとに書く）
