# 編集者 E（JEDM の担当編集者）・round 2 の判定

対象: commit dd636a87 の `manuscript-jedm/`。読んだ範囲は main.txt の 1〜35 頁（抄録・§1〜§10・必須の 3 節・参考文献・付録 A の冒頭）と、context-A.md・carryover-E.md・接地の 4 文書。〔補足〕の印のファイルは読んでいない。

## 1. 接地（この編集者が原稿に求める基準）

- **G1 範囲（jedm-home.txt）**: "It is an international and interdisciplinary forum of research on computational approaches for analyzing electronic repositories of student data to answer educational questions."
- **G2 優先（jedm-home.txt）**: "Accepted submissions should extend beyond mere application and must include elements that contribute to broader knowledge, such as generalizable methodologies or comparative analyses."
- **G3 編集者の門と査読の問い（jedm-about.txt）**: "Upon submission, the editor will verify that the article can be read and is within the scope of the journal." / "What is the scientific contribution of this submission? Is it clearly explained, in terms of how the paper advances the EDM field" / "Are the presentation, organization and length satisfactory?"
- **G4 中心の貢献は 1 つ（Mensh & Kording 2017, Rule 1）**: "Focus on a single message; papers that simultaneously focus on multiple contributions tend to be less convincing about each and are therefore less memorable."
- **G5 素人の読者に向けて書く・ジグザグを避ける（同, Rule 2・4）**: "Define technical terms clearly because readers can become frustrated when they encounter a word that they don't understand. Avoid abbreviations and acronyms" / "Only the central idea of the paper should be touched upon multiple times. Otherwise, each subject should be covered in only one place" / "Resist the temptation to use a different word to refer to the same concept"

## 引き継ぎの判定（carryover-E.md）

| # | 判定 | 根拠 |
|---|---|---|
| M1 範囲の語 | 解消 | 抄録の第 1 文 "Educational data mining studies how students write from keystroke logs"。序論の第 1 段 "Educational data mining and writing research use the logs of students' essays"。キーワードに "student writing, educational data release"。 |
| M2 貢献の割れと並び | 解消 | C1（§7）→ C2（§8）→ C3（§9.3）の順になった。題の "Processing Does Not Prevent It, and What Can Be Released Instead" も、処理では防げない → 代わりに何を出せるか、という 1 本の筋で読める。 |
| M3 分量 | 一部 | 本文は 13,078 → 12,922 語で、1.2% しか減っていない。§8 は 2,642 語のまま。本文に要らない細部がまだ残る（下の M-a）。 |
| M4 定義なしの語 | 一部 | DP と ε は C2 で定義された。次の語はまだ初出で定義が無い: "R-burst"（p.14 §6.3。P-burst には定義があり、R-burst には無い）、"δ"・"zero-concentrated differential privacy"（p.25）、"distance correlation"（p.26）、"quantile gradient boosting with cross-fitting"（p.24）、"sin(πτ/2)" で写す理由（p.24）。抄録の "ε"・"writer-level differential privacy" も定義が無い。 |
| M5 「分からない」の包み方 | 解消 | 抄録 "No release of per-writer values was shown both to prevent the link among 1,000 and to keep the measures useful."、C2 "an undetermined result"。 |
| M6 一般化 | 解消 | 抄録は "the rank correlation of each measure with the score on each prompt" に限り、"Regression coefficients did not survive the noise." と書いた。ただし題の一般化は残る（下の M-d）。 |
| M7 繰り返し | 一部 | 寄せた分のほかに、同じ文がまだ 5〜7 回出る（下の M-b）。 |
| m1 | 解消 | 本文の tex に "in this venue"・"It it" は無い。 |
| m2 | 解消 | §9.4 "Returning to educational data mining" が足された。 |
| m3 | 解消 | §9 の冒頭に数値が無い。序論に ENJA の値が無い。 |
| m4 | 解消 | 図 4 の題は主張になった。図 2 の題に凡例がある。 |
| m5 | 解消 | §8.2 に "at 31.2 times when the score was added (Table 20)" がある。 |

## 2. 1 の 1 文（要旨と序論だけから）

