# review-R3（prereg-gain-source round 4・paper-reviewer・opus）

推奨: minor（直してから凍結）。評価表 a 4・b 3・c 3・d 3・e 4・f 3・g 4。carryover 10 件: 解消 7・ほぼ 1・一部 2（線形の仮定・ν_N）。

## 接地（逐語）
- Varma & Simon「Since selection of classifier parameters that minimize CV error estimates is a kind of training, it should be included as part of the classifier training algorithm.」
- 同「using CV to compute an error estimate for a classifier that has itself been tuned using CV gives a significantly biased estimate of the true error.」
- 同「Over-optimistic estimates of error close to zero are obtained, even for data where there is no real difference between the two classes.」
- Liu & Meng「creating "good" control problems represents the key stumbling block in inference.」「we must decide how closely the features of a control dataset should match those of the actual dataset in order for the control problem to be deemed relevant.」
- 同「our inferences can be hurt either by too much matching (not robust) or too little matching (not relevant).」

## 指摘
- [major] 対照 I の前提「使えないだけ」が確かめられていない。I では本人の訓練が k 個の連鎖の混ぜ（非定常）になり、共有の訓練の中身も変わる。本文は前提を事実として書く。解消: (a) A_I と I の本人側・共有側の評価を S16 に必ず並べ、本文に限定の 1 句、または (b) "cannot be used … so they serve as the control" を "are not available to a per-person fit from earlier sessions" のような作りの記述に弱める。自信 中。
- [minor] U_P は「使える割合 × 映し方」。評価の単位の D が訓練の最後の単位と一致する割合を S16 に。
- [minor] P-TILTRUN で止まった後の直しが余地になる。F の駆動は全部解けるまで GF を書かず表示しない、代わりの解き方を今決めるか止めたままにする。
- [minor] 語の付かない M_N が本文で 0.188 と並ぶ。S16 へ移すか比べられない句を。
- [minor] S16 の留保と「条件で決めていなかった所見」の行き先。定型の句に限り、所見は S16 の "Findings not specified in advance" に分け本文に入れない。
- [nit] 削りの「最初の 1 本」がどれか。
- [nit] P-REPRO-W の環境（Python 3.11.9・numpy 2.4.4）を固定。

確かめて問題なし: rng7・rng8 の流れ、添字 19、ρ = 1 で v < 1 が常に真、13 = 0.5 × 26、τ の選び、split、置き換え元の文字列（52・204・332・361・382・405 行）。

## 読めなかった範囲
varma・liumeng の大半、main.tex の大半、supplement、tau-extend の conditions、hmm2.py、pins.json、SEED。注入の疑い: なし。
