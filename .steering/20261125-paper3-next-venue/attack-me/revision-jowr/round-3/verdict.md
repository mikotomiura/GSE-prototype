# verdict（revision-jowr round 3・対象 jowr.tex commit ff660ad6）

## 1. 判定: major revision（E が「直してから回す」・4b の規則で major 以上）

- 各役: R1 minor・R2 minor（major に近い）・R3 minor・E「直してから回す」（round 2 は「査読に回す」）。Codex は研究者に問う（下の 6）。
- 推移: round 1 major → round 2 minor（E は回す）→ round 3 major（E が直してから回す）。round 3 の指摘の中心は、この版で足した UB の結果の書き方（要約が留保を落とす・主の主張への意味を言わない・台帳に無い）と、本文の語数の余り（11 語）。前の round の直しから出た指摘はほぼ無い（R1〜R3 の引き継ぎはすべて解消か著者の判断どおり）。
- 有効な査読: R1・R2・R3・E の 4 本（全員が接地の文献から逐語の基準を抜き出した）。失敗した役・再起動なし。
- 接地の引用の照合（正規化して grep・査読者ごとに 1 件以上）: R1 pohle "tend to favor models with numbers of states that are undesirably large"・singer "four different, yet complementary"、R2 duxspeltz "Behavioral stability serves as a foundational assumption"・conijn "The overall accuracy is low"、R3 varma "The parameter selection bias, on the other hand, is always negative"・liumeng "The degree of individualization should therefore scale with the reliability of our model"、E mensh "Only the central idea of the paper should be touched upon multiple times" — すべて本文に在った。捏造なし。
- 対象物の逐語（"two of eight cells" 61・410 行、"best two random starts" 339、"both datasets" 410、"without stable differences" 42、"the former Section 4.5" 1133、"between-person heterogeneity" 738、"not days apart" 337、"fixed before its code" 61、"CoAuthor: up to 0.19" 339、"recomputed from the public data" 414、"Nine changes" 735、"seventeen later checks" 715 ほか）はすべてその行に在った。

## 2. 一致した指摘（分母 4: R1・R2・R3・E。監査役は別に書く）

| # | 指摘 | 一致 | 監査役 | 裏取り |
|---|---|---|---|---|
| A | 序論 61・結論 410 の "two of eight cells" が、その 2 セルで開始点の差が得を上回るという 4.5 の留保を落とす | 4/4 | 1-1 | 真 |
| B | UB の結果が主の主張の何を強め何をぼかすかを本文が言わない（考察 384 は事実だけ） | 3/4（R1・R2・E） | 1-3 | 真 |
| C | UB が S8 の台帳に無い。固定の後・実記号の前の変更の中身と件数が論文から読めない。UB は CoAuthor の結果を見た後に企画した | 3/4（R1・R2・R3） | 1-3・2-6 | 真 |
| D | 開始点の差の手順が書かれていない・S4 の当て方と食い違って見える。同じ量が CoAuthor の得にも問いを投げる | 3/4（R1・R2・R3） | 1-2 | 真（下の「新しく分かったこと」） |
| E | UB の 8 セルの半分は書き写しで、書くこと（作文）ではない。限界は自由課題の混ざりにしか触れない | 4/4 | — | 真 |
| F | 結論の "in both datasets" がデータの数（3）と合わない | 3/4（R1・R2・R3） | 3-1 | 真 |
| G | UB は公開データでない。著者注の非公開の理由 "because they can be recomputed from the public data" は UB に当てはまらない | 3/4（R1・R2・R3） | — | 真 |
| H | 4.5 の判定の語の規則（約 90 語）とキーの写像などを付録へ移して語を空ける | 3/4（R2・R3・E） | — | 真（語数の対応） |
| I | 抄録の最後の文がセミコロンで探索の開示と UB の結果をつなぐ・"under fixed conditions" が曖昧 | 2/4（R1・E） | 1-3 | 真 |
| J | "The sessions above are not days apart."（337）・"sessions and assignments are not days"（398）は「間が日と分かっていない」に限るべき | 2/4（R2・E） | 2-2 | 真 |

