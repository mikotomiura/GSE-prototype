# review-R2（個人化・機械学習の評価の実務・round 2・2026-12-15 に受領。指摘と引用を落とさずに写した）

## 0. 引き継いだ指摘の判定
- R2-1 解消（3.3・S10・要旨。含意は新しい M1 へ）
- R2-2 一部（中央値だけの読みで 1〜3 時間の見出しが崩れないことは示せた。符号の置換検定や DeMasi 型の平均 user lift の検定は回していない。題は条件つきになっていない）
- R2-3 一部（nats/時間の 1 文。精度や perplexity への橋は無い。研究者の決定は理解するので求めない）
- R2-4 解消（3.2 の数は表 2 と合う）
- R2-5 解消 / R2-6 解消 / R2-7 解消 / R2-8 解消 / R2-9 解消 / R2-10 解消 / R2-11 解消（2.5 に相手を明示）
- R2-12 未解消（不採用）。理由は受け入れる。考察の冒頭の ρ=0.9 の例外で実務家への警告として足りる
- R2-13 解消 / R2-14 解消

## 1. 接地
1. DeMasi 2017「To prevent comparing with the wrong baseline and to control against obscuring the range of how well algorithms do on individuals with aggregate statistics, we propose using statistical tests with the metric of user lift」
2. DeMasi 2017「We propose then reporting descriptive statistics on the distribution of user lift and utilizing statistical tests to determine whether the average user lift is greater than zero. Nonparametric permutation tests are appropriate and powerful tests」
3. Saeb 2017「for this procedure to be meaningful, the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use」
4. Saeb 2017「If the use-case is diagnosis , i.e., we want to develop global models that can be used for new subjects, CV must be subject-wise ... On the other hand, if the goal is prognosis , i.e., we want personal models that can predict future c[ases]」
5. Saeb 2017「if the algorithm can (implicitly) detect the identity of the person based on the features, it can automatically also "diagnose" the disease」
6. DeMasi 2017「studies are prone to making falsely optimistic conclusions that can unintentionally mis[lead]」

## 2. 評価表
a 4（見出しは主・副・中央値だけのどの読みでも成り立つ。数え上げは表 2 と合う。印のセルの「差は 10 以上」が表 2 と矛盾・M2）/ b 3（短い記録の非検出は τ を他の書き手で選ぶ手続きによるのに、その選び方が使い方を写すかの検討が無い・M1。共有のプールの件が軽い・M3）/ c 3（推奨とコードは役立つが、τ の選び方・共有のプールの大きさ・割合の条件が (b) に名前で出ない）/ d 4（3.3 の最後の段落が密）/ e 5 / f 4（考察の Saeb の引き方・m3）

## 3. 指摘
- [major] M1 τ を他の書き手で選ぶ手続きが、個人化を使う場面を写しているかの説明が無い。位置: 2.5「The structure and $\tau$ for the target writer are chosen on the other panel writers」/ 3.3「Short records thus lost detection mainly through the choice of the shared model」/ 表 S-tauinf。理由: 実際の利用者は本人の記録を時間で分けて τ を選ぶかもしれず、地図は変わりうる（Saeb「should mimic ...」）。解消: 他の書き手で選ぶことがどの使い方を写すかを 1 文、書き手の中で選ぶ方式は回しておらず短い記録の結論はこの選び方を条件とすると明記、(b) の rules に τ の選び方を名前で。自信 高。
- [major] M2 印のセルで「識別が 10 以上多い」が表 2 と矛盾（本文 3.2「in each of these cells the identification count exceeded the prediction count by at least 10 of 20」・補足 S10「In every marked cell the identification count exceeds the prediction count by at least 10.」）。P・k=50 の B† は 20/16（差 4）と 20/19（差 1）、補足は N† の R・k=5・1e-3 の 7/0（差 7）も含む。解消: identification-only の 6 セルに絞る・B と N は別に。自信 高。
- [major] M3 共有のプールを大きくすると 1e-2 の予測の検出が消えたのに計画の変数として扱っていない（3.5「changed prediction detection at $10^{-2}$ from 16 of 20 to 0 of 6」・S10 の中央値だけで 1/6・限界）。運用では共有モデルはずっと多くの利用者で学習するので、予測側の L80 は右へずれうる。解消: 限界に共有のプールの大きさを 1 水準しか調べていないこと・大きくすると下がる向きだったこと（6 複製）、(b) に自分の共有のプールの大きさで作り直すことを。自信 中。
- [minor] m1 3.3「the share of $\tau = \infty$ was zero at both lengths」が base R には当てはまらない（R・1e-2・k=50 は 0.06）。解消: 「zero or nearly zero (at most 0.06)」か P に限る。自信 高。
- [minor] m2 「long records mainly through the share condition」は大きい水準に限られる（k=110・1e-3 で τ=∞ の割合 0.39・0.53、中央値だけでも 6/20）。解消: 「at $10^{-2}$ and above」。自信 中。
- [minor] m3 考察「identification can stand in for prediction in an evaluation \citep{Saeb2017}」が是認と読める。解消: 欠陥として書く。自信 中。
- [minor] m4 平均 user lift の置換検定との対比が限界の 1 行だけ。τ=∞ で差が 0 の書き手はどの閾値でも寄与しない、だから短い記録の結論は検定の形より選ぶ段に依存する、を 1 文。自信 中。
- [nit] n1 要旨がちょうど 250 語。5〜10 語削る。自信 中。

## 4. 総合の推奨: minor
見出しの主張はどの読みでも崩れず、round 1 の指摘はほぼすべて反映。残るのは予測側の手続き（τ の選び方・共有のプールの大きさ）が使い方を写すかの説明と (b) への反映、数の記述 1 か所の誤り。新しい計算は要らない。

## 5. 読めなかった範囲・注入の疑い
supplement.tex の S1〜S7 の本文の大半と s-tables.tex は読んでいない（照合は S6〜S10 と s-posthoc.tex だけ）。references.bib は項目名だけ。接地は grep と部分読み。注入の疑い: なし。
