# verdict（revision-mbr round 5・stage revision・投稿先 MBR・対象 commit 5a677872）

## 1. 判定: major revision（4b の規則による。R1〜R3 は 2 回続けてそろって minor）

- 各役: R1 minor・R2 minor・R3 minor・E「直してから回す」・Codex は第 2 節の別枠。
- 有効な査読: R1〜R3・E の 4 本（全員が接地に入った）。判定を出す条件を満たす。E が「直してから回す」なので major 以上（4b）。
- 判定の推移: round 1〜5 すべて major。R の推奨は round 1（3 人 major）→ round 3（R1 major・R2/R3 minor）→ round 4（3 人 minor）→ round 5（3 人 minor）。E は round 3 から「直してから回す」（round 3・4 は「軽い直しで足りる」、round 5 は「この 2〜3 点を直せばそのまま回してよい」）。前の round の指摘の解消は R1 6/9（一部 3）・R2 7/9（一部 2）・R3 8/10（一部 2）・E 5/11（一部 2・未解消 4〔うち 3 は著者が保留と決めた〕）・監査役 11/14（一部 1・承知の上 2）。
- この round の指摘の出どころ: 中心（題の総称・3.4 の壊れた文・用語表の定義・多層の HMM の仮説の対比項・抄録の "attributable"）は round 4 の直し（判断 24）で書いた文から出た。E の major 4 件のうち 3 件（序論の第 1 段落の読者・抄録の数の量・4.7 の重さ）は、研究者が前の round までに保留と決めた論点の重さを言い直したもの。新しい計算を求める指摘は無い。
- 接地の逐語はメインが tmp/sources を引いて各役 1 件以上を確かめた（改行・空白をそろえて照合）: R1 "additional states may be able to capture this ignored data structure"（pohle）・"choosing the model with the highest likelihood is biased towards models with more parameters"（singer）、R2 "the person-specific baseline outperformed all nomothetic models"（aalbers）・"should mimic the relationship between the training set"（saeb）、R3 "The parameter selection bias, on the other hand, is always negative"（varma）・"if we exercise too much judgement in determining which controls are relevant"（liumeng）、E "talk about results before the reader is ready to understand them"（mensh）。捏造は無し。

## 2. 一致した指摘（分母 4: R1・R2・R3・E。監査役と Codex は別に書く）

| # | 指摘 | 一致 | 監査役 | 裏取り |
|---|---|---|---|---|
| A | 題 "the per-person model loses to each person's own Markov chain" が総称で、選ばれた人ごとの模型（結合の選択の AR3）は全員で本人の連鎖に勝つ（表 3 の Joint choice +0.220〜+0.013・S9 の対称の当て直し 0.222〜0.030）。本人の連鎖も人ごとの系列モデルなので「人ごとのモデルが人ごとのモデルに負ける」。CS1 は k=1・2 で "all but one"。"recovered" は MBR の recovery（植えた差を推定が取り戻す・序論の ParkFisher の段落）と衝突。題が長く 2 つの主張を持つ（E） | 4/4（R1 M1・R2 1・R3 1・E5-5） | B-2（"most of" と "not recovered" が分解に読める・"stronger comparisons" の複数形） | 真（mbr.tex:31・:50・表 3・:184）。判断 24 で研究者に選んでもらった案 A から出た。私が推奨した案で、序論の第 4 段落の頭も同じ語 |
| B | 3.4 の定義の文 "the \emph{symmetric remainder}; which keeps that structure and chooses only $\tau$." が壊れている。用語表の Remainder の行は対称の残りでも構造と τ を結合で選ぶと読め、3.4・3.5・S9（AR3 に固定し τ だけ）と食い違う | 3/4（R1 n1・R2 2・E5-8） | C-3 | 真（mbr.tex:162・:148）。判断 24 の直しで生じた |
| C | 考察の多層の HMM の仮説の対比項 "look more different than stable differences between persons would" が S16 と噛み合わない。安定した差も「持ち越す差」に入り（4.7 "appeared only with differences that carry over"）、合成では安定した差そのものが植えた大きさの 2.5〜4 倍に見えた（S16 の U 2.47・4.04）。持ち越す差と安定した差の対比が語の上で成り立たない | 3/4（R1 m1・R2 3・R3 2） | C-2（持ち帰り 6 の文も同じ形で、意図の側の語の問題でもある） | 真（mbr.tex:288・:277・supp の S16 の表）。判断 24 の直しで書いた文 |
| D | 「違う 2 つの共有モデルに対する差の比」「一桁以上」「同じ乗数でも」を本文で何度も繰り返し、比を理由にしないと言いながら見出しのように扱う | 2/4（R1 m3・E5-3） | B-2 | 真（"differences against two different shared models" 4 か所・"differences against different shared models" 2 か所。判断 24 で序論・貢献 (1)・図表のキャプションに足した） |
| E | 図 3 のキャプションの桁は AR3 の線だけで、図に描いた AR1 の線（k=15 で約 82）には当たらない | 2/4（R2 7・R3 5） | — | 真（mbr-figures.tex:72・:80 の凡例に AR1） |
| F | 4.7 の第 2 の検査の 1 文が長く、入れ子の括弧と内部の語 "reading word" を使う。答えの文が中ほどに埋まる | 2/4（R2 5・E5-4） | — | 真（mbr.tex:277 に "reading word" 2 回） |
| G | 3.3 の経験ベイズの文: 方法の節で事後の結果を述べる（R2: 参照だけにする）／AR-HMM の値だけで HMM3 の推定 τ（17.8・56.2）に触れない（R1）。限界の Status の項に経験ベイズが 2 回（E） | 2/4（R2 4a・R1 n4）＋E5-3 | — | 真（mbr.tex:123・:303）。直す向きが R1 と R2 で違う |

