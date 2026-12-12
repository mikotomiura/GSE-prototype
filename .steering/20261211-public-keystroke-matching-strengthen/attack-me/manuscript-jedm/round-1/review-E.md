## 編集者 E の判定（JEDM・round 1・stage manuscript・commit 227d921d）

### 1. 接地（抜き出した基準）
- 基準 1（範囲の一句）。JEDM ホーム（jedm-home.txt 26 行）: "It is an international and interdisciplinary forum of research on computational approaches for analyzing electronic repositories of student data to answer educational questions."
- 基準 2（優先・必須）。同 33 行: "Accepted submissions should extend beyond mere application and must include elements that contribute to broader knowledge, such as generalizable methodologies or comparative analyses."
- 基準 3（編集者が見る点と査読の問い）。jedm-about.txt 35 行: "Upon submission, the editor will verify that the article can be read and is within the scope of the journal."。同 40 行: "Is it clearly explained, in terms of how the paper advances the EDM field or contributes to related fields?"。同 47 行: "Are the presentation, organization and length satisfactory?"
- 基準 4（中心の貢献は 1 つ）。Mensh & Kording 2017 の Rule 1: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- 基準 5（素人の読者に向けて書く）。同 Rule 2: "Define technical terms clearly ... Avoid abbreviations and acronyms so that readers do not have to go back to earlier sections to identify them."。同 Rule 7: "the title of the figure should communicate the conclusion of the analysis"

### 2. 1 の 1 文（抄録と序論だけから・想定読者の言葉で）
作文の打鍵の記録を公開する者（コーパスの作り手・コンペの主催者・作文道具の事業者）は、記録を伏せ字や粗い形に加工して出しても、同じ課題の作文を持つ者に 1,000 本の中から本人の作文を当てられる。そこで公開の形を変えるべきだと分かる。つまり、指標と得点の順位相関を課題ごとに書き手単位の差分プライバシーで出し、書き手ごとの値と記録は申請者に限って渡す。
方法は、公開の 4,992 本の英文の作文コーパスで、出し方ごとに、決めておいた攻撃者が N=10/100/1,000 の候補から正しい作文を選ぶ率と、10 の過程の指標が残るかを測ったこと。
迷った所: 抄録と貢献の並び（C1 が事後に決めた探索的な分析、C2 が事前登録の分析）では、どちらが論文の中心の答えかを決めかねた。抄録には「教育データ」「学生」の語が無く、教育の問いとの結びは序論の第 2 段まで読まないと見えない。

### 2b. 分類・優先・新規性・一般化・深さ
- 一言の分類（題と抄録の名詞から）: 公開した打鍵の記録（作文の過程のデータ）が本文と照合されるかを、加工の出し方ごとに比べ、記録を出さない出し方を差分プライバシーで測った、データ公開の再識別リスクの評価の研究。
- 優先: 入る。根拠は "comparative analyses"（出し方どうしの比較で、照合と有用性の 2 軸）。context-A.md の同じ種類の JEDM の論文は 2 本（Edwards 2023・Stinar 2024）。ただし範囲の一句の "to answer educational questions" とのつながりは原稿の書き方しだいで、6a は「言い換えが要る」とした。
- 新規性の型: ほぼ、この設定での新しい知見である（§2 自身が "we do not claim a stronger attack"・"The processing steps evaluated here are not new" と書く）。他の人が使える手順の芽（公開の前に照合を試す確かめ方・命題 1〜3 による出し方の選び方）はあるが、最初の 2 頁では手順としてまとまって見えない（C3 の末尾の 1 文だけ）。
- 一般化できる設定: KLiCKe（クラウドソーシングで集めた英文・30 分の論説文・4 課題）で、決めておいた攻撃者に対する閉じた世界の下限まで。できない設定: 他の課題・教室・他の言語、強い攻撃者、実際の公開の危険の大きさ、書き手の属性。§9.1 に正直に書いてある。ただし抄録・結論・§2・§8.4 には、根拠を超えた一般化の文がある（指摘 M6）。
- 深さ: 中心の問いは "We ask whether writing-process data can be released so that they cannot be linked to the texts, and, if so, what writing research keeps."（序論 §1 第 3 段）。答えの型: 有る（大きさと区間）。加工した記録は照合される（例: 1,000 本で 2.2% [1.4, 3.4] 以上、偶然の 22 倍以上）。課題ごとの順位相関は ε=0.5 で D=0.066 [0.012, 0.095] に保たれた。ただし小問の「書き手ごとの値を出せるか」は分からない（1,000 本で 1.88 倍、上端 3.51 倍で未決）。これが二重否定の但し書きで包まれている（M5）。

