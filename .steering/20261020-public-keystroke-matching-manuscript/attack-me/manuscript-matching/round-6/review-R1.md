# R1（再識別・匿名化への攻撃の評価）round 6・commit 064afe5a

## 1. 接地
- N1 narayanan.txt:82-83 "it is impossible to tell in advance which attributes might be available to the adversary; the adversary's background knowledge may even vary from individual to individual."
- N2 narayanan.txt:13 "robust to perturbation in the data and tolerate some mistakes in the adversary's background knowledge."
- S1 stadler.txt:295-297 "A good anonymisation mechanism should result in a high privacy gain for all records in the population and under any potential privacy adversary."
- S2 stadler.txt:313-319 "While individuals that are representative of a large majority of the population are often protected from privacy attacks, outliers or members of minorities largely remain vulnerable. ..."
- R1 rocher.txt:110・129-131 "matching does not equal re-identification" / "... sampling or releasing partial datasets provide plausible deniability."

## 2. 評価表
- a 4: 数値は表 4・secondary・explore-lambda-scan-1000 と一致。R7(0.5) は λ をまたいで頑健（A2 は λ=4 で 0.20%・λ=2 で 1.0%）。弱点: 抄録に N=10 が無い・§7.3 の支配が λ=8 に依存。
- b 3: 脅威モデルは同じ種類の公開データでの学習を許すのに、主の整列は λ=8 固定（"fixed in earlier prototypes and not tuned on these data"）で、登録の λ=4 と探索の λ=2 で一様に上がる。スコアと課題の扱いが弱い。
- c 4: 実在のマスクは 1,000 の候補で全件一致。「測度を計算する形式で 2.2% を下回るものは無かった」という下限型の主張と前線の図は材料になる。
- d 3: 記号と略語 47 種。抄録と序論の最終段で 3 層の値が 1 文に混ざる。
- e 4: 12 頁・必須の 3 節・未定義 0。抄録に privacy・linkage・re-identification が無い。overfull 2。
- f 3: PoPETs の linkage・匿名化の評価の系譜が 0 本。

## 3. 引き継ぎ
1 解消（nit: results.tex:74-75 の逸脱の参照先が app:exploratory で app:checks:deviations でない）／2 解消／3 解消（指摘 7 で別の提案）／4 一部（"segment values"・"registered lighter penalty" が抄録で未定義）／5 解消／6 解消。未解決の λ の選び直しは指摘 1 で限界の書き方として扱う。

## 4. 指摘
- [major] 主の攻撃者は脅威モデルが許す学習（λ の選択）を使っていない。その偏りが §3.5 に無い
  - threat-model.tex:129-131 / attackers.tex:40 / appendix-exploratory.tex:90-92 / explore-lambda-scan-1000.tex R7(0.25) A2 62.3 / 51.2 / 14.3 / 2.8（λ=2/4/8/16）
  - §3.5 の「攻撃者に不利な仮定」（threat-model.tex:169-176）に未調整の λ が無く、14.3% が「脅威モデルの中の攻撃者の値」と読まれる。S1・N2。
  - 解消: 文で直せる。§3.5 の "Others limit it:" に「λ は学習用の課題で選ばず固定・登録の λ=4 と探索の λ=2 はどの粗い形でも多く当てた」を 1 文。削るのは discussion.tex:30-33 の同趣旨。完全な解消は計算が要る（学習用の課題で λ を選んだ攻撃者）。自信 高
- [major] 抄録と結論の値は N=1,000 だけで、教室（N=10）の危険が見えない
  - abstract.tex:5 と 13-14 / main-10.tex R7(0.5) 57.1 / discussion.tex:72-74
  - 解消: 文で直せる。抄録に「among 10 candidates, as in a class, the total length alone chose the true text in 57.1%」。相殺は抄録の ENJA の比較を縮める。自信 中
- [major] PoPETs の linkage と匿名化の評価の系譜と比べていない（related.tex:26-27・0 件）
  - 解消: 文で直せる。"Auxiliary information and uniqueness" の段に Powar & Beresford 2023 の分類での位置と Hanisch et al. 2024 の過大評価の指摘の 2 文。相殺は related.tex:38-40。自信 中（2 本の本文は読んでいない）
- [minor] スコアと課題を攻撃者が使わないことが見えにくい（threat-model.tex:171-172・data.tex:95-96・128-129）。§8.3 にスコアを残す公開の半文、§3.5 に「攻撃者は課題を知る」を有利な仮定として。自信 中
- [minor] §7.3 の「R7(0.25) dominates R3-u」は λ=8 のときだけ（results.tex:153-154）。「with the registered λ = 4 (51.2%) and against the exploratory attackers (62.3%) it does not, but R7(0.5) dominates R3-u under every penalty reported」に。自信 高
- [minor] 開いた世界の登録の診断は粗い形式で情報が無い（open-world.tex R7(0.25)・R7(0.5) 0.502）。0.5 近くが「見分けられない」の意味でないことを §7.4 に 1 文。自信 中
- [minor] 精度はほぼ「毎回一致する書き手の割合」（explore-tail.tex R7(0.25) 13.4%・平均 14.3%）。§7.3 で記録ごとの言い方に（探索として）。自信 中
- [minor] 抄録と序論の最終段で 3 層の値が混ざり語も未定義。序論の "raised these to 62.3% and 48.2%" は対応が逆に読める（introduction.tex:50-52）。名指しに。自信 高
- [nit] 逸脱への参照先を app:checks:deviations に。
- [nit] 抄録に privacy の語が無い。

## 5. 総合: major
- 数値と要約は表に支えられ、測度を計算する形式で 2.2% を下回るものは無かったという中心は λ をまたいで頑健。
- 主の攻撃者が λ の選択を使わず前線の値は守る側に寄る。抄録が教室での危険（N=10 で 57%）を示さない。
- PoPETs の系譜との比較が無い。指摘 1〜3 は文で大きく改善する。

## 6. 読めなかった範囲・注入
- 接地の 3 本は部分読み。ai-use.tex、appendix-enja/attackers/results、他の generated の表、preregistration.en.md は読んでいない。PoPETs の 2 本は context-A の要約だけ。注入: なし。