Codex（別枠・推奨 minor・round 1〜4 は major で、minor は初めて。既知の未決の一覧と重なるものは数えない）:
- ① 題が失敗した HMM と成功した AR-HMM を区別しない。—— 真。Claude の査読者の一致 A と重なる。
- ② 貢献 (3) "the detection limit of the second null at the fixed base smoothing lay above the planted sizes it was given" は、試した水準が規則を満たさなかった以上を言う（検出率が効果量に単調とは限らず、S10 では大きく植えても負の残りが出た）。—— 真（判断 24 で書いた句）。E5-6 と同じ所。"No tested planted level met the reliable-detection criterion under the second null." の形に。
- ③ 4.7 "The generator smooths more strongly than the real panel" は、平滑の効き方（予測の差）を平滑の強さと取り違える。4.5 は生成器の当てはめの倍率と評価の手順の倍率を分けたのに、4.7 で混ざる。—— 真（main.tex 由来の要約の文）。"produced a smoothing effect about 2.4 times that of the real panel" の形に。
- ④ S4 の学習のチャンク化（"Sequences are cut into chunks of 900 symbols for fitting ..."）がどの MAP の目的を定義するか不明。本文 3.3 は全系列の MAP と読める。—— 真（記述の不足。新しい計算は要らない）。S4 にチャンクの目的と切れ目での扱いを 1〜2 文、本文は「チャンクに分けた学習の目的の MAP」と限定。
- ⑤ 「2 つの源」は分類の軸が違い（時間の持続と分布の側面）、重なりうる。—— 真。一致 C・監査役 C-2 と根が近い（持ち越す差が安定した差を含む）。「持続する差が頻度・遷移・両方のどこに現れるかは特定しない」と整理する。

