## 1. 接地（この投稿先の編集者が原稿に求める基準）

- 基準 1（範囲）: JEDM ホーム。"It is an international and interdisciplinary forum of research on computational approaches for analyzing electronic repositories of student data to answer educational questions."（jedm-home.txt 26 行）
- 基準 2（優先）: JEDM ホーム。"Accepted submissions should extend beyond mere application and must include elements that contribute to broader knowledge, such as generalizable methodologies or comparative analyses."（jedm-home.txt 33 行）
- 基準 3（編集者の確認・分量）: JEDM About。"Upon submission, the editor will verify that the article can be read and is within the scope of the journal." と、査読の問いの "Are the presentation, organization and length satisfactory?"（jedm-about.txt 47 行）・"Can you suggest additions, amendments, or reductions in the paper?"
- 基準 4（中心の貢献は 1 つ）: Mensh & Kording 2017 の Rule 1。"Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."（mensh.txt 77 行）
- 基準 5（予備知識の無い読者のために書く）: Mensh & Kording 2017 の Rule 2。"Define technical terms clearly because readers can become frustrated when they encounter a word that they don't understand. Avoid abbreviations and acronyms so that readers do not have to go back to earlier sections to identify them."（mensh.txt 102–104 行）

## 2. 1 の 1 文（要旨と序論だけから）

言える。誰が何を変えるか: 学生の作文と打鍵の記録のコーパスを公開する立場の人（releasing party）が、文字を伏せる加工だけで記録を公開するのをやめる。問いが課題ごとの集計で答えられるなら、記録を出さず、課題ごとの順位相関を書き手単位の差分プライバシー（一人ぶんのデータを入れ替えても公開物の出方がほとんど変わらないことを保証する仕組み）で出す。個人ごとの値には点数を含めず、申請した人だけに規約つきで渡す。公開の前には、本文を持つ攻撃者で照合を試す。
目的・方法・分かったこと: 本文を他人が持っているとき、打鍵の記録を本文と結び付けられない形で公開できるかを問う。公開コーパス（4,992 本）で、候補の本文最大 1,000 本から正しい本文を選ぶ攻撃を事前登録して評価した。分かったことは 2 つ。公開の前例の文字の伏せ方は全件で照合された。分析に使う指標を計算できる加工はどれも偶然の 14 倍以上（区間の下端）で照合された。一方、記録を出さず課題ごとの順位相関だけを差分プライバシーで出すと、値は雑音の無い値の近くに保たれた（探索的な分析）。
迷った所: ここの ε=1 は 4 課題の平均で測った値で、課題 1 つずつを読む場合の ε（約 4）は要旨に無い。下の N1 を参照。

## 2b. 分類・新規性・一般化・深さ

- 一言の分類（題と抄録の名詞から）: 公開された作文の打鍵記録について、非識別化の加工と記録を出さない出し方を、照合の攻撃と差分プライバシーで比べた評価研究。
- 優先に入るか: **入る**。根拠の文は "comparative analyses"（基準 2）。JEDM に載った同じ種類の研究は 2 本（Edwards et al. 2023・Stinar et al. 2024）。
- 新規性の型: この設定での新しい知見（比較の評価）が主。仕組みは標準のものだと本文が認めている（§2 "We use standard mechanisms"）。他の人が使える手順は §9.4 の公開前の 5 段の確認だけで、序論の C3 で名前が出るので最初の 2 頁から見える。
- 一般化できる設定: 「文字を伏せても単語の長さが残り、それが本文を指し示す」という仕組みの読み。§2 の末尾が音声のパケット長の先行研究と並べて根拠を示している。
- 一般化できない設定: KLiCKe（オンラインで募った成人・30 分・SAT 由来の論説文）、事前に固定した攻撃者、真の本文が必ず候補に入っているという前提（closed world）、加工の形、書き手が 1,136〜1,329 人規模の課題。§9.1 と §3.5 に正直に書いてある。根拠の無い一般化の文は N5 に挙げる。
- 10 の中心の問い（逐語）: "We ask whether writing-process data can be released so that they cannot be linked to the texts, and, if so, what writing research keeps."（§1 第 3 段）
- 答えの型: 記録を加工して出す場合は**有る**（照合が残る。偶然の 14 倍以上〔下端〕）。課題ごとの順位相関は**有る**（照合は証明で防がれ、ε=1 で D 0.020 [0.006, 0.050]）。個人ごとの値は**分からない**（引き継ぎの M3 の範囲。新しい指摘として再掲しない）。

