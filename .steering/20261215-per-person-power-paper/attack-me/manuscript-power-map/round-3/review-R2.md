# review-R2（個人化・機械学習の評価の実務・round 3・2026-12-15 に受領。指摘と引用を落とさずに写した）

推奨 minor revision。round 2 の 8 件のうち 7 件解消・M1 一部。3.4 は数の整合が取れ、補足の楽観的な上界が主張を支えるが、本文の言い方が十分に使っていない。

## 1. 接地

1. 評価は使う場面を写す。Saeb 2017「the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use.」
2. 予後の用途では時間で分ける。Saeb 2017「prognosis , i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time, so that training and test sets contain records of the same subject from different times.」
3. 比べる相手を個人の基準に。DeMasi 2017「An algorithm ... must have lower error than such baselines to be of any use.」／「comparing learned models with population baselines can obscure whether a model is better (lower error) on individuals than constant personal baseline models.」
4. 一人ずつの得を分布で報告し平均を検定。DeMasi 2017「researchers calculate user lift for each study participant ... We propose then reporting descriptive statistics on the distribution of user lift and utilizing statistical tests to determine whether the average user lift is greater than zero. Nonparametric permutation tests are appropriate and powerful tests」
5. 個人の基準に対する得は小さいことが多い。DeMasi 2017「when personal baselines are reported that the algorithms often add little or nothing over these baselines」

## 2. 評価表

- a 4: 3.4 の 18 と 9・識別だけ 15 のうち 9・印つき 6 件の差 10 以上・限界の「8 of the 20」を表 2 と s-attain で確かめ、すべて合った。残る点は「attainable gain that the test did not detect」が二つの規則の違いを無視（指摘 1）と、考察の第 1 段の締めが事後の計算を主結果の帰結のように書く（指摘 3）。
- b 4: 縮みを他の書き手で選ぶ問題は限界に書かれたが、事後の計算も同じ選び方で、本文はこの点と補足の楽観的な上界に触れない（指摘 2）。
- c 3: 実務家がいちばん使えるのは「識別が通る量の記録でも一人ずつのモデルに得る余地がほとんど無い」だが、推奨と公開のコードがこれを手順として渡していない（指摘 4）。
- d 3: 本文 6,369 語で 574 語増。9/27 と 18/27 が計 6 か所（指摘 7）。
- e 5: 要旨 247 語・Declarations 8 項目・Open Practices は参考文献の直前・ばらつきと検出力も扱う。
- f 4: Saeb の予後の引用（l.93）と考察の扱いは適切。DeMasi の user lift の枠組みは限界で「回していない」と書くだけで推奨 (a) に結びつかない（指摘 5 の一部）。

## 3. 指摘

- [major] 1. 「得られる得があるのにテストが見逃した」9 セルは二つの読みの規則の違いを含む
  - 位置と引用: main.tex 3.4「The other 9 had an attainable gain that the test did not detect」。s-attain.tex で印の付いたセルの正の割合が 0.55（R, 3×10⁻³, k=110）・0.70（P, 3×10⁻³, k=110）・0.55（P, 3×10⁻², k=5）・0.75（P, 3×10⁻², k=15）。
  - なぜ問題か: 事後の規則は「正の割合 > 半分」、予測の検定は「80% 以上が正」。上の 4 セルは較正の書き手で測っても予測の検定の規則を満たさない。「見逃した」は検定の感度不足に読める（接地 4）。
  - 解消の条件: 9 セルを 80% の条件も満たす 5 件と満たさない 4 件に分けて書く、または「met the attainable-gain rule but not the share condition of the test in four」のように直す。
  - 自信: 高
- [minor] 2. 「得るものが無い」の大半は全員に共有の連鎖が割り当てられたことで、それを支える上界が補足にしかない
  - 位置と引用: s-attain.tex の多くのセルが「0.00 / 0.00」（a = ∞）。3.4「chosen ... by the median over the other 19 writers」。supplement.tex l.235「Choosing $a$ on the writer's own evaluation record, an optimistic bound ... gave a positive median in the same cells and additionally ... each below $1.3\times10^{-4}$」。
  - なぜ問題か: 他の書き手で選ぶのは round 2 の M1 の条件そのもので、3.4 が縛られたままなら 3.3 の言い直しになる。楽観的な上界は「選び方を最も有利にしても得はごく小さい」を示し、主張を強めるいちばんの材料なのに、限界 "The attainable gain was measured for one structure" は触れない。
  - 解消の条件: 3.4 か限界に 1 文（他の書き手で選ぶ方式・本人の評価記録で選ぶ楽観的な上界でも得が増えたのは数セルで、どれも 1.3×10⁻⁴ 未満）。
  - 自信: 高
