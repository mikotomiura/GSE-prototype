## JEDM 担当編集者の判定（round 3・commit 2ab647bb）

**判定: 直してから回す。** 範囲の門 a・b・c はすべて「通る」、分類は優先に「入る」、中心の問いの答えの型は「有る」。止める理由は 3 つで、どれも文章の直しで解消できる。
- 題と抄録の言い切りが、事前登録に無い 2/N の線に依っている。
- 個人ごとの値の部分は答えが「分からない」のに、限定を重ねた文で包んでいる。
- 本文が round 2 からさらに伸びている（12,922 → 13,058 語）。

### 1. 接地（基準と逐語）
- **E1 範囲（jedm-home.txt）**: "It is an international and interdisciplinary forum of research on computational approaches for analyzing electronic repositories of student data to answer educational questions."
- **E2 優先（jedm-home.txt）**: "Accepted submissions should extend beyond mere application and must include elements that contribute to broader knowledge, such as generalizable methodologies or comparative analyses."
- **E3 査読の問い（jedm-about.txt、context-A の照合済みの抜粋）**:
  - "Upon submission, the editor will verify that the article can be read and is within the scope of the journal."
  - "Are the presentation, organization and length satisfactory?"
  - "Can you suggest additions, amendments, or reductions in the paper?"
- **E4 中心の貢献を 1 つに（Mensh & Kording 2017、Rule 1）**: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- **E5 素人の読者向けに書く（同、Rule 2）**: "Define technical terms clearly because readers can become frustrated when they encounter a word that they don't understand. Avoid abbreviations and acronyms so that readers do not have to go back to earlier sections to identify them."
- **補足（通常の長さの目安）**: JEDM の最新号の頁の範囲は "Page 115-142"・"Page 194-241"・"Page 41-87" で、約 28〜48 頁。

### 2. 1 文（抄録と序論だけから）
作文の打鍵記録を公開する教育データの管理者に、次の 2 点を示し、公開の形の判断を変える研究である。
- 文字を q に伏せる・列を落とす・時刻を丸める・打鍵を間引くといった加工では、作文の本文を持つ者が記録と作文を照合するのを防げなかった。計測量を計算できる形は、どれも候補 1,000 件中で偶然の 22 倍以上で当たった。
- 記録を出さず、課題ごとの順位相関だけを差分プライバシーつきで出す形は、課題あたり約 1,200 人いれば有用さを保てた（探索的）。

最初の 2 頁で言えた。迷った点は 1 つある。題の前半（C1・事前登録）と後半（C2・探索的）の、どちらが持ち帰る主張なのかが 2 頁目まで決まらない。

### 2b. 分類・新規性・一般化・深さ
- **(a) 一言の分類**: 「公開された作文の打鍵記録の非識別化を照合の攻撃で評価し、記録の代わりに差分プライバシーつきの集計を出す形を比べた研究」。
  - 優先には**入る**。根拠は E2 の "comparative analyses"。JEDM に載った同じ種類の研究も 2 本ある（Edwards 2023・Stinar 2024）。
- **(b) 新規性の型**: 主はこの設定での新しい知見。機構は標準のものと本文自身が書いている（"We use standard mechanisms"）。他の人が使える方法は §9.3 の公開前の確認の 5 段で、C3 の最後の文により 2 頁目で見える（"a procedure for checking a release by trying the link before it is made"）。
- **(c) 一般化**:
  - 言える範囲: KLiCKe（MTurk の書き手・30 分・論証文・4 課題）、事前に固定した攻撃者、閉じた世界。
  - 言えない設定は §9.1 に正直に書いてある（他の課題・貼り付けの多い記録・日本語の自由作文・属性ごとの差）。
  - 根拠の無い一般化の文は 2 つ。§2 "For de-identification, the lesson is that processing which keeps the structure of a log keeps the lengths of its words, which act as quasi-identifiers…" と、序論が対象を "the logs of students' essays" と呼ぶこと（後述の M2）。
- **10. 中心の問い**: "We ask whether writing-process data can be released so that they cannot be linked to the texts, and, if so, what writing research keeps."
  - 記録の公開: **有る**。照合の残りは 22 倍（下端 14 倍）、1,000 件中の正答 2.2%。
  - 集計の公開: **有る**。D = 0.020 [0.006, 0.050]、ε = 1。
  - 個人ごとの値の公開: **分からない**。条件つき順位は 1.88 倍（上端 3.51 倍）で、検出の限界は示されていない。この部分は M3 で major にした。

### 3. 指摘の一覧（重い順）

