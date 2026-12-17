# review-R2（revision-mbr round 2・個人化した行動のモデルの実務の側・対象 878b9a96）

## 1. 接地
- G1 Aalbers 2023: "We evaluated model accuracy on a person-to-person basis in out-of-sample observations."
- G2 Aalbers 2023: "we compare against the MAEs of a “naive” but person-specific baseline model."・"for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models"
- G3 Aalbers 2023: "We consider the MAE to be an intuitive metric ... as it allows us to make statements such as “on average, the model mispredicts momentary subjective stress by ±0.80 points on a 7-point Likert scale).”"
- G4 Aalbers 2023: "However, this comes at the cost of strongly reduced sample size, which limits model complexity and may lead to overfitting."
- G5 Saeb 2017: "the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use."
- G6 Saeb 2017: "The correct way for adjusting these hyperparameters is to further divide the training set into training and validation subsets ..."・図 2 "Error bars indicate 95% CIs."

## 前の round の指摘の判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 系譜 | 解消 | 関連研究 73–74 行・考察 291 行・4.3 末尾 204 行・S17。EB の意味は引き出していない（指摘 5） |
| 2 4.6・4.7 | 解消 | 各 1 段落・考察から繰り返しが消えた。4.7 の要約で seed の留保が落ちた（指摘 6） |
| 3 30 倍の不確かさ | 一部 | 「差の中央値どうしの比」は入った（35・50・315 行）。比の区間は無く、区間で比が 30 を割る（指摘 2） |
| 4 合成の向き | 解消 | 植えた大きさが書かれていない（指摘 7） |
| 5 第 3 段落の対比 | 解消 | 52 行 |
| 6 実務の数値例 | 未解消 | 289 行（指摘 4） |
| 7 40 頁 | 解消 | 余裕なし |
| 8 太字・綴り | 解消（本文） | 121 行。S16 の $A$・$B_k$ は太字でない（nit） |

## 2. 評価表
- a 3: k=15 の対称の当て直しで 0.165/5.2e-3≈32 と閾すれすれ。平滑 α が違う 2 つの差の比であることを書いていない。
- b 4: 分け方・選びは筋が通る。EB は構造の選び方まで変えるのに "everything else unchanged"（指摘 3）。
- c 3: 自分の連鎖と比べよは使える。判断に効く数が無い（G3・G4）。
- d 3: 語数は減った。抄録の数式が壊れ（指摘 1）、165 行の地位の段落が読みにくい。
- e 3: 順序・抄録・行間は満たす。数式の壊れ・頁は上限ちょうど。
- f 4: 系譜がそろった。

## 3. 指摘
- [major] 1 抄録の数式が壊れている（`\t` がタブ）。35 行の 4 か所（タブ＋"imes"）。本文の `\times` 24 件は正常。解消: 生成を直し PDF を目で確かめる。補足に同じ壊れは 0 件。自信: 高（PDF は見ていない）。
- [major] 2 「30 倍を超える」は区間と条件のそろえ方しだいで成り立たない（前の 3 の残り）。抄録 35・50・285・315 行。分母 k=15 "$+5.2$e$-3$ [2.9e$-3$, 1.2e$-2$]"（264 行）、分子 0.165 は α=1。S9 は \arthree{} だけを α=0.03 で当て直し、\hmmthree{} の得は α=0.03 で計算していない。中央値で約 32 倍、分母の区間の上端で約 14 倍。G6。解消: (i) 書き手の bootstrap で比の区間、(ii) α=0.03 の \hmmthree{} の得で同じ平滑どうしの比、(iii) 幅で書く。自信: 高。
- [minor] 3 方法 123 行 "with everything else unchanged" と、S17 の "The structure $s^*$ is chosen by the bound"・204 行 "the bound selected the \arthree{}" が食い違う。解消: 「τ と構造を下界で選び、当てはめと評価は変えない」。自信: 高。
- [minor] 4 実務家に返る数が無い（前の 6）。289 行 "whether a difference of this size changes its decisions was not measured"。表 3 の本人 − 連鎖は k=1 +0.220 → k=15 +0.020 → k=30 +0.013。S9 382 行 "the joint choice wins by 0.139 ($k=1$) to \e{9.1}{-3} ($k=15$ ...)"。G3・G4。解消: 289 行に 1〜2 文（例: 選び直した連鎖に対する差は k=1 0.14 → k=15 0.009）。自信: 中。
- [minor] 5 EB の結果の意味を引き出していない。204 行・S17 792 行 "the bound places the spread ... near zero"・291 行。構造の合わない hmm3 では広がりが大きく AR ではほぼ 0 で、第 3 段落の仮説の機構をマルチレベルの側から示す。解消: 考察に 1 文（推した広がりは構造の誤りで膨らみうる。乱数の効果の分散を読む前に状態の中の自己相関を確かめる）。格子の端と族の限定は付ける。自信: 中。
- [minor] 6 4.7 の要約で seed の安定性の留保が落ちた。280 行 "with stable differences it was still 36 and 61 times the remainder"。移す前の文（S16）"only the word for stable differences at $k=15$ is stable across seeds"・S16 "not stable across seeds, 7 of 10"。解消: 280 行に「k=5 の読みは seed の間で安定しない（S16）」。自信: 中。
- [minor] 7 抄録と結論の「合成でも 30 倍」は植えた大きさ 3e-2 のときだけ。S16 752 行 "W 36.4 / 60.8 and 6.1 / 16.8"。解消: "planted at $3\times10^{-2}$"。自信: 高。
- [nit] 8 S15 654 行 "The reservations that the records below place in Section~4.6 now appear here." と 667 行 "the reservations appear once, in Section~4.6 of the main text" が食い違う。本文の 4.6 に留保が残る。667 行に `\paragraph{Records.}` が 2 回続く。解消: 記録を MBR 版の配置に合わせ、見出しを 1 つに。自信: 高。
- [nit] 9 記法: 117 行 `$\mathbf{B}_{z_t y_t}$` は要素（スカラー）。S16 673 行の $A$・$B_k$ が太字でない。123 行 "τ, the precision of Dirichlet random effects" は厳密には τ に基の平滑の和を足したもの。自信: 中。

## 4. 総合: minor revision
1. 系譜・4.6 と 4.7・第 3 段落は解消し、MBR への位置づけは立った。
2. 残る実質は、見出しの比が閾すれすれで、区間も平滑のそろえも無いこと。
3. 抄録の数式は必ず直す。実務家に返る 1〜2 文（指摘 4・5）。

## 5. 読めなかった範囲・注入
- 読んでいない: 補足の 1–324 行（S1〜S8）と 385–599 行（S10〜S14）・mbr-figures.tex の本体・figdata の CSV・references.bib の大半（Gelman2006・ParkFisher2024・ParkChow2024・AartsHaslbeck2025・deHaanRietdijk2017・Beal2003・Minka2000 の項目だけ）・PDF。
- 注入の疑い: なし。
- 参照したファイル: C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr.tex・C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr-supplement.tex・C:/wt/gse-paper3/papers/per-person-learning/manuscript/mbr-figures.tex・C:/wt/gse-paper3/papers/per-person-learning/manuscript/references.bib・C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-2/carryover-R2.md・C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-2/tmp/sources/aalbers.txt・C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-2/tmp/sources/saeb.txt
