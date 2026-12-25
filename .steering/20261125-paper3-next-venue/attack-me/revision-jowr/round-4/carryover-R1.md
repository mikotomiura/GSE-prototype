# carryover-R1（revision-jowr round 4）

あなた（この立場の査読者）が round 3（対象 commit ff660ad6）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit e6e9ef9a）。round 3 のあなたの推奨は minor。各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません（解消していないと判断したときだけ理由を書く）。

この round で重く見てほしい所: 直しで書き直した UB の文（序論の UB の 1 文・4.5・抄録・考察の "What was established"・限界・結論）と新しい付録 S18、語数のために付録への参照にした方法の文（3.3 の当てはめの文・3.4 の多層の HMM の文・4.2 の刻みの文）。直しが新しい言い過ぎや食い違いを生んでいないか。

| # | 指摘（round 3） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| M1 | UB の要約が主の主張のどこを弱め支えるかを言わず、k のずれた比べ（"CoAuthor: up to 0.19"）で時の隔たりで得が縮んだと読ませる。開始点の留保が序論・結論・抄録に無い | 真 | 採る | 4.5 の括弧を "(CoAuthor at $k=1$ and 2: $+0.012$ and $+0.066$)" に。考察に、同じ構造の得は 1〜2 回の訓練で小さく CoAuthor も k = 1 では小さい・隔たり・k・課題・キーボードを分けられないので UB はどちら向きの証拠にもしない、の文。序論と結論に開始点の留保。抄録は 2 文に分けた。UB の訓練の記号の数は付録 S18 |
| M2 | UB が S8 の台帳と 210 行に無い。企画が CoAuthor の後・閾値も CoAuthor を知って決めた・実記号の前の変更の件数が無い | 真 | 採る | S8 の後の検査に 18 番目として足した（"eighteen later checks"）。付録 S18 に企画の時点・固定の時点・実記号の前の変更 4 件（行・格子・閾値は変えていない）。4.5 の冒頭に "After the results above were known" |
| M3 | "best two random starts" の手順が無く S4 と食い違って見える。同じ診断が CoAuthor の得に無い | 真（原稿の記述が誤りだった） | 採る | 4.5 を「2 つの開始点（共通と乱数の開始点 1 つ）の訓練の目的の差」に訂正。CoAuthor の同じ量（既存の集計: k = 1・2・5・15 で 0.126・0.014・0.064・0.079。k = 5・15 では得の下、k = 1 では上）を S18 に |
| m1 | 58 行 "two public keystroke datasets"・410 行 "both datasets" がデータの数と合わない | 真 | 一部 | 410 を "in all three datasets" に。58 は UB を別に書いている（序論の UB の文）ので残した |
| m2 | UB は公開データでない | 真 | 採る | 著者注に「合意書が再配布を認めないので集計だけを出す」。添え状にも書く |
| m3 | UB の半分は書き写しの課題 | 真 | 採る | 限界に "its tasks are transcription and a free task that mixes writing with everyday computer use"。序論の UB の文にも "transcription and free typing" |
| n1 | 抄録の最後のセミコロンと "under fixed conditions" | 真 | 採る | 2 文に分け "under conditions fixed in advance" |

未解決として著者が把握していること: 取り置いた書き手での確認の検査は、どのデータでもしていない（本文に書いた）。UB では多始点の再計算をしていない（記号を作った後にコードを変えない規則）。