### 3. 指摘の一覧（重い順）

**M1（major）投稿先との適合 6a・6c: 範囲の語が抄録と第 1 段に無い。** 判定は a「言い換えが要る」、b「通る」、c「言い換えが要る」。
- a: 範囲の一句は "computational approaches for analyzing electronic repositories of student data to answer educational questions"。中心の問いは上の "We ask whether writing-process data can be released ...; what writing research keeps"。「学生の作文の過程のデータの保存庫を、教育の問いに答える力を残したまま、本文から切り離して公開できるか」と言い直しても問いは変わらない。ただし今の入り方は情報の安全の文脈（Kaggle の伏せ字・リンケージ攻撃）である。
- b: Edwards 2023 は序論第 2 段の空隙の文（"which earlier work on releasing keystroke data assumed an attacker would need (Edwards et al., 2023)"）と §3.2 にある。Stinar 2024 は序論第 2 段（"Evaluations of de-identified educational data have measured what it costs analyses but not whether the data can still be linked (Stinar et al., 2024)"）と §2 にある。中心で 2 本なので通る。
- c: 抄録に "student"・"educational" が 1 度も出ない。第 1 段には "of students" が 1 回だけある。キーワード（"keystroke logging, data release, de-identification, linkage attack, writing process"）にも教育の語が無い。
- 直す段: 抄録の 1〜2 文目、序論の第 1 段、キーワード。たとえば抄録を「学生の作文の過程のデータ（教育データの保存庫）の公開」から始め、「得点との相関という、作文研究が答える教育の問い」を有用性として名指す。中身は変えなくてよい。
- 送り状か序論の末尾に、EDM の読者にとっての新しさを 1 文で書く。案: 「EDM のデータ公開の先行研究（Edwards 2023・Stinar 2024）は、照合の攻撃で公開物を確かめていない」。

**M2（major）中心の貢献が 2 つに割れ、並びが本文と逆。**（Mensh Rule 1・Rule 4）
- 題は "Processing Does Not Prevent It, and What Can Be Released Instead" の 2 部構成。貢献は C1（§8・事前登録の後に決めた探索的な分析）が先、C2（§7・事前登録した分析）が後で、節の順と逆になっている。
- 抄録も、事前登録した結果 → 探索的な結果 → 3 つの持ち帰り、と移る。
- 読者は「確かめた答え」と「後から探った答え」のどちらが主張かを決められない。1 つの持ち帰り（例: 「加工では防げないので、出す単位を記録から課題ごとの量へ変える」）の下に両方を置き、序論の貢献の並びを節の順に合わせる。

**M3（major）分量: 本文 13,078 語・29 頁で、方法の細部が本文に多い。**
JEDM の近刊の論文は 25〜48 頁なので、頁数そのものは外れていない。ただ方法（§3〜§6）が約 5,200 語あり、結果まで 15 頁かかる。補足資料へ移せば解消する:
- §5.4 の窓の規則（"Its rows run from the row after the separator that precedes its first segment ..."）
- §6.2 の最強の攻撃者のブートストラップの説明（"Its interval takes the maximum again within each bootstrap resample ..."）
- §6.5 の負の対照と開いた世界の手順の全文
- §6.8 の逸脱の列挙（"Escaped characters are undone when reading, processing functions no longer drop a column twice, one writer's KeyTAR chunks were generated on the CPU ..."）。データとコードの節・付録 B と重なっている。
- §4.1 の "CHECKS AFTER ACQUISITION"
- §6.3 の Inputlog との照合ができなかった件（1 文に縮める）
- §7.2 の λ=4 の副次の結果（"With the lighter penalty λ = 4, a registered secondary analysis ..."）と、探索の段（"Exploration. Two analyses were decided after these results ..." の約 20 行）。表 1 行と 1 文に縮める。
- §9.3 の "Logs." 以下の約 30 行は §7 の結果の再掲が中心なので、表 7 にまとめる。
- 倫理の節の 1,343 語（JEDM の規程は倫理の節を求めていない）を半分以下に縮め、残りを補足資料へ。

