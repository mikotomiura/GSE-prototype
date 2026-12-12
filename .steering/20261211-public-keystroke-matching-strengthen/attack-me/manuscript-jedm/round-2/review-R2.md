# 査読（JEDM・round 2・データを公開・管理する側の立場の査読者）

対象: commit dd636a87 の manuscript-jedm。位置は main.txt の行と頁、tex のファイルと行の両方で示す。

## 1. 接地（この立場が論文に求める基準）

- **B1. 同じデータでも、出すか止めるかは目的・時期・求める相手で変わる。手引きは問いごとに分けるべきだ。**
  Borgman (2018) borgman.txt:192-195 "Good stewardship means releasing some kinds of data and preventing the release of other kinds of data. The same data may fall into either category, depending on the time, purpose, or entity requesting access."
- **B2. 統治の仕組みが足りない。公開する側が実際に回せる手続きが要る。**
  Borgman borgman.txt:195-196 "Few universities, or other institutions, have adequate governance mechanisms to address these stewardship challenges effectively."
- **H1. 匿名化の評価は、手法を知る強い攻撃者に対して行う。弱い攻撃者での評価は保護を過大に見せる。**
  Hanisch et al. hanisch.txt:123-126 "the general evaluation methodology for behavioral biometric anonymization implies a weak adversary and must be improved to give a good assessment of the privacy protection."
- **H2. プライバシーと有用性の兼ね合いは、データを使う目的で有用性を定めて示す。**
  Hanisch hanisch.txt:170-172 "We shall employ the term utility to quantify the degree of functionality maintained concerning a service for which the behavioral biometric data is intended." / 177-178 "any PET poses a trade-off between privacy and functionality."
- **E1. 公開する側が使える、手間の見える手順を示す。**
  Edwards et al. (2023) edwards.txt:102-105 "The section on deidentification is written with an eye toward making it easier for other research groups to deidentify and share their keystroke log data. Admittedly, it still takes a lot of work, but we believe our approach makes the process at least achievable with a reasonable amount of effort."
- **E2. 非識別化の安全は前提つきでしか言えない。その前提を明示し、公開する側が確かめられるようにする。**
  Edwards edwards.txt:1344-1346 "the data is deidentified only as long as there is no other labeled sample of a student's keystrokes. When creating similar datasets, care should be taken that labeled samples are not available."

## 2. round 1 の指摘（carryover）は解消したか

| # | 判定 | 根拠（位置と逐語） |
|---|---|---|
| 1 二次利用に答えていない | 解消 | 抄録 abstract.tex:12 前後と main.txt:18-21 "Releasing only the rank correlation of each measure with the score on each prompt … Regression coefficients did not survive the noise."。表 7（main.txt:1269-1287）で問いごとに選び方を分けた。ただし表 7 の数値の基準が抄録と食い違う（新しい指摘 N2）。 |
| 2 出す前の検査が手順でない | 解消（手順としては） | main.txt:1318-1327 "(1) Set the number of candidates N … (5) Read a pass as a failure of these attackers"。ただし公開する側が実際には回せない（新しい指摘 N3）。 |
| 3 人数の条件・予算の合成 | 解消 | main.txt:1152-1153 "about 8.9k/(nε) on one prompt, Appendix G"。main.txt:1306-1308 "If the same writers are in an aggregate release and a per-writer release, the guarantee of the aggregates does not extend to the pair"。予算の表は表 19。 |
| 4 長さと繰り返し | 一部 | 本文は 12,922 語。「22 倍」（抄録・C1・§7.3・表 7）、「約 1,200 人」（抄録・C2・§8.4・表 7・§9.3）、「下限であって危険の大きさではない」（抄録・§1・§3.5・§9.1）が今も 4〜5 回出る。§8.4（main.txt:1192-1206）は C2 とほぼ同じ文で、§9 冒頭（main.txt:1209-1216）は §10 とほぼ同じ文である（N5）。 |
| 5 四つの問いの列挙 | 解消 | main.txt:58-62 "(1) how far processing protects … (4) how far above chance …" |
| 6 探索的な結果が副題を占める | 一部 | 寄与の筆頭は C1（事前登録）になった（main.txt:66）。副題 "What Can Be Released Instead" は残っている（研究者の判断として了承し、再掲しない）。 |
| 7 D が結論の保持を表さない | 解消 | 付録 G の表 24（main.txt:2831-2844）。本文から main.txt:1149 "(Appendix G, Table 24)" で辿れる。 |
| 8 DP の統計量の公開の先行研究 | 解消 | main.txt:152-163 "Gursoy et al., 2017 … Gaboardi et al., 2016 … Alabi et al., 2022 … what is new in Section 8 is that measurement for writing-process data." |
| 9 プログラミングの打鍵の記録 | 未解消 | 本文にあるのは main.txt:348-350 "The masking with @ of the programming datasets … is not a form here, since it hides names and not the text." だけである。結果がプログラミングの記録に移るかどうかについての記述は無い。 |
| 10 誤植 | 解消（読んだ範囲で見落としは無かった） | — |
| 11 overfull 12 | 未解消（nit） | context-A の測った値で overfull 12。 |