1 人だけの指摘（すべて裏取りした）:
- R1 m2: 貢献 (3) が書き手の分割を「帰属を述べる検査」に数えるが、分割は選択の楽観の検査。—— 真（4.4 自身 "whether this remainder is an artifact of choosing and reporting on the same writers"）。
- R1 n2: 補足の版の履歴の語の残り（S14 "the main text now refers here instead"・S16 "Section~4.7 of the main text was written as"）。—— 真（supp:630・:797。判断 24 の直しで残した・書いた語）。
- R1 n3: 4.7 の「約 1%」が seed の中央値であることを本文で示さない。—— 真。
- R2 4b: 推奨 (3) の括弧が 4.7 を指すが、検出の下限と誤警報率は 4.5。"for one generator" の係り先が決まらない。—— 真（判断 24 の直しで書いた括弧）。
- R2 6: 補足の記法の残り（S17 の j が状態と要素を兼ねる・r が S4 では要素で S17 では行・S16 の $B_j(s)$ と S4 の $B_{jy}$）。—— 真。
- R3 3: 抄録 "Neither was attributable to stable writer differences" が否定の主張に読める（本文は "could be attributed" / "was attributed"）。—— 真。監査役 B-6 も同じ。判断 24 で語数のために縮めた語。
- R3 4: 同じ乗数の再当ての α=0.03 は AR3 について選んだ値で HMM3 では選んでいない（判断 24 で 4.4 の "the multiplier was chosen for the \arthree{}" の句を外した）。"What was established" の "far below the gain at both smoothings" が k を限らない（同じ乗数の再当ては k=5・15 だけ）。—— 真（S9 には "the multiplier chosen for the symmetric refit" だけ）。
- R3 6: S16 の $D$ が細字（S10 の $\mathbf{D}_w$ と食い違う）。—— 真（supp:727）。
- R3 7: 結論の "In the median these remainders are more than an order of magnitude below the gain" が中央値どうしの比と読めない。—— 真（前の round の R3 #10 の残り）。
- R3 8: S16 Status "neither evidence for nor against contribution (1)" と、本文が 4.7 を限定に使うことのずれ。—— 真（軽い。語の選び）。
- E5-1: 序論の第 1 段落が MBR の読者でなく適応系の設計者に向く。—— 真。既知の未決（序論の第 1 段落の読者・研究者が保留）。
- E5-2: 抄録が数と限定を詰める（"synthetic null" も未定義）。—— 真。既知の未決（抄録の数の量・研究者が両方を置くと決めた）。
- E5-6: 貢献 (3) が 1 度で読めず、「検出の限界が与えた大きさより上」が遠回し。—— 真（判断 24 で書いた句）。
- E5-7: 独自の用語が多い（前の m5）。E5-9: 用語表の "(not $\tau$)" が読めない。—— 真。
- E5-4 の後半（4.4 の入れ替えの段落を 2 文に）: 判断（4.4 の入れ替えは本文に残すと決めた）。

## 3. 直す順（案）

fatal: なし。

major（どれも文の直しで、新しい計算は要らない）:
1. 題と序論の第 4 段落の頭（A）: 負けたモデルを名指しする。案: "Per-person sequence models of keystroke behavior: a per-person three-state HMM loses to each writer's own Markov chain, and a stronger shared model leaves a far smaller per-person advantage"（R1・R3 の案。"recovered" を外し、比べの相手が違うことを "a stronger shared model" で示す）。序論の第 4 段落の頭も "The per-person three-state HMM loses to the writer's own chain, and against a stronger shared model far less remains." の形に。貢献 (1)・考察の "does not recover the gain" は残すか（recovery の衝突）を題と合わせて決める。語は研究者に見せてから（判断）。
2. 用語と定義（B）: 3.4 の文を直し（"...the \emph{symmetric remainder}; that refit keeps the \arthree{} and chooses only $\tau$."）、用語表の Remainder の行を「対称の当て直しでは構造を AR3 に固定し τ だけを選ぶ」に。
3. 多層の HMM の仮説（C）: 対比項を「安定した差も含めて、人の差が実際の大きさより大きく見えうる」に替え、合成では安定した差も植えた大きさより大きく見えた（4.7・S16）ことと、差を植えないと得はほぼ 0 だったことを並べる。序論の第 5 段落と "What was established" の「持ち越す差」に、安定した差を含むことを 1 語で（例 "differences carried over from earlier units, stable or not"）。監査役 C-1 の序論の第 2 段落 "repairs a structure that is too simple" も 2 つの源に合わせる。
4. 比の扱い（D・R3 7・監査役 B-1/B-2）: 「違う 2 つの共有モデルに対する差」の説明を 3.4（定義）と図 3・表 3 のキャプションに置き、序論の第 4 段落・貢献 (1)・考察の第 1 段落の重複を外す（移す・まとめる）。結論を "The median remainders are more than an order of magnitude below the median gain" に。結論 "a per-person sequence model's gain ... says little" を持ち帰り 1 の限定（この HMM を選ぶ理由にならない・強い共有モデルを超える上積みを示さない）に、抄録の最後の文 "Before crediting per-person modeling" を "Before crediting per-person gains" に（語数は同じ）。

