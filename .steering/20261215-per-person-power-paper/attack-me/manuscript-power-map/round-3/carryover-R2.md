# carryover-R2（round 2 のあなたの指摘と、その扱い）

round 2 の版は commit 62f3eaf4、今回の版は commit dfc05068。各指摘が今回の版で解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません。

今回の版で新しく足したもの: 結果 3.4 と補足 S10 の「Attainable gain at $k$ sessions」の段落と表（tab:s-attain）。較正の書き手で、各 k の記録で推して縮めた 1 次の連鎖に得られる得を測った事後の計算で、量・縮みの選び方・読みの規則・自己検査を計算の前に作業の記録にコミットした。事前登録の外の計算として評価し、それ自体を欠陥にしない（判定に使っていれば指摘する）。

| 指摘 | 裏取り | 研究者の採否 | 対応（今回の版の位置） |
|---|---|---|---|
| M1 τ を他の書き手で選ぶ手続きが、個人化を使う場面を写しているかの説明が無い | 真 | 採る（限界に書く。書き手の中で選ぶ方式は新しい計算になるので回さない） | 限界の新しい項 "Conditions of the prediction procedure"（他の書き手で選ぶのは先行の評価のまま・書き手の中で選ぶ方式は回していない）・推奨 (b) に縮みの選び方を名前で入れた |
| M2 印のセルで「識別が 10 以上多い」が表 2 と矛盾 | 真 | 採る | 結果 3.2 第 2 段落（見分けだけの 6 セルで 10 以上・both の 2 セルは 20 対 16 と 20 対 19）・補足 S10 の境界の印の段落 |
| M3 共有のプールの大きさを計画の変数として扱っていない | 真 | 採る | 限界 "Conditions of the prediction procedure"（共有のプールは 1 つの大きさ・大きくすると 1 セルで予測の検出が下がった・6 複製）・推奨 (b) に共有のプールの大きさを名前で入れた |
| m1 3.3 の τ=∞ の文が base R に当てはまらない | 真 | 採る | 結果 3.3 第 2 段落（"zero on base P and at most 0.06 on base R"） |
| m2 「long records mainly through the share condition」は大きい水準に限る | 真 | 採る | 結果 3.3 第 2 段落（"long records at $10^{-2}$ and above"） |
| m3 Saeb の引き方が是認に読める | 真 | 採る | 考察 "Relation to earlier work"（識別が予測に化ける欠陥の逆の場合として書いた） |
| m4 τ=∞ の書き手はどの検定でも寄与しない旨 | 真 | 採る | 限界 "Conditions of the prediction procedure"（"A writer assigned the shared model contributes a zero gain to any test of predictive gain"） |
| n1 要旨がちょうど 250 語 | 真 | 採る | 要旨 247 語（texcount） |

未解決として残したもの: 符号の置換検定や平均の user lift の検定は回していない（限界の "The divergence is conditional on the detection rules"）。