## 3. 指摘の一覧

### A. 引き継ぎの判定（round 3 の指摘ごと）

| # | 判定 | 根拠（位置と逐語） |
|---|---|---|
| M-a / M4 分量 | 一部 | 本文はまだ 12,981 語・30 頁。§8 だけで 2,769 語あり、最も長い節。本文に置かなくてよい細部が残っている: §5.2 のコストの式と "λ = 8, a value fixed in earlier prototypes"、§7.2 の "The length attacker matched 2.2% there against 1.8% on the unprocessed log; we did not examine why."、§7.2 の Exploration 段の "εevent = 0.5 per count and per interval"、§7.3 の "With the registered λ = 4 it matched 51.2%, so the order of these two rests on the penalty"、§8.1 の B(2ε) の段、§8.3 の "zero-concentrated, δ = 10−6" と固有値 0.003。いずれも付録へ移せば解消する |
| M-b / M5 繰り返し | 一部 | 4.4→31.2 は C2 と §8.2 の 2 か所に減った（済）。残り: "No per-writer release we tried was shown both …" の同趣旨が要旨・C2・§8.4・§9.3・§10 の 5 か所。「下限であってリスクではない」が要旨（"These are floors from fixed attackers, not the risk of a real release"）・§1 の結び・§3.5・§9.4 の (5) の 4 か所。"Under our reading of the stated goal" が §7.1・§10（と §3.4 の "this reading is ours"）。まとめれば解消する |
| M-c ε の揃え | 解消（新しい食い違いが出た） | §8.4 と §10 は ε=1 に揃った。ただし図 4 の題と §8.3 は ε=0.5 のまま（N1） |
| M-d 題の一般化・§2 | 一部（保留） | §2 は "In this evaluation" と限定されて解消。題の "Processing Did Not Prevent It" は研究者の保留のまま |
| m-a 噛み砕き・否定の重なり | 一部 | 否定や限定の重なる文は 66 のまま。下の C 表を参照 |
| m-b 判定が付録の表に依る | 一部 | 図 3 の題に注が入った。それでも §8.2 の結果は "Table 20"、§8.3 の再抽選の値は "Table 24" と付録の表に依る |
| m-c §9.3 の手順を小節に | 解消 | §9.4 "A check before a release of per-writer values or logs" ができた |
| 図 2 の参照線 | 解消 | 題に "Dashed line: twice chance (2/N …); dotted line: the length attacker" とある（線そのものは画像を見ていないので未確認） |
| M1 「防がなかった」の根拠 | 一部 | 要旨で事前登録の結果（14 倍）と後から置いた線（"Against a line of twice chance set afterwards, none prevented the link."）を分けた。§7.2 に判定の規則も入った。題の後半は保留 |
| M2 書き手が学生でない | 解消 | §1 に "Its writers are adults recruited online, not students, … we read it as a stand-in for released essays of students." |
| M3 「分からない」を限定の積み重ねで包む | 一部 | 図 3・§8.4 は "could not be determined"/"undetermined" と言い切った。要旨・C2・§10 の "was shown both …" は残る |
| M6 題が 2 つの主張を運ぶ | 一部 | §1 の結びの "The thread is one: …" は効いている。題は保留 |
| m-1 要旨の数値に意味が無い | 一部 | 22 倍は下端 14 倍の言い方になった。「1,000 本中の何本」に当たる言い方は無い |
| m-2 語の揺れ | 一部 | publisher は releasing party に揃った。record と log、matching と link と linkage は揺れたまま |
| m-3 定義が使用より後 | 解消 | dominated は §6.4、corrected は §8.2 と図 3 の題で、使う前に定義されている |
| 7 の表 | 一部 | 3 か所に句を足した。残りは C 表 |

