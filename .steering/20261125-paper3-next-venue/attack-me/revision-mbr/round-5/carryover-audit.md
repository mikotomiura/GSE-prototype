# 引き継ぎ（revision-mbr round 5・意図の監査役）

前の round（対象 562a081d）でのあなたの指摘と、その扱い。判定（指摘が事実として正しいか）はメインが対象物で確かめ、採否は著者が決めた。この round では、各項目が解消したかを 1 件ずつ判定し、そのうえで新しい食い違いを探す。再掲は求めない。対応の欄は、直した版の原稿で該当の文を確かめてから書いた。

| # | 前の指摘（要旨） | 判定 | 採否と対応 | 未解決 |
|---|---|---|---|---|
| 1-1 | 序論の第 4 段落の頭が (ii) で、比の留保が無い | 真 | 採る。頭を "The per-person model loses to the writer's own chain, and most of its gain is not recovered by a stronger comparison." に、比の文に "this ratio of medians of differences against two different shared models describes the result and does not explain it" を足した | — |
| 1-2 | 抄録に持ち帰り 1 の結論の文が無い | 真 | 採らない（200 語の上限。抄録は事実 → 推奨の形のまま） | 承知の上 |
| 1-3 | 持ち帰り 3 は暗に示されるだけ | 真 | 採らない（変えていない） | 承知の上 |
| 2-1 | 多層の HMM の仮説が「取り逃した依存を人ごとの乱数の効果が吸う」という仕組みを前提にする | 真 | 採る（考察に残し機構を直した）。「持ち越す差や記号の頻度の差が人ごとの母数を安定した差より違って見せうる。差を植えない合成では同じ構造の得はほぼ 0 なので、見かけには差が要り、取りこぼしだけでは出ない。比べは各人の後のデータでの本人の 1 次の連鎖」 | 確かめていない仮説のまま |
| 2-2 | "as sources of the gain" が 2 つを源と前提にする | 真 | 採る。"Nor does this design separate the two possible sources of the gain named in Section 1, differences carried over from earlier sessions and differences in symbol frequencies." に。序論の第 5 段落も "these two possible sources" | — |
| 2-3 | 題と表・図のキャプションの「落ち」の言い方が分解に読める | 真 | 採る。題に本人の連鎖への負けを入れた（"... the per-person model loses to each person's own Markov chain, and most of its gain over a shared model is not recovered against stronger comparisons"）。表 3 と図 3 のキャプションに「違う共有モデルに対する差」を書き、図 3 は「k=1 で一桁以上、それより大きい k で二桁以上」に | 題の後半の語は前のまま |
| 2-4 | S17 の読みの規則の文が本文の 3 言明と同じ語で並び、頑健性の確認に読める | 真 | 採る。"Reading (rules fixed before computation, to see whether the readings of the main analysis recur at the estimated τ, not to support them)" に | 表の行は前のまま |
| 2-5 | S17 が S14 を経験ベイズの推定への反証の材料に使う | 真 | 採る。その句を外した | — |
| 2-6 | 抄録の "stayed large" が 1e-2 の k=5（6）で言い過ぎ | 真 | 採る。"Synthetic ratios exceeded five even with stable planted differences, so ratios do not show their absence." に | — |
| 2-7 | 貢献 (1) の "returned little" が対照の限定を落とす | 真 | 採る。その句を外し、"The ratio is descriptive, a ratio of medians of differences against two different shared models (Section 4.7 for what it does not show)." に | — |
| 2-8 | 抄録 "the second was unchecked" がデータの入れ替えも無かったように読める | 真 | 採る。"the symmetric one was not checked against synthetic writers" に（残りは名で呼ぶ） | — |
| 3-1 | 考察の凍結の文 "mainly because ... not because of this ratio alone" が比を理由の側に置く | 真 | 採る（MBR 版だけで言い換えた・逸脱として記録）。"The gain is not read as a reason to choose the per-person 3-state HMM because it loses to the own chain, and not as an improvement beyond the stronger shared model because that comparison does not recover it; the ratio of the gain to the remainder describes this and is not a further reason." 考察の第 1 段落も主張を「この 3 状態 HMM を選ぶ理由にならない／他の人で選んだ強い共有モデルを超える人ごとの上積みを示さない」に限定した（本人の 1 次の連鎖もそれ自体が人ごとの系列モデルなので） | — |
| 3-2 | 判断に使う残り（対称）が post hoc で検出の限界が無い | 開示はある | 採る（開示を足した）。考察の設計者の段に「この役は結果を見た後に与えた（S8 の (c)）・対称の当て直しの検出の限界は分からない」。限界の第 1 項に「書き手の分割もしていない」 | 検出の限界は無い |
| 3-3 | 経験ベイズの notes.md の「頑健性の確認」と S17 の文型 | 記録 | S17 は 2-4 のとおり。notes.md は記録として変えていない | 記録の語 |
| 前 2-3・2-4 | 「新しい推定量は出さない」と推奨 (3) が抄録に無い | 真（既知） | 直していない | 承知の上 |
| 前 1-D | 序論の第 1 段落の読者 | 真（既知） | 直していない | 承知の上 |
