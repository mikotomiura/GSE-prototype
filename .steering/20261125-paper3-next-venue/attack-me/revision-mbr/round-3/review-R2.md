# review-R2（revision-mbr round 3・個人化した行動のモデルの実務の側・対象 de0c25e9）

## 1. 接地
- S1 Saeb 2017: "The definition of independence, however, depends on the use-case scenario."・"if the goal is prognosis , i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time, so that training and test sets contain records of the same subject from different times."
- S2 Saeb 2017: "record-wise CV often massively overestimates the prediction accuracy of the algorithms."
- S3 Aalbers 2023: "To evaluate if our models perform better than random guessing, we compare against the MAEs of a “naive” but person-specific baseline model."・"these models are not highly accurate, as they often do not outperform a person-specific baseline."
- S4 Aalbers 2023: "a person-specific baseline based on the person-specific average level of stress in the participant’s train data (ie, first 80%) rather than all their data to prevent data leakage from train to test data."
- S5 Aalbers 2023: "4% (180/224) of participants at least one of the idiographic models outperformed the person-specific baseline."（80.4% の文の断片として確認）

## 2. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1 | 解消 | 抄録 :35 の数式は正しく、制御文字なし |
| 2 | 解消（新しい穴 M1） | 4.4 "53.7 [30.9, 74.0] and 33.0 [12.2, 50.0] times the symmetric remainder"（:241）・S9 "at $k=15$ it exceeds 10 but not 30, so the main text says ``more than an order of magnitude''"（supp:385） |
| 3 | 解消 | 3.3 "The check also chooses the structure by this bound, uses a grid of $\tau$ from 10 to $10^7$ and keeps the fixed base smoothing"（:123） |
| 4 | 一部 | 考察 designer の段落（:288）は確率・データ量・母数に換算するが、何を配備するかが無い（M2） |
| 5 | 方針で閉じた・方針どおり | 4.3 "they are not estimates of how much writers differ; we do not use the check as support for the main result"（:201） |
| 6 | 解消・句の位置がずれる（m2） | :279 "(6 and 17 times with differences of $10^{-2}$; the reading at $k=5$ is not stable across seeds)" |
| 7 | 解消 | 抄録 "stable differences planted at that size also gave a ratio over thirty"・4.7 の 6 と 17 |
| 8 | 解消 | `\paragraph{Records.}` は supp:706 の 1 か所 |
| 9 | 一部（n1） | `$\mathbf{B}_{z_t y_t}$`（:117）・S14 の行列 |

## 3. 評価表
- a 3: 本文は丁寧に限定。抄録は合成で確かめていない対称の当て直しの残りに合成の非検出をつなぐ（M1）。抄録と結論は本文が比べないとする比を並べる。
- b 3: 使い方（S1 の prognosis）と分割は合う。標的の単位の漏れは開示（:119・:307）。対称の当て直しは事後・構造 1 つ・合成の較正なし（限界に書いてある）。
- c 2: 手順は持ち帰れるが、点検の片側性と配備の判断が無い（M2・M3）。
- d 2: 抄録が "remainder"・"the shared model itself was chosen"・"a check for strongly dependent symbols" を定義せず使う。4.7 と 4.4 の留保が入れ子で重い。7,549 語（+64）。
- e 4: 200 語・40 頁・数値例とコード。要素の記法と S14 の行列（n1）。
- f 4: Saeb・Aalbers・DeMasi・Leenaerts・多層の HMM との関係は正確。

