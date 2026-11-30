# review-R2（prereg-gain-source round 3・paper-reviewer・opus）

推奨: major。評価表 a 3・b 3・c 3・d 3・e 4・f 3・g 3。carryover はすべて解消（M3 は概ね）。新しい合成の乱数の流れはコードと整合し、穴は見つからなかった。

## 接地（逐語）
- Saeb 2017「for this procedure to be meaningful, the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use.」
- Saeb 2017「if the goal is prognosis , i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time」
- Saeb 2017「Subject identification, which we know to be relatively easy, thus replaces disease recognition」
- Saeb 2017「very often, these are chosen such that the prediction error is minimized over the whole dataset. This makes the algorithms overfit the available datasets」
- Aalbers 2023「for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models」
- Aalbers 2023「We evaluated model accuracy on a person-to-person basis in out-of-sample observations.」

## 指摘
- [major] M-A 結果を見た後に凍結し直すと本文の語を差し替えられる（137・182 行）。本文は常に凍結した版の語で書くか、凍結し直してよい場合を門の失敗とコードの誤りに限る。自信 高。
- [major] M-B A_c は植えた違いと生成の変化（C の行の鋭さ・平滑の効き方）を分けない。I（ρ = 0）は本人の当てはめが使えない違いで、生成の変化だけの対照に当たるのに、英文は "raised this gain … with non-persisting differences" と違いが得を上げたように書く。解消: I を対照として明示し A_W − A_I・A_P − A_I を読む、英文の I の句を "which a per-person fit cannot use" の形に、補足に作りごとの共有 hmm3 の評価の絶対値。自信 中〜高。
- [major] M-C R に雑音の守りが無い。種で対にした差（m_r^P − m_r^W の中央値と符号の一致数）にするか、A_W の下限を置く。τ の上の端への集中を A の読みの前提として書く。自信 中。
- [minor] S は実データの得の大きさを確かめないのに見出しと要旨の文で "size" の括りに入る。
- [minor] 固定の主張に、F・S の結果が根拠にも反証にもならないことを「読まないこと」に。
- [minor] M_c の中央値の取り方（inverted_cdf）を書く・偶数の例。
- [minor] F の「解けない」の扱いを 1 通りに。
- [minor] 削りの判断は時間だけで行い、駆動は値を表示しないと書く。
- [minor] F を person-specific frequency baseline の系列版として位置づける。
- [nit] P-PERSIST の「番目」が 0 始まりか 1 始まりか。

## 読めなかった範囲
main.tex は 326〜335 行だけ通読・supplement・hmm2.py・data.py・pins.json・SEED・tau-extend の conditions.md。注入の疑い: なし。
