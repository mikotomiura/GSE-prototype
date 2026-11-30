# review-R2（prereg-gain-source round 1・paper-reviewer・opus）

推奨: major（直して再査読）。評価表 a 2・b 2・c 3・d 3・e 4・f 3・g 4。

## 接地（逐語）
- Saeb ほか 2017「for this procedure to be meaningful, the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use.」
- Saeb ほか 2017「if the goal is prognosis , i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time, so that training and test sets contain records of the same subject from different times.」
- Saeb ほか 2017「To find the true prediction error, we generated an additional dataset of 10 subjects, which were not used for CV, using the same generative model」／「we were interested in two properties: cross-subject variability and within-subject variability .」
- Aalbers ほか 2023「we compare against the MAEs of a "naive" but person-specific baseline model. This "naive" baseline model always predicts an individual's average level of stress.」／「for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models」
- Aalbers ほか 2023「a person-specific baseline based on the person-specific average level of stress in the participant's train data (ie, first 80%) rather than all their data to prevent data leakage」
- Aalbers ほか 2023「a confirmatory approach would be to test a small number of (preregistered) hypotheses that make explicit what relation we expect」

## 指摘
- [major] R3 の帰無は主張と対立する説明を分けられない作り。全員が同じ生成なので、どちらの説明も得はほぼ 0 と予想し、ν が小さいのは作りで決まる。そのとき D4 は貢献 (1) を試していない機構（closeness / amplifies）の文に置き換える。解消: (i) R3 は「差が無ければ得は出ない」しか言えないと書き、置き換えから試していない機構を外す、(ii) 共有の弱さそのもの（強い共有 − 共有 hmm3）を書き手ごとに G3 と対にする、(iii) 単位ごとの揺らぎを入れた帰無を足す。自信 高。
- [major] 比べやすさの前提（平滑 2.4 倍・記号の数）が読みと置き換えに入っていない（conditions 21・50 行・null notes 54 行）。解消: 記号の数の比の許す範囲を事前に置き外れたら止めるか「比べられない」に、平滑の行き過ぎを第 2 段落の英文に 1 句。自信 高。
- [major] R1 は中央値どうしの比で対にせず、分母の不確かさを無視（40・42 行）。"gave at least half as much" は割合の読みを誘う。解消: HP Z2 で書き手ごとの G3 と対にする、できなければ G3 の区間でも振り、英訳を大きさの比べの語に限る。自信 中。
- [major] 「割れる」とき元の主張がそのまま残る非対称な既定（131・135 行）。解消: 中立な文に替えるか、"(the post hoc check in Section~\ref{sec:res-source} did not settle this)" を必ず足す。自信 高。
- [minor] 共有 hmm3 の弱さが EM の局所解から来る代替説明を書いていない（ml.py POOL_STARTS = 10）。自信 中。
- [minor] 保存済みの hmm3 の行が実データの G3 と同じ定義かの照合が無い（P-NULL は ar3 の 2 段だけ）。門 P-HMM3DEF を足す。自信 中。
- [minor] 「目視していない」は申告だけで、null notes の所見 1〜4 を読んでいた。予想した型を計算の前にコミットする。自信 中。
- [minor] length-log の削りを結果の後に選べる（137 行）。候補を列挙するか新しい小節と 4.6 の中で吸収と固定。自信 中。
- [nit] 同点の「大きい τ」は cands の並び順しだい。P-SEL に同点の例。自信 中。
- [nit] R1 の区切り 1/2・1/10 の根拠が書かれていない。自信 低。

## 読めなかった範囲
supplement.tex 全体・main.tex は 40〜64 行だけ・tau-extend の conditions.md・hmm2.py・data.py は読んでいない。注入の疑い: なし。
