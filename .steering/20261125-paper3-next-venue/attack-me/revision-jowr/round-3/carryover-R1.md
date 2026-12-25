# carryover-R1（revision-jowr round 3）

あなた（この立場の査読者）が round 2（対象 commit e4767740）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit ff660ad6）。round 2 の判定は minor。各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません（解消していないと判断したときだけ理由を書く）。

この round の新しい所: 別のデータ（UB の打鍵データ・同じ書き手の約 28 日おきの 3 セッション）で、計算の前に固定した条件で比べを繰り返した結果を足した（序論の UB の 1 文・結果 4.5 と表 5・抄録・考察・限界・結論の該当の文・著者注）。ここを重く見てください。

| # | 指摘（round 2） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| R1-1 | 推奨 (2) が約 1% の回収を平滑を両側に当てる比べに帰すが、1% は固定の基準の平滑での値。限界と矛盾 | 真 | 採る | 考察の推奨の段落で "at the fixed base smoothing a per-writer fit of the generator's structure recovered only about 1%" と "the symmetric refit was not checked on synthetic writers" と書いた |
| R1-2 | 貢献 (3) "no planted level tested at the fixed base smoothing was reliably detected" が第 1 の null の検出と食い違う | 真 | 採る | 序論の貢献を "in the second null at the fixed base smoothing" に限った |
| R1-3 | CoAuthor の提案の受け入れは経過時間として記号に入り、提案の使い方の差がリズムの差に見えうる | 真 | 採る | 限界の "Data and symbolization" に 1 句 |
| R1-4 | 考察の "with our non-overlapping windows the direction of a per-writer gain returned" が読めない | 真 | 採る | "the \hmmthree{} beat the own chain" に |
| R1-5 | 5.3 が数の塊で本文の流れを止める | 真 | 採る | 本文は 4 文に縮め、全文を付録 S16 へ |
| R1-6 | 用語表の "Drop of the gain" が付録へ移した節の語 | 真 | 採る | 用語表から外し、S15 の冒頭に |
| R1-8 | per-writer の統一の残りと行き過ぎ | 真 | 採る | 4.1 の見出しを "fitted per writer" に。関連研究の書く研究の外の段落は "person-specific" に戻した |

未解決として著者が把握していること: 取り置いた 30% の書き手での確認は、CoAuthor でも UB でもしていない（本文に書いた）。round 1 の N2（特徴量の番号の飛び）と N3（"persist across sessions" と "carry over" の揺れ）は直していない。