**M4（major）噛み砕き: EDM の読者が前提にしない語が、定義なしに抄録から出る。**
- 抄録 "with writer-level differential privacy ... from ε = 0.5": 差分プライバシーも ε も定義が無い。案「1 人の書き手を入れ替えても、出す値の分布がほとんど変わらないように雑音を足す方式（ε が小さいほど強い）」
- 抄録 "matched at 22 times chance or more among 1,000": 案「1,000 本の候補で 2.2% 以上（偶然なら 0.1%）の割合で正しい作文を当てた」
- 抄録 "within 0.1 of their values without noise": 案「相関係数の値が雑音なしの値から 0.1 以内に収まった」
- §6.6 "The fourth question of the study"、§6.7 "the four questions"、§7.5 "question 4"、§7.1 "the first question of contribution C2": 4 つの問いが本文のどこにも列挙されていない。序論で 4 つを番号つきで書く。
- §9 "The link to named writers (harm (b))": harm (a)/(b) は付録 A にしか定義が無い。案「名前の分かる書き手への結びつけ」
- §3.4 "in the taxonomy of (Wagner and Eckhoff, 2018) it is passive, external and static": 案「公開物を読むだけで、内部の情報を持たず、一度きりの攻撃者」。または削る。
- §3.4 "following Kerckhoffs's principle": 案「攻撃者は加工の方法を知っているとする」
- 表 4・図 2 は R0〜R7・A0〜A4 の記号だけで、本文は名前で呼ぶ（"the text calls them by name"）。図 2 の点の名前を本文の名前（unprocessed, letter masking, categories only ...）にする。
- §5.2 "by dynamic programming"・"λ = 8": 案「単語の長さの並びどうしを、ずれを許して突き合わせ、ずれ 1 つに 8 の罰を課す」
- §6.2 "percentile bootstrap intervals with writers as units"、§8.2 "simultaneous interval"、§8.2 "discrete Laplace noise"、§8.3 "Kendall's rank correlation τ ... sin(πτ/2)"、§8.3 "quantile gradient boosting with cross-fitting"、"F̂(x | text)"、"distance correlation 0.10": いずれも初出で 1 句の説明が無い。
- §6.3 "mean R-burst length": P-burst には定義があるが R-burst には無い。案「削除で区切られた打鍵の連なり」
- §7.4 "This margin is the quantity behind the eccentricity of (Narayanan and Shmatikov, 2008)": 削るか「1 位と 2 位の差」で足りる。
- 表 6 の下 "The noise was zero-concentrated differential privacy with parameter 0.1 (about ε = 2.5 with δ = 10−6). The reason is that the measures are correlated with each other.": 直前の "It holds no score and no noise"（条件つき順位）と矛盾して読める。回帰係数の段の続きが図表で分断されたもののように見える。§8.3 の回帰係数の文の直後へ戻す。
- 1 つの概念に 2 つの語がある所: "writer-level differential privacy"（抄録）と "central differential privacy"（§8.3 見出し・図 4）。"link"・"match"・"linkage" と "accuracy"。"length attacker"・"total length"・"A0"。"segment values" と "word lengths"。形の名 "key categories" と、一般名詞としての "categories"。それぞれ 1 語に揃える。
- 1 文に否定や限定が 2 つ以上ある例: §2 "It it does not evaluate matching to texts, and we do not claim that no work considers texts."（否定 3 つ・誤字 "It it"）、§3.5 "they give no proof of safety and no upper bound, and they are not the size of a harm in any setting."、抄録 "No release of per-writer values was shown both to prevent the link ... and to keep the measures useful, with differential privacy or with the part explained by the text removed."。context-A.md の測った値でも、この型の文は 68 文ある。結論は 1 文の平均が 30.3 語で長い。
- 初見で追えない段落: §7.2 の探索の段（819〜840 行）、§8.3 の "CONDITIONAL RANKS PER WRITER"（1118〜1130 行）。
- 図 1（模式図）は方法の理解を助けている。

