# review-R2（prereg-gain-source round 4・paper-reviewer・opus）

推奨: minor（直してから凍結）。評価表 a 4・b 4・c 3・d 3・e 5・f 3・g 4。carryover 10 件のうち 9 件解消・1 件一部（F と S14 の違いが本文に無い）。

## 接地（逐語）
- Aalbers 2023「To evaluate if our models perform better than random guessing, we compare against the MAEs of a "naive" but person-specific baseline model.」「This "naive" baseline model always predicts an individual's average level of stress.」
- Aalbers 2023「for 89.3% (200/224) of participants, the person-specific baseline outperformed all nomothetic models」「these models are not highly accurate, as they often do not outperform a person-specific baseline.」
- Aalbers 2023「compared with a person-specific baseline based on the person-specific average level of stress in the participant's train data (ie, first 80%) rather than all their data to prevent data leakage from train to test data.」
- Saeb 2017「While the subject-wise method mirrors the clinically relevant use-case scenario of diagnosis in newly recruited subjects, the record-wise strategy has no such interpretation.」
- Saeb 2017「record-wise in addition uses data from the same test subject (red arrows) to predict its state.」「the record-wise CV method can overestimate the prediction accuracy of the algorithm.」
- Saeb 2017「we were interested in two properties: cross-subject variability and within-subject variability.」

## 指摘
- [minor] F を試しにしない理由と φ が何に使えるか（人ごとの素朴な基準の型）を第 2 段落に 1 文。
- [minor] P が使える違いの割合は k・評価の単位の位置で決まる（ρ = 0.9 で評価 5 単位の平均約 0.74）。解析で期待値を数えて条件に書き、S16 に並べる。予想「P は W に近い」も合わせる。
- [minor] I の本人の当てはめが N より損をすると U が膨らむ。S の文に M_I を M_N と並べるか、S16 に固定の留保。
- [minor] 語数の上限を超えたときの裁量。最も長い組み合わせで P-TEXT を通し、凍結の前に 400 語以下を確かめる。
- [minor] F と S14 の頻度だけの基準の違いを本文の F の文に数語。
- [nit] N の種の数が違うことを S16 に。

## 読めなかった範囲
SEED・pins.json・synth.py・hmm2.py・calibration.json・第 2 の null の資料・tau-extend の conditions.md・supplement。main.tex は 48〜55・322〜363 行だけ。注入の疑い: なし。