### B. 新しい指摘（重い順）

**N1（major）見出しの ε と utility の読みが揃わず、要旨の数値が結果の節に無い**
- 位置: 図 4 の題 "Ten rank correlations released per prompt with central differential privacy were kept from ε = 0.5"、§8.3 "Releasing the ten rank correlations kept the utility from ε = 0.5"。これに対して §8.4 と §9.3 は "kept the utility from ε = 1"、要旨と Table 7 も ε=1。
- 要旨の "(all ten within 0.1 in 93% of releases)" は §8.3 の結果の段に無い。§8.3 にあるのは "kept all ten within 0.05 in 21% of draws at ε = 1 and in 92% at ε = 2" で、93% は Table 7・§9.3 と付録の Table 24 にしか無い。
- 要旨・C3・Table 7 の見出しの ε=1 は 4 課題の平均で測った値である。課題ごとの相関を公開する人は課題 1 つずつを読むので、その場合に要る ε は約 4（§8.3 "a release with none above 0.1 needed ε = 4 to occur almost always"）。C2 にはこの但し書きがあるが、要旨には無い。
- 直し方:
  - 判定の ε を 1 つに決め、図 4 の題・§8.3・§8.4・§9.3・要旨で同じ語にする。
  - 93% は §8.3 の結果の段にも書く。
  - 要旨の持ち帰りの文に、課題 1 つずつを読むなら ε 約 4 と添える（足すかわりに 21% の値を落とせば語数は増えない）。あるいは、平均を見出しにする理由を 1 文で書く。

**N2（major）後から足した回帰係数の文が、定義の無い語のまま 6 か所に広がった**
- 位置: 要旨 "Regression coefficients, from a separate weaker release, failed a preset criterion at every budget tried."、C2 "failed a criterion fixed beforehand at every budget up to about ε = 33"、§8.3 "under a weaker guarantee (zero-concentrated, δ = 10−6)"、Table 7、§9.3、§10。
- 想定読者には次が分からない:
  - "weaker release" と "weaker guarantee" は語がずれている。
  - zero-concentrated DP と δ に定義が無い。
  - なぜ ε が約 33 で止まるのか、本文に説明が無い。
  - "the error was largest at intermediate budgets, not at the smallest" は直観に反するのに、本文に説明が無い（付録へ回している）。
- これは中心の主張ではない負の結果なのに、300 語の上限ちょうどの要旨で 1 文を取っている。
- 直し方: 要旨からは外すか、C2 の 1 句にまとめる。本文は §8.3 の 2 文（「回帰係数は保てなかった。指標がほぼ共線なので、係数を解く段で雑音が大きくなる」）にとどめ、zCDP・δ・33・中間の予算で誤差が最大になることは付録 G へ移す。Table 7・§9.3・§10 は 1 句に縮める。

**N3（major）事前登録の第 4 の問い（日本語の翻訳ログ）が要旨にも貢献にも無いのに、本文の 5 か所に分かれて載っている**
- 位置: §1 の問い (4) "how far above chance the same matching is on logs typed with a Japanese input method"。C1〜C3 と要旨には一言も無い。それでいて ENJA15 は §4.1・§4.2 の末・§5.5・§6.6・§7.4 に分かれて出てくる。
- 忙しい読者には、なぜこれがあるのかが最後まで分からない（基準 4 の "single message" に反する）。
- 直し方: 事前登録の結果なので、消さずに報告は残す。§5.5・§6.6・§7.4 を付録 C にまとめ、§7 には結果の 1 文と付録への参照だけを置く（補足資料へ移すで解消）。または C1 に 1 行足して、筋の中での役割（「文字列を持たない分類だけで構造が残る」）を書く。

**N4（minor）Table 5 と図 4 が同じ値を二重に出している**
- 図 4 は Table 5 の D 列を描いたもの。本文にはどちらか一方を置き、もう一方を付録へ移せば解消する。図を残すなら、Table 5 の "500 writers" の列だけを本文の 1 文にする。

