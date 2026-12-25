# carryover-R3（revision-jowr round 3）

あなた（この立場の査読者）が round 2（対象 commit e4767740）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit ff660ad6）。round 2 の判定は minor。各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません（解消していないと判断したときだけ理由を書く）。

この round の新しい所: 別のデータ（UB の打鍵データ・同じ書き手の約 28 日おきの 3 セッション）で、計算の前に固定した条件と言葉の規則で比べを繰り返した結果を足した（序論の UB の 1 文・結果 4.5 と表 5・抄録・考察・限界・結論の該当の文・著者注）。過剰主張と、固定した規則の運用（どの言葉がどの値から出たか・固定の後に何を変えたか）を重く見てください。

| # | 指摘（round 2） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| R3-1 | 推奨 (2) の 1% の帰属 | 真 | 採る | "at the fixed base smoothing" と "the symmetric refit was not checked on synthetic writers" を書いた |
| R3-2 | 序論 "Such a margin shows that the shared model is weak" が植えた安定した差でも得が増えた所見と食い違う | 真 | 採る | "A large margin can arise when ..."・"the design does not separate these accounts" に |
| R3-3 | 書き手の分割の見出しと "survives a split" が合格の枠 | 真 | 採る | 見出しを "The median remainder is unchanged by a writer split ..." に |
| R3-4 | 抄録に k の範囲が無い | 真 | 採ったが入らない | 抄録の語数の上限で入れていない（17% の値の位置は本文のとおり） |
| R3-5 | 「計算の前にコミットした」を第三者が確かめる手段と時刻の限界 | 真 | 採る | 付録 S8 に "commit times are recorded by the authors' machine and are not certified by a third party" |
| R3-6 | 4.2 "so the drop followed the number of symbols more than the step" が固定した読みより強い | 真 | 採る | その文を消した |
| R3-7 | "They apply to any coding" | 真 | 採る | "can be applied to" に |
| R3-8 | "Two inexpensive comparisons" の一方は安価でない | 真 | 採る | "inexpensive" を外した |
| R3-9 | per-writer の統一の残り | 真 | 採る | そろえた |
| R3-10 | 付録 S3 の "burst" | 真 | 採る | "typing-run length" に |
| R3-11 | 結論の推奨に確認の検査の但し書きが無い | 真 | 採る | 結論の最後の文に（この round で UB の文と合わせて書き直した） |

未解決として著者が把握していること: 取り置いた 30% の書き手での確認は、CoAuthor でも UB でもしていない。UB の試験は主の解析の格子と行をそのまま使った（格子そのものは探索の段で広げたもの）。