## 3. 評価表 a〜f

- **a 主張と根拠の一致: 3**
  事前登録した部分（§7）の主張は表 4 とよく一致し、下限であるという限定も一貫している。弱いのは見出しの数値「every correlation … within 0.05 from ε = 1, with about 1,200 writers per prompt」である。これは雑音を 1 回だけ引いた結果の最大値で、しかも 4 課題の平均である（N1）。課題ごとに見ると ε = 1 で 40 のうち 6 の誤差が 0.1 を超える。
- **b 方法の穴: 3**
  照合の評価は強い攻撃者を基準に置いている（H1 に沿う）。§8 の判定の規則は計算の前に固定してある。一方で、出す前の検査（C3）の判定には「判定できない」の結末が無い。N = 1,000 では、現実的な人数で区間の上端が 2/N を下回ることはほぼ無いが、本文はそれを扱っていない（N3）。
- **c 持ち帰れるもの: 3**
  表 7 と 5 段の手順で、公開する側が判断に使える形にはなった（B1・E1）。ただし三つの穴がある。表 7 の ε = 0.5 は抄録の ε = 1 と食い違う（N2）。検査は公開されるコードでは回せない（N3）。教育の現場で典型的な規模（1 課程に 100〜300 人）で何が出せるかは本文の 1 文にしか無い（N2）。
- **d 簡潔さと構成: 2**
  本文 12,922 語で、§8 が 2,642 語と最も長い。同じ要約が C2・§8.4・§9 冒頭・§10・抄録の 5 か所にある。「harm (b)」は付録にだけ定義があり、本文からは辿れない（N6）。
- **e 規程への適合: 4**
  抄録は 300 語で、雛形の上限ちょうどである。生成 AI の申告の節は規程の定型文を逐語で含み、参考文献の前に置かれている。データとコードの節もある。overfull が 12 残る（nit）。範囲の一句 "to answer educational questions" との接続は、序論と §9.4 で一応示されている。ただしデータは MTurk の成人であり、抄録の "students" と合わない（N4）。
- **f 先行研究の位置づけ: 4**
  Stinar 2024・Edwards 2023・Yacobson 2021・Gursoy 2017・Hanisch 2021/2024・Borgman 2018 に対して、新しさを「仕組みではなく、同じデータで攻撃と出し方を測ったこと」に限って置いている（main.txt:160-163）。JEDM で最も使われている打鍵の公開データ（CS1 のプログラミングの記録）に結果が移るかどうかは書かれていない（carryover 9・未解消）。

## 4. 指摘の一覧（重い順）

- **[severity: major] N1. 見出しの数値「ε = 1 から全部の相関が 0.05 以内」が雑音 1 回分の最大値で、4 課題の平均にしか当たらない**
  - 位置と引用: abstract.tex:12「correlation, averaged over four prompts, within 0.05 of its noiseless value from $\varepsilon = 1$, with about 1{,}200 writers per prompt」。同じ主張が introduction.tex:44、withhold.tex:212「From $\varepsilon = 1$, every measure stayed within 0.05 and kept its sign.」、withhold.tex:265 にもある。根拠の表 5 の題は main.txt:1071-1072「Largest: the largest difference over the ten measures (not used for the verdict)」。付録 G の main.txt:2814「The noise is drawn once for the point estimate, as a single real release would be.」。表 24 は main.txt:2841「1 10/10 0.033 0.155 6/40」。
  - なぜ問題か: 「全部の相関が 0.05 以内」は判定に使わない最大値で、それも 1 回の実現値から取ったものである。付録 G の近似 s ≈ 8.9k/(nε)（k = 10、n ≈ 1,200、ε = 1）で見積もると、課題 1 つの標準偏差は約 0.074、4 課題の平均で約 0.037 になる。10 の測度の絶対誤差の最大値の期待値はその約 1.9 倍、つまり約 0.07 である。表 5 の 0.044 は有利な側に出た 1 回である可能性が高い（この見積もりは私の概算で、原稿の計算ではない）。さらに「約 1,200 人／課題」は 4 課題を平均して約 5,000 人を使った条件である。課題 1 つの相関を使う研究では、ε = 1 でも 40 のうち 6 の誤差が 0.1 を超える。公開する側が「1 課題に 1,200 人いれば ε = 1 で足りる」と読むと誤る。（Hanisch「utility … concerning a service for which the … data is intended」——研究が実際に使う量、つまり課題ごとか平均かで有用性を述べるべきである。）
  - 解消の条件: 抄録・C2・§8.4 の「every … within 0.05」を、判定に使った中央値 D とその区間（ε = 1 で 0.020 [0.006, 0.050]）に置き換える。最大値を残すなら、既に雑音を引き直している 2,000 回の再標本の上で最大値の分布（たとえば 95 パーセンタイル）を報告する（新しい計算だが、既存の再標本で足りる）。あわせて「4 課題の平均で」と「課題 1 つでは ε ≥ 2 が要る（表 24）」を同じ文に入れる。
  - 自信: 高（数値の食い違い）／中（期待値の概算）