minor:
5. 抄録の "Neither was attributable" → "Neither could be attributed"（R3 3・監査役 B-6）。"Synthetic ratios" を「得と残りの比」と分かる語に（語数の範囲で）。
6. 4.7（F・R1 n3・監査役 B-3）: 第 2 の検査の文を 3 文に割り、"reading word" を「事前に決めた読み」の平文にし、「約 1%」に "(median over seeds)"。大きさの並べで得の分解ではない 1 句。
7. 図 3 のキャプション（E）: "for the AR3 line" と明示。
8. 経験ベイズ（G）: 3.3 の文に HMM3 の推定 τ を括弧で添えるか、3.3 は参照だけにするか（R1 と R2 で向きが違う・判断）。限界の Status の項の 2 回を 1 回に。
9. 同じ乗数の再当て（R3 4）: 4.4 に「倍率は AR3 について選んだ値で、HMM3 では選んでいない。α=1 の比も同じ桁（S9）」の 1 句。"What was established" に "at five and fifteen training sessions"。
10. 貢献 (3)（R1 m2・E5-6）: 書き手の分割を「選択の楽観の検査」、合成と入れ替えを「帰属の検査」と書き分け、2 文に割り "no planted size up to $3\times10^{-2}$ was reliably detected" と直接書く。
11. 推奨 (3) の括弧（R2 4b）: "(Sections 4.5 and 4.7; met here only in part; Section 6)" の形に。
12. 補足: 版の履歴の語（R1 n2・S14 の "now"・S16 の "was written as"）・S16 の $\mathbf{D}$（R3 6）・S17 の要素の添字と r・S16 の $B_{js}$（R2 6）・S16 Status の語（R3 8）・S17 の読みの規則の前置き（監査役 B-5: 比を主の読みに数えていた時の規則）。

13. Codex ②〜⑤: 貢献 (3) の検出の限界を「試した水準はどれも規則を満たさなかった」に（10 と合わせる）・4.7 の「生成器の平滑が強い」を「平滑の効き方が実データの約 2.4 倍」に・S4 にチャンクに分けた学習の目的を書き、本文 3.3 を限定・「2 つの源」が重なりうることを 1 文（3 と合わせる）。

nit: E5-9（"(not $\tau$)"）・監査役 B-4（後付けの分岐の中身を本文に 1 句・任意）。

判断が要るもの（6 で問う）: 題の語（1）・E の保留の論点（序論の第 1 段落・抄録の数・4.7 を縮めるか）を今回どうするか・3.3 の経験ベイズの向き・round 6 を回すか閉じるか。

既知の未解決（今回も直さない案）: own chain の次数・推奨 (3) の "met here only in part"・実務の数値例と配備の文・順位の検査の数・潜在クラスの混合マルコフ連鎖・4.6 を縮めること・多層の HMM の仮説の置き場・E5-7 の用語の数。

## 4. 意図の監査役
- 意図にあって対象物に無い: 持ち帰り 1 の限定が考察の第 1 段落と "What was established" にしか無い。結論 "a per-person sequence model's gain ... says little"・抄録の最後の文 "Before crediting per-person modeling"・序論の第 1 段落 "when a reported gain says little"・貢献 (1)(2) は一般の形（B-1）。4.7 に「得の分解ではない」の句が無い（B-3）。
- 対象物にあって意図に無い（漂流）: 題と序論の "most of its gain ... not recovered"・"survives"・"remains" が分解の読みを作る（B-2）。序論の第 2 段落 "repairs a structure that is too simple for the data" が第 3 の源を挙げる（C-1）。S17 の読みの規則が比を主の読みとして扱う古い形（B-5・語は凍結）。抄録の "attributable"（B-6）。
- 矛盾: 持ち越す差と安定した差の対比（C-2・意図の側の語にも根）。3.4 の文（C-3）。
- 引き継ぎ 14 項目: 解消 11・一部 1（2-3）・承知の上 2（1-2・1-3）。

## 4b. 編集者 E の判定: 直してから回す
理由: (1) 中心の主張は明瞭で、数値の例と再現のコードの要件も満たし、査読に値する芯はある。(2) MBR の innovativeness と読者への適合が、序論の第 1 段落の向きと抄録の密度で最初の 2 頁のうちに損なわれる（E5-1・E5-2）。(3) 直しは移すこととまとめることで足り、語数は増えない（E5-3・E5-4）。「この 2〜3 点を直せばそのまま回してよい」。

## 4c. 本文の分量
7,629 語（5a677872・`texcount -inc -sub=section mbr.tex` の序論〜結論の text+headers+captions の和）。前の round の対象 562a081d は同じ定義で 7,560（+69）。mbr.pdf 36 頁＋図 4 頁＝40 頁（この round の直しの後に組んで数えた）。

