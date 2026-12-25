# carryover-R2（revision-jowr round 4）

あなた（この立場の査読者）が round 3（対象 commit ff660ad6）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit e6e9ef9a）。round 3 のあなたの推奨は minor（major に近い）。各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません（解消していないと判断したときだけ理由を書く）。

この round で重く見てほしい所: 直しで書き直した UB の文（序論・4.5・抄録・考察・限界・結論）と付録 S18 が、書く研究の読者にとって UB の意味を正しく伝えているか。語数のために付録への参照にした方法の文で、書く研究者が方法を使うのに要る記述が本文から消えていないか。

| # | 指摘（round 3） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| M1 | UB の結果が主の読みに何を言うのかが書かれていない（時間の近さの説明を支えるのか・違いと分けられないのか） | 真 | 採る | 考察の "What was established" に: 本人の連鎖への負けの再現は比べの点検の再現、同じ構造の得は 1〜2 回の訓練で小さく CoAuthor も k = 1 では小さい、隔たり・k・課題・キーボードを分けられないので UB はどちら向きの証拠にもしない。抄録は "the gain stayed small" |
| M2 | 「8 セル中 2 セル」の要約が留保と 3.5 の規則を落とす | 真 | 採る | 序論と結論に開始点の留保。4.5 の末尾に「3.5 の規則により UB の残りはどちら向きの証拠にもしない」。判定の語の規則は付録 S18 へ移した（本文は 1 句） |
| M3 | 初期値の差が CoAuthor の主の利得にも問いを投げる | 真 | 採る | 開始点の差の記述を訂正（2 つの開始点〔共通と乱数の開始点 1 つ〕の訓練の目的の差）。CoAuthor の同じ量は既存の集計にあり、k = 5・15 では得の下（S18） |
| m1 | 本人の連鎖への負けの再現は記号化の性質から予想される | 真 | 採る | 4.5 に "With the same symbolization, this repeats a check of the comparison, not a finding about writing processes." |
| m2 | UB の課題が書くことかを抄録と序論で示していない | 真 | 採る | 序論の UB の文を "transcription and free typing by the same participants" に。限界にも |
| m3 | 結論の "both datasets" | 真 | 採る | "in all three datasets" |
| m4 | UB の手順と変更が付録の台帳に無い・"before any code" と "Changes made before the real symbols" の食い違い | 真 | 採る | 付録 S18 と S8 の 18 番目 |
| m5 | 剰余が負のときの規則 | 真 | 採る | S18 の規則を max(R, 0) で書き、「0 以下の剰余は reproduced を妨げない」 |
| m6 | UB のデータの公開と JoWR の規程 | 真 | 採る | 著者注と添え状 |
| n1 | S15 "the former Section 4.5" | 真 | 採る | "(the comparison of steps)" を添えた |
| n2 | "sessions ... are not days" | 真 | 採る | "Whether the sessions above are days apart is not known." と限界も同じ形 |

未解決として著者が把握していること: 取り置いた書き手での確認の検査はしていない。R2-12（付録の名前）は添え状で説明する。
