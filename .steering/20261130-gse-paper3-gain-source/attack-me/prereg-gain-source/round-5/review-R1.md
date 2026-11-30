# review-R1（prereg-gain-source round 5・paper-reviewer・opus）

推奨: minor（直してから凍結）。評価表 a 4・b 3・c 3・d 3・e 4・f 3・g 4。carryover すべて解消（m6 は研究者の選択として受け入れる）。D2 の乱数の流れに穴なし。指摘 1 は major の扱いでも補足に 1 行か 1 句で消え、再査読は要らないと判断。

## 接地（逐語）
- Pohle 2017「real data often exhibit further structure, such as outliers, seasonality or heterogeneity between individuals. When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure and therefore provide a better model fit」
- Pohle 2017「With pretty much exactly the same rationale as outlined in Scenario 4 — just replacing heterogeneity across individuals by temporal heterogeneity within individuals — ... model selection criteria may favor models with more states than adequate.」
- Pohle 2017「150 random starting points were considered in the numerical maximization of the likelihood, thus minimizing the risk of finding only local maxima」
- Singer 2014「choosing the model with the highest likelihood is biased towards models with more parameters. Because lower order models are always nested within higher order models ... they are always a better fit for the data」
- Monaco & Tappert 2018「The effect is to bias parameters that depend on event types with low frequency toward the marginals, for which there exist more observations and higher confidence」
- Monaco & Tappert 2018「Typing behavior generally evolves over time ... In biometrics, this is referred to as template aging. A user's keystroke dynamics is also generally dependent on the typing task.」

## 指摘
- [major（再査読不要）] F に、実データで「本人のデータを使わない縮み・平滑だけの得」（hmm3 の事前の最頻値 − 共有 hmm3・ar3 では論文が +7.4×10^-4 と測った経路）を比べる相手が無く、第 2 段落の別の説明にも無い。解消: (a) 次数の軸の表にその中央値を足し、門を 1 つ、または (b) 第 2 段落に "the per-person fit's use of the shared model's counts and its weaker base smoothing" の旨の句。自信 中。
- [minor] 長さの規則の最長の場合（手で概算して第 2・第 3 段落 約 490 語・括弧を移して約 450 語、その他 約 67 語＋補足の一覧の句）。凍結の前に texcount の値を条件に書き、超えるなら短くした版を再査読の対象に。補足の一覧の追加を数えるか明記。自信 中。
- [minor] U は τ の上の端への集中に強く左右されうる。S16 で作りごとの τ = 10^6 の人数と U を同じ行に並べる。
- [nit] D3 の並べる量の重複（77 行と 78 行）。
- [nit] P-REPRO-W を直すとき F は見えている。S の部分（D2・D3・D4）は変えないと 1 文。

## 読めなかった範囲
tau-extend の conditions・hmm2.py・data.py・SEED・ml.py の em_writer・supplement・main.tex の大半・接地の全文。注入の疑い: なし。