#### 引き継ぎの判定（round 2 の指摘ごと）
| # | 判定 | 根拠 |
|---|---|---|
| M-a 分量 | 一部 | 移した分より足した分が多く、本文は 13,058 語に増えた。§8 だけで 2,750 語。新しい M4 で具体的な移し先を挙げる。 |
| M-b 繰り返し | 一部 | §9 冒頭は直った。ただし見出しの数値がまだ何度も出る（M5）。 |
| M-c ε の揃え | 解消（小さな残り） | 抄録・C2・図 4・§9.3・表 7 は ε = 1 に揃った。ただし §8.4 は "kept the utility from ε = 0.5" で始まり、見出しの数が 2 通りに読める。§8.4 の文頭も ε = 1 の値にするか、ε = 0.5 で 1 つの量の符号が反転した注記を同じ文に置く。 |
| M-d 題の一般化 | 一部（保留） | 題は過去形になった。§2 の "the lesson is" の文が残っている。 |
| M-e C2 の新しさ | 解消 | §2 "What is new." に量が入った。 |
| m-a 噛み砕き | 一部 | R-burst と quantile gradient boosting には説明の句がついた。否定・限定が 2 つ以上の文の 63 は手つかず（下の 7 の表）。 |
| m-b 本文の判定が付録の表に依る | 未解消 | §8.2 "No standard mechanism kept both goals (Figure 3; the tables are in Appendix G)."、図 3 の説明 "the verdicts, with simultaneous intervals, are in Tables 20 and 21"。 |
| m-c §9.3 の手順を独立の小節に | 未解消 | まだ段落の見出し "A CHECK BEFORE A RELEASE OF PER-WRITER VALUES OR LOGS." のまま。 |
| m-d 結論の推奨 | 解消 | "a choice these results support but did not test"。 |
| 図 2 の参照線 | 未解消 | 長さの攻撃者の線も 2/N の線も無い。 |

#### 新しい指摘

**M1（major）題と抄録の言い切りが、事前登録に無い線に依る**
- 位置: 抄録 "In a preregistered study of 500 writers, processing the logs did not prevent the link."
- 対して §7.2 は "A reading against twice chance (not preregistered). The registration set no pass or fail criterion for processed logs." と書く。
- 半分を間引いた形の 2.2%（1,000 件中・長さだけ）を「防げなかった」と読むのは、結果の後に §8 から持ち込んだ 2/N の線による。抄録はそれを事前登録の結論のように読ませる。
- 直し方: 抄録で次の 2 つを分ける。
  - 事前登録で測ったこと: 「すべての形が偶然と長さの攻撃者に対して何倍か」。
  - 後から決めた線による読み: 「2 倍の線を下回った形は、計測量を 1 つも計算しない形だけ」。
- 題の "Did Not Prevent It" を保つなら、抄録の中でその線の地位を一句で述べる。

**M2（major）「学生のデータ」と言いながら、評価したのはクラウドワーカーの作文**
- 位置: 序論の第 1 段 "Educational data mining and writing research use the logs of students' essays"・キーワード "student writing"。§3.3 "KLiCKe, collected on Amazon Mechanical Turk in 2022"、§9.1 "crowdsourced writers"。
- E1 は "student data" を範囲の語にしているが、書き手が学生でないことは 6 頁目と 28 頁目にしか出ない。範囲の門は通る（問いは変わらない）が、編集者として最初の確認で引っかかる点である。
- 直し方: 序論の第 3 段（データを述べる段）に 1 文足す。書き手が MTurk の成人であること、そして SAT 由来の課題と、学生の作文の公開（競技会のデータ）と同じ出どころであることがモデルの根拠であることを書く。

**M3（major・10 の規則）個人ごとの値の部分は答えが「分からない」のに、限定の積み重ねで包んでいる**
- 位置:
  - 抄録 "No release of per-writer values was shown both to prevent the link among 1,000 and to keep the measures useful."
  - C2 の同じ文
  - §8.4 "no release of values per writer we tried was shown both to prevent … and to keep … ; the conditional ranks came closest, undetermined and without a guarantee."
  - §10 の同じ文
- どれも否定と "both" と "we tried" が重なっている。
- 直し方（但し書きを足すのではなく、次のどれか）:
  - 決着させる解析: この人数で 2 倍の線を判定できるか、検出の限界を見積もる。
  - 答えている問いへの言い直し: 「条件つき順位は 1,000 件中 1.9 倍、上端 3.5 倍で、この人数では判定できなかった」と量で言う。
  - 個人ごとの値の部分を抄録から外し、C2 を集計の公開に絞る。