## 4. 指摘
- [major] M1 抄録は、合成で確かめていない残りに非検出の文をつなぎ、本文が比べないとする比を並べる。抄録（:35）"the remainder ... was $3.4\times10^{-3}$ and $5.2\times10^{-3}$ ... It could not be attributed to stable writer differences; a second synthetic null did not rule out differences up to $3\times10^{-2}$, and stable differences planted at that size also gave a ratio over thirty."。限界（:302）"planted differences up to $3\times10^{-2}$ were not reliably detected in the second null at the fixed base smoothing, and the symmetric refit was checked neither against synthetic writers"・4.7（:279）"the real ratio (about 340 and 400) is not compared with the synthetic ones"・結論（:314）。"It" は対称の当て直しの残りを指すが、非検出は固定の平滑の較正。合成の比 36・61 の分母は固定の平滑の 2 段の残り（S16 "Ratio of the median \hmmthree{} gain to the median two-stage remainder"）で、実データの同じ平滑の比（54・33）の直後に "also" でつなぐと禁じた比べを促す。1e-2 では合成の比 6・17 で実データより小さい。解消: 非検出を「固定の平滑の残りについて」と限定し、対称の当て直しは合成で確かめていないと書く。合成の比は「比は安定した差の有無を示さない」の結論だけにし、数を並べるなら 1e-2 の 6・17 も。結論の "also" も同じ。自信: 高。
- [minor] M2 実務家に何を配備するかが返っていない（前の #4）。考察（:288）"whether a difference of this size changes its decisions was not measured, and whether it is worth a per-person model is left to the designer's costs."。表 3（:213–217）の選ばれた模型は重み 0.06〜3% の縮めた AR-HMM で own chain に +0.220〜+0.020 で勝つ。S5。解消: designer の段落に 1〜2 文（他の書き手で選んだ共有の \arthree{} が own chain より良く、人ごとの上積みは高々 X）。自信: 中。
- [minor] M3 安い点検は片側（負ければ警告、勝っても保証しない）であることを推奨で言っていない。貢献 (2)（:56）"whereas with non-overlapping windows or, in unsmoothed symbols, steps of 15\,s or longer the per-person \hmmthree{} beat the chain"・推奨 (1)（:293）・S15 "this study does not judge whether the gap vanishes against a shared structure that can carry the dependence"（supp:689）。解消: 推奨 (1) か貢献 (2) に「点検に勝っても強い共有の模型との比べの代わりにならない」。自信: 中。
- [minor] m1 抄録の語が未定義（"the remainder"・"a check for strongly dependent symbols"・"In programming data, the shared model itself was chosen."）。解消: 残りを定義・CS1 は「人ごとの模型が選ばれず差は 0」。語数は "also at equal smoothing, though against another shared model" を削って。自信: 中。
- [minor] m2 4.7 の seed の留保が対象とずれる。:279。S16 の "Seeds in band" は対照に対する U の語で、比についてではない。1e-2 の k=15 も 4 of 10（supp:751）。解消: 「植えた差への応答の語（U）は 3e-2 の k=5 と 1e-2 の両方の k で安定しない」と対象を明示。自信: 中。
- [nit] n1 記法: 要素 `$\mathbf{B}_{z_t y_t}$`・`$\mathbf{A}^{(z_t)}_{y_{t-1} y_t}$`（:117）はスカラー（規程 "Scalar quantities should be italicized, non-boldface"）。S14 の `$N^A_v$`・`$S$`（supp:595）と S9 の `$\bar S$`（supp:351, 400）が太字でない。自信: 高。
- [nit] n2 精度: 本文（:123）"$\tau$, which with the base smoothing acts as the precision" と S17（supp:806）"whose precision is $\tau$ plus the row's base smoothing and 1 per entry"。自信: 高。
- [nit] n3 S8 の列挙の体裁（supp:318 の項 13 が ")."・項 15 が大文字 "Sizes"）。自信: 高。

## 5. 総合: minor revision
- 前の指摘の 6 件は解消。#5 は方針どおり。残るのは #4 と #9 の一部。
- M1 は抄録が合成の非検出を対称の当て直しの残りに付け、禁じた比べを促す点。文言の直しで済む。
- M2・M3 を 2〜3 文で引き出せば MBR の "substantive researchers" に持ち帰れる。

## 6. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・references.bib・figdata・補足の S1〜S7 と S10〜S13・接地の 2 本の通読（Grep のみ）。
- 注入の疑い: なし。
