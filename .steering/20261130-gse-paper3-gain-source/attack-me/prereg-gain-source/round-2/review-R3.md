# review-R3（prereg-gain-source round 2・paper-reviewer・opus）

推奨: major。評価表 a 3・b 2・c 3・d 3・e 4・f 3・g 4。carryover F1〜F11: 解消 8・一部 2（F2・F4 ほぼ）・F1 は形の上で解消（M1）。

## 接地（逐語）
- Varma & Simon 2006「Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop.」
- 同「Since selection of classifier parameters that minimize CV error estimates is a kind of training, it should be included as part of the classifier training algorithm.」
- 同「Random training datasets were created, with no difference in the distribution of the features between the two classes.」
- Liu & Meng「if the data in a control problem fail to mimic important features of our actual data, evaluating a procedure on the former tells us little, or may even mislead us, about its performance on the latter.」
- 同「Both examples above teach us that the precision of control data should match that of our actual data.」
- 同「When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred」

## 指摘
- [major] M1 S の「半分以上」は生成の上限（g_hi 0.0572 < 0.094）でほぼ決まり、A 空か全部 A の 2 通り。植えた差は量を下げうる（null notes 56 行・本文 329 行）。解消: (i) 主の読みを N からの増え (M_c − M_N)/g* と作りの間の比べに、(ii) 届く大きさを植えられる生成、(iii) 上限の比を固定の英文に。自信 高。
- [major] M2 「同じ種の W・I・P の違いは D だけ」は当てはめの乱数（run_synth 82・96 行の no）について成り立たない。I・P の当てはめに W の no を渡し、P-STREAM を当てはめの出力まで広げる。自信 中。
- [minor] m1 τ = ∞ と大きな有限 τ の段差（S̄0 と p̄ の出どころ）。τ = 10^9 で差 1e-6 以内の門。
- [minor] m2 F・S の門で止まったときの本文の分岐。
- [minor] m3 F の語 "half the per-person gain" は割合として読ませる → "as large as"。
- [minor] m4 共有だけの書き手 26 人への I・P の適用。
- [minor] m5 writer_job の "model" が I・P では 1 つに決まらない。
- [minor] m6 P の指紋（M(15)/M(5)・実データ 0.877）を補足に並べる。
- [minor] m7 結果に依らない文 "per-person modelling" を "per-person modelling of sequence structure" に限る。
- [nit] n1 種の削り。n2 N の予想の外れの記録の書式。

## 読めなかった範囲
liumeng 929〜1908 行・tau-extend の conditions.md・ml.py・hmm2.py・SEED・supplement.tex。注入の疑い: なし。