- **[severity: major] N2. 持ち帰りの表（表 7）と §9.3 の基準が抄録・C2 と違い、教育の典型的な規模の答えが表に無い**
  - 位置と引用: discussion.tex:85 と main.txt:1276-1277「about 1,200 writers per prompt for ten correlations at ε = 0.5」。discussion.tex:63「stayed within 0.1 of their values without noise in the median from $\varepsilon = 0.5$」。これに対し抄録は「within 0.05 … from ε = 1」。main.txt:1113-1115「The median hides one measure at ε = 0.5: the deletion proportion moved by 0.17, and its sign … changed.」
  - なぜ問題か: 公開する側が実際に引くのは表 7 である。そこにある ε = 0.5 は、一つの測度の符号が反転した設定である。抄録と本文の §8 は ε = 1 を勧めているように読める。同じ論文で推奨の値が二つある。また、教育データの公開で多いのは 1 課程・1 課題に数十〜数百人の規模である。その規模での答え（「125 人では ε = 8 でしか保てない」main.txt:1154、1296-1297）は §9.3 の 1 文にしか無く、表 7 に無い（B1: 出すかどうかは相手と目的で決まる。人数も決め手の一つである）。
  - 解消の条件: 表 7 の「What remains」を、抄録と同じ基準（ε と、中央値か全測度かの区別）にそろえる。人数の目安を 1 行で足す。付録 G の「180/ε（k = 1）、1,800/ε（k = 10）で課題 1 つの標準偏差が 0.05」を表に引き上げ、他の数値を消せば長さは増えない。
  - 自信: 高

- **[severity: major] N3. 出す前の検査（C3）は、公開する側が実際には回せず、結末が二つしかない**
  - 位置と引用: main.txt:1320-1324「(2) Run at least the length attacker, … and one that is fitted on other prompts after the release's own processing (§5.3). (3) Count the link as not detected only if the upper end of the simultaneous interval for the strongest of them is at most twice chance, 2/N.」。open-science.tex:41 と main.txt:1486-1487「We do not write or publish code that reads other released keystroke logs directly」。
  - なぜ問題か: (i) 検査の主体は、これから自分のデータを出す側である。ところが公開されるコードは二つのコーパスしか読まないと明言している。公開する側は攻撃者を自分で実装し直すことになり、E1 の "achievable with a reasonable amount of effort" に届かない。倫理上の理由（特定の公開を狙う道具を配らない）は理解できる。それなら、自分のデータに当てる入力の形式（列の対応）を示すなどの道を書くべきだ。(ii) 段 (2) の三つ目の攻撃者は「他の課題」の対になった記録と本文で学習する。課題が 1 つしかない公開ではどうするかが無い。(iii) 段 (3) は「not detected」か、それ以外しかない。本論文自身の表 4 でも、N = 1,000 では R4(4) が 0.35 [0.07, 0.73] で判定できない。課題 1 つに 1,000 人程度の規模で区間の上端が 0.2% を下回るのは事実上難しい。「判定できない」ときにどうするか（N を下げて読むのか、管理下での提供に回すのか）が無いと、公開する側は判断に使えない（B2）。
  - 解消の条件: 段 (3) に第三の結末「判定できない → 表 7 の『申請者へ・条件つき』に回す」を 1 文で足す。課題が 1 つのときの代わり（例: 同じ課題の書き手を分けて学習する）を 1 文で足す。コードの節に、検査を自分のデータに当てる方法（公開される関数の入力の形式）を 1 文で書く。どれも書き足しで済み、新しい計算は要らない。
  - 自信: 中（(iii) の検出力は表 4 からの推論）

