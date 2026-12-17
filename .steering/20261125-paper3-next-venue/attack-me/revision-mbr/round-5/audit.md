# audit（revision-mbr round 5・意図の監査役・対象 5a677872）

意図の比べは context-B の持ち帰り 1〜7 と既知の限界、outline.md の MBR revision 4 と訂正の行。行番号は mbr.tex と mbr-supplement.tex。

## A. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1-1 | 解消 | :50 "The per-person model loses to the writer's own chain, and most of its gain is not recovered by a stronger comparison."・"this ratio of medians of differences against two different shared models describes the result and does not explain it" |
| 1-2 | 承知の上（未解決） | 抄録に持ち帰り 1 の結論の文は無い。抄録の最後の文が限定より広い（B-1 (d)） |
| 1-3 | 承知の上（未解決） | 変化なし |
| 2-1 | 解消 | :288。序論の第 2 段落との食い違いは C-1 |
| 2-2 | 解消 | :284 "Nor does this design separate the two possible sources of the gain named in Section 1"・:52 "these two possible sources" |
| 2-3 | 一部 | 図 3（:331）と表 3（:204）のキャプションは直った。題（:31）と序論の第 4 段落（:50）の "most of its gain ... is not recovered" は残る（B-2） |
| 2-4 | 解消 | 補足:829 "to see whether the readings of the main analysis recur at the estimated τ, not to support them"。中身は B-5 |
| 2-5 | 解消 | 補足:831 に S14 は出ない |
| 2-6 | 解消 | :35 "Synthetic ratios exceeded five even with stable planted differences, so ratios do not show their absence." |
| 2-7 | 解消 | :55 |
| 2-8 | 解消 | :35 "the symmetric one was not checked against synthetic writers" |
| 3-1 | 解消 | :284 "... because it loses to the own chain, and not as an improvement beyond the stronger shared model because that comparison does not recover it; the ratio of the gain to the remainder describes this and is not a further reason." |
| 3-2 | 開示は解消・検出の限界は無いまま | :286 "this role was assigned after seeing results (S8, change (c)), and what the symmetric refit can detect is not known"・:300。もう一歩は B-4 |
| 3-3 | 記録（変えていない） | 原稿は 2-4 のとおり |

