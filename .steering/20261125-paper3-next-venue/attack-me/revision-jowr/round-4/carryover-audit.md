# carryover-audit（revision-jowr round 4）

あなた（意図の監査役）が round 3（対象 commit ff660ad6）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit e6e9ef9a）。各項目が解消したかを 1 件ずつ判定し、そのうえで新しい食い違いを探してください。再掲は求めません。

この round で重く見てほしい所: context-B の持ち帰り 6 を round 4 で書き直した（UB の読みを直しに合わせた）。直した UB の文と付録 S18 が持ち帰り 6 と UB の凍結した条件・notes（「追記 2」を含む）に合っているか。語数のために消すか付録への参照にした文で、意図の一部が本文から消えていないか。

| # | 指摘（round 3） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| 1-1 | 開始点の留保が UB の節の外へ届かない | 真 | 採る | 序論と結論に留保 |
| 1-2 | 開始点の差が何を意味するかの 1 句が無い | 真 | 採る | 4.5 を「2 つの開始点（共通と乱数の開始点 1 つ）の訓練の目的の差」に訂正（原稿の記述が誤りだった）。CoAuthor の同じ量を付録 S18 に |
| 1-3 | UB の格子が探索の段で広げたものだという限界・UB を確かめの試験と読ませる並び | 真 | 採る | 4.5 の冒頭 "After the results above were known"、4.5 の末尾と考察に「3.5 の規則で UB の残りはどちら向きの証拠にもしない」、S18 に企画の時点 |
| 1-4 | 抄録から "overlapping" が消えた | 真 | 直さない | 抄録は 200 語。"(26 symbols)" も外した |
| 1-5 | outline に UB の版の記録が無い | 真 | 採る | outline に "JoWR revision 3" の節 |
| 2-1 | 抄録 "without stable differences" | 真 | 採る | "without showing stable differences" |
| 2-2 | "not days apart" | 真 | 採る | "Whether the sessions above are days apart is not known."、限界も同じ形 |
| 2-3 | 序論 "at most 0.043" に median が無い | 真 | 採る | "the median same-structure gain was at most 0.043" |
| 2-4 | "beat the own chain in every cell" | 真（軽微） | 採る | "had positive medians against it in every cell" |
| 2-5 | "As in CoAuthor" | 真 | 採る | "As in CoAuthor at the same $k$" |
| 2-6 | "fixed before its code and symbols" と判断 44・45 | 真 | 採る | 序論は "conditions fixed before its real symbols"。S18 に変更 4 件 |
| 3-1 | "both datasets" | 真 | 採る | "in all three datasets" |
| 3-2 | 377 行の「持ち越す差のときだけ」と「安定した差でも 36・61 倍」 | 真（読みにくさ） | 直さない | 付録 S16 の定義で読める・語数 |
| D1 | 390 行の 1% の水準が書かれていない | 真 | 直さない（この round の一覧に入れなかった） | — |
| D3 | 序論 "what remains" | 真 | 直さない | round 2 の採否のとおり |
