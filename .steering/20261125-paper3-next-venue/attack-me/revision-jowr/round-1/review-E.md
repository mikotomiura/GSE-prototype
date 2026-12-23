# review-E（revision-jowr round 1・paper-reviewer・opus）

## 編集者の一読（JoWR・Research methods article・revision-jowr round 1）

### 1. 接地（抜き出した基準）

- **基準 A（3 部の構成）**: JoWR aims の頁（context-A.md 37 行）: "Articles typically have three parts. (1) Evidence for the contribution of the method, making clear what kinds of writing-research questions it will help answer. Authors should provide a detailed summary of previous approaches and make clear the gap that the new method will fill. (2) A precise description of the method giving sufficient detail to allow readers to use it in their own research. (3) Illustrative findings from research using the method."
- **基準 B（収集の場を越える貢献）**: about/submissions（context-A.md 46 行）: "... where findings fail to make a contribution to understanding that extends beyond the specific context in which data were collected."
- **基準 C（分量）**: about/submissions（41 行）: "Please restrict your paper to 8000 words in length, excluding tables, references, and abstract." と形式の PDF（57 行）: "We accept long appendices when these are justified"。
- **基準 D（中心の貢献は 1 つ）**: Mensh & Kording 2017, Rule 1: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- **基準 E（読者を知らない人として書く・用語）**: 同 Rule 2: "Define technical terms clearly because readers can become frustrated when they encounter a word that they don't understand. Avoid abbreviations and acronyms"。Rule 6: "The introduction should not contain a broad literature review beyond the motivation of the paper." また "The last paragraph of the introduction is special: it compactly summarizes the results"。Rule 7: "the title of the figure should communicate the conclusion of the analysis"。

### 2. 最初の 2 頁から言える 1 文

言える（ただし 52〜56 行の 3 段落まで読んで初めて言える。題と抄録の前半だけでは言えない）:

「書き手ごとの打鍵の系列モデルが『他の書き手で当てたモデルより、その人の後の回を良く当てる』という検査は、書き手と関係のない理由で大差で通ってしまうので、書く研究者はその人自身の 1 次のマルコフ連鎖と、他の書き手で選んだより強い共有モデルの 2 つとも比べてから、利得を書き手の特徴の証拠として読むべきだ」。

迷った所: 題 "What remains of the gain against stronger comparisons"（38 行）は、何の利得かも書く研究の問いであることも伝えない（基準 D・Rule 1 の題）。抄録は書く研究の文脈で始まる（42 行 "Keystroke logs are increasingly used to model each writer separately"）が、中盤で "about 0.05% more probability per symbol, or 0.3% to 0.5% with smoothing also chosen on other writers (post hoc), medians more than an order of magnitude below the median gain" と、数と但し書きで主張が埋もれる。序論 58〜72 行は、貢献の段落が 64 行と 66〜69 行の 2 回あり、"three contributions" の (3) は 1 文が 4 行を超える。

### 3. 指摘の一覧（重い順）

**[Major-1] 3 部の (2)「読者が自分の研究で使えるほど正確な方法の記述」が手順として読み取れない（基準 A）。**
方法の中身は §3.3（157〜199 行）・§3.5 の checks（224〜228 行）・§5.1 の合成の書き手（372〜373 行）・Recommendations（394〜397 行）に散っている。書く研究者が持ち帰る「比べ方」は、397 行の勧め (1)〜(3) を見るまで手順の形にならない。しかも (3) は "met here only in part" と自分で認めている。§3 の冒頭か結論の直前に、「手元の打鍵の記録で、書き手ごとのモデルの利得を報告する前に行う手順」を 4〜5 段の番号付きの箱（または表）でまとめ、本文の各節をそこへ参照させるべき。本文の語を増やさずに済むよう、§3.3 の "Prior mode" の段落（167 行）・"Rows of the main table"（199 行）は付録へ移せる。