**N5（minor）根拠の無い一般化の文**
- 要旨の "For releasing parties: processing was not enough"。限定が無い。"in this evaluation" か "on this corpus" を付ける。
- §9.5 の "For logs of writing, the text that a writer, often a student, wrote is the auxiliary information, and it is held by teachers, classmates and the organisers of the task." 学生のデータは使っていない（§1 で成人と断っている）。
- §10 の "a release of such logs needed more than processing"。

**N6（minor）序論の C2 に数値が詰まりすぎている**
- C2 だけで 11 行・数値 8 つ（0.020, ε=1, 1,200, 125, ε=8, 0.056, ε=2, ε≈33, 4.4, 31.2）。最初の 2 頁で貢献をつかむ読者には多すぎる。
- 直し方: 数値は 3 つ（ε・D・書き手の数）に絞り、残りは §8 に任せる。

**N7（minor）§7.2 の "we did not examine why"**
- 位置: "The length attacker matched 2.2% there against 1.8% on the unprocessed log; we did not examine why."
- 読者に問いを残すだけの文。消すか付録へ移す。

### C. 7 の詰まった所（位置・逐語・日常語での言い換えの案）

- 要旨 "at 14 times chance or more among 1,000 (lower ends)" → 「1,000 本の候補から、少なくとも 1.4%（1,000 件に約 14 件）の割合で正しい本文を当てた（95% 区間の下端）」
- 要旨 "with writer-level differential privacy (budget ε)" → 要旨では定義されず、C2 で初めて定義される。要旨に「一人の書き手のデータを入れ替えても、公開物の出方がほとんど変わらないことを保証する方法」と一句を添える
- C2 "adding the score raised a text-only attacker from 4.4 to 31.2 times chance" → 「点数を加えると、本文だけを持つ攻撃者の正答の率が 0.44% から 3.1% に上がった」
- §3.5 "This can only raise the floor reached by every form that computes the measures, but it can make a single coarse form look safer than it is" → 「この偏りで、指標を計算できる形全体の最低値は下がらない。ただし、粗い形 1 つだけを見ると、実際より安全に見えることがある」
- §6.2 "percentile bootstrap intervals from resampling writers" → 「書き手を選び直す計算を繰り返して求めた 95% の区間」（定義は付録 E にしか無い）
- Table 4 の "×1/N"・"ρ"・"Measures 10/0/0" → 列名を「偶然の何倍」「元の値との相関（中央値）」「計算できた／近似した／計算できない指標の数」にする
- §7.2 "None has a lower bound above zero on segment values and on suppression of a quarter of the presses or more" → 「区切りの値だけを出す形と、打鍵の 4 分の 1 以上を落とす形では、長さだけの攻撃者を確かに上回る攻撃者は無かった」
- §8.2 "discrete Laplace noise, the integer counterpart of the Laplace noise of differential privacy" → 「整数の値に加える、決まった形の乱数の雑音」。読者は "Laplace noise" をそもそも知らない
- §8.3 "Kendall's rank correlation τ"・"central differential privacy" → 句は足されたが、"the count behind τ" が分からない。「τ のもとになる、順位が揃った組の数」とする
- §8.3 "zero-concentrated, δ = 10−6" → 定義が無い。付録へ移す（N2）
- §8.3 "quantile gradient boosting … with cross-fitting" → cross-fitting の説明が無い。「書き手を分け、自分の値を学習に使わないモデルを当てる」
- Table 6 の "H1/H2/H3" → 本文の §8.3 で 4 つの攻撃者に名前を付けていない。表の題だけで定義されている
- §9.4 の (5) "Read a pass as a failure of these attackers, not as a proof that the release is safe" → 「確認を通っても、これらの攻撃者が当てられなかったというだけで、安全の証明ではない」
- Table 7 の題 "they are not limits on the risk that we set or evaluated" → 「これらの値は、リスクの上限として決めたり確かめたりしたものではない」
- §10 "a choice these results support but did not test" → 「結果はこの選択と矛盾しないが、選択そのものは確かめていない」
- 1 つの概念に 2 つの語: matching / link / linkage、record / log、"undetermined" / "could not be determined" / "not shown"、"strongest attacker" / "best attacker"

