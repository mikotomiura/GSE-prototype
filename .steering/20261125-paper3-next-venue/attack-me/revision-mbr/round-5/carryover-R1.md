# 引き継ぎ（revision-mbr round 5・R1: 行動の記号列の系列モデルの方法論の立場）

前の round（対象 562a081d）でのあなたの立場の指摘と、その扱い。判定（指摘が事実として正しいか）はメインが対象物で確かめ、採否は著者が決めた。この round では、各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探す。再掲は求めない。行の番号は版が変わったのでずれている（位置は節と逐語で探すこと）。対応の欄は、直した版の原稿で該当の文を確かめてから書いた。

| # | 前の指摘（要旨） | 判定 | 採否と対応 | 未解決 |
|---|---|---|---|---|
| 1 minor | 貢献 (1) の "as the stronger comparison returned little even of stable differences planted in synthetic writers" が、S16 の Status（"neither evidence for nor against contribution (1)"）と食い違う | 真 | 採る。その句を外し "The ratio is descriptive, a ratio of medians of differences against two different shared models (Section 4.7 for what it does not show)." に | — |
| 2 minor | 4.4 で区間の下端を「計算前に固定した規則」で読むと書くが、規則と「α=1 の点の比は規則の前に分かり得た」開示は S9 にしかない | 真 | 採る（移す）。4.4 の本文は 2 つの比（53.7・33.0、違う 2 つの共有モデルに対する差の中央値の比）と「一桁以上」だけにし、区間・読みの規則・α=1 の開示・HMM3 に選ばれた τ は S9 への参照にした（S9 の文は前の版のまま） | 総重みが構造で違うことは限界の文に残る |
| 3 minor | 題と序論の第 4 段落の頭が弁別力の無い量を見出しに置き、本人の連鎖への負けが題に無い | 真 | 採る。題を "Per-person sequence models of keystroke behavior: the per-person model loses to each person's own Markov chain, and most of its gain over a shared model is not recovered against stronger comparisons" に。序論の第 4 段落の頭を "The per-person model loses to the writer's own chain, and most of its gain is not recovered by a stronger comparison." に、同じ段落の比の文に "this ratio of medians of differences against two different shared models describes the result and does not explain it" を足した。考察の第 1 段落と "What was established" の理由の文も「連鎖への負け → HMM を選ぶ理由にならない／強い比べが取り戻さない → 上積みを示さない・比は記述」に組み直した | — |
| 4 minor | 考察の多層の HMM の仮説の機構（人ごとの乱数の効果が取りこぼした依存を吸う）が、序論の 2 つの源と合成の結果と合わない | 真 | 採る（考察に残し機構を直した）。"differences carried over from earlier units or differences in symbol frequencies may make person-specific parameters look more different than stable differences between persons would. Our synthetic writers without planted differences gave almost no same-structure gain (Section 4.7), so the appearance would need such differences, not the misfit alone; such models could also be compared with each person's first-order chain on the person's later data." | 確かめていない仮説のまま |
| 5 minor | 「対照に比べて約 1%」の範囲（3e-2・固定の平滑）と、ar3 列の seed の幅 | 真 | 採る。4.7 を「固定の平滑で当てた生成器の構造の人ごとの当てはめが、3e-2 の安定した差の約 1%（1e-2 では 0.3 と 1.8%）」に。推奨 (3) の括弧は 4.7 への参照だけ。S16 に「ar3 列の seed の幅は示さない。保存したのは seed の中央値だけ」（新しい計算はしていない） | seed の幅は無い |
| 6 nit | 補足の版の履歴の語 | 真 | 採る。S14〜S16 の段の見出しを "(Prespecified) sentences relocated from the main text" に、"earlier versions" を外した。S16 の "decided after review" を "decided after all other results had been seen" に | — |
| 7 nit | 抄録の重さ（単位・"also chosen on others"・"in the median"） | 真 | 採る。抄録を組み直した: 単位 "nats per symbol"・残りを "at fixed smoothing" と "the symmetric remainder, post hoc" と名で呼ぶ・"medians over an order of magnitude below the median gain"。"applied to both models" は語数の上限で入れず、"symmetric" の名と本文の定義に任せた | "applied to both models" は抄録に無い |
| 8 nit | 記法（本文 3.3 の要素の太字・S16 の遷移と状態の添字・S17 の j・S10 の行列） | 真 | 採る。本文 3.3 の `B_{z_t y_t}`・`A^{(z_t)}_{y_{t-1} y_t}` を細字に（行列 Π は太字のまま）。S16 の遷移を Π・状態の添字を j（q_j・B_j(s)・B'_j(s)）。S17 の格子の添字を i に。S10 の C_0・C_w・D_w を太字に | — |
| 9 nit | S8 の列挙の句読点 | 真 | 採る。項 15 の終わりをセミコロンに（項 17 は句点） | — |
| 前 m-4 | 順位の検査の向きと数が本文から消えた | 真 | 今回も採らない | 承知の上 |
| 前 #6 | own chain を 1 次のまま推奨 | 真 | 直していない | 承知の上 |
| 前 #9 | 潜在クラスの混合マルコフ連鎖が関連研究に無い | 確かめられない | 足していない | 残る |