## 5. 逸脱・注入の疑い
- 注入の疑い: どの役も無し。
- 依頼文: make_briefs.py で round 4 から作り、古い語の検査（round-4・"returned little"・"the second was unchecked"・"for the first"・"stayed large"・「前の 3 つの round」ほか）を通した。起動は round 4 と同じ（依頼文はファイル・「このファイルを読んで従え」）。5 本とも依頼文を読み接地に入った。
- 引き継ぎ: 今回は「対応」の欄を判断 24 の記録ではなく、直した版の原稿の該当の文で確かめてから書いた。査読者が「一部」とした項目（R1 #3・#4・#6、R2 m-2・n-1、R3 #8・#10、E M1・M3）は、引き継ぎの記述の誤りではなく、直しが新しい穴を生んだか直しの範囲が足りなかったもの（R3 #10 と E M1 は引き継ぎに「一部採る」と書いた範囲どおり）。
- 応答の保存: 5 本とも secrets-filter の終了コード 0。応答の中の絶対パスは一覧・tmp/sources・引き継ぎ・依頼文・context-B の指定のファイルの中だけで、保存した記録からは参照したファイルの一覧を外した。記録は応答の項目を落とさずに整形と圧縮をした（逐語の引用は残した）。
- 規程: round 2〜4 と同じ日（2026-12-17）に Chrome で照合した抜粋を使った（取り直していない）。
- Codex: 研究者の OK（2026-12-17）を取ってから 1 回。入力は依頼の頭（既知の未決 14 行）＋ mbr.tex ＋ mbr-supplement.tex（188,816 バイト・secrets-filter 0）。応答の検査も 0・絶対パスなし。冒頭の "do not edit by hand" は指示と扱わなかったと Codex が報告。
- 費用: Opus 5 本（8.5〜14.6 万 tokens）・Codex 1 回（84,061 tokens）。Codex の記帳は worktree の台帳（本日 249,687 / 3 回・未コミット）に入ったので、予算ガードが読む C:/GSE-prototype の台帳にも同じ量を足し注記を残した（本日 329,976 / 4 回）。

## 6. 研究者に問うこと
1. 直す一覧（3 の 1〜13）を入れてよいか。
2. 題の語（3 の 1）: 負けたモデル（三状態 HMM）を名指しし "recovered" を外すか。
3. E の major のうち保留にしてきた論点（序論の第 1 段落の読者・抄録の数の量・4.7 を縮める）を今回どうするか。
4. 直した後に round 6 を回すか、メインの確かめで閉じて投稿の準備へ進むか（R1〜R3 は 2 回続けて minor・E は「この 2〜3 点を直せば回してよい」）。

## 7. 研究者の選択（2026-12-17）
- 直す一覧（3 の 1〜13）を入れる。題は案 A "Per-person sequence models of keystroke behavior: a per-person three-state HMM loses to each writer's own Markov chain, and a stronger shared model leaves a far smaller per-person advantage"（"recovered" を外す。序論の第 4 段落の頭も同じ形に）。
- E の保留の論点のうち、序論の第 1 段落だけを直す（MBR の問いを頭に置き、適応系は応用の例の 1 句に）。抄録の数の量と 4.7 の大きさは保留のまま（4.7 は直す一覧 6 の文の割りだけ）。
- 直した後は round 6 を回さず、メインの確かめで閉じる（Step 5・直す一覧の各項目を原稿で 1 行ずつ確かめて第 8 節に書く）。

