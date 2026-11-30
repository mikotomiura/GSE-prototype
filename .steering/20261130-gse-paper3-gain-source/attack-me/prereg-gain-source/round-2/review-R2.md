# review-R2（prereg-gain-source round 2・paper-reviewer・opus）

推奨: major。評価表 a 3・b 2・c 3・d 3・e 5・f 3・g 4。carryover: 解消 5・一部解消 3・ほぼ解消 1・形式上解消 1。

## 接地（逐語）
- Saeb 2017「for this procedure to be meaningful, the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use.」
- Saeb 2017「Subject identification, which we know to be relatively easy, thus replaces disease recognition, which we know to be hard.」
- Saeb 2017「we wanted to see how the prediction errors evaluated by subject-wise and record-wise CV methods compared to the true prediction error.」
- Aalbers 2023「To evaluate if our models perform better than random guessing, we compare against the MAEs of a "naive" but person-specific baseline model.」
- Aalbers 2023「a confirmatory approach would be to test a small number of (preregistered) hypotheses that make explicit what relation we expect」
- Aalbers 2023「Our findings show that model personalization is warranted especially when smartphone app use features are added to the model.」

## 指摘
- [major] M1 S の「半分以上」の境目（0.094）に植えた 3e-2（最大 λ = 1 でも 0.057・calibration.json g_hi）は作りの上で届かず、A は空か N だけになる。違いの種類（予想の W・P・I の順）が読みに入らない。解消: 上限を書き、読みを作りの間の比べ（増え方 (M − M_N)/g* の順）に替えるか、S を ν_N に絞る。自信 中。
- [major] M2 生成が実データの現象（hmm3 の得が 2 段の残りの 30 倍を超える）を再現するかの確かめが無い。各作りの「hmm3 の得 / 2 段の残り」を並べ、桁に届かなければ固定の英文を置く。自信 中。
- [major] M3 貢献 (1) の "what it reflects is examined in Section~…" と見出しが、節が答えられない問いを約束する。見出しと参照を「大きさの比べ」に合わせる。自信 高。
- [minor] m1 F の本文が中央値の比だけで、書き手ごとの対の差と勝つ人数が本文に無い。
- [minor] m2 I・P を共有だけの書き手 26 人に当てるか、rng7 の引く順が書かれていない。
- [minor] m3 種の削りの文が曖昧・W と本数がずれる。
- [minor] m4 P-REPRO で F が止まったときの本文の扱い。
- [minor] m5 本文の頻度だけの基準（S14・363 行）と F の関係。
- [minor] m6 保存済みの N の 1 本を新しい駆動で当て直して hmm3 の値を照らす門。
- [nit] n1 傾けは近似（周辺は p_w に一致しない）。
- [nit] n2 I の planted は単位ごと。

## 読めなかった範囲
tau-extend の conditions.md・hmm2.py・pins.json・run_synth.py・第 2 の null の conditions.md・supplement.tex。注入の疑い: なし。
