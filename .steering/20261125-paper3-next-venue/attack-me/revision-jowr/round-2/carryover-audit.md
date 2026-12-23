# carryover-audit（revision-jowr round 2）

あなた（意図の監査役）が round 1（対象 commit 54d76886）で出した指摘と、メインの裏取りの判定・著者の採否・対応（対象 commit e4767740）。各指摘が解消したかを 1 件ずつ判定し、そのうえで新しい食い違いを探してください。再掲は求めません（解消していないと判断したときだけ理由を書く）。行番号は新しい jowr.tex のもの。

| # | 指摘（round 1） | 判定 | 採否 | 対応（新しい版） |
|---|---|---|---|---|
| 1-1【重】 | 抄録が理由を「書き手と無関係」と言い切り、2 つのデータの両方でそうだったと読ませる | 真 | 採る | 抄録 42 行を "This check can be passed by a wide margin without showing stable writer differences" に、結果の文を CoAuthor（"In sessions written with a language-model assistant"）に限った |
| 1-2【重】 | 抄録と序論で負けたモデルが「HMM 一般」に読める | 真 | 採る | 抄録と序論（54 行）に "three-state" を戻した |
| 1-3【中】 | 「取り除く」「消えた」が得の分解に読める | 真 | 採る | 序論の "disappeared"・"removes"・"is not a description of the writer" を外し、"does not by itself show/describe" の形に（54〜56 行） |
| 1-4【中】 | 限界の書く出来の項が「関係が無かった」という所見に読める | 真 | 採る | "We did not examine how the per-writer advantage relates to writing quality"（386 行） |
| 1-5【中】 | 「安定の主張は残りだけに懸かる」と言い切る | 真 | 採る | 考察の段落を "A claim that writers differ in stable ways needs more than a gain over a same-structure shared model ... so neither difference settles the question alone" に |
| 1-6【軽】 | 抄録の冒頭が文献の傾向を根拠なしに断定する（"increasingly"・"often credited"） | 真 | 採る | "Keystroke logs are used to model each writer separately ... Such models are credited when ..." に |
| 1-7【軽】 | 意図に無い支援の例と介入の効果の主張 | 真（軽） | 直す一覧に入れなかった | 支援の例（372 行）は「測っていない」の句つきのまま。52 行の Dux Speltz に帰属した文もそのまま |
| 2-1【中】 | 「人ごとの系列モデル一般の否定ではない」が本文に無い | 真 | 採る | 序論 56 行 "the results do not speak against per-writer sequence models in general" |
| 2-2【軽】 | 結論の推奨から「検出できる最小の差の報告」「選んだ平滑を両側に当てる」が落ちる | 真 | 採る | 結論に推奨の全部を書いた |
| 2-3【軽】 | 付録へ移した段落で経験ベイズの留保が本文から消えた | 真 | 採る | 3.3（165 行）に "A post hoc empirical Bayes estimate of τ is not an estimate of how much writers differ and is not used as support" を戻した |
| 3-1 | 外枠の JoWR 版の段落が持ち帰り 2・3 と緊張する | 真 | 採る | outline の "JoWR revision 1" の節に訂正を書いた |
| 3-2 | 対象物の中の矛盾（54 行の頻度・持ち越しの差と「無関係」・抄録と CS1・"can and cannot detect" と第 5 節の題） | 真 | 一部を採る | 「無関係」の語を外し、抄録を CoAuthor に限り、序論 56 行を "with a report of what it detected in synthetic writers and what it did not" に。第 5 節の題 "What the comparison can detect" はそのまま |