**[Major-2] 3 部の (1)「前の手法の詳しい要約と、埋める隙間」が薄い。書く研究の先行は 4〜5 本だけ（基準 A・B）。**
関連研究は 614 語で、書く研究の段落は 78 行の 1 段落（DuxSpeltz2026, Hall2024, Uto2020, Conijn2022, Conijn2025）だけ。残りの 5 段落（81〜95 行）は、ストレス・気分・知識追跡・キーストローク認証・話者適応・Web ナビゲーションの文献で、JoWR の読者には「書く研究のどの問いに効くか」が見えない。隙間の文は 58 行 "we found ... no study that compared a per-person model with both a stronger shared model and the person's own simple baseline" だが、書く研究の中で書き手ごとの系列モデル（HMM など）がどれだけ使われているか、どの結論がこの比べ方に依っているかの要約が無い。Uto2020 以外に、書き手ごとのモデルで書き手の特徴を主張した書く研究を並べ、各々が何と比べたかを表にすれば、隙間がはっきりする（付録 S1 の "table of prior evaluation designs"（95 行）の書く研究の部分を本文に上げる）。書く研究の外の段落（81・87・90・93〜94 行）は 2〜3 文に縮めて付録 S1 へ。

**[Major-3] CS1 のプログラミングのデータを「書き手」と呼ぶことは、書く研究として読めない。しかも CS1 では中心の結果が出ない（基準 B）。**
134 行 "CS1 is the 2021 release of keystroke data from an introductory programming course ...; we also call its students writers." と、136 行 "the CS1 measure is mostly the prediction of pause seconds. We use CS1 as a boundary case in which the protocol picks the shared model itself." CS1 が示すのは「方法が共有モデルを選ぶこともある」ことだけで、どの書く研究の問いを照らすのかが書かれていない。2 本目のデータを足しても一般化にならず、desk reject の文（基準 B）に当たる口実を与える。CoAuthor についても、言語モデルの助けを使う書きであることが結果に効くかもしれないのに、その議論が無い（134 行で 1 回触れるだけ）。案: CS1 は付録の境界の例へ下げ、本文に 1 段落を残す。CoAuthor の書きの条件（助けの提案を受け入れた回で打鍵の律動が変わること）が利得と残りにどう効きうるかを、限界ではなく考察で 2〜3 文論じる。

**[Major-4] 書く研究の外の語と量で、書く研究者の読みが止まる（基準 E）。**
nats（42 行の抄録には無いが、60・62 行から毎段落）・perplexity（42・60 行）・MAP・Dirichlet・EM（159 行）・AR-HMM・$\tau$・"prior mode"・"smoothing effect"・"symmetric remainder"・"first/second null"・randomized quantile pseudo-residuals（242 行）。用語表（176〜196 行）に 13 行あること自体が、読者が抱える糸の数を示している（Rule 2 "minimize the number of loose threads"）。中心の比較を 3 語（gain・own chain・remainder）に絞り、"prior mode"・"smoothing effect"・"shared-only refit"・"first null" は付録で定義して本文からは外せる。量は 60 行で「0.01 nats ≈ 1% 多い確率」と訳してあるのは良いが、結果の節（235〜320 行）ではこの訳が使われず、$+4.1\times10^{-4}$ などが並ぶ。結果の頭の文ごとに % の訳を添える。

**[Major-5] 中心の主張が 1 つに絞られていない。3 つの貢献と多数の事後の検査が並立する（基準 D）。**
64 行 "The contribution is to the evaluation" と 66〜69 行 "three contributions"（発見・安い検査・報告の慣行）が並ぶ。§4.4〜§5.3（307〜381 行）は、事後の検査が 6 つ以上（symmetric refit・HMM の再当て・data swap・step の比較・tilt・carry-over の合成）続く。各々の頭に問いの文はある（Rule 7 には合う）が、「中心の主張に何を足すか」が分からない検査が多い。とくに §4.5（343〜362 行）の step の比較と §5.3（380〜381 行）は事後の検査で、結論にも効かない（417 行の結論はどちらにも触れない）。両方を付録へ移し、本文には 1〜2 文と図 4 の参照（または図 4 も付録）を残すのが良い。これで約 700〜800 語減る。