言える。**「作文の打鍵の記録を公開する者（コーパスやコンペのデータを出す研究者・教育データの管理者）が、文字を伏せるなどの加工だけで記録を公開するのをやめ、測度と得点の課題ごとの順位相関を差分プライバシーつきで出す（書き手ごとの値と記録は申請者に条件つきで渡す）ようにする。その根拠が、本文を持つ者による照合の攻撃で 4,992 本の公開の作文を評価した結果として、初めて示された。」**

目的・方法・分かったことを想定読者の言葉で書くと次のとおり。
- 目的: 作文の打鍵の記録を、別の所にある本文と結び付けられない形で出せるか、出せるなら書く過程の研究に何が残るかを問う。
- 方法: 本文が分かっている公開のコーパスで、候補の作文 10・100・1,000 本の中から正しい 1 本を選ぶ攻撃を、事前登録して試した。
- 分かったこと: 公開のコンペで使われた文字の伏せ字は全件で破られた。測度を計算できる加工はどれも、偶然の 22 倍以上の率で結び付いた。記録を出さずに課題ごとの順位相関を差分プライバシーで出すと、相関はほぼ保たれた（約 1,200 人／課題が必要）。

迷った所: 抄録の "22 times chance or more among 1,000" が、1,000 本中で何割に当たるかがすぐには分からない（実際は 2.2%）。

## 2b. 分類・優先・新規性・一般化・深さ

- **一言の分類（題と抄録の名詞から）**: 公開された学生の打鍵の記録の非識別化を照合の攻撃で比べた評価。それに、集計値の差分プライバシーつきの公開の評価を添えたもの。
- **優先に入るか: 入る**。根拠は G2 の "comparative analyses"。加工の形と攻撃者を並べて比べる評価であり、公開の前の確かめの手順（§9.3）も持つ。同じ種類の研究は JEDM に 2 本ある（Edwards et al. 2023・Stinar et al. 2024）。
- **新規性の型**: 主に、この設定での新しい知見（著者自身が "we do not claim a stronger attack"・"The processing steps evaluated here are not new"・"We use standard mechanisms" と書く）。他の人が使える方法は §9.3 の 5 段の確かめ。最初の 2 頁では抄録の末尾と C3 に 1 句で見えるだけで、手順としての中身は 28〜29 頁まで出てこない。
- **一般化**: 言えるのは KLiCKe（英語・30 分の論証文・クラウドの書き手・約 1,100〜1,300 人／課題）と、決めておいた攻撃者の下での下限だけ。ENJA15 は 76 件で、条件つきの補い。§9.1 に、他の課題・入力方式・属性・人数の少ない場面へは一般化しないと正直に書かれている。根拠を超える文は題 "Processing Does Not Prevent It" と §2 の "the lesson is that processing which keeps the structure of a log keeps the lengths of its words, which act as quasi-identifiers"（下の M-d）。
- **中心の問い（逐語）**: "We ask whether writing-process data can be released so that they cannot be linked to the texts, and, if so, what writing research keeps."
- **答えの型: 有る**。加工した記録の結び付きは「残る」で、その大きさは区間つき（最も低い形で 2.2% [1.4, 3.4]、1,000 本中で偶然の 22 倍）。集計値の公開で効用が「保たれる」ことも大きさと区間つき（ε=1 で D=0.020 [0.006, 0.050]）。書き手ごとの値は小問として「判定不能」と明示されている（M5 で処理済み。新しい指摘にしない）。

## 3. 指摘の一覧（重い順）

fatal は無い。

### major

