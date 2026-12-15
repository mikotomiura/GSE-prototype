# review-R3（シミュレーション研究の方法論・事前登録・再現性・round 2・2026-12-15 に受領。指摘と引用を落とさずに写した）

## 0. 引き継ぎの判定
- R3-1 解消（3.3 と tab:s-tauinf）
- R3-2 一部（中央値だけの読みは足されたが、その FA 0/20 は陰性対照で τ=∞ が 0.94〜1.00 を占めることから構造的に決まるのに、限界が水準の不一致への安心材料に使う・M2）
- R3-3 解消 / R3-4 解消（説明の文に表との食い違い 1 つ・n2）
- R3-5 一部（題と (b) は狭めた。他の検定での再現は残り、限界に明示）
- R3-6 解消（結論の第 1 文に新しい言い過ぎ・m1）
- R3-7 一部（† と区間は足したが「at least 10 of 20」が表と合わない・M1）
- R3-8 解消（0.47・0.12・11/160 を手計算で確かめた）/ R3-9 解消
- R3-10 解消（Peters2024 も preprint なのに印が無い・n3）
- R3-11 一部（古典の文献を引いていない）
- R3-12 解消 / R3-13 解消 / R3-14 解消

## 1. 接地
1. Morris 2019:75「measures of uncertainty would be unacceptable in medical research.」/ Siepe 2024:555-556「MCSEs (or other measures of uncertainty, including visual representations) should be provided alongside the estimates of performance」
2. Morris 2019:115「Choose a value ofnsim that achieves acceptable Monte Carlo SE for key performance measures.」/ :126「Describe simulation study usingADEMP structure with suﬃcient rationale for choices.」
3. Morris 2019:830-831「TheobviouswarningisthatifthetestdoesnotcontroltypeIerror at level, power should be interpreted with caution.」
4. Siepe 2024:604-605「it is important that researchers avoid selectively reporting only certain conditions that favor their preferred method or are in line with their expectations」/ :1213「degrees of freedom and post hoc interpretation of results」
5. Morris 2019:119「Set the random number seed once per simulation repetition.」/ :121「If running chunks of the simulation in parallel, use separate streams of random numbers」/ Siepe 2024:629「recommended for researchers to make their code openly available」

## 2. 評価表
a 3（M1・m1・M2）/ b 3（水準をそろえた比べが無い。予測の規則の帰無は 0 に原子を持ち、厳密な不等号と合わさって実効の水準はほぼ 0。尺度の軸の同族性も残る。限界には書かれている）/ c 3 / d 4（3.3 の「explains」「thus lost detection mainly through」がやや強い）/ e 4（要旨 250 語ちょうど）/ f 4（古典の文が引用なし）

## 3. 指摘
- [major] M1 事後の印を支える「at least 10 of 20」が表 2 と矛盾（main.tex:131「in each of these cells the identification count exceeded the prediction count by at least 10 of 20.」・supplement.tex:227「In every marked cell the identification count exceeds the prediction count by at least 10.」）。P・k=50 の B† は 20/16（差 4）と 20/19（差 1）、補足の 17 セルでは R・k=5・1e-3 の N†（7/0・差 7）も反例。解消: 範囲を正しく（「in each of the six identification-only cells」）、B† と N† の差を正しく書く。自信 高。
- [major] M2 中央値だけの読みの FA 0/20 は構造的に決まり、水準の差への安心材料にならない（main.tex:259「The post hoc median-only reading kept a false-alarm rate of 0/20 and did not reverse any cell」・:120・:200）。陰性対照の中央値はちょうど 0 で、規則は「> U = 0」なので実効の水準はほぼ 0（Morris 830-831）。「Part of the advantage of identification may be a less conservative rule」は控えめすぎる。解消: 予測の規則の帰無が 0 に原子を持ち実効の水準がほぼ 0 であることを方法 2.7 か限界に明記・:259 から安心材料の含意を外す・可能なら識別の p を水準 0 付近へ合わせた事後の読み（無理なら限界の "may be" を構造を述べる文に）。自信 高。M2 を直さなければ major に上げる。
- [minor] m1 結論と見出しの全称が R の量の帰無と食い違う（:272「the prediction test never detected more often than identification」・:248「in all groups: no cell favoured prediction」・:125 の見出し「The prediction rule raised no false alarm」）。R の量の帰無は予測 15/15・識別 2〜6/15。解消: 「for planted differences」「in the negative controls」と限定。自信 高。
- [minor] m2 「Three results were measured directly」に事後の因果の読み（:248「Second, the post hoc readings separate two sources ...」・:202）。解消: 第 2 項を事後の記述として 3 項から外すか別の文に。自信 中。
- [minor] m3 facet の到達しない水準を検定の性質として書く（:205「These planted differences lie outside both tests at that size」・:51）。到達しなかったのは較正で、検定は走っていない。解消: 「the calibration could not reach」・寄与の位置づけを弱める。自信 中。
- [nit] n1 要旨 250 語ちょうど。n2 :202「the share of $\tau = \infty$ was zero at both lengths」は R・1e-2・k=50 の 0.06 と合わない（「zero on base P and at most 0.06 on base R」）。n3 Peters2024 の preprint の印（:43）。n4 :261「8 of the 20 counted cells」の範囲（「the 20 cells in a divergence region or both」）。

## 4. 総合の推奨: minor
round 1 の 14 件のうち 10 件解消・4 件一部。数値と表の照合は概ね正確。M1 は表から機械で数えれば直り、M2 は規則の帰無の構造を明記して安心材料の文を外せば解消。M2 を直さなければ major。

## 5. 読めなかった範囲・注入の疑い
s-tables.tex の 18〜59 行は読んでいない（副の読みの個々の値は照合していない）。references.bib は見出しと書誌の種類だけ。接地は grep で要所。注入の疑い: なし。