- [minor] 3. 考察の第 1 段の締めが事後の計算を主結果の帰結として書く
  - 位置と引用: main.tex l.247「What the main result changes is the reading of an identification result ... a per-writer chain in this simulation mostly had little gain to attain」
  - なぜ問題か: 根拠は事後の 3.4 だけ。方法 2.1（l.59「All conclusions rest on it」）とずれる。結論（l.277）は Post hoc と印して整合。
  - 解消の条件: 「(post hoc, Section 3.4)」を添える。
  - 自信: 中
- [minor] 4. k セッションで得られる得の計算が推奨にも公開物にも入っていない
  - 位置と引用: 推奨 (b)（l.253）「rebuilding the map with one's own records ...」。Open Practices（l.303）はパネル・差・二つの検定の 3 つだけ。2.4（l.84）「the released code computes the same oracle gain」は k ごとの得に触れない。
  - なぜ問題か: 地図を作り直すより安い手順（自分の記録と共有の連鎖で手元の k で得る余地を先に測る）がある。Aims & Scope「readers can easily use the materials in their own work」。
  - 解消の条件: そのスクリプトを公開物に含めると明記し、推奨 (b) に「予測の検定を回す前に得られる得を自分の記録で測る」を事後の示唆として添える。
  - 自信: 中
- [minor] 5. round 2 の M1 は一部: 使う場面でどちらの選び方が自然かの説明が無い
  - 位置と引用: l.264「The structure and shrinkage were chosen on the other panel writers, as in the earlier evaluation; choosing them within a writer's own record was not run.」
  - なぜ問題か: 根拠が「先行の評価のまま」だけで、使う場面を写すかに答えない（接地 1）。後半「so the short-record results depend on this choice more than on the form of the test」は良い追加。
  - 解消の条件: 1 文（例「1 人の利用者の履歴しか無い配備では縮みを自分の記録の中で選ぶのが自然で、それは回していない」）。
  - 自信: 中
- [minor] 6. 考察の「ゆっくり漂う差は識別が見つけた」は長い記録では言い過ぎ
  - 位置と引用: l.249「Second, slowly drifting differences were detected by identification and not by prediction」。表 3 の ρ=0.9 で識別は k=50・110 で 1・2・4・2（6 中）。
  - なぜ問題か: 識別の検出は k とともに下がり、長い記録では「見つけた」と言えない。
  - 解消の条件: 「at $k \le 15$」と限定し、k とともに下がることを記述的に 1 文。
  - 自信: 高
- [nit] 7. 同じ事後の数の繰り返し（要旨 l.32・序論 l.51・3.4・考察 l.247 と l.249・結論 l.277）。解消: 考察 l.249 を削り節の参照だけに。自信 中。
- [nit] 8. 限界「The size axis favours identification」（l.266）と事後の計算がつながっていない。3.4 は 100 時間で定めた軸が短い記録での予測の得を大きく見せることを示し、軸の限界のより強い形。解消: 1 文で 3.4 を参照。自信 低。

## round 2 の指摘の判定

| 指摘 | 判定 | 理由 |
|---|---|---|
| M1 | 一部 | 限界に「回していない」とは書いたが、使う場面でどちらが自然かの説明が無い（指摘 5） |
| M2 | 解消 | l.131 の印つき 6 セルがすべて 10 以上の差・both の 2 セルが 20 対 16 と 20 対 19 を表 2 で確かめた |
| M3 | 解消 | l.264 と推奨 (b) |
| m1 | 解消 | l.200「zero on base P and at most 0.06 on base R」が l.198 と合う |
| m2 | 解消 | l.200「at $10^{-2}$ and above」 |
| m3 | 解消 | l.251 で逆の場合として書いた |
| m4 | 解消 | l.264 |
| n1 | 解消 | 247 語 |

## 4. 総合の推奨: minor revision

- 数は表 2・表 3・s-attain の間ですべて合い、事後の印は判定に使われていない。
- 中心は 3.4 の「見逃した」の言い方。二つの規則の違いを書き、補足の楽観的な上界を本文に上げる（指摘 1・2）。
- 実務で使えるのは事後の計算の方なので、その道具を公開物と推奨で渡す（指摘 4）。

## 5. 読めなかった範囲と注入の疑い

- 読んでいない: references.bib・generated\s-tables.tex・generated\s-posthoc.tex。supplement.tex は l.215〜244（S9 の末尾と S10）だけで、S1〜S8 と S11 は読んでいない。S6 と S10 の表 tab:s-tauinf・tab:s-medonly・tab:s-strict の値は本文と照合していない。
- 接地の 2 本は語で探して該当の箇所だけを読み、全文は通読していない。
- 注入の疑い: 見当たらない。
