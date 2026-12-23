# carryover-R3（revision-jowr round 2）

あなた（この立場の査読者）が round 1（対象 commit 54d76886）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit e4767740）。round 1 の判定は minor。各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい穴を探してください。再掲は求めません（解消していないと判断したときだけ理由を書く）。行番号は新しい jowr.tex のもの。

| # | 指摘（round 1） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| M1 | 抄録と序論の平易な言い換えが根拠より強い | 真 | 採る | 抄録 42 行を "This check can be passed by a wide margin without showing stable writer differences" に、CoAuthor に限った文に。序論 54〜56 行を "it does not by itself show that the writer has a stable way of typing" の形に |
| M2 | 考察が、付録で種によって安定しないとされた値（2.5 と 4 倍）を但し書き抜きで使う | 真 | 採る | 考察から外し、種の但し書きとともに付録 S4 へ移した |
| M3 | 書き手の分割を「楽観の検査」と掲げるが、本文自身が力の無さを認めている | 真 | 採る | 序論の貢献 (3)（69 行）を "checks whether choosing and reporting on the same writers inflates it" に。考察 368 行の "survives a split of the writers between choice and report" はそのまま |
| M4 | 取り置いた 30% の書き手での確認が無いまま推奨を一般の実践として書く | 真 | 採る（計算はしない） | 推奨の後（378 行）に "These practices come from one exploratory panel; the writers set aside before the analysis (Section 3.1) remain for a confirmatory test." |
| m1 | "the next two sections test this" の指す先がずれた | 真 | 採る | 276 行を "Sections~\ref{sec:res-smooth} and~\ref{sec:synthetic} test this" に |
| m2 | 抄録の範囲の示し方と、本文なしで読めない文 | 真 | 一部を採る | CS1 の文を "In programming-course data, the procedure selected the shared model itself." に。"at five and fifteen training sessions" は足していない |
| m3 | 「計算の前にリポジトリへ固定した」を第三者が確かめられない | 真 | 直す一覧に入れなかった（未対応） | 著者注はリンクを匿名の査読のため伏せ、編集者に渡したと書くだけ（401 行）。コミットの履歴には触れていない |
| m4 | 序論の重複 | 真 | 一部を採る | 序論の貢献の段落を縮めた。69 行の後半 "authors and reviewers can ask for the detection limit a protocol reaches next to any reported remainder" は残る |
| m5 | 方法を使うための手順が 1 か所にない | 真 | 採る（形を替えた） | 付録の冒頭ではなく、本文の考察の推奨を番号つきの手順にした（374〜377 行） |
| n1 | 第 5 節の "Finally" | 真 | 採る | 消した |
| n2 | 第 5 節の文の繰り返し | 真 | 採る | 1 つにした |
| n3 | per-person と per-writer の揺れ | 真 | 採る | 題と本文を per-writer にそろえた |
| n4 | 図 1 の太字 | 真 | 採る | 斜体にした |

未解決として著者が把握していること: 取り置いた 30% の書き手での確認はしていない。別のデータの分析の枠（`% @@UB-SLOT`）は空のまま。