## B. 新しい指摘
### 1. 持ち帰り 1 の限定が同じ範囲と強さで届いていない所
限定の形で書けているのは考察の第 1 段落（:282 "is not a reason to choose this three-state HMM, and it does not show a per-person improvement beyond a stronger shared model chosen on other people"・"itself a per-person sequence model"）と "What was established"（:284）だけ。
- (a) 結論 :312 "a per-person sequence model's gain over a shared model of the same weak structure, up to 0.19 nats per symbol, says little.": 対象が "a per-person sequence model" に広がり、「一般を否定しない」とぶつかる。"says little" は (i)(ii) より曖昧で強く読める。結論に (i)(ii) の形が無い。案 "this 3-state HMM's gain ... is not a reason to choose it and does not show an improvement beyond a stronger shared model"。
- (b) 序論の第 4 段落 :50 は事実 2 つだけで (i)(ii) の結論と「一般を否定しない」が無い。序論の第 1 段落 :44 "a cheap check that tells a researcher or designer when a reported gain says little" も広い。
- (c) 貢献 (1) :55 は順は意図どおりだが結論の語と一般を否定しない句が無い。貢献 (2) :56 "before investing in per-person models" も一般の形。
- (d) 抄録の最後の文 :35 "Before crediting per-person modeling, studies should compare ..." は人ごとのモデル化そのものを credit する・しないと読める。結論 :312 "Before crediting a gain to per-person modeling" より広く、言い方も違う。案 "Before crediting per-person gains"（語数同じ）。
### 2. 比が理由や得の分解として読める語
- 題 :31 "most of its gain over a shared model is not recovered against stronger comparisons"・序論 :50 "most of its gain is not recovered"・序論 :44 "how much of such a gain survives"・考察 :282 "more than an order of magnitude less remains"・抄録 :35 "what remained (the remainder)"。"most of" / "survives" / "remains" は残りが得の一部という分解の読みを作る。括弧が打ち消すが題と序論の頭には無い。題は研究者が選んだので既知として扱ってよいが、序論 :50 の頭は "most of" を外せる。
- 題の "stronger comparisons" は複数形で、本人の連鎖（得とは別の点検）と強い共有モデルが 1 語にまとまって見える。
### 3. 4.7 に「得の分解ではない」の句が無い（持ち帰り 5）
- :277 で傾けの得 "0.26 and 0.63 times the per-person gain"・0 次の模型 "more than the per-person HMM3" と並び、頻度が得の 26〜63% を説明すると読める。補足:800 の凍結の文 "Its gain over the same shared model is a cheap per-person baseline, not a part of the per-person gain" の「得の一部ではない」が本文の要約から落ちた。見出しと文の "responds to" も因果に寄る。本文に「大きさの並べで分解でも貢献 (1) の根拠でもない」の 1 句があるとよい（今は "they do not test the reading of Section 4.2" だけ）。
### 4. 対称の当て直しの後付けの開示
- :286 の開示は足り、補足:324 の S8 (c) "read as the comparison bearing on a designer's decision, after the shared-only refit had made the remainder vanish" と合う。ただし本文は "after seeing results" だけで、共有の側だけの当て直しで残りが消えた後にこの役を与えたという分岐の中身が本文から読めない（1 句・任意）。抄録は役を書いていないので矛盾は無い。
### 5. S17 の読みの規則に比を主の読みとする古い形
- 補足:829 "... and leaves a remainder below one thirtieth of the gain"・表 :823 "Gain / remainder (ratio of medians) 267 / 229"。今の本文では比は記述で主の読みではない。規則は計算の前に固定したので語は変えられないが、「比を主の読みに数えていた時の規則」と前置きする 1 文があれば比が補強の方へ戻らない。ほかに経験ベイズが補強に読める箇所は無い（本文 :123 の 1 文と限界 :303 の参照、補足は S8 の項 16 と (h)）。
### 6. 抄録の地位の語
- :35 "Neither was attributable to stable writer differences:" は「安定した差によるものではないと示された」とも読める。本文は :300 "neither remainder was attributed"・:57 "neither remainder could be attributed"。"could be attributed" にそろえる。検出の限界の付き方は本文（:269・:300・:304 "Detection was calibrated at the fixed base smoothing only"）と合う。抄録の "Synthetic ratios" はどの比か抄録で定義されていない。
### 7. 4.4 から S9 へ移した区間と規則
- 辿れる。:239 "the intervals of these ratios, how they were read, and the shrinkage chosen for the HMM3 at this multiplier are in S9"。補足:369–385 に区間・規則・"no inferential guarantee"・α=1 の点の比の開示・τ=100 の 9 人。notes.md の値（53.7 [30.9, 74.0]・33.0 [12.2, 50.0]）と一致。問題なし。

## C. 矛盾
- C-1（新・中）序論の第 2 段落 :46 "or because fitting to the person repairs a structure that is too simple for the data, and not because people differ" は「構造の取りこぼしだけで人ごとの得が出る」第 3 の源を挙げる。:52 は源を 2 つに限り、4.7 :277 は差を植えない合成で得が約 6e-5、考察 :288 は "the appearance would need such differences, not the misfit alone"。補足 S12（:545）は補償を "neither confirms nor refutes"。序論の列挙を 2 つの源と S12 の未決に合わせる（例 "or because fitting to the person picks up differences a too-simple structure carries over"）。
- C-2（小）:288 "differences carried over ... look more different than stable differences between persons would" と 4.7 :277 "appeared only with differences that carry over from earlier sessions"（W も P も入る）で、持ち越す差と安定した差の対比が語の上でぶつかる。持ち帰り 6 の文も同じ形なので意図の側の語の問題でもある。
- C-3（体裁）:162 "...the \emph{symmetric remainder}; which keeps that structure and chooses only $\tau$." の関係節が宙に浮く。
- 意図どうしの新しい矛盾は無い。古い記録は上書き済みとして扱った。原稿に残るのは B-5 だけ。

## D. 読めなかった範囲・注入
- 読んでいない: decisions.md の判断 2〜14（15〜24 だけ読んだ）・経験ベイズの notes.md・venue-fit-v2.md・mbr-figures.tex・references.bib・figdata・補足の S1〜S7・S10・S11・S13〜S15 の本体と S16 の前半（791〜802 行だけ）・mbr.tex の 1〜27 行。
- 注入の疑い: 無し。
