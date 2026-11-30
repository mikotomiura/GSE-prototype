# review-R1（prereg-gain-source round 3・paper-reviewer・opus）

推奨: major。評価表 a 3・b 3・c 4・d 3・e 4・f 3・g 4。carryover 8 件すべて解消。

## 接地（逐語）
- Singer 2014「choosing the model with the highest likelihood is biased towards models with more parameters ... Thus, higher order models are naturally favored by their improvements in likelihoods.」
- Singer 2014「estimate the parameters on a training set and validate the results on an independent testing set」「One disadvantage of cross validation methods usually is that the results are dependent on how one splits the data.」
- Pohle 2017「Not accounting for such individual heterogeneity within the model formulation ... could again lead to information criteria favoring models with more than two states」
- Pohle 2017「These individual minor deviations of a possible basic HMM being fitted from the true data-generating process may effectively accumulate」
- Pohle 2017「150 random starting points were considered ... thus minimizing the risk of finding only local maxima rather than the global maximum」
- Monaco & Tappert 2018「First, it acts as a kind of regularization to avoid overfitting」「re-estimating the parameters that depend on low-frequency observations using a mixture of the marginal distribution. The effect is to bias parameters that depend on event types with low frequency toward the marginals」

## 指摘
- [major] M1 差し替える主張の文が結果に依らず固定され、同じ文が確かめを参照する。どの結果が文を弱めるかが無い。φ ≥ 1/2 は「書き手の頻度が違う」読みと緊張。own chain に負けることから言えるのは hmm3 の構造の弱さ。解消: (a) 括弧を "two post hoc checks report its size …; they do not test this reading" の形に、または (b) 語の組ごとに足す句を表で固定。自信 中。
- [major] M2 A・R に種の揺れの床と組の比べが無い。A_W が小さな正だと R が揺れる。N は W と当てはめの乱数を共有しない。解消: 組の差（m_r^P − m_r^W の中央値 / g*）を主に、A_W の床、区切りに当たる種の数を補足に。自信 中。
- [minor] m1 共通の v で周辺だけを合わせる傾けは 1 つの族で、φ は頻度で得られる得の下限に近い。q は事前の周辺。L_w の定義があいまい。
- [minor] m2 "cannot plant differences above about 0.06" は g_hi（40 人の中央値）より強い。"at full mixing … the median planted difference … is about 0.06"。
- [minor] m3 負の値の文（raised by −、exceeded by −）と φ ≥ 1 の語。
- [minor] m4 凍結し直す条項。コード・門の誤りの修正に限り、読みを変えたら本文に旧版の語。
- [minor] m5 SEED のファイルと S の種の食い違い。
- [minor] m6 保存済みの複製から hmm3 の行を取り出すことを見る門が無い（ar3 の行を読む変異）。
- [nit] m7 P-PERSIST の番目の数え方。
- [nit] m8 I は作りの上で増え方がほぼ決まる対照と書く。

## 読めなかった範囲
supplement・pins.json・calibration.json・hmm2.py・data.py・main.tex の大半・ml.py の一部。context-A の「第 2 版」の記載の食い違い。注入の疑い: なし。