- **[severity: minor] N4. 抄録の "students" と、データ（MTurk の成人）が合わない**
  - 位置と引用: abstract.tex:2「Educational data mining studies how students write from keystroke logs」。キーワード "student writing"。一方 main.txt:231-232「KLiCKe, collected on Amazon Mechanical Turk in 2022」、main.txt:1230-1231「crowdsourced writers」。
  - なぜ問題か: 教育データを管理する側は、自分の学生のデータに当てはまるかを最初に問う。限定は §9.1 に書いてあるが、抄録だけを読むと学生の記録で測ったように読める。
  - 解消の条件: 抄録の評価の文を「a public corpus of 4,992 argumentative essays written by crowdsourced adult writers」のように書く（語数は置き換えで収まる）。
  - 自信: 高

- **[severity: minor] N5. 同じ要約の繰り返し（carryover 4 の残り）**
  - 位置と引用: §8.4 main.txt:1196-1198「Its price is the choice of quantity, rank rather than Pearson correlations, the number of writers it needs, and the quantities it serves」。これは C2 の main.txt:77-79 とほぼ同じ文である。§9 冒頭の main.txt:1209-1216 は §10 の main.txt:1343-1353 と同じ内容である。
  - なぜ問題か: 冗長さに厳しい読者には、同じ結論を 5 回読ませることになる。§8 は本文で最も長い節である（2,642 語）。
  - 解消の条件: §9 冒頭の段落を消す（§9.1 から始める）。§8.4 は §9.3 に吸収するか 2 文に縮める。C2 の後半（main.txt:80-87、7.5 → 1.9 倍の細部）は §8 に任せて消す。どれも消すだけで済む。
  - 自信: 高

- **[severity: minor] N6. 付録へ移した後に本文から辿れない語「harm (b)」**
  - 位置と引用: discussion.tex:8 と main.txt:1212「The link to named writers (harm (b))」。(a)・(b) の定義は付録 A の main.txt:1770-1771 にしか無い。
  - なぜ問題か: 本文だけを読む読者には、記号が未定義のまま出てくる。
  - 解消の条件: 「(harm (b))」を消す。§3.4 の main.txt:274-275 の文「a link would also tie the log to a named person」で意味は足りている。
  - 自信: 高

- **[severity: minor] N7. 一つの公開の中で ε をどう配るかの具体例が本文に無い**
  - 位置と引用: main.txt:1088-1090「We release the ten measures (k = 10) or one measure (k = 1, each measure evaluated as its own release, so its ε is that of a single release)」。付録の main.txt:2630「the ten such releases about the same writers spends 10ε by sequential composition」。
  - なぜ問題か: 「one measure は ε = 0.25 でも保てた」（図 4 の題）を、公開する側は「測度ごとに別々に出せばよい」と読みかねない。合成の注意は付録にしか無い。
  - 解消の条件: 図 4 の題か表 7 に「10 の測度を別々に出すと合計の ε は 10 倍」を 1 句で足す。
  - 自信: 中

- **[severity: nit] N8. overfull 12（carryover 11）** — context-A の測った値。投稿前に組版を直す。自信: 高

## 5. 総合の推奨: major

1. 事前登録した照合の評価（§7）は堅く、強い攻撃者を基準にした評価（H1）と下限という限定がよく保たれている。JEDM の読者にとって明確な寄与である。
2. 一方で、見出しの数値（ε = 1・0.05 以内・1 課題に約 1,200 人）は雑音 1 回分の最大値で、4 課題の平均にしか当たらない。持ち帰りの表 7 は別の基準（ε = 0.5）を示しており、公開する側が明日の判断に使うと誤りうる。
3. 出す前の検査は手順にはなったが、公開されるコードでは回せず、「判定できない」の結末も無い。いずれも主に書き直しと既存の再標本の再集計で直せるので reject ではなく、要の数値に関わるので minor でもない。

## 6. 読めなかった範囲と注入の疑い

- 読んだ範囲: main.txt の 1〜1612 行（抄録・本文 §1〜§10・必須の 3 節・参考文献の大半）、1650〜1775 行（付録 A の一部）、2800〜2889 行（付録 G の表 24・人数の近似・回帰係数）。carryover-R2.md・context-A.md。接地の 3 本は該当する箇所を grep と部分の読みで見た。tex のファイルは grep で行番号を確かめただけ。
- 読んでいない範囲: 付録 B〜F・H の大部分（main.txt の 1776〜2799 行と 2890 行以降）。generated/*.tex の個々のファイル、proposition2_curve.py、preregistration.en.md。誤植（carryover 10）は読んだ範囲でしか確かめていない。接地の論文の全文（Borgman・Hanisch・Edwards は該当の段だけを読んだ）。
- 注入の疑い: なし（読んだ範囲に、査読者や LLM に向けた指示の文は見当たらなかった）。