**M-a（分量: M3 の残り）** 本文 12,922 語・29 頁、付録が 40 頁。本文に置く必要の無い手順の細部が残っている。どれも「付録へ移す」で解消できる。
- §6.7（p.15）"Eight analyses were added after the preregistration was fixed … These attackers are a grid of λ, an alignment of chunks …": 8 件の列挙は付録 F へ移す。本文には 1 文だけ残す。
- §6.8（p.15–16）"REGISTRATION. The plan, its parameters and its seed were registered …": "Data and Code Availability" の "REGISTERED FILES AND SEEDS" と重なる。どちらか一方にまとめる。
- §4.2 "WHAT THE COARSER FORMS KEEP"（p.8）"A drag's duration, and that of a held key when the next press follows its release, still remains as a lower bound …": 付録 B・H へ移す。
- §7.2（p.18）"On all 4,992 writers (Appendix H), with the main penalty, segment values coarsened by four reached 0.65% [0.47, 0.87] … With the lighter registered penalty λ = 4 …": 付録 H へ移す。
- §7.4 の窓（p.20）"On windows, where the draft and replay attackers are not run …": 測度が定義されない設定で、中心の主張に使われていない。2 文に縮め、残りは付録 H へ移す。
- §8.2 "JUDGING THE LINK AND THE UTILITY"（p.22–23）"the procedures then set it to infinity, so a D undefined in every resample counts as lost, and one whose interval reaches infinity from a finite lower end is undetermined": 判定の規則の細部は付録 G へ移す。
- §8.3（p.25）"Standardised regression coefficients … under zero-concentrated differential privacy with parameter 0.1 (about ε = 2.5 with δ = 10−6) …" と、p.26 の "distance correlation 0.10 … significant at the 5% level in one of two pairs of prompts": 結論（回帰係数は残らない）だけを本文に残し、計算の条件は付録 G へ移す。
- 表 4（p.17）は (a)(b) で計 28 行あり、主張に要るのは R1・R3・R3-u・R4(1)・R7 の 3 段階程度。残りの行は付録へ移す（図 2 が同じ情報を一目で示している）。

**M-b（繰り返し: M7 の残り・G5 "each subject should be covered in only one place"）** 同じ文の出る位置（全部）。
- 「書き手ごとの公開で両立したものは無い」: 抄録、C2、§8.4、§9 の冒頭、§9.3、表 7、§10 の 7 か所。
- 「回帰係数は残らない」: 抄録、C2、§8.3、§8.4、§9.3、表 7、§10 の 7 か所。
- 「条件つき順位で 7.5 → 1.9 倍・判定不能・保証なし」: C2、§8.3、§8.4、§9.3、表 7 の 5 か所。
- 「下限であり実際の公開の危険ではない」: 抄録、§1 の末尾、§3.5、§9 の冒頭、§9.1、§9.3 の手順 (5) の 6 か所。
- 「探索的である」: 抄録、C2、§6 の冒頭の "STATUS OF THE ANALYSES"、§6.7、§8 の冒頭、§9.1、§10 の 7 か所。

直し方: 抄録・C2・§8.4・§10 の 4 か所に寄せ、§9 の冒頭と §9.3 では節を参照させる（まとめる）。

**M-c（見出しの数値が 2 通り）** 抄録・C2・§8.4 は「ε = 1 から各相関が 0.05 以内」と書く。一方、表 7 は "about 1,200 writers per prompt for ten correlations at ε = 0.5"、§9.3 は "stayed within 0.1 … in the median from ε = 0.5"、図 4 の題は "kept their relation with the score from ε = 0.5" と書く。基準（各相関の最大 0.05 か、中央値 0.1 か）と ε が場所で変わり、忙しい読者には食い違いに見える。持ち帰りの数を 1 つに決め、表 7・§9.3・図 4 の題をそれに合わせるか、2 つの基準の関係を 1 句で明示する。

**M-d（題の一般化）** 題 "Processing Does Not Prevent It" は、1 つのコーパスと決めておいた攻撃者の下での結果を、無条件の一般命題として述べている。§9.1 の限定（"The results on KLiCKe are not generalised to other tasks …"）と合わない。§2 の "the lesson is that processing which keeps the structure of a log keeps the lengths of its words, which act as quasi-identifiers" も同じ型である。題を「…on a Public Corpus」のように範囲つきにするか、"Did Not" の過去形にする。

**M-e（C2 の新しさが JEDM の読者に見えない・G3 "Is it clearly explained, in terms of how the paper advances the EDM field"）** 著者は "We use standard mechanisms, and what is new in Section 8 is that measurement for writing-process data" と書く。しかし、集計値に差分プライバシーをかけて出せば書き手ごとに結び付けられないのは定義から明らかで、読者は「何が意外だったのか」を問う。意外な点は次の 3 つと読める。
- 約 1,200 人／課題で順位相関が 0.05 以内に残る。
- 125 人／課題では ε = 8 まで残らない。
- 得点を含めると書き手ごとの値が 4.4 倍 → 31.2 倍に跳ねる（命題 2）。