1 人だけの指摘:
- R1 M1 後半: 339 の "(CoAuthor: up to 0.19)" は k = 5 の値で、UB は k = 1・2 だけ。CoAuthor の同じ k は +0.012（k = 1）と +0.066（k = 2）（tau-extend の summary.json・P15・hmm3 の τ 他人）。UB の訓練の記号の中央値は k = 1 で 1,072〜1,366、CoAuthor は k = 1 で 624・k = 2 で 1,235 — 真。UB の得の小ささは 28 日の隔たりでも k の小ささでも課題でも説明でき、括弧の比べは誤った方へ誘う。
- E F2〜F4: 語数の余りが 11 語。序論 54 行と 60 行が同じ所見を 2 回言う。同じ但し書きが 8 か所など。付録へ移せる方法の細部（149・155・233・377 行）— 真（E の重み）。
- E F7: 抄録 "It can be passed by a wide margin without stable differences." が存在について言う（序論 54 は "without showing that writers differ in stable ways"）— 真。監査 2-1 も同じ。
- E F6: 表 5 の題に換算の 1 句が無い — 真。
- R2 m1: 本人の連鎖への負けの再現は記号化の性質から予想される面がある — 真（言い方の限定として採れる）。
- R2 m5: 剰余が負のときの規則（凍結の条件は "≥ 10 × max(R, 0)"）が本文に無い — 真。付録へ移す規則に書く。
- R2 n1: S15 1133 "the former Section 4.5" が新しい 4.5 とぶつかる — 真。
- R3 m6: UB は k ≤ 2 だけ — 真（B と R1 M1 と同じ直しで解く）。
- R3 m7: 共通は両方のキーボードの群をまたいで学習する（conditions 38 行）のに本文が曖昧 — 真。
- R3 n8: S8 738 "between-person" — 真。

監査役だけ: D1 の 390 行の 1% の水準（3×10^-2）が書かれていない（377 行には在る）・D3 序論 60 "what remains" の残り・1-4 抄録から "overlapping" が消えた・2-3 序論 61 "at most 0.043" に median が無い・2-4 "beat the own chain in every cell" は notes の線より一歩強い（中央値と並べてあるので軽微）・2-5 "As in CoAuthor" は CoAuthor の k = 1〜12 では 10^6 で合うが k = 15 は 3×10^5（同じ k に限れば合う）・3-2 377 行の「持ち越す差のときだけ」と「安定した差でも 36・61 倍」の並びが読みにくい・1-5 outline に UB の版の記録が無い（記録の漏れ）。すべて真（3-2 は読みにくさ）。

### 新しく分かったこと（D の裏取りで）

- 339 行の "the median difference between its best two random starts" は誤り。コード（ml.py `fit_self_all`・hmm2.py `fit`）では、τ = 0 の本人の当てはめの開始点は 2 つ（w を除く共通と、乱数の開始点 1 つ）で、gap12 は 2 つの開始点の**訓練の目的**（1 記号あたり）の差。取り置いたデータの点ではない。notes の訂正の節の「1 位と 2 位の開始点の差」は正しいが、原稿に写すときに "random starts" と書いた（私の誤り）。
- 同じ量は CoAuthor の主の解析の集計（tau-extend の summary.json・P15・hmm3・τ = 0）に既に在る: 中央値 0.126（k = 1）・0.014（k = 2）・0.064（k = 5）・0.079（k = 15）。k = 5・15 の得（0.188・0.165）はこれを上回り、k = 1 の得（0.012）は下回る。UB に固有の性質ではなく、短い記録での本人の HMM の当てはめの性質。新しい計算はしていない（既存の集計の値を読んだだけ）。
- UB の条件の後・実記号の前の変更は 4 件（判断 42 書き損じの訂正・43 文で決まらない所の読み替え・44 合成の対照の基準・45 レビューの後の対照と数え方の追加）。行・格子・判定の語の閾値を変えたものは無い。

## 3. 直す順（案）

