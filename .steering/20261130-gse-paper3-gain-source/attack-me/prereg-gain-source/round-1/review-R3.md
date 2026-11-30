# review-R3（prereg-gain-source round 1・paper-reviewer・opus）

推奨: major。評価表 a 2・b 2・c 3・d 3・e 4・f 2・g 3。

## 接地（逐語）
- Varma & Simon 2006「Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop.」
- 同「With "null" and "non null" (with differential expression between the classes) data, we also tested a nested CV procedure」
- 同「Since the bias is caused by the variability in the estimates of prediction error for different values of the tuning parameters it is a general phenomenon.」
- 同「The total bias ( i.e . the sum of inherent bias and parameter selection bias) is what must be kept in mind when interpreting error estimates.」
- Liu & Meng「if the data in a control problem fail to mimic important features of our actual data, evaluating a procedure on the former tells us little, or may even mislead us, about its performance on the latter.」
- 同「Both examples above teach us that the precision of control data should match that of our actual data.」
- 同「When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred」

## 指摘
- [major] F1 R3 の null では「本人の当てはめが単純な構造を補う」仕組みが起きない（書き手が交換可能・移ろい無し）のに、結果で貢献 (1) と考察の第 1 文を書き換える。τ = ∞ が候補にあるので得は 0 か負に寄る。置き換えの文は試していない説明（closeness）を持ち込む過剰主張。解消: (i) 問いを「共有 hmm3 の当てはめの弱さだけで得が出るか」に限り本文の外を書き換えない、(ii) 移ろい・近さのある陽性対照を足し読みの規則が区別できることを確かめる、(iii) 予想される結果を先に書き、出ても主張は動かないと明記。
- [major] F2 R1 は結果がどうであれ主張を動かさず、英訳 "gave at least half as much"・"part of it" は割合として読まれる。解消: R1 を書き手間の頻度の違いの記述と位置づけ、英訳を "a median gain <ρ> times that of the 3-state HMM, against a different shared model" の形に。
- [major] F3 null の平滑 2.4 倍が ν の読みと英文に入っていない（null notes 54 行・本文 383 行）。解消: 固定の文として入れる。
- [major] F4 null の hmm3 の行が実データの hmm3 の得と同じ量かの確かめが無い（sens の run_rep で回っている）。解消: P-HMM3EQ と変異。合わなければ "the same" を外す。
- [minor] F5 ν = 0 ちょうど（∞ が選ばれた）に "the shared model won" は誤り。別の語に分け、∞ の人数を添える。
- [minor] F6 ν ≥ 1/2 に上の区切りが無く "comparable size" が ν ≫ 1 にも付く。
- [minor] F7 R1 × R3 の組み合わせの読みが無い。
- [minor] F8 ρ の区間は分母を固定して狭すぎる。G3 の ci も使った範囲を並べる。対の比べを HP Z2 で検討。
- [minor] F9 R3 の盲検は自己申告で、null の振る舞いの多くは既知。予想を先に書く。
- [nit] F10 ハッシュが先頭の数桁だけ。
- [nit] F11 長さの削り所を結果の後に選ぶ。

## 読めなかった範囲
Liu & Meng 929〜1908 行・ml.py の大半・hmm2.py・data.py・supplement.tex・main.tex の一部。注入の疑い: なし。