序論の C2 の第 1 文を、この「教育データの管理者が事前には知らなかった量」として書き直す。C2 は 14 行あるので、命題と条件つき順位の説明は §8 に任せ、C2 は 5 行程度に縮める（付録・本文へ移す）。

### minor

**m-a（噛み砕き・7）** 位置・逐語・日常語での言い換えの案を 1 行ずつ。
- 抄録 "The letter masking of one public release was matched for every sampled log." → "Logs masked as in one public release were all linked to their essays."（主語が伏せ字そのものに読める）
- 抄録 "matched at 22 times chance or more among 1,000" → "linked in at least 2.2% of cases among 1,000 candidates, 22 times what guessing gives"（意味の添えられていない倍率）
- 抄録 "from ε = 1"・"writer-level differential privacy" → 抄録で 1 句足す（"noise calibrated so that no single writer changes the release much"）か、数値を出さない。
- 序論 "ten process measures used with this corpus"（p.2）→ "ten process measures such as pause lengths, burst lengths and the share of deleted characters"（何の測度かが §6.3 まで分からない）。
- §6.3 "mean R-burst length" → "mean length of a burst ended by a revision"（定義が無い）。
- §8.3 "mapped to the scale of a Pearson correlation by sin(πτ/2)" → "converted to the scale of an ordinary correlation by a standard formula"（理由を 1 句添える）。
- §8.3 "learned by quantile gradient boosting with cross-fitting" → "estimated by a machine-learning model of the measure's distribution among similar texts, fitted on other writers"。
- §8.3 "distance correlation 0.10" → "a measure of any dependence, 0 meaning none"。
- §7.1 "The open-world area was 1.000."（§6.5 の定義から 4 頁離れる）→ "In the open-world check (§6.5), the area under the curve was 1.000."
- §7.2 "None has a lower bound above zero on segment values and on suppression of a quarter of the presses or more"（否定と限定が重なる）→ "On segment values and on suppressing a quarter of the presses or more, the gain was indistinguishable from zero."
- 命題 1 "with the released values of the other candidates' writers held fixed"（初見で追えない）→ 例 1 文を足す。
- 1 つの概念に 2 つ以上の語（G5 "Resist the temptation to use a different word"）: "match / link / linkage / chose the true text" が同じ事象を指す。"releasing party" と "publisher"（§8.3）、"segment values" と "word lengths"（§5 冒頭 "roughly correspond"）も同じ型。どれか 1 つに揃える。
- 表 6: 判定の記号 "M"（twice chance 未満）と攻撃者の記号 "M1・M2・M4" が衝突する。また本文は 4 攻撃者を順に述べるが、表の題は "M4: gradient boosting" で、M3 が出てこない。判定は "below / not prevented / undet." の語にし、攻撃者は名前で書く。
- 読みやすさの値: 否定や限定が 2 つ以上の文が 63（§1〜§7・§9・§10）。結論は 1 文の平均 26.6 語で、本文の平均より長い。結論の 8 文は M-b の寄せで短くできる。

**m-b（本文の判定が付録の表に依る）** 図 3 の題 "the verdicts, with simultaneous intervals, are in Tables 20 and 21"、§8.2 "(Table 20)"、§8.3 "Table 19 in Appendix G"・"Table 24"。本文で述べる判定の値（31.2 倍など）は本文の表か図で見えるようにするか、付録の表であることを明示する。

**m-c（§9.3 の手順の位置）** C3 の「公開の前の確かめ」は、優先の "generalizable methodologies" に当たる唯一の部分で、28〜29 頁にある。§9.3 の 5 段の手順を表 7 の直後の独立した小節にし、序論の C3 から節番号で指す。今は "Section 9.3" と書かれているだけで、手順だとは見えない。

**m-d（結論の推奨が測っていない手段に依る）** §10 "what writing research needs per writer is better given under controlled access"、§9.3 "are better given under the controls of Section 9.2"。条件つきの提供は評価していない。「この研究で測った出し方では足りなかったので」という根拠の型であることを 1 句で示す。

