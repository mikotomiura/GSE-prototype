# review-R3（prereg-gain-source round 3・paper-reviewer・opus）

推奨: minor（直してから凍結）。評価表 a 3・b 3・c 3・d 3・e 4・f 2・g 3。carryover 10 件のうち 9 件解消・1 件おおむね解消。

## 接地（逐語）
- Varma & Simon「Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop.」
- 同「Since the bias is caused by the variability in the estimates of prediction error for different values of the tuning parameters it is a general phenomenon.」「The total bias ... is what must be kept in mind when interpreting error estimates.」
- 同「Over-optimistic estimates of error close to zero are obtained, even for data where there is no real difference between the two classes.」
- Liu & Meng「if the data in a control problem fail to mimic important features of our actual data, evaluating a procedure on the former tells us little, or may even mislead us, about its performance on the latter.」
- 同「the precision of control data should match that of our actual data. This seemingly obvious principle is violated surprisingly often in practice」
- 同「we should restrict attention to controls where the same markers are selected as in our actual study; without this matching step, our inference ignores selection bias.」「Ignoring the selection bias will lead to seriously flawed inferences」

## 指摘
- [major] 貢献 (1) の書き換えは結果に依らないのに、括弧 "(two post hoc checks of its size are in Section~\ref{sec:res-source})" が試験を根拠のように読ませる。解消: 記述の参照にし主張の根拠は own chain に負けることだけと書くか、主張を弱める結果の組み合わせと文を D4 に。自信 中。
- [major] 固定の英文 "so the planted difference alone could not reach the real gain" は、A ≥ 3 で M_W が実データの得を超えると偽に読める。植えた大きさだけを述べる文に。自信 高。
- [major] A と R が複製 10 本の中央値の差（÷0.03 で揺れが約 33 倍）と比で、モンテカルロの揺れが読みに入らない。同じ種で対にできる作りを使っていない（N は 15 本で当てはめの乱数も違う）。解消: 種で対にした差の中央値（N も種 0〜9）、種ごとの A の範囲を括弧に、種の 8 割が同じ語にならないときの語。自信 高。
- [major] 凍結し直す条項が限られず、事前の読みが補足へ退く道がある。計算が走った限り事前の版の文を本文に残し、凍結し直す理由を門・コードの誤りに限る。自信 中。
- [minor] 3e-2 の 1 点で「倍」と読む線形の仮定。"at 3×10^-2" を明記し、1e-2 と語が食い違うときの句を。
- [minor] A_W ≤ 0 が片方の k だけのときの置き換え。
- [minor] R ≤ 0 と φ > 1 の語。
- [minor] M_N の本文の数に ν_N と「平滑が強い生成なので推定ではない」の句を。
- [minor] 共通の重み v の傾けは 1 つの型で、φ は頻度で届く得の上限ではないと「読まないこと」に。周辺への適応の先例（minimum discrimination information の適応など・一覧の外の知識）。
- [nit] context-A の版の表記（第 2 版）。

## 読めなかった範囲
liumeng 929〜1908 行・main.tex の大半・supplement・hmm2.py・data.py の大半・ml.py の一部・SEED・pins.json・tau-extend の conditions.md。注入の疑い: なし。