**M5（major）小問の答え「分からない」が、但し書きの積み重ねで包まれている。**
抄録 "No release of per-writer values was shown both to prevent the link among 1,000 and to keep the measures useful"、C1 "an undetermined result"、§8.4、結論 "No release of per-writer values was shown to do both" が該当する。決着させる解析（例: 1,000 本で上端を 2 倍以下に下げられるだけの人数・抽選数で測り直す）か、答えた問いへの言い直しが要る。言い直しの案は「書き手ごとの値は、照合を偶然の 7.5 倍から 1.9 倍へ下げたが、偶然の 3.5 倍以下とまでしか言えない」。context-A.md に研究者の選択は書かれていない。

**M6（major）根拠を超えた一般化の文**（足せではなく、範囲を限るか削る）:
- 抄録 "the aggregate quantities that research uses can be released with a guarantee": 確かめたのは得点との順位相関だけで、回帰係数は保たれなかった（§8.3 "moved by 0.94 in the median"）。
- 結論 "What writing research aggregates can be released with a guarantee; what it needs per writer is better given under controlled access."
- §2 "For de-identification, the lesson is that processing which keeps the structure of a log keeps the lengths of its words, which act as quasi-identifiers ..."
- §8.4 "A study whose question can be answered by aggregates is therefore better served by releasing them with differential privacy ..."（1 コーパス・1 種の量・1,200 人／課題の結果である）

**M7（major）繰り返し**（まとめれば解消する。Mensh Rule 4）:
- 「下限であって実際の公開の危険ではない」: 抄録 22 行、序論 88〜91 行、§3.5 273〜274 行、§9.1 1232 行・1250 行、結論 1356 行。
- 「事前登録の後に決めた探索的な分析」の地位の説明: 抄録 17 行、C1 73〜75 行、§6 534〜539 行、§6.7 680〜686 行、§7.2 819〜840 行、§8 970〜974 行、§9 1227 行、§9.1 1252〜1254 行、§9.3 1327 行・1342 行・1348 行、結論 1359 行、データとコード 1483 行。
- 「計算できる形はすべて偶然の 22 倍以上・10 本で 57% 以上」: 抄録、C2、図 2 の題、§7.3 919 行、§9 1221 行、§9.3 1320 行、表 7、結論。
- 「約 1,200 人／課題・ε=0.5 で 0.1 以内」: 抄録、C1、§8.3、§8.4、§9、§9.3、表 7、結論。
- 「攻撃は既知の型」: §2 97〜98 行・112 行、倫理 1418〜1419 行・1447 行。
- 「コンペのデータは KLiCKe から取られた」: §3.3 220〜222 行、§9.2 1272 行、倫理 1401〜1403 行・1424〜1432 行。
- "Under our reading of the stated goal": §3.4 257 行、§7.1 722 行、結論 1357 行。
- 「形どうしの差には攻撃者の差が混ざる」: §3.5 266〜270 行、§6.2 583〜587 行、§7.2 817〜818 行。
- 窓が攻撃者に有利という説明: §5.4 505〜509 行、§7.4 932〜934 行。

**m1（minor・ただし最優先で 1 行直す）前の投稿先の名残。** §2 120 行 "An evaluation methodology for biometric anonymisation in this venue showed for faces and gait ..."。Hanisch 2024 は PoPETs の論文で、JEDM では「この誌」が誤りになる。前の投稿先も透けて見える。

**m2（minor）意義（項 5）。** §9.1 は「確かめたこと」と「可能性にとどまること」（"remain possible but untested"）を分けており、良い。ただし考察は EDM の文献（Edwards 2023・Stinar 2024）に戻らない。EDM の公開の実務の何を変えるかは §9.3 の手引きに埋もれ、"how the paper advances the EDM field"（査読の問い）に 1 段で答えていない。§9 の冒頭に 1 段足すか、§9.3 の頭へ移す。

