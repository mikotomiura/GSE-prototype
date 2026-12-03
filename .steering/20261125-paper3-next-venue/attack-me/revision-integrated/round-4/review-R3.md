# R3（評価の偏りと個人への推論・revision-integrated round 4・対象 310b1153）
推奨: minor（major との境目）
接地: Varma & Simon "all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop" / "Even though there is no real difference between the two classes for the "null" datasets, the CV error estimate ... was less than 30% on 18.5% of simulated training data-sets." / "The total bias ... is what must be kept in mind when interpreting error estimates."、Liu & Meng "if the data in a control problem fail to mimic important features of our actual data, evaluating a procedure on the former tells us little, or may even mislead us" / "This increase in estimation error can wipe out benefits from matching." / "if we exercise too much judgement in determining which controls are relevant, our inferences will not be robust."
評価: a3 b3 c3 d2 e3 f3。節 4.7 第 1 段落の数は S16 と全部一致（5.8e-5/5.2e-5・36.4/60.8・約 340/400・ar3 0.009/0.011・GF>0 0.65/0.59・φ の区間・0 次 0.217/0.223・stable k=15 8 of 10・"In no cell did most writers choose the largest shrinkage"）。
引き継ぎ: M-A 一部・M-B 一部・M-C 解消・m-A 解消・m-B 解消していない（凍結・指摘 1 で主張に響く分）・m-C 解消していない・m-D 既知・m-E 一部（"approach" は妥当）・nit 一部。
- [major] 1 考察の第 1 文の根拠（368 行 "not evidence ...: ... more than thirtyfold less remains"）を、足した 370 行 "The size of the shrinkage does not settle it: ... 36 and 61 times the two-stage remainder" が同じ段で否定する。有効な根拠は own chain への負け。解消: 凍結の外の "What was established" に根拠の順を 1 文（gain is not evidence because the per-person HMM3 loses to the own chain; the thirtyfold shrinkage alone would not show it）。自信 高
- [minor] 2 凍結の語 "at least half as large"（k=15）は中央値の比 φ=0.63 から出て、同じ段の対の差の中央値 0.097（G3 0.165）では半分未満。17 of 17 だけ退け、語には触れない非対称。解消: 第 1 段落に「k=15 の語は中央値の比から。対の差の中央値では典型の書き手で半分未満」を 1 文。自信 高
- [minor] 3 AR3 が植えた差の 0.009/0.011 しか拾わない知見が推奨と貢献 (3) に届かない。解消: 推奨 (3) か考察の designer の段に限定つきで 1 文。自信 中
- [minor] 4 節 4.7 第 1 段落が定義（tilt・control・stable）の前に結果を並べる。"two-stage remainder" は本文にも表にも定義なし。解消: 数の文を定義の後へ、または "remainder (Table 1)"。自信 高
- [minor] 5 "shrinkage" が 3 つの意味（358・370 行は得から残りへ、359 行 "largest shrinkage" は τ、表 174 行は歩み）。解消: "the gain-to-remainder ratio" と書き、τ は数で。自信 高
- [nit] 359 行 "no word rests on the largest shrinkage" と 363 行の凍結文の並び。"Of the reading words below" に種の無い傾けの語も入る。解消: "Of the synthetic-writer words below"。自信 中
深さ: 前進（null での校正に答えた）。推奨に上がっていない。+293 語は中身に見合うが置き方で効果が薄れる。題は残してよい。
読んでいない: liumeng 929 行以降・main.tex の一部・S16 以外の補足・references.bib・figdata・kit README。注入の疑い: なし
