# carryover-R3（round 2 のあなたの指摘と、その扱い）

round 2 の版は commit 62f3eaf4、今回の版は commit dfc05068。各指摘が今回の版で解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません。

今回の版で新しく足したもの: 結果 3.4 と補足 S10 の「Attainable gain at $k$ sessions」の段落と表（tab:s-attain）。較正の書き手で、各 k の記録で推して縮めた 1 次の連鎖に得られる得を測った事後の計算で、量・縮みの選び方・読みの規則・自己検査を計算の前に作業の記録にコミットした。事前登録の外の計算として評価し、それ自体を欠陥にしない（判定に使っていれば指摘する）。

| 指摘 | 裏取り | 研究者の採否 | 対応（今回の版の位置） |
|---|---|---|---|
| M1 事後の印を支える「at least 10 of 20」が表 2 と矛盾 | 真 | 採る（型ごとに機械で数え直した） | 結果 3.2 第 2 段落（見分けだけの 6 セルで 10 以上・both の 2 セルは 20 対 16 と 20 対 19）・補足 S10 の境界の印の段落（型ごとの差: I は 10 以上・B は 4 と 1・N は 7〜15） |
| M2 中央値だけの読みの FA 0/20 は構造的に決まり、水準の差への安心材料にならない | 真 | 採る（構造を書き、安心材料の文を外し、見分けを p ≤ .005 で読む事後の表を足す。水準は計算の前に作業の記録で固定） | 結果 3.1 の最後の文（実効の水準はほぼ 0）・限界 "The divergence is conditional on the detection rules"・結果 3.2 第 1 段落の最後と補足 S10 の表（tab:s-strict） |
| m1 結論と見出しの全称が R の量の帰無と食い違う | 真 | 採る | 見出し 3.1（"In the negative controls, ..."）・考察 "in every group with a planted difference"・結論 "in no cell with a planted difference" |
| m2 「measured directly」の列に事後の因果の読み | 真 | 採る | 考察 "What was measured and what remains possible"（直接測った 2 つと、"Post hoc and descriptively" の文を分けた）・3.3 の "explains" をやめた |
| m3 facet の到達しない水準を検定の性質として書く | 真 | 採る | 結果 3.5 第 1 段落（"the calibration could not reach that size"）・序論の貢献の 3 番目 |
| n1 要旨 250 語ちょうど | 真 | 採る | 要旨 247 語（texcount） |
| n2 3.3 の τ=∞ の文 | 真 | 採る | 結果 3.3 第 2 段落（"zero on base P and at most 0.06 on base R"） |
| n3 Peters2024 の preprint の印 | 真 | 採る | 序論第 2 段落 |
| n4 「8 of the 20 counted cells」の範囲 | 真 | 採る | 限界 "The size axis favours identification"（"8 of the 20 identification-only and both cells"） |
| R3-11（round 1 からの一部）古典の文献を引いていない | 真 | 古典の枠組みの文そのものを消した（測っていない主張で、事前登録の書いてよい文の範囲の外だった） | 考察（該当の文は無い） |
