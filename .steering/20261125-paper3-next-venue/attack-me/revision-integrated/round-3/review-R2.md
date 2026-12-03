# R2（個人化した行動モデルの実務・revision-integrated round 3・対象 f1ef5084）
推奨: major
接地: Saeb 2017 "the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use" / "we can split the data based on time" / "further divide the training set into training and validation subsets" / "we generated a simulated dataset to find out which properties of human subject data make the performance ... different"、Aalbers 2023 "we compare against the MAEs of a "naive" but person-specific baseline model" / "a confirmatory approach would be to test a small number of (preregistered) hypotheses"
引き継ぎ: M1 解消・M2 一部・M3 解消・m1〜m3 解消・n1 一部
評価: a3 b3 c3 d2 e3 f4
- [major] S16 の合成は見出しの thirtyfold が差の有無を区別しないことを示すのに、本文は伝えない（740 行 W 36.4/60.8・ar3 0.009/0.011・N 5.8e-5・361 行 "synthetic gains are read relative to the planted size"）。解消: 凍結の外に 2〜3 文（比は差があっても 30 を超える／AR3 は約 1% しか拾わず HMM3 は数倍に膨らませる／thirtyfold は比べの選び方の帰結）。題は凍結の一覧に無い。自信 中〜高
- [major] 傾けの比に語を当てるが、区間が 0 をまたぎ約 4 割で負けることを本文が言わない（363 行・674 行・GF>0 0.65/0.59）。自信 高
- [major] 節 4.6 と 4.7 は中心の論に要る範囲を超え、貢献 (1) と考察の冒頭を占める。解消: 凍結の外で 4.6 の最初の段落を縮め、4.7 の第 1 段落に持ち帰りを 1 文。貢献と考察から 4.6 を外すのは第 9 版として凍結し直す価値がある。自信 中
- [minor] 貢献 (1) の since の節は own chain（これも人ごと）を根拠にしていて、根拠を取り違えて読まれうる。強さは適切。自信 中
- [minor] 要旨 "Two further checks..." が中身を伝えない（凍結）。自信 高
- [minor] S14〜S16 のコード未公開。自信 高
- [nit] 節 4.7 の見出しが知見を言わない（凍結の外）
- [nit] 節 4.7 第 3 段落の数と語の帯の二重書き（凍結）
読んでいない: S1〜S11・S13〜S15、references.bib、figdata（一覧の名前が実在と違う）、kit README。注入の疑い: なし