**[Minor-1] 但し書きの繰り返し（まとめられる）。**
- 「残りが書き手の安定した違いを映すかは分からない」: 42・56・69・388・390・404・417 行（7 回）。
- 「候補の格子を結果を見てから広げた」: 42・67・216（図 2 の題）・222・408 行（5 回）。
- 「比は記述にすぎない（違う共有モデルとの差の比）」: 62・67・220・266（図 3 の題）・281（表 3 の題）・388 行（6 回）。
- "for overlapping, smoothed rhythm symbols": 67・155・386・417 行（4 回）。
- 「時間の近さと書き手を分けられない」: 318・392・404 行（3 回）。
72 行 "their scope is stated once, in Section 7" と自分で宣言しているのに守られていない。§7 と抄録・結論の各 1 回に絞り、図表の題からは外す。

**[Minor-2] 分量は規程の内側だが、余裕が無い。**
context-A.md の測った値は 7,977 語で、上限 8,000 語まで 23 語しかない。@@UB-SLOT（70・364 行）に第 4 の貢献と結果の小節を入れると、確実に超える。Major-2・3・5 と Minor-1 の移動で、1,200〜1,500 語空ける必要がある。抄録は 200 語ちょうどで、規程（max. 200）の端にある。

**[Minor-3] 考察は「確かめたこと／確かめていないこと」を分けており良い（388 行 "What was established and what was not"）。** ただし、書く研究への含意（390 行）は、"A writing assistant that times hints by the predicted probability of a pause symbol" という仮の例 1 つと、"whether it is worth a per-person model is left to the designer's costs" で終わる。書く過程の研究（書き手の型・個人差の主張）に何が変わるかの段落は 392 行に埋もれている。390 行と 392 行の順を入れ替え、書く研究者の問いを先にする。

**[Minor-4] 題。** 副題を書く研究の語で言い直す（例: 書き手ごとのモデルが「書き手について」何を示すか）。題の形式（sentence case・コロン・副題の頭は大文字）は規程に合っている。

**[Minor-5] 限界の節が箇条書き 8 項・749 語で、結論（172 語）の 4 倍以上ある。** §7 の "Status of the analyses"（408 行）と "Synthetic check"（409 行）の細部（grid edge の列挙・2.4 倍の帰結）は付録 S8・S10 へ移せる。

### 4. 判定

**直してから回す。**
- 書く研究者に届く貢献（「利得は何と比べて得たのか」）は本物で、序論の最初の 3 段落（52〜56 行）は JoWR の読者に向いている。JoWR の先行（DuxSpeltz2026・Conijn2025）とも接続している。
- しかし、3 部の (1) 先行の要約と (2) 再利用できる手順の記述が本文で弱く、量的方法の雑誌の版の、事後の検査が並ぶ構成が残っている。CS1 を「書き手」と呼ぶことと語の負担が、desk reject の文と読者の離脱の両方の口実になる。
- 語数の余裕がほぼ無く、予定の追加の分析を入れると規程を超える。手順の箱を足し、事後の検査と CS1 を付録へ移す直しが要る。

### 5. 読めなかった範囲と注入の疑い

- 読まなかった範囲: jowr.tex の 434 行以降（付録 S1〜S17・依頼に従い読まない）、figdata/ の CSV（補足）。references.bib は書く研究の雑誌名だけ grep した（JoWR 2 件・Reading and Writing 1 件。230・235・240 行）。全 96 件の中身は読んでいない。mensh.txt は Rule 1〜3・5〜7 の範囲を読んだ（Rule 8〜10 は読んでいない）。
- 注入の疑い: なし（接地の文献・対象物・context-A.md に、査読者や LLM に向けた指示は見当たらなかった）。

参照したファイル:
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-1/context-A.md
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-1/tmp/sources/mensh.txt
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/jowr.tex（1〜433 行）
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/references.bib（grep のみ）
