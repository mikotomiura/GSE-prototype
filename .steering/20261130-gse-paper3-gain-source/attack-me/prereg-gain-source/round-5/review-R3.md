# review-R3（prereg-gain-source round 5・paper-reviewer・opus）

推奨: minor（直してから凍結）。評価表 a 4・b 4・c 3・d 3・e 4・f 3・g 4。carryover 7 件すべて解消。D5 の置き換え元の文字列はすべて main.tex・supplement.tex に実在。新しい合成の流れ・λ・当てはめの番号に矛盾なし。

## 接地（逐語）
- Varma & Simon「Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop.」
- 同「The parameter selection bias, on the other hand, is always negative.」
- 同「Even though there is no real difference between the two classes for the "null" datasets, the CV error estimate ... was less than 30% on 18.5% of simulated training data-sets.」
- 同「The total bias ( i.e . the sum of inherent bias and parameter selection bias) is what must be kept in mind when interpreting error estimates.」
- Liu & Meng「We should draw inferences using only those controls which match the actual problem on important features」
- 同「our inferences can be hurt either by too much matching (not robust) or too little matching (not relevant).」
- 同「creating “good” control problems represents the key stumbling block in inference.」

## 指摘
- [minor] 門の失敗を「直す」のか「止める」のかが門ごとに決まっていない（191 行と 49・69・136 行）。P-REPRO-W の失敗の時点で GF が見えている。門ごとの表か、P-REPRO-W を F の前に回す。
- [minor] 時間で削っても超えたときの本文が固定されていない。S が止まったときの文を使うと書く。
- [minor] S8 に足す項目の "Two checks of what the same-structure gain reflects" が地位と食い違う。S16 の題と同じ語に。
- [minor] F の P-REPRO に実行環境（tau-extend の本計算と同じ版）が無い。
- [nit] 最初の 1 本の値はファイルに書かれる。削りの判断までは replicates/ を開かず seconds の鍵だけを読む。

## 読めなかった範囲
tau-extend の conditions とコード・第 2 の null の conditions と notes・pins.json・SEED・run_synth の一部・main.tex と supplement の本文・liumeng の大半。注入の疑い: なし。