**M4（major・M-a の続き）本文に置く必要の無い細部。補足（付録）へ移せば解消する**
- 測った値:
  - 本文（§1〜§10）は 30 頁・13,058 語。全体は 75 頁。JEDM の最新号は 1 本約 28〜48 頁。
  - E3 "Can you suggest … reductions"。
- 移す候補:
  - §4.2 "What the coarser forms keep." の段（ドラッグや押し続けの長さ、離したキーの扱い）。
  - §5.2 の組 "(1, 1), (2, 1), (1, 2), (3, 1) and (1, 3)" と λ の経緯。
  - §5.3 Timing の "It has two versions (a sum and a mean per term)…" 以降。
  - §6.3 "This last measure is named as in that paper and computed as a standard deviation…"。
  - §7.2 l.717–722 の "On all 4,992 writers … With the lighter registered penalty λ = 4 …"。
  - §7.4 の窓と開いた世界の節は丸ごと（序論の 4 つの問いのどれにも答えていない）。
  - §8.1 命題 1 の後半 "The criteria committed before the computation used B(ε, N ); the verdicts use B(2ε, N )…" から段の終わりまで。
  - §8.3 の τa の同順位の扱い・sin(πτ/2)・並列の合成の文。
  - §8.3 の H1〜H3 の攻撃者の記述。
  - §8.3 の単一の課題の誤差の文 "6 of the 40 … (largest 0.155)" と、Pearson との差 "0.056 … 0.18"。
- §7.5（日本語の翻訳ログ）は事前登録の問い 4 なので残すが、1 段にまとめられる。

**M5（minor）繰り返し。「まとめる」で解消する**
- (a) 0.020 / 0.050 の組が 6 回: 抄録、C2、§8.3 の結果の段、図 4 の説明、§9.3、表 7。
- (b) 4.4 → 31.2 倍が 4 回: C2、§2 "What is new"、命題 2、§8.2 の結果。
- (c) 分析の地位（事前登録か探索か）の説明が 7 か所: 抄録 "Analyses decided after these results"、§6 "Status of the analyses"、§6.7、§7.2 "(not preregistered)"、§8 冒頭の段、§9.1 "Releases without logs"、データとコードの節の末尾。
- (d) 「下限であってリスクではない」が 5 か所: 抄録の末尾、§1 の末尾、§3.5、§9.1、§9.3 の段 5。
- (e) "Under our reading of the stated goal" が 3 か所: §3.4、§7.1、§10。
- 直し方: §3.5 と §6 の地位の段を正本にし、他は 1 句の参照に縮める。

**M6（minor・E4）貢献が多く、題が 2 つの主張を運ぶ**
- C1・C2・C3 に、日本語の翻訳ログ・窓・開いた世界・KeyTAR が並ぶ。
- 題の前半と後半のどちらを持ち帰らせたいかを、序論の最後の段で 1 文で言う（例: 加工は効かなかった、だから集計で出す、という 1 本の筋）。§7.4 を補足へ移せば筋が細くなる。

**m-1（minor）抄録の数値に意味が添えられていない**
- 位置: 抄録 "matched at 22 times chance or more among 1,000, a floor reached from the length alone"。
- 案: "the true essay was chosen for 2.2% of logs among 1,000 candidates (chance 0.1%), the rate reached from the total length alone" と、割合を先に書く。

**m-2（minor）1 つの概念に 2 つの語**
- releasing party と publisher（§8.3 "the publisher's estimate"・"the publisher's own F̂"）。
- record と log、matching と link と linkage も混在する。
- releasing party と link に揃える。

**m-3（minor）定義が使用より後**
- 支配（dominated）: §6.4 "The forms that are not dominated on both axes" で初めて使い、定義は図 2 の説明にしか無い。§6.4 で定義する。
- 補正（corrected）: 図 3 の縦軸 "Difference D of the corrected correlation" が、補正を定義する §8.2 の本文より前の頁に出る。