## 8. 直しの確かめ（メイン・round 6 は回さない・2026-12-17・判断 26）
各項目を生成した mbr.tex・mbr-supplement.tex・mbr-titlepage.tex で grep して確かめた（to_mbr.py の古い語の検査も通った）。
1. 題と序論の第 4 段落: 案 A の題が本文・補足の題・title page の 3 か所にある。序論の第 4 段落の頭 "A per-person three-state hidden Markov model (HMM) loses to each writer's own Markov chain, and a stronger shared model leaves a far smaller per-person advantage."。"recover" は本文に 2 か所（MBR の系譜の "recover planted subgroups"・"recovering planted subgroups"）と S17 の "recovered a planted τ" だけで、どれも recovery の意味。貢献 (1)・(3)・考察の第 1 段落・"What was established" から "recover" の句を外した。直った。
2. 3.4 の文は "...which keeps that structure and chooses only $\tau$, the \emph{symmetric remainder}." の 1 文に。用語表の Remainder の行は「対称の当て直しでは AR3 に固定し τ は結合の選択と同じく選ぶ」。直った。
3. 多層の HMM の仮説: "differences between persons, stable or not, may make person-specific parameters look more different than the differences are"・合成では差を植えないと得はほぼ 0、安定した 3e-2 で対照に比べ 2.5 と 4 倍（S16 の U 2.47・4.04）。序論の第 5 段落と "What was established" の「持ち越す差」に "stable or not"、2 つの描き方が重なることを「頻度・遷移・両方のどこに出るかは分からない」で書いた。序論の第 2 段落の "repairs a structure" は「単純すぎる構造が人の差を実際より大きく見せる」に。直った。新しい矛盾は見つからない（4.7 の「持ち越す差だけで得が出た」は安定した差を含む語として読める）。
4. 比の扱い: 定義は 3.4 の 1 か所（"differences against two different shared models" は本文 1 か所・補足 1 か所〔S9〕）。図 3・表 3 のキャプションは "differences against different shared models" のまま。「同じ乗数」は 4.4・"What was established"・結論。序論・結論 "The median remainders are more than an order of magnitude below the median gain"。結論の最初の文を「この 3 状態 HMM を選ぶ理由にならず、強い共有モデルを超える得を示さない」に、抄録の最後を "Before crediting per-person gains" に。直った。
5. 抄録 "Neither could be attributed"・"synthetic gain-to-remainder ratios still exceeded five"。200 語（to_mbr.py の数え方）。直った。
6. 4.7: 3 文に割り、"reading word" を外し（"how the gain responded to stable differences was not stable across seeds"）、"(median over seeds; ...)"、"These checks compare sizes; they do not decompose the per-person gain."。直った。
7. 図 3 のキャプションに "for the \arthree{} line"。直った。
8. 経験ベイズ: 3.3 は結果を外した 1 文（交絡・書き手の違いの推定ではない・補強に使わない・S17）。限界は事後の一覧の 1 回だけ（"whose limits are stated in S17"）。本文の "empirical Bayes" は 2 か所。R1 n4（HMM3 の推定 τ を添える）は R2 4a の向き（方法の節に結果を置かない）を採ったので入れていない。
9. 4.4 に "The multiplier was chosen for the \arthree{}, not for the \hmmthree{}; the gain at the fixed base smoothing gives ratios of the same order to the symmetric remainder (55.6 and 31.9)."（S9 の表の値）。"What was established" に "(with the same multiplier, at five and fifteen training sessions)"。直った。
10. 貢献 (3): 合成（固定の平滑の残り）と入れ替え（対称の残り）を帰属の検査、書き手の分割を選択の楽観の検査と書き分け、"No planted level tested in the second null at the fixed base smoothing met the criterion for reliable detection"・"even when, as here, it was not reached within the levels tested."。直った。
11. 推奨 (3) の括弧 "(Sections 4.5 and 4.7, for one generator; met here only in part; ...)"。直った。
12. 補足: S14 の "now" を外した・S16 の前書きを "were prespecified for Section~4.7" に・S16 の $D$ 4 か所を $\mathbf{D}$・$B_{js}$・S16 の地位の文 "they limit how contribution (1) is read but are neither evidence for nor against it"・S17 の行を ℓ、要素を i に（j は A^{(j)} の状態だけ）・S17 の読みの規則に「この規則の比も本文と同じく記述としてだけ読む」。直った。
13. Codex ②〜⑤: 貢献 (3) の検出の限界（10）・4.7 "Under the evaluation protocol the generator gave a smoothing effect about 2.4 times the real one"・S4 にチャンクの目的（π の期待度数はすべての切れ端の頭を含む・AR の切れ端の頭は本当の前の記号の表・H は本当の系列の頭だけ。experiments/20261104-timeseries-tau-extend/scripts/hmm2.py の make_rows と E 段で確かめた）と本文 3.3 "a MAP estimate for the training sequences cut into chunks"・2 つの源の重なり（3）。直った。
- E の保留の論点: 序論の第 1 段落を MBR の問い（Molenaar 2004）で始め、適応系は応用の 1 句に（第 5 段落の重複した Molenaar の文は外した）。抄録の数の量と 4.7 の大きさは保留のまま。
- nit: E5-9 の "(not τ)" を "(a step in seconds, not the shrinkage τ)" に。
- 測った値: 本文 7,656 語（前 7,629 から +27）・mbr.pdf 36 頁＋図 4 頁＝40 頁（25 頁 314 語・26 頁 75 語）・補足 27 頁・title page 3 頁・エラーと未定義の参照なし・7 語の並び 72 件（前 68）。