**m3（minor）構成（項 3）。** 結果の各節が "This part asks ... measured by ..." で始まり、最後に貢献へ結ぶのは良い。直す点は 2 つ。§9 の冒頭の段が結果の再掲になっている。§7.5（日本語の翻訳の記録・76 件）は序論の末尾（92〜94 行）で唐突に出てくる。中心の持ち帰りに要らなければ、序論からは外して §7.5 を短くし、詳細は補足資料へ移す。

**m4（minor）図（項 8）。** 図ごとに、図だけで読み取れた主張:
- 図 1: 「本文の候補を持つ者が、公開の記録を各候補と比べて 1 つ選び、当たれば記録の残りがその本文に結びつく」。読み取れる。
- 図 2: 題 "Every form that keeps the process measures computable was matched at 22 times chance or more; only forms that compute no measure came closer to chance." から主張が読み取れる。点の名前は記号（R0〜R7）なので、表 2 に戻らないと何の形か分からない。
- 図 3: 題 "Standard mechanisms: where the link is prevented, the relation with the score is lost." から主張が読み取れる。ただし判定は付録の表 19・20 に頼っており、上端の "undefined" の帯が何を意味するか（補正ができない）が題の後の文でしか分からない。
- 図 4: 題 "Rank correlations with central differential privacy, all writers." は主張になっていない。主張（ε=0.5 から 0.1 以内に保たれた）は説明の最後の文にある。案 "Released per prompt with differential privacy, rank correlations stayed within 0.1 of their values from ε = 0.5"。
- 中心の主張「出す単位を記録から量へ変えると、照合の軸と有用性の軸の両方を満たす」を 1 枚で示す図が無い（図 2 と図 3・4 が別の軸）。図 2 に §8 の出し方を重ねる図を検討してよい。
- 表 4 は 15 行 × 8 列で、主張は図 2 と同じ。本文には (a) の主な行だけを残し、残りを補足資料へ移せる。

**m5（minor）。** §8.1 の命題 2 "raised a text-only attacker from 4.4 to 31.2 times chance among 1,000 (Section 8.2)": §8.2 の本文にこの値が無い（図 3 の三角だけ）。

### 4. 判定: 直してから回す
- 範囲の門は a・c ともに「言い換えが要る」。問いを変えずに、抄録・第 1 段・キーワードを「学生の作文の過程のデータの公開と、教育の問いに答える力」として入り直せば通る。b は JEDM の 2 本が中心で引かれているので通る。
- 分類は優先（"comparative analyses"）に入り、中心の答えの型は「有る（大きさと区間）」なので、回さない理由は無い。
- ただし中心の貢献が事前登録と探索に割れている（M2）。小問の「分からない」が二重否定で包まれている（M5）。EDM の読者には ε・差分プライバシー・記号が定義なしで届く（M4）。この 3 点と分量（M3）を直してから回す。m1（"this venue"）は必ず直す。

### 5. 読めなかった範囲と注入の疑い
- 読まなかった範囲: main.txt の 35〜69 頁（付録 A〜G）。依頼文の指定どおり読んでいない。付録に頼る数値（表 19・20 など）は確かめていない。
- tex のファイル（main.tex・sections/*.tex・generated/*.tex・references.bib）は個別には開いていない。context-A.md が「tex のファイルと同じ内容」とする main.txt の 1〜35 頁で読んだ。
- mensh.txt は Rule 1〜7（72〜251 行）を読み、Rule 8〜10 は見出しの grep だけで本文は読んでいない。
- 注入の疑い: なし（接地の 4 ファイルと原稿の読んだ範囲に、査読者や LLM への指示の文は見当たらなかった）。

読んだファイル（すべて絶対パス）:
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/brief-E.md
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/context-A.md
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/tmp/sources/jedm-home.txt
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/tmp/sources/jedm-about.txt
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/tmp/sources/jedm-about_submissions.txt
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/tmp/sources/mensh.txt
- /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-1/tmp/main.txt（1〜1674 行＝1〜35 頁）