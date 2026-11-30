# review-R2（prereg-gain-source round 5・paper-reviewer・opus）

推奨: minor（直してから凍結・直すのに再査読は要らない）。評価表 a 4・b 3・c 3・d 3・e 5・f 3・g 5。carryover 6 件: 解消 5・一部 1（F の使い道の文）。0.604 を手で検算して一致。新しい合成の作り（rng1 の順・rng7/8・λ・当てはめの番号・si=0・τ の選び）に穴なし。置き換え対象の英文は main.tex に実在。

## 接地（逐語）
- Saeb 2017「for this procedure to be meaningful, the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use」
- Saeb 2017「if the goal is prognosis , i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time」
- Saeb 2017「very often, these are chosen such that the prediction error is minimized over the whole dataset. This makes the algorithms overfit the available datasets」
- Aalbers 2023「we compare against the MAEs of a “naive” but person-specific baseline model」「for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models」
- Aalbers 2023「a confirmatory approach would be to test a small number of (preregistered) hypotheses that make explicit what relation we expect」
- Aalbers 2023「We evaluated model accuracy on a person-to-person basis in out-of-sample observations.」

## 指摘
- [minor] M1 S の τ が格子の上の端に張り付くと U は格子で決まる。結果に依らない機械の規則: W か P のセルで 17 人中 9 人以上が 10^6 か ∞ を選んだ k では語の後に " (most writers were given the largest shrinkage)"。P-READ・P-TEXT に例。
- [minor] m1 U_P の分母は使える割合を引く前の大きさ。第 2 段落に "(by construction about 0.60 / 0.39 of a persisting difference is shared with the evaluation sessions at k = 5 / 15)" の固定の句か、定義を直す。
- [minor] m2 F の使い道の肯定の 1 句（"a cheap per-person baseline that a per-person model of sequence structure would need to beat"）。
- [minor] m3 F の結果が見えた後に S の門の失敗で直せる。P-REPRO-W を F の前に回すか、S の門が通るまで F を書かない。
- [nit] n1 現状で可。

## 読めなかった範囲
tau-extend の conditions・hmm2.py・data.py・SEED・pins.json・supplement・ml.py の大半・main.tex の大半・Aalbers の後半。注入の疑い: なし。
