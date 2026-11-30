# review-R1（prereg-gain-source round 2・paper-reviewer・opus）

推奨: major。評価表 a 4・b 3・c 3・d 3・e 4・f 3・g 4。carryover 10 件のうち 9 件解消（M1 は一部解消）。

## 接地（逐語）
- Pohle 2017「when a semi-Markov structure is ignored in the model formulation, then model selection criteria can be expected to point to models with larger number of states than there are genuine (biological) states」
- Pohle 2017「150 random starting points were considered in the numerical maximization of the likelihood, thus minimizing the risk of finding only local maxima」
- Singer 2014「choosing the model with the highest likelihood is biased towards models with more parameters. Because lower order models are always nested within higher order models ... they are always a better fit for the data」
- Monaco & Tappert 2018「The effect is to bias parameters that depend on event types with low frequency toward the marginals, for which there exist more observations and higher confidence」
- Monaco & Tappert 2018「Typing behavior generally evolves over time ... In biometrics, this is referred to as template aging. A user's keystroke dynamics is also generally dependent on the typing task.」

## 指摘
- [major] M-A 区切りを使う S の読みで、植えた差（W・I・P）は原理的に「半分以上」に届かない。半分の区切りは 0.094（k = 5）・0.082（k = 15）、植えた差は 0.03、λ = 1 でも calibration.json の g_hi 0.0572。届くのは N の得が既に区切りの近くにあるか、回収が植えた量の 2〜3 倍を超えるときだけで、S の読みは事実上 ν_N 1 つで決まる。解消: (a) 主の読みを N に対する増分 (M_c − M_N)/g* の W・P・I の順に替え、ν は並べるだけ、または (b) 上限を固定の文にし、読みを N の得と植えた違いの上乗せの 2 文に分ける。自信 高。
- [major] M-B A／B の集合の文が、閾値を小さくまたぐだけで違いの種類が得を生んだと読ませる（ν_N 0.45・ν_W 0.51 の例）。解消: A に上乗せの区切りを置くか、N を基準に "raised by" の型で書く。P-READ に例。自信 中。
- [minor] m-1 傾きの基準 p̄ と共有 hmm3 の周辺の分布 q̄ の食い違い。状態ごとの正規化で傾けた模型の周辺は p_w にならない。並べる量に距離を足すか、q̄ を分母にした変種を補足に。
- [minor] m-2 「種を 9 から 5 へ削る」が 2 通りに読める。残す種を列挙。
- [minor] m-3 I・P の rng7・rng8 の引く順（書き手と単位の入れ子）と、共有だけの書き手 26 人にも入れ替わりを入れるかが文で閉じていない。P-STREAM は ρ = 1 だけ。
- [minor] m-4 330 語を 2 つ移しても超えたときの手と、凍結し直したときの旧版の扱い。
- [minor] m-5 N の予想「ほぼ 0」に、得を上げうる経路（hmm3 の仕様の外れ・共有 hmm3 の局所解）を書く。
- [nit] n-1 考察の第 1 文の置き換え後 "most of … is not evidence" は量の言い方として不自然。

## 読めなかった範囲
SEED・tau-extend の conditions.md・hmm2.py・pins.json・run_synth.py・supplement.tex。main.tex は 324〜363 行だけ。注入の疑い: なし。
