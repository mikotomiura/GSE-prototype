# 引き継ぎ（revision-mbr round 5・R2: 個人差のある行動データで人ごとの模型を使う応用の立場）

前の round（対象 562a081d）でのあなたの立場の指摘と、その扱い。判定（指摘が事実として正しいか）はメインが対象物で確かめ、採否は著者が決めた。この round では、各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探す。再掲は求めない。行の番号は版が変わったのでずれている（位置は節と逐語で探すこと）。対応の欄は、直した版の原稿で該当の文を確かめてから書いた。

| # | 前の指摘（要旨） | 判定 | 採否と対応 | 未解決 |
|---|---|---|---|---|
| m-1 minor | 設計者の判断に効く比べを対称の当て直しに定めたのは後付け（S8 (c)）だが、本文がそれを示さない | 真 | 採る。考察の設計者の段に "this role was assigned after seeing results (Supplementary Material, S8, change (c)), and what the symmetric refit can detect is not known (Section 6)"。限界の第 1 項に「書き手の分割もしていない」を足し、貢献 (3) でどの検査がどちらの残りに当たるかを書き分けた（固定の平滑の残りには書き手の分割と合成、対称の残りには入れ替え）。"symmetric remainder" を 3.4 と用語表で定義した | 対称の残りの検出の限界は無い |
| m-2 minor | 考察の多層の HMM の仮説の仕組みが序論と合成の結果と合わない | 真 | 採る（考察に残し機構を直した）。「持ち越す差や記号の頻度の差が、人ごとの母数を安定した差より違って見せうる。差を植えない合成では同じ構造の得はほぼ 0（4.7）なので、見かけには差が要り、取りこぼしだけでは出ない。比べは各人の後のデータでの本人の 1 次の連鎖」 | 確かめていない仮説のまま |
| m-3 minor | "ratio" が 3 種類あり、抄録の "the ratio" が決まらない | 真 | 一部採る。抄録では比を "medians over an order of magnitude below the median gain" と "Synthetic ratios exceeded five even with stable planted differences, so ratios do not show their absence" に書き直した。本文 4.5 の「平滑の効き方に対する残りの比」の "the ratio" の文は変えていない | 4.5 の語 |
| m-4 minor | 抄録 "the second was unchecked" がデータの入れ替えと食い違って読める | 真 | 採る。"the symmetric one was not checked against synthetic writers" に（2 つの残りは名で呼ぶ） | — |
| m-5 minor | 「約 1%」が推奨 (3) の括弧に埋もれ、範囲も無い | 真 | 採る。推奨 (3) の括弧は "for one generator, Section 4.7" の参照だけ。4.7 を「固定の平滑で当てた生成器の構造の人ごとの当てはめが、3e-2 の安定した差の約 1%（1e-2 では 0.3 と 1.8%）」に | — |
| m-6 minor | 支えに使わない経験ベイズが本文 3 か所 | 真 | 採る。本文は 3.3 の 1 文（推定は格子の端・基の平滑と交絡・書き手の違いの推定ではない・補強に使わない）だけ。4.3 の段落を外し、限界は "the limits of the empirical Bayes check are stated in Supplementary Material, S17" の参照に | 限界の事後の一覧に名は残る |
| n-1 nit | 記法（本文 3.3 の要素・S10 の行列・S16 の遷移と要素） | 真 | 採る。本文 3.3 の要素を細字（行列 Π は太字）。S10 の C_0・C_w・D_w を太字。S16 の遷移を Π、状態の添字を j に | — |
| n-2 nit | 4.4 の最後の留保が宙に浮き、区間の読みの規則が S9 にしかない | 真 | 採る（移す）。4.4 の本文は 2 つの比と「一桁以上」と S9 への参照だけにし、区間・読みの規則・α=1 の開示・HMM3 に選ばれた τ は S9 にある | — |
| n-3 nit | S8 の 15 項目めの句読点 | 真 | 採る。セミコロンに | — |
| 前 M2 | 実務家に何を配備するかが返らない | 真 | 今回も採らない（配備の文と実務の数値例は足さない） | 承知の上 |
