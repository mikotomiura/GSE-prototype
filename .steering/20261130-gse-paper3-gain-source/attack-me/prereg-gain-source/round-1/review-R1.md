# review-R1（prereg-gain-source round 1・paper-reviewer・opus）

推奨: major。評価表 a 2・b 2・c 3・d 4・e 4・f 2・g 3。

## 接地（逐語）
- Singer 2014「In such a zero order Markov chain model the next state does not depend on any current or previous events, but simply can be seen as a weighted random selection – i.e., the probability of choosing a state is defined by how frequently it occurs in the navigational paths. This should serve as a baseline for our evaluations.」
- Singer 2014「Because lower order models are always nested within higher order models and as higher order Markov chains have exponentially more parameters than lower order models (potential overfitting), they are always a better fit for the data」
- Pohle 2017「We showcase scenarios where there is additional structure in the data that is not accommodated within basic HMM formulations. … the misspecification of the model formulation will often be compensated by additional states which, to some extent, "mop up" the neglected structure.」
- Pohle 2017「A key assumption of both AIC and BIC is that the true data-generating process can indeed be represented by one of the candidate models considered. … neither an HMM nor in fact any other computationally feasible statistical model can be expected to be a complete representation of the true process」
- Monaco & Tappert 2018「our parameter smoothing approach uses the marginal distributions, which can be estimated with higher confidence due to there being more observations」「it acts as a kind of regularization to avoid overfitting, a problem often encountered when there is a large number of parameters and small number of observations.」

## 指摘
- [major] M1 R3 は 2 つの説を分けられず、陰性の結果は作りからほぼ決まる（15・21・70 行）。同じ生成・移ろい無しでは本人 hmm3 が勝つ材料が無く、残るのは平滑の薄まりと局所解だけ。反証するのは誰も主張していない読み。解消: (a) 第 2 の null の dose の筋（g = 1e-3〜3e-2・保存済み）で hmm3 の得が植えた差の何倍かを同じ量で並べ、増幅をこの倍率で書く、または (b) 作りから予想されることを明記し、貢献 (1) を差し替えない。自信 中〜高。
- [major] M2 「小さい」場合の貢献 (1) の差し替え（130 行）が、読みの文（121 行）の「書き手の差」を落とし、単位の近さだけを挙げる。解消: 両方入れるか「something the synthetic writers lack」に。自信 高。
- [major] M3 合成の hmm3 の得が実データの G3 と同じ量かを照らす門が無い（P-NULL は ar3 の 2 段だけ）。τ の格子・make_prior・基の擬似度数・開始点・頭の採点。解消: 小さな合成で sens の流れの hmm3 の値と tau-extend の ml・hmm2 の計算し直しが一致する門。自信 中（コードを読めば minor に下がりうる）。
- [major] M4 R1 は主張を確かめる形でない。比べの相手が入れ子でなく、どの結果でも主張の文を変えない（19・40・136 行）。解消: (a) 共有 hmm3 の放出を本人の頻度に寄せた入れ子の比べ、または (b) R1 を「次数の軸の下端」と明記し G0・G3・ar3 の残りを 1 つの表に並べる読みを決める、(c) 対の比べを HP Z2 で行うか、行わない理由を限界に。自信 中。
- [minor] m1 次数の並び（G0・G3・ar3 の残り）として読む形を S16 の表に決める。
- [minor] m2 R1 で τ = ∞ が多数選ばれると G0 = 0 で「得が無い」と読まれる。∞ の人数の固定の句を。
- [minor] m3 「割れる」の既定と結果の後の削り。
- [minor] m4 帰無の平滑の行き過ぎが ν を上へ寄せる向き。桁と区切りの距離を書く。
- [minor] m5 R3 で選ばれた τ の分布を読みに使わない。合成で τ = 0 が半分未満なら留保の句を。
- [nit] n1 SHA-256 が先頭の桁だけ。

## 読めなかった範囲
tau-extend の conditions.md・ml.py・hmm2.py・data.py・supplement.tex は読んでいない。main.tex は一部。注入の疑い: なし。
