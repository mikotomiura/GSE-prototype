# carryover-R1（revision-jowr round 2）

あなた（この立場の査読者）が round 1（対象 commit 54d76886）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit e4767740）。round 1 の判定は major。各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません（解消していないと判断したときだけ理由を書く）。行番号は新しい jowr.tex のもの。

| # | 指摘（round 1） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| M1 | 抄録と序論が「書き手と無関係な理由」と言い切り、CS1 の結果や書き手ごとの頻度・持ち越しの差と食い違う | 真 | 採る | 抄録 42 行を "This check can be passed by a wide margin without showing stable writer differences" に、CoAuthor に限った文に。序論 54〜56 行を "without showing that writers differ in stable ways"・"Such a margin shows that the shared model is weak; it does not by itself show that the writer has a stable way of typing" に |
| M2 | 推奨する比べ方が植えた安定した差の約 1% しか回収しないことを推奨の前に言っていない | 真 | 採る | 推奨を番号つきの手順にし（考察の Recommendations）、約 1% の回収と、そのため残りが小さくても差が無いとは読めないことを推奨と同じ所に置いた |
| M3 | 発見が重なり平滑化した記号の性質に依ることを抄録と序論で言わない | 真 | 採る | 抄録に "in overlapping windows" と "three-state" を戻し、序論にも |
| M4 | CoAuthor の言語モデルの提案の挿入が特徴量にどう入るか本文に無い | 真 | 採る | 3.1（134 行）に提案の扱い（打鍵として数えない）を、限界の "Data and symbolization" にジャンルと提案を名指した |
| M5 | 第 5 節の頭の文・"Finally"・重なる文 | 真 | 採る | 第 5 節の継ぎ目を直した（"Finally" を消し、重なる文を 1 つに） |
| M6 | 関連研究の最後の "That comparison" の指す先がずれた | 真 | 採る | 関連研究の段落を組み直した |
| M7 | 考察が結果に無い数値（2.5 と 4 倍）を種の但し書き抜きで使う | 真 | 採る | 考察の多層の HMM の仮説の段を、種の但し書きとともに付録 S4 へ移した |
| M8 | 書く研究の先行のやり方の要約が薄い | 真 | 採る | 関連研究の先頭の段落（78 行）に、書き手の安定を確かめる手続きの 3 つの型と、この比べがどこに当たるかを足し、書く研究の外の研究を付録 S1 へ移した |
| M9 | "HMMs with 3 and 10 hidden states" が選択の格子と食い違う | 真 | 採る | その句を消した |
| N1 | 付録の表の `\footnotemark` | 真 | 採る | 表の注にした |
| N2 | 特徴量の番号が飛ぶ（f2 が無い） | 真 | 直す一覧に入れなかった（未対応） | 付録の記号の定義はそのまま |
| N3 | "persist across sessions" と "carry over from earlier sessions" の揺れ | 真 | 直す一覧に入れなかった（未対応） | — |

未解決として著者が把握していること: 取り置いた 30% の書き手での確認はしていない（本文に書いた）。別のデータの分析の枠（`% @@UB-SLOT`）は空のまま。
