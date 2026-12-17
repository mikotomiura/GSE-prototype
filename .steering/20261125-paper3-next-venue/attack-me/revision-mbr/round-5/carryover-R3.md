# 引き継ぎ（revision-mbr round 5・R3: 投稿先の方法論と再現性の番人の立場）

前の round（対象 562a081d）でのあなたの立場の指摘と、その扱い。判定（指摘が事実として正しいか）はメインが対象物で確かめ、採否は著者が決めた。この round では、各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探す。再掲は求めない。行の番号は版が変わったのでずれている（位置は節と逐語で探すこと）。対応の欄は、直した版の原稿で該当の文を確かめてから書いた。

| # | 前の指摘（要旨） | 判定 | 採否と対応 | 未解決 |
|---|---|---|---|---|
| 1 minor | 貢献 (1) の「強い比べは植えた安定した差もほとんど返さない」が 1 つの生成器を一般化し、対照の限定を落とす | 真 | 採る。その句を外し "The ratio is descriptive, a ratio of medians of differences against two different shared models (Section 4.7 for what it does not show)." に | — |
| 2 minor | 多層の HMM の仮説の機序が、差の無い群で得がほぼ 0 という合成の結果と噛み合わない | 真 | 採る（考察に残し機構を直した）。「持ち越す差や記号の頻度の差が人ごとの母数を安定した差より違って見せうる。差を植えない合成では同じ構造の得はほぼ 0（4.7）なので、見かけには差が要り、取りこぼしだけでは出ない。比べは各人の後のデータでの本人の 1 次の連鎖」 | 確かめていない仮説のまま |
| 3 minor | 図 3 のキャプション「二桁を超えて縮む」が k=1（約 25）で成り立たない | 真 | 採る。"the stronger AR3 gains far less over its own shared model, by more than one order of magnitude at k=1 and more than two at larger k (differences against different shared models)" に。表 3 のキャプションの "falls from ... to" も「HMM3 では得・強い構造と τ を他の書き手で選ぶと残り（違う共有モデルに対する差）」に | — |
| 4 minor | 対称の当て直しに書き手の分割が無いことが限界に無い・貢献 (3) の検査の束がどちらの残りか分からない | 真 | 採る。限界の第 1 項を "the symmetric refit was checked neither against synthetic writers, nor with a split of the writers between choice and report, nor against closeness in time or the amount of data" に。貢献 (3) を「固定の平滑の残りには書き手の分割と合成、対称の残り（symmetric remainder）には入れ替え」と書き分けた。考察の設計者の段に、対称の当て直しを判断に効く比べとしたのは結果を見た後（S8 の (c)）で、検出の限界は分からない、と書いた | 対称の残りの分割・合成・入れ子は無い |
| 5 minor | S8 の数え方の規則が自分の例外（歩みの比べ）と食い違う | 真 | 採る。規則の文の中に例外を書いた: "the changes are the two extensions (a) and (b) and the additions marked post hoc, with one exception: the comparison of steps (14) is marked post hoc in the paper because it was conceived after the two ends were known, but it is not counted as a change, because its conditions were committed before its code and data." 順位の検査（13）の理由は次の文 | — |
| 6 minor | 4.4 は「計算前に固定した規則」とだけ書き、S9 の開示を本文で示さない | 真 | 採る（移す）。4.4 の本文から区間と規則の句を外し、2 つの比（53.7・33.0）と「一桁以上」と、区間・読み方・HMM3 に選ばれた τ は S9 への参照にした（S9 の規則と開示の文は前の版のまま） | — |
| 7 nit | 「約 1%」に seed の安定の記述が無く、推奨 (3) の要点をぼかす | 真 | 採る。推奨 (3) の括弧は 4.7 への参照だけ。4.7 を「固定の平滑・3e-2 の安定した差で約 1%（1e-2 では 0.3 と 1.8%）」に。S16 に「ar3 列の seed の幅は示さない。保存したのは seed の中央値だけ」（新しい計算はしていない） | seed の幅は無い |
| 8 nit | 記法（本文 3.3 の要素・S10 の行列・S16 の D・S8 の句点） | 真 | 採る。本文 3.3 の要素を細字、S10 の C_0・C_w・D_w を太字、S8 の項 15 をセミコロンに。S16 の遷移を Π・状態の添字を j に | — |
| 9 nit | 抄録の "for the first" が帰無の番号と衝突 | 真 | 採る。残りを "at fixed smoothing" と "the symmetric remainder" の名で呼び、first/second をやめた | — |
| 10 nit | "in the median over an order of magnitude" が中央値どうしの比と読めない | 真 | 一部採る。抄録 "medians over an order of magnitude below the median gain"・序論の第 4 段落 "this ratio of medians of differences against two different shared models"・貢献 (1) "a ratio of medians of differences against two different shared models"。考察の第 1 段落と結論の "in the median" の文は変えていない（考察は "differences against two different shared models" の括弧つき） | 結論の語 |
