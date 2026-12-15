# carryover-R1（round 2 のあなたの指摘と、その扱い）

round 2 の版は commit 62f3eaf4、今回の版は commit dfc05068。各指摘が今回の版で解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません。

今回の版で新しく足したもの: 結果 3.4 と補足 S10 の「Attainable gain at $k$ sessions」の段落と表（tab:s-attain）。較正の書き手で、各 k の記録で推して縮めた 1 次の連鎖に得られる得を測った事後の計算で、量・縮みの選び方・読みの規則・自己検査を計算の前に作業の記録にコミットした。事前登録の外の計算として評価し、それ自体を欠陥にしない（判定に使っていれば指摘する）。

| 指摘 | 裏取り | 研究者の採否 | 対応（今回の版の位置） |
|---|---|---|---|
| N1 予測の検定の対立仮説が各 k で真であると示されていない（得の軸は 100 時間の記録の神託の得） | 真 | 採る。文で狭めるだけでなく、各 k で得られる得を新しく測る（事後・計画を先に固定） | 結果 3.4・補足 S10 の段落と表 S14。要旨・序論の主張の文を差し替えた（"although each carried a positive oracle gain" を外し、得られる得のあるセルの数を書いた）。考察の冒頭・測ったものの段・結論に 1 文ずつ。限界の旧項 "The gain axis is defined on long records" を "The attainable gain was measured for one structure" に置き換えた |
| N2 「少なくとも 10 の差」が表 2 と食い違う | 真 | 採る | 結果 3.2 第 2 段落（見分けだけの 6 セルで 10 以上・both の 2 セルは 20 対 16 と 20 対 19）・補足 S10 の境界の印の段落（型ごとの差） |
| N3 base R の量の帰無 15/15 が主の地図の予測の陽性を守っていない | 真 | 採る（限界に書く。量をそろえた再計算は凍結した集計の外なので行わない） | 限界の "Record volume"（R の予測が 80% に届いたセルは植えた差が記録を約 1.6 倍にしたセル・向きは予測に有利で順序を逆にしない） |
| N4 水準をそろえた比べが凍結した集計からでも一部できる | 真 | 採る（見分けを p ≤ .005 で読む事後の表。水準は計算の前に作業の記録で固定） | 結果 3.2 第 1 段落の最後・補足 S10 の表（tab:s-strict）・限界 "The divergence is conditional on the detection rules" |
| N5 Revol・Zhang との向きと構成概念の違い | 真 | 採る | 考察 "Relation to earlier work"（PAA は精度の基準で Revol では推奨の幅が小さい・ここでは予測を検定にして予測の側が多くの記録を要した） |
| N6 要旨が上限ちょうど | 真 | 採る | 要旨 247 語（texcount） |
| N7 「in all groups」に量の帰無が含まれうる | 真 | 採る | 考察 "in every group with a planted difference"・結論 "in no cell with a planted difference" |
| N8 3.3「share of τ=∞ was zero at both lengths」 | 真 | 採る | 結果 3.3 第 2 段落（"zero on base P and at most 0.06 on base R"） |
| N9 Peters2024 がプレプリントと分からない | 真 | 採る | 序論第 2 段落（"In a prediction study and in a preprint"） |

未解決として残したもの: 量をそろえた事後の再計算（複製の記号を切り直すのは凍結した集計の外）。書き手の中で τ を選ぶ方式は回していない（限界の "Conditions of the prediction procedure"）。