major
1. 339 行の開始点の文を事実どおりに: 「τ = 0 の本人の当てはめの 2 つの開始点（共通と乱数の開始点 1 つ）の訓練の目的の差の中央値（0.045・0.071）が得の中央値（0.027・0.043）を上回った」。CoAuthor の同じ量（k = 5・15 で 0.064・0.079、得より小さい・k = 1 は 0.126 で得 0.012 より大きい）は付録の UB の小節と S4 に 1 文（D・A）。
2. 339 行の括弧を "(CoAuthor at $k=1$ and 2: $+0.012$ and $+0.066$)" に（R1）。
3. 考察 "What was established" の UB の句を置き換え: 再現したのは本人の連鎖への負け（比べの手順の点検）で、CoAuthor の大きな同じ構造の得は 1〜2 回の訓練では出ていない（CoAuthor も k = 1 では小さい）。28 日の隔たり・k・課題・キーボードを分けられないので、3.5 の規則によりどちらの向きの証拠にもしない（B）。
4. 序論 61・結論 410: "two of eight cells" に開始点の留保を付けるか、その数を外して「得は小さく、比べの規則を満たした 2 セルでも開始点の差より小さい」に。"some on a new keyboard each time," を消す（4.5 に在る）。"with its conditions fixed before its code and symbols" は "with conditions fixed before its real symbols"（A・C・監査 2-6）。410 の "in both datasets" → "in all three datasets"（F）。
5. 4.5 の判定の語の規則・キーの写像・取り置きの手続きを付録の新しい小節（UB の検査）へ移し、本文は「判定の語は計算の前に定めた（付録）」の 1 句に。付録の小節には、企画が CoAuthor の結果を見た後であること・条件の固定の時点・実記号の前の変更 4 件（行・格子・閾値は変えていない）・開始点の手順・訓練の記号の数・剰余が 0 以下のときの規則（max(R, 0)）・共通が両方の群をまたぐことを書く。S8 の後の検査に UB を 1 項目足す（H・C・D・R2 m5・R3 m7）。
6. 語数の余りを作る（E）: 推奨は、上の 5 に加えて、序論 54 行の所見の文（60 行と重複）を消す、233 行の刻みの比べの文を S15 へ、155 行の多層の HMM と経験ベイズの文を S4 へ。目安は 7,700 語以下。E の言う 7,300 語前後まで（149 行の式・5.3 の丸ごと移動・但し書きの集約）は研究者に問う。

minor
7. 抄録: 文を 2 つに分け、"without showing stable differences"、UB の文は "under conditions fixed in advance" と「大きな同じ構造の得は再現しなかった」が分かる語に（I・E F7・監査 2-1）。200 語に収める。"overlapping" を戻せるかを見る（監査 1-4）。
8. 限界 398: UB の課題は書き写しと日常の作業が混ざる自由課題・訓練は 1〜2 セッション。"no detection limit was computed for its records"（4.5 に在る）を消して相殺（E・R3 m6）。"sessions and assignments are not days" を「間が日と分かっていない」に（J）。
9. 著者注 414: 非公開の理由の主語を CoAuthor と CS1 に限り、UB はデータ利用の合意で再配布できないので集計だけを出すと書く（G）。添え状にも同じ説明。
10. 337 の "The sessions above are not days apart." を「上のセッションの間が日だとは分かっていない」に（J）。4.5 の共通の範囲に "(both keyboard groups)"（R3 m7）。
11. 4.5 に「本人の連鎖への負けの再現は、同じ記号化での点検の再現で、書く過程についての所見ではない」の句（R2 m1）。表 5 の題に換算の 1 句（E F6）。
12. 序論 61 "at most 0.043" → "at most 0.043 in the median"（監査 2-3）。339 "As in CoAuthor" → "As in CoAuthor at the same $k$"（監査 2-5）。

nit
13. S15 1133 "the former Section 4.5" に中身を添える（R2 n1）。S8 738 "between-person" → "between-writer"（R3 n8）。
14. outline に JoWR の UB の版の記録を足す（監査 1-5・原稿は変えない）。notes.md の訂正の節に、gap12 の定義（共通と乱数の開始点 1 つの訓練の目的の差）と CoAuthor の同じ量を追記（原稿の直し 1 の根拠）。

直さない案（理由）: 監査 D3 の "what remains"（題と同じ著者の選んだ語の系統・round 2 で採否済み）、監査 3-2 の 377 行（付録 S16 の定義で読める・語数）、R1 M1 の「UB の訓練の記号の数を S2 の表へ」（5 の付録の小節に書くので足りる）。

## 4. 意図の監査役

