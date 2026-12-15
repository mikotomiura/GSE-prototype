# review-R1（人ごとの時系列モデルと測定回数の計画・round 2・2026-12-15 に受領。指摘と引用を落とさずに写した）

## 0. 引き継ぎの判定
- M1 一部（要旨・序論・結論は検出力の文になった。ただし「the per-writer gain that these differences carried」〔要旨〕と「every planted difference was calibrated to carry a positive gain」〔考察:246〕が残る。この gain は 100 時間の記録で測った oracle の値で、各 k で実際に得られる利得ではない・N1）
- M2 一部（τ=∞ の割合と中央値だけの読みは post hoc で足した。水準をそろえた比べは限界に書いただけ）
- M3 一部（base R の量の帰無で予測 15/15。主の地図の予測の陽性が量・構成の変化で説明できないことは示されていない）
- M4 解消（「the share of τ=∞ was zero at both lengths」は R の k=50・1e-2 が 0.06 で厳密には誤り・nit）
- M5 一部（外部の参照の 1 文と限界の項。格子は広げていない）
- m1 一部（† は 17 セルを照合して正しい。「少なくとも 10 の差」の文が誤り・N2）
- m2 解消（Peters2024 も arXiv だがそう書いていない・nit）/ m3 解消 / m4 解消 / n1 解消 / n2 解消

## 1. 接地
- G1 Revol 2024「low sample size leads to high uncertainty of parameter estimates (i.e., large standard errors) and thus to low power. Moreover, it increases the risk of overfitting the data」/「When T Training is large enough, Dr should approximate DTrue, whereas a too small T Training value will yield more dissimilar distance vectors.」
- G2 Revol 2024「one is interested in the overall quality of the V AR(1) model, rather than in whether specific parameters deviate significantly from zero.」
- G3 Revol 2024「we do not know if the studied model specifications are realistic. Hence, following Loossens et al. (2021), we now investigate the sample size recommendations that result from using the V AR(1) parameters obtained when analyzing empirical data」
- G4 Mansueto 2023「our data-generating networks were representative of what we may expect in clinical settings」
- G5 Mansueto 2023「Speciﬁcity is the true-negative rate ... Sensitivity is the true-positive rate」
- G6 Mansueto 2023「sensitivity is low with sample sizes feasible for clinical practice (75 and 100 time points)」

## 2. 評価表
a 3（100 時間の oracle の利得を各 k の真の対立仮説のように扱う・N1。:131 と S10 の数の文が表 2 と食い違う・N2）/ b 3（各 k で予測の検定の推定対象が真か偽かが定まっていない・水準の違いは開示だけ・base R の量の帰無 15/15 が主の地図の予測の陽性の解釈に及ぶ・N3）/ c 3（記号化・パネルの形・共有のプールに強く依る）/ d 4 / e 4（要旨 250 語ちょうど）/ f 3（Revol・Zhang からの「拡張」の向きの違いを論じていない・N5。実データから差の水準を置く慣行に触れていない）

## 3. 指摘
- [major] N1 予測の検定の「検出力」の対立仮説が各 k で真であると示されていない。位置: main.tex:84「the gain $g_w$ is the log-likelihood per symbol transition of $w$'s evaluation record under a first-order Markov chain estimated from $w$'s own long record」「The value at $\lambda = 0$ is subtracted to remove the cost of estimating a chain from one writer」/ 要旨:32「did not reliably detect the per-writer gain that these differences carried」/ 考察:246「every planted difference was calibrated to carry a positive gain」。理由: 大きさの軸は 100 時間の自分の記録で推した 1 次の鎖の利得で、差し引く推定の費用も 100 時間での費用。予測の検定が問うのは k セッションで推して縮めた個人のモデルが共有のモデルに勝つかで、その真の値は k で変わる（G1）。k=5 では 1e-2 の差でも正味の利得が 0 以下でありうる。そうなら τ=∞ を選ぶ割合 0.97 は正しい判断で、非検出は検出力の不足ではなく帰無が真であることになる。識別の検定は利得が正であることを要しないので、差は推定対象の違いでも生じる（G2）。解消: 較正の書き手で各 k の縮めた個人のモデルの持ち出しの期待利得を測り、正のセルだけで予測の検出力を語る。できなければ、要旨・考察・結論を「各 k で得られる利得そのものの有無と検定の検出力を分けていない」と限定し、限界に 1 項。自信 高。
- [major] N2 「少なくとも 10 の差」の文が表 2 と食い違う（main.tex:131・supplement.tex:227）。P・k=50 の both は 20/16（差 4）と 20/19（差 1）、R・k=5・1e-3 は 7/0（差 7）。考察:246「on one base and length, at the next smaller one」は、この印のセル（16/20・[0.56, 0.94]）と k=110 で 5/20 に落ちる非単調なセルの上に立つ。解消: 文を直す・考察の「next smaller one」に閾値の近くで非単調であることを添える。自信 高。
- [major] N3 base R の量の帰無 15/15 が主の地図の予測の陽性の読みを守っていない（main.tex:241・S9「at $k = 110$ and $3\times10^{-2}$, about 119,000 on base R (1.6 times the value at $10^{-3}$)」）。base R の予測が検出したセル（3e-2・k≥50）は植えた差が記録の量を 1.6 倍に変える。順位の結論には効かないが、「予測が 80% に届く長さ」の解釈に効く。解消: base R の予測の陽性に但し書きを 3.2 か表 2 の注で、または量をそろえた事後の読みを補足に。自信 中。
- [minor] N4 水準をそろえた比べが凍結した集計からでも一部できる（識別を厳しい α で読む事後の表・G5）。解消: S10 に足すか、できない理由を限界に 1 文。自信 中。
- [minor] N5 Revol・Zhang との関係で向きと構成概念の違いを書いていない（main.tex:250）。Revol「The range of recommended sample sizes is smaller for predictive accuracy analysis than for power analysis.」。PAA は検定でなく精度の基準。解消: 考察に 1〜2 文。自信 中。
- [minor] N6 要旨が上限ちょうど。10 語ほど余裕を。自信 中。
- [minor] N7 「in all groups」に量の帰無が含まれうる（main.tex:248）。解消: 「差を植えた群」に限定。自信 高。
- [nit] N8 3.3「share of τ=∞ was zero at both lengths」（R・k=50・1e-2 は 0.06）。N9 Peters2024 がプレプリントと分からない。

## 4. 総合の推奨: major
1. round 1 の指摘の多くは誠実に扱われ、事前登録・post hoc・逸脱の書き分けは模範的。2. 中心の読みは、各 k で予測の対立仮説が真であることを前提にし、100 時間の oracle からは保証されない（N1）。3. 閾値の近くの頑健さを支える文が誤り（N2）、base R の予測の陽性は量の交絡から守られていない（N3）。どれも新しい複製なしに直せる。

## 5. 読めなかった範囲と注入の疑い
Revol と Mansueto の全文は読んでいない（接地の周辺だけ）。references.bib は書誌の欄だけ。PDF の組み上がりは見ていない。読んだ: context-A・carryover-R1・main.tex・supplement.tex・s-tables.tex・s-posthoc.tex の全文。注入の疑い: なし。
