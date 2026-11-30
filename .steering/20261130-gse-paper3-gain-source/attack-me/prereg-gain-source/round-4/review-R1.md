# review-R1（prereg-gain-source round 4・paper-reviewer・opus）

推奨: minor（直してから凍結）。評価表 a 4・b 3・c 3・d 3・e 4・f 3・g 4。carryover 10 件すべて解消。乱数の流れと λ の流用に致命的な穴なし。

## 接地（逐語）
- Pohle 2017「When neglecting these features in the formulation of an HMM, then additional states may be able to capture this ignored data structure and therefore provide a better model fit than models with a lower, but (biologically) more realistic number of hidden states」
- Pohle 2017「we suggest a more pragmatic approach … which takes into account formal criteria for guidance, but also stresses the importance of the study aim, expert knowledge and model checking procedures.」
- Monaco & Tappert 2018「a surrogate data sample the same size as the empirical sample is generated. Estimated parameters θ̂s are determined using the surrogate sample in a similar fashion as the empirical sample.」
- Monaco & Tappert 2018「we address the problem of parameter smoothing, which acts as a kind of regularization and avoids overfitting」
- Singer 2014「Because lower order models are always nested within higher order models and as higher order Markov chains have exponentially more parameters than lower order models (potential overfitting), they are always a better fit for the data」
- Singer 2014「In order to reduce variance we perform a stratified 10-fold cross-validation.」

## 指摘
- [minor] m1 U の区切りに構造の合ったモデルの基準が無い。同じ複製の ar3 の行で U^{ar3} を補足の主の並べに（計算不要）。
- [minor] m2 対照 I は本人の当てはめを害しうる（m_I < m_N）。U がその損を含みうると 1 文、(M_I − M_N)/g* を補足に。
- [minor] m3 5 種への削りで英文の "ten"・"of 10" が偽になる。<n_seeds> と P-TEXT。
- [minor] m4 語数を超えたときに移す括弧が S の文で特定できない。逐語で名指しし、最長の場合を今数える。
- [minor] m5 強い縮み（τ が上の端）で U が小さく出る経路を第 2 段落に 1 句。
- [minor] m6 確かめを貢献 (1) の文の中に置いている。参照だけ残すか題と問いを「大きさを並べる」に。
- [minor] m7 「中央値はどこでも inverted_cdf」は `ml.select_other`（np.median・偶数で平均）と食い違う。書き分ける。
- [nit] n1 P・I の `g` の欄の名。n2 共有の訓練に入る D の数は W と I で違う（近似）。n3 負の U の英文。

## 読めなかった範囲
tau-extend の conditions・hmm2.py・ml.py の大半・data.py の大半・SEED・main.tex と supplement の大半。語数は目で数えた見積もり。注入の疑い: なし。