- 意図にあって対象物に無いもの: 1-1 開始点の留保が UB の節の外へ届かない（A）・1-2 開始点の差の意味の 1 句（直し 1）・1-3 UB の格子が探索の段で広げたものだという限界（直し 5 の付録の小節と 3 の「3.5 の規則」で書く）・1-4 抄録の "overlapping"・1-5 outline の記録。
- 対象物にあって意図に無いもの: 2-1 抄録の存在の言い方・2-2 "not days"・2-3 median の欠け・2-4（軽微・直さない）・2-5・2-6。
- 矛盾: 3-1 "both datasets"・3-2 377 の読みにくさ。意図どうしの矛盾は無く、持ち帰り 6 の数値・表 5・339 行は notes と一致。

### 4b. 編集者 E

「直してから回す」。理由は (1) UB の割れた結果を抄録・序論・結論が解釈せず、"two of eight cells" を留保なしで出す、(2) 本文が上限まで 11 語で改訂の余地が無い、(3) 序論の所見の言い直しと但し書きの繰り返しで貢献が埋もれる。E の引き継ぎは E-E1・E2・E6 解消、E3 一部（表 5 の題）、E4 未解消、E5 後退（UB の 1 文が足された）、E9 は引き継ぎが文を特定していなかった（記録の不備・メインの責任）。

### 4c. 本文の分量

- この round の対象（ff660ad6）: 7,989 語。前の round の対象（e4767740）: 7,427 語（+562）。その直しの後（43d7a54f）は 7,267 語で、UB を入れて +722。数え方は paper-write Step 5（count_jowr.py・texcount の text+headers+captions・表と図の描画を除く）。

## 5. 注入の疑い・逸脱

- 注入の疑い: どの役も報告なし。メインも見つけていない。
- 逸脱: なし（5 本とも 1 回で返った）。依頼文の行の範囲（"1〜413 行"）と context-A（413〜426 必須の節）が食い違っていた（E が指摘）。E は context-A に従った。次の round の依頼文で揃える。
- 記録の不備: carryover-E の E-E9 が対象の文を特定していなかった。

## 6. 研究者に問うこと

- 直す一覧（上の 1〜14）の承認。設計の判断が要るのは、6 の語数の目標（7,700 以下か 7,300 前後か）と、3 の考察の UB の読み（3.5 の規則で「どちらの向きの証拠にもしない」と書く）。
- Codex を加えるか（推奨: 加える。round 2 では typing run の定義と CS1 の単位の順の 2 件の新しい穴を出した）。入力は公開予定の原稿（ff660ad6 の jowr.tex 全体）と規程の抜粋と既知の未決 5 件で、`--preview` を確かめた（氏名・メール・内部の文書・他の役の指摘なし・secrets-filter で変化なし）。今日の台帳 68,715 / 800,000。
- 直した後に round 4 を回すか（Step 5: major なので回すのが規則。直しは UB の結果の読みという主張に触れる）。

## 7. Codex（別枠・研究者の OK の後に 1 回・推奨 major）

既知の未決 5 件と重なる指摘は無かった。4 件とも major。
- ① UB の事前固定を監査する経路（S8 に無い・"Changes made before the real symbols" の中身・共通が群をまたぐか）— 真。Claude の C・R3 m7 と重なる。直し 5 で解く。
- ② 開始点の差が訓練の目的か評価の点か不明 — 真。D と重なる（訓練の目的。直し 1）。追加案の「多始点の再計算を感度分析として」は採らない: UB は記号を作った後にコードを変えない規則（条件と判断 46）。CoAuthor の同じ量は既存の集計にある（第 2 節）。
- ③ 「2 セルで再現」が証拠の強さに見える・8 セルは独立した 8 回の追試ではない（k = 1 と 2 は同じ書き手と同じ評価のセッションを共有する）— 真。後半は Codex だけ（新しい穴）。直し: 4.5 の分類の数え方の文を「記述の規則に当てはまったセルの数で、独立した再現の数ではない」に（直し 4 と同時）。
- ④ 著者注の「公開データから計算し直せる」は UB に当てはまらない・公開の要件との関係 — 真。G と重なる。直し 9。採択の時点の公開の要件の例外は、投稿前の問い合わせ（判断 32 の (5)・判断 33）で確かめる（添え状にも書く）。
