# R1（系列モデルの方法論・revision-integrated round 3・対象 f1ef5084）
推奨: major（直れば minor に近い）
接地: Singer 2014 "choosing the model with the highest likelihood is biased towards models with more parameters" / "It is difficult to make plausible statements about the appropriate Markov chain order having insufficient data but a vast amount of states"、Pohle 2017 "additional states may be able to capture this ignored data structure and therefore provide a better model fit" / "with (i) and (ii) specified with little or no investigation into the corresponding goodness-of-fit"、Monaco 2018 "parameter smoothing, which acts as a kind of regularization" / "be able to recover the true model parameters from the observed data"
引き継ぎ: 1 解消・2 解消（context-A の CSV 名が図の読むファイルと違う）・3 一部（0 次の軸 0.217/0.223 が補足に語なしで埋もれる）・4 解消（考察の第 1 段落は k=15 の不安定さに触れない）・5 一部・6〜9 解消・10 判定の外（凍結）
評価: a3 b3 c3 d2 e3 f3
- [major] M1 30 倍を超える縮みは、安定な差を植えた合成でも起き、差の有無を見分けない。本文は言わない（supplement.tex:740 "W 36.4 / 60.8 ... (real panel about 340 and 400)"・ar3 列 0.009/0.011・貢献 (1) "more than thirtyfold larger than the remainder"）。解消: 凍結の外に 1 文、貢献 (1) の finding の範囲を比べの作りの発見に限る。自信 中〜高
- [major] M2 頻度の傾けは寄与の下限で、φ の区間 [−0.32,0.59]/[−0.23,0.81] と GF>0 0.65/0.59 を本文が書かない。0 次の得 0.217/0.223 が HMM3 の得 0.188/0.165 を上回るのに補足に語なし。解消: 凍結の外に区間・割合・下限であること・0 次の 3 つの数。自信 中
- [minor] m1 節 4.7 に持ち帰りの一文が無い（"do not test the reading"）。例「同じ構造の得は、頻度だけの得より小さく、植えた安定な差より大きく出うる」。自信 中
- [minor] m2 "not stable across seeds" がどの語かを本文が言わない（S16 705 行・安定は k=15 の stable だけ）。自信 高
- [minor] m3 S14〜S16 のコード未公開（412 行）。自信 高
- [minor] m4 考察の第 1 段落が k=15 の不安定さなしに歩みの結果を言い直す（368 行）。自信 中
- [nit] n1 要旨 "Two further checks were also added after seeing results." が中身を運ばない（凍結）
- [nit] n2 context-A の CSV 名（fig_step_k5.csv）と図の読むファイル（fig_step_paired_k5.csv）が違う
読んでいない: S1〜S11・S13〜S15、references.bib、figdata、kit README、接地の文献の冒頭 200〜250 行より後。注入の疑い: なし