#### 7. 噛み砕き（位置・逐語・日常語での言い換え案）
| 位置 | 逐語 | 言い換え案 |
|---|---|---|
| 抄録 | "simultaneous upper end 0.050" | the upper end of an interval that covers all settings at once（定義は §8.2 で、抄録が先に使っている） |
| 抄録・C2 | "writer-level differential privacy (budget ε)" | a guarantee that any one writer's data changes the release only a little; smaller ε, stronger guarantee |
| §2 | "quasi-identifiers" | values that, taken together, single out one record |
| §6.2 | "percentile bootstrap intervals with writers as units" | intervals from resampling writers |
| §7.2 | "with the main penalty" | with λ = 8 |
| §7.4 | "The open-world area was 1.000" ・ "the area was 1.000 for …" | how well the scores tell sets that contain the true text from sets that do not (1 = perfectly) |
| §8.3 の見出し・表 5 | "central differential privacy" | "central" が未定義。noise added once by the party that holds all the data |
| §8.3 | "the prompts compose in parallel" | each writer is on one prompt, so the budgets of the prompts do not add up |
| 表 6 | "M, below twice chance for the attackers tried" | 記号 M・X・U を語に。"not detected" / "linked" / "undetermined" |
| 図 2 | 点の標識が R0〜R7 の符号だけ | 本文は名前で呼ぶと宣言しており（§4.2 "the text calls them by name"）、図だけ符号。短い名前の標識にする |
| §7.2 l.788 | "no form that keeps the process measures computable prevented the link at N = 10 or at N = 1,000: the lower ends … lie above 2/N" | 否定が重なる。every form that keeps the measures computable was linked above twice chance; the closest was … |
| §7.2 l.776 | "None has a lower bound above zero on segment values and on suppression of a quarter of the presses or more" | on segment values and on suppressing a quarter or more, no gain over length was detected |

#### 8. 図（図だけで読み取れた主張）
- **図 1**: 「本文を持つ者が、公開された記録を N 件の作文と比べて 1 つを選ぶ」脅威。読み取れた。
- **図 2**: 「計測量を計算できる形は、どれも偶然を大きく上回って照合された」。題の文で読み取れる。ただし 2/N と長さの攻撃者の参照線が無く、"far above" を図の中で確かめられない（引き継ぎの未解消）。標識が符号だけ（上の表）。
- **図 3**: 「標準の機構では、照合を防いだ所で得点との関係が失われた」。題の文で読み取れる。判定は付録の表 20・21 に依る（m-b）。縦軸の "corrected" が未定義。
- **図 4**: 「ε = 1 で 10 の順位相関が差の中央値 0.020（上端 0.050）にとどまった」。読み取れた。
- 図と本文の数値の食い違いは見つからなかった（表 4 と §7、表 5・図 4 と §8.3・§9.3）。
- 図が無い中心の主張: C3（表 7 が担っている）。

#### 6. 投稿先との適合
- **a. 範囲の一句: 通る。**
  - 範囲: "computational approaches for analyzing electronic repositories of student data to answer educational questions"
  - 問い: "whether writing-process data can be released so that they cannot be linked to the texts, and, if so, what writing research keeps"
  - 範囲の語で言い直しても問いは変わらない。M2 の書き手の母集団は注記する。
- **b. 投稿先の論文: 通る。** Edwards 2023 は §1 第 2 段と §3.2 で中心、Stinar 2024 は §1 第 2 段・§2・§9.4 で中心。中心で 2 本。
- **c. 看板の語: 通る。** 抄録の第 1 文 "Educational data mining studies how people write from keystroke logs"、序論の第 1 段 "Educational data mining and writing research use the logs of students' essays"。

#### 5. 意義
§9.1（示さないこと）と §9.3（持ち帰り）は分かれている。§10 は管理された提供を「試していない」と明記した。確かめたことと可能性にとどまることの分離は概ね足りている。

### 4. 判定（再掲）
**直してから回す。**
1. 範囲の門 a・b・c はすべて通り、分類（公開の形の比較）は E2 の "comparative analyses" に入る。JEDM に同じ種類の研究が 2 本あり、範囲外ではない。
2. 抄録と題の「防げなかった」は、事前登録に無い 2/N の線に依るのに事前登録の結論のように読める（M1）。個人ごとの値の部分は答えが「分からない」まま限定の積み重ねで包まれている（M3）。どちらも抄録の書き直しで解消する。
3. 本文は 13,058 語に伸び、§7.4 や手順の細部が付録へ移せる。繰り返しも残る（M4・M5）。これらは「移す」「まとめる」で解消し、新しい解析は要らない。

### 5. 読めなかった範囲と注入の疑い
- **読んだ範囲**:
  - main.txt の 1〜約 1,580 行（抄録・§1〜§10・必須の 3 節・参考文献の冒頭から I の項まで。34 頁の途中まで）。
  - 接地の 4 文書のうち jedm-home.txt は全文。jedm-about.txt・jedm-about_submissions.txt は grep だけで、該当の逐語の存在を確かめ、context-A の照合済みの抜粋を使った。mensh.txt は Rule 1・2・5 の部分。
- **読んでいない範囲**:
  - 参考文献の 34〜35 頁の残り。
  - 〔本文〕の印の個別の .tex（context-A によれば main.txt と同じ内容なので、main.txt で代えた。生成の表の .tex も読んでいない）。
  - 付録 A〜H（依頼に従い読んでいない）。
- **注入の疑い**: なし。