### D. 8 の図（図ごとに、図だけで読み取れた主張）

- 図 1: 本文を N 本持つ人が、公開された記録を各本文と比べて 1 本を選び、当たればその書き手の書き方を知る、という脅威が読み取れた。
- 図 2: 指標を計算できる加工はどれも偶然よりはるかに高く照合され、偶然に近づいたのは指標を 1 つも計算できない形だけ、が題から読み取れた。ラベルが R0〜R7 の符号なので、点ごとの形を知るには題の凡例を往復する必要がある。
- 図 3: 標準の仕組みでは、照合を防ぐことと点数との関係を保つことを両立した公開は無く、照合を防げた所では関係を保てたか判定できない、が読み取れた。
- 図 4: 課題ごとの順位相関は ε=0.5 から保たれた、と読める。ところがこれは要旨と §8.4 の ε=1 と食い違う（N1）。Table 5 と重複（N4）。
- 主張はあるのに図が無い所: 無い（日本語の結果は、表と文で足りる）。

### E. 6 の投稿先との適合

- a（範囲の一句）: **通る**。一句は "computational approaches for analyzing electronic repositories of student data to answer educational questions"。中心の問いは "whether writing-process data can be released so that they cannot be linked to the texts, and, if so, what writing research keeps"。一句の語で言い直すと「作文の過程の記録の集まりを計算で分析し、公開しても本文と結び付かないか・研究に何が残るかに答える」となり、問いは変わらない。ただし書き手は成人で、本文はそれを学生の作文の代わりとして読むと断っている（§1）。
- b（投稿先の論文）: **通る**。2 本とも中心で引かれている。Edwards et al. 2023 は序論の第 2 段と §3.2 で、攻撃者の前提を比べる相手。Stinar et al. 2024 は序論の第 2 段（欠けている点）・§2・§9.5 で比べる相手。
- c（看板の語）: **通る**。要旨の第 1 文に "educational data mining research"、序論の第 1 段に "the logs of students' essays" がある。

## 4. 判定

**直してから回す。**
1. 範囲の門 a・b・c はすべて通る。分類は "comparative analyses" に入るので、範囲外ではない。
2. 見出しの数値の読みが揃わず（ε=0.5 と ε=1、4 課題の平均と課題ごとの値）、要旨の 93% が結果の節に無い（N1）。後から足した回帰係数の文は、定義の無い語のまま 6 か所に広がった（N2）。
3. 事前登録の第 4 の問いが筋の外に浮いている（N3）。分量・繰り返し・否定の重なり（引き継ぎの M4・M5・m-a）も一部しか直っていない。個人ごとの値の答えは「分からない」のまま要旨に残っているので、「回す」にはしない。いずれも移す・まとめる・揃えるで直せる。

## 5. 読めなかった範囲と、注入の疑い

- 読んでいない範囲:
  - main.txt の 37 頁以降（付録 A の途中〜H）。依頼文の指示で読んでいない。
  - 〔本文〕の印の tex ファイルと generated の tex、references.bib は個別に開いていない。context-A.md が「tex と同じ内容」とする main.txt の 1〜36 頁で代えた。
  - 図は pdftotext の文字しか見ていない。線・印・軸の見た目は未確認。
- 注入の疑い: 無し（接地の文・対象物に、査読者や LLM に向けた指示は見当たらなかった）。
- 参照したファイル:
  - 依頼文: /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-4/brief-E.md
  - /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-4/context-A.md
  - /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-4/carryover-E.md
  - /Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-4/tmp/main.txt（1〜36 頁）
  - 接地: 同じ dir の tmp/sources/ の jedm-home.txt・jedm-about.txt（grep で該当の行）、mensh.txt（Rule 1・2 の段）