### 図（8）: 図ごとに、図だけで読み取れた主張
- **図 1**: 本文を持つ者が、公開の記録を N 本の候補と比べて 1 本を選ぶ、という脅威が読み取れた。題 "The threat." は主張でなく名前だが、模式図なのでこれでよい。
- **図 2**: 測度を計算できる形はどれも偶然よりはるかに上で結び付き、偶然に近づいたのは測度を何も計算しない形だけ、と読み取れた。ただし、中心の主張の後半 "a floor reached from the length of the log alone" は図に無い。長さだけの攻撃者の値を横軸の参照線として描けば、抄録の主張が一目で見える。点のラベルが R 記号だけで、本文は名前で呼んでいるのも読みにくい（M4 の一部の残り）。
- **図 3**: 標準の機構では、結び付きを防いだ所で得点との関係が失われる、と読み取れた。
- **図 4**: 課題ごとの 10 の順位相関は ε = 0.5 から保たれる、と読み取れた。ただし抄録の持ち帰り（ε = 1・0.05 以内）とは数が違う（M-c）。
- **図にした方が速いもの**: 表 4 の (b) N = 10。図 2 と同じ軸で N = 10 の点を並べれば、「教室の大きさ（10 本）では長さだけで 61.6% 当たる」という §9.3 の要点が一目で分かる。
- **図と本文の数値の食い違い**: 見つからなかった（表 4・表 5・表 6 と本文の値は一致した）。

### 投稿先との適合（6）
- **a 範囲の一句: 通る**。一句 "computational approaches for analyzing electronic repositories of student data to answer educational questions"。原稿の問い "whether writing-process data can be released so that they cannot be linked to the texts, and, if so, what writing research keeps"。効用は「測度と得点の関係」という教育上の問いが答えられるかで測られている。そのため「学生のデータの保管庫を、教育上の問いに答えられる形のまま、結び付けられずに共有できるか」と一句の語で言い直しても、問いは変わらない。
- **b 投稿先の論文: 通る**。Edwards et al. 2023 は序論の第 2 段の欠け（"which earlier work on releasing keystroke data assumed an attacker would need"）と §3.2 で中心。Stinar et al. 2024 は序論の第 2 段（"have measured what it costs analyses but not whether the data can still be linked"）・§2・§9.4 で中心。中心の引用が 2 本。
- **c 看板の語: 通る**。抄録の第 1 文に "Educational data mining … students"、序論の第 1 段に "Educational data mining … students' essays"、第 2 段に "In student data"。

## 4. 判定: 直してから回す（直しは軽い）

1. 範囲（6a〜c）はすべて「通る」。分類は優先（"comparative analyses"）に入り、答えの型は「有る」で区間つき。査読に回すのを止める実体の穴は無い。
2. ただし最初の 2 頁が、想定読者にはまだ重い。抄録で ε と差分プライバシーが定義されず、倍率に「何割か」が添えられていない。持ち帰りの数も場所で 2 通りになっている（M-c・m-a）。C2 は 14 行あるのに、JEDM の読者にとっての新しさが 1 文で言われていない（M-e）。
3. 本文の分量はほぼ減っていない（−1.2%）。同じ但し書きが 5〜7 回出る（M-a・M-b）。M-a・M-b・M-c・M-e と題（M-d）を直せば、次は査読に回してよい水準である。直しは「付録へ移す」「まとめる」で済み、新しい解析は要らない。

## 5. 読めなかった範囲と、注入の疑い

- 読んでいない範囲: main.txt の 36〜74 頁（付録 A の途中〜H）。〔補足〕の印の tex・生成の表・台本・事前登録。本文の tex は grep で 1 回照らしただけで、通読は main.txt で行った。
- 注入の疑い: なし（読んだ範囲に、査読者や LLM に向けた指示の文は見つからなかった）。
- 関係するファイル:
  - `/Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-2/tmp/main.txt`
  - `/Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-2/carryover-E.md`
  - `/Users/johnd/GSE-wt-matching-manuscript/.steering/20261211-public-keystroke-matching-strengthen/attack-me/manuscript-jedm/round-2/context-A.md`