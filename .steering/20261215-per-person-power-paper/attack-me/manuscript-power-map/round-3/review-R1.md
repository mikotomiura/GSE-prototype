# review-R1（人ごとの時系列モデルと測定回数の計画・round 3・2026-12-15 に受領。指摘と引用を落とさずに写した）

## 1. 接地

- G1 計画の値には根拠が要る（Revol 2024）: "the parameter values must be motivated based on literature or previous studies"
- G2 計画の結論はモデルの前提しだい（Revol 2024）: "PAA builds on the premise that the specified VAR(1) parameters are correct and that the VAR(1) assumptions hold. If one or more of these assumptions do not hold, actual predictive accuracy may be quite worse."
- G3 推奨の大きさは対象とする量ごとに違う（Revol 2024）: "The power calculations have to be done for each parameter of interest separately. Hence, ... the minimal sample size recommendation will almost always differ across these effects."
- G4 反復数と揺らぎ（Revol 2024）: "R = 1000 is usually deemed sufficient, though the empirical power estimate will still be subject to small sampling fluctuations."
- G5 生成の構造を推定に都合よくしない（Mansueto 2023）: "previous work on validating these network models relied on synthetic network structures under which network estimation can be expected to work well and did not investigate expected limitations in clinical data"
- G6 取れる長さで何が取り出せて何が取り出せないかを分けて書く（Mansueto 2023）: "Results indicate that sensitivity is low with sample sizes feasible for clinical practice (75 and 100 time points). It seems possible to retrieve the global network structure but not to recover the full network."

## 2. round 2 の指摘の判定

- N1 一部（3.4 と表 S14 で各 k の得を測ったが、読みの規則〔陽性が過半〕と予測の検定の規則〔陽性が 80%〕が食い違う・M1）
- N2 解消（印の付いた識別だけの 6 セルの差 17・13・11・10・18・19。both の 20 対 16・20 対 19 も表 2 と一致）
- N3 解消（限界 "Record volume" の約 1.6 倍と向き・S9 と一致）
- N4 解消（p ≤ .005 の表・水準をそろえていないことを限界に明記）
- N5 解消（"Relation to earlier work"）
- N6 解消（247 語）／N7 解消／N8 解消（"zero on base P and at most 0.06 on base R"）／N9 解消

## 3. 評価表

- a 4: 主の読みと事後の区別はおおむね保たれるが、考察冒頭の "What the main result changes" の文が事後の計算（3.4）を主の帰結の中で使う（m1）。
- b 3: 3.4 の読みの規則が予測の検定の規則と食い違い「得があったのに見逃した」9 セルの解釈が定まらない（M1）。主の規則での検出の非単調が、3.4 で得が k とともに増えると示された今も診断されていない（M2）。
- c 3: 地図はコードで作り直せるが、1 セル 20 反復（G4 の 1000 との差）で L80 は境界の印に左右される。持ち帰れるのは順序で、長さそのものではない（本文もそう書く）。
- d 3: 3.3 と 3.4 が数の列挙で密・要旨の最後の 3 文に但し書きが詰まる・5,795 → 6,369 語。
- e 5: 要旨 247 語・Declarations 8 見出し・Open Practices は参考文献の直前・Clopper–Pearson と MCSE 0.09。
- f 4: Revol・Zhang・Mansueto との違いが明確になった。

## 4. 指摘

- [major] M1 「得られる得」の読みの規則（陽性が過半）が予測の検定の規則（陽性が 80%）と食い違い、「9 セルで得があったのに検定が見逃した」は規則の差でも生じる
  - 位置と引用: main.tex 3.4「A cell was read as having an attainable gain if the median gain was positive and more than half of the writers had a positive gain.」／同「The other 9 had an attainable gain that the test did not detect」／supplement.tex S10「the threshold 0 equals the threshold $U$ of the prediction test」／s-attain.tex で 9 セルのうち 4 セルの陽性の割合が 0.80 未満（R 3e-3 k=110「0.47 / 0.55」・P 3e-3 k=110「0.97 / 0.70」・P 3e-2 k=5「3.49 / 0.55」・P 3e-2 k=15「14.29 / 0.75」）。
  - なぜ問題か: 予測の検定は "at least 80% of the writers have a positive value" を要する。上の 4 セルは 1 次の連鎖の得が 10 時間の評価の記録でさえ 80% に届かず、held-out が約 55 分の複製ではさらに下がる。この 4 セルの「見逃し」は規則の設計上検出できない領域にある。閾値 0 を U にそろえたと書く一方で割合の条件はそろえていない（G3）。
  - 解消の条件: 9 セルを陽性の割合 0.8 以上と 0.8 未満に分けて本文に書き、「見逃し」は前者に限る。後者は「得はあるが、割合の条件の下では検出の対象にならない」。S14 の注にも割合の閾値が違うことを明記。
  - 自信: 高
- [major] M2 主の規則での検出が k に対して単調でないことが、得られる得が k とともに増えると示された後も診断されていない
  - 位置と引用: main.tex 3.3「Detection under the main rule was not monotone in record length (base P at $10^{-2}$: 16 of 20 at $k = 50$ and 5 of 20 at $k = 110$ ...)」「Why more writers came out negative at the longer length was not examined.」／s-attain.tex P 1e-2「3.99 / 0.90$^\dagger$ [16] & 6.45 / 1.00$^\dagger$ [5]」（R 1e-2「4.23 / 0.80 [9] & 7.22 / 1.00 [7]」）／supplement.tex l.217「per-writer fits, summed per $k$, increasing with $k$ to 8 to 13 (base R) and 15 to 17 (base P) at $k = 110$」
  - なぜ問題か: 1 次の連鎖では k=110 で書き手の 100% が陽性の得を持つのに、予測の検定は割合の条件で落ちる。豊かな構造の当てはめ（収束しない開始点が k とともに増える）か構造の選び方の側で起きている可能性が高く、そうなら長い記録の検出率は検定でなく推定の手続きの性質で、地図を計画の資源に使う読者を誤らせる（G2・G6）。順序は逆にしないが、考察 "it needed more record" の長い側の根拠は弱まる。
  - 解消の条件: 凍結した集計から取れる範囲（選ばれた構造の分布・収束しない開始点の数・陽性でない書き手の選んだ構造など）で、k=110 で陽性の割合が下がる機序を事後の読みとして 1 段落で報告する。取れないなら限界 "Conditions of the prediction procedure" に、長い記録の検出率は手続き（構造の選択・収束）に依存しうることと、得られる得の表と食い違うことを明記。
  - 自信: 中
- [minor] m1 考察冒頭の主の帰結の文が事後の計算を区別せずに使う
  - 位置と引用: 考察第 1 段落「What the main result changes is the reading of an identification result ...: identification shows that the records are distinct, but at the amounts of record that sufficed for it, a per-writer chain in this simulation mostly had little gain to attain」／2.1「All conclusions rest on it.」「All are labelled post hoc wherever they appear」
  - なぜ問題か: "mostly had little gain to attain" は 3.4（事後）だけに基づき、主の帰結の文の中に事後の印なしで入る。
  - 解消の条件: この節を post hoc と明示して別の文に分けるか、主の帰結の文から外す。
  - 自信: 高
- [minor] m2 事後の計算への反論として最も強い証拠（自分の記録で a を選ぶ楽観の上界）が補足にしかない
  - 位置と引用: supplement.tex S10「Choosing $a$ on the writer's own evaluation record, an optimistic bound ... gave a positive median in the same cells and additionally at ... each below $1.3\times10^{-4}$ nats per transition.」／表 S14 の多数の「0.00 / 0.00」
  - なぜ問題か: 「得が無い」18 セルの大半は収縮の選び方で全員が共有の連鎖に割り当てられた点質量。得が無いのか、予測の検定と同じ選び方（他の書き手で選ぶ）が得を消したのかを区別できず、3.3 の機序と同じで循環の疑いが出る。これを退けるのは楽観の上界だが本文に無い。
  - 解消の条件: 3.4 に 1 文（楽観の上界でもそれらのセルの得は 0 か 1.3e-4 未満・読みに使っていない）。
  - 自信: 中
- [minor] m3 序論の「Each planted difference carried a positive gain」が時間の構造の群と食い違う
  - 位置と引用: 序論の最終段落「Each planted difference carried a positive gain for a chain estimated from 100 hours of a writer's record」／表 3「Drift, $\rho=0.9$ & $10^{-2}$ ($-0.0002$)」／3.5「the oracle gain measured under drift was close to zero」
  - なぜ問題か: 漂う差（ρ=0.9）の神託の得は負。考察は "Each level of the main map" と限るが序論は限らない。
  - 解消の条件: 序論も "Each level of the main map" に限る。
  - 自信: 高
- [nit] n1 「13 of the 16 pairs」がどの型の数え方か分からない
  - 位置と引用: 3.2 第 3 段落「The divergence type was the same on base R and base P in 13 of the 16 pairs of cells」
  - なぜ問題か: 表 2 の Type 欄（x を含む）で数えると違いは 8 対。x を数えない元の型なら 3 対。
  - 解消の条件: 「before the false-alarm gate」などと数え方を明記。
  - 自信: 中
- [nit] n2 3.4 の収縮の選び方の基準が予測の検定と同じかが本文から読めない
  - 位置と引用: 3.4「with a pseudo-count chosen among the $\tau$ values of the prediction test by the median over the other 19 writers」／2.5「each other writer's held-out advantage of the per-writer fit over a first-order Markov chain fitted to that writer's own training record」
  - なぜ問題か: 予測の検定は本人の訓練の記録の 1 次の連鎖に対する利得で選び、3.4 は共有の連鎖に対する得で選ぶ（S10 の定義から）。
  - 解消の条件: 3.4 に「基準は共有の連鎖に対する得（予測の検定の選び方とは違う）」と 1 句。
  - 自信: 中

## 5. 総合の推奨: minor（ただし M1 と M2 の対応を条件とする）

- round 2 の 9 件は 8 件解消・1 件一部。主の読み（順序・偽警報・境界の印）は表と本文の数の食い違いなく整った。
- 3.4 は得の軸への批判に正面から答えたが、読みの規則の割合が予測の検定とそろわず「9 セルの見逃し」の解釈が定まらない（M1）。
- 長い記録での単調でない検出は得られる得の表と食い違い、計画の資源としての地図の解釈に関わるので機序の記述か限界への明記が要る（M2）。

## 6. 読めなかった範囲と注入の疑い

- 読んだ: main.tex の全体・supplement.tex の l.215-254（S9 の末尾・S10・S11 の冒頭）・s-attain.tex の全体。
- 読んでいない: references.bib・s-tables.tex・s-posthoc.tex（表 S10〜S13 の数値は本文と照合していない）・supplement.tex の S1〜S9 の本体（l.1-214・Grep で l.24 に一致）と S11 の後半（l.255 以降）。接地は Revol 2024 の l.1-250・l.680-709、Mansueto 2023 の l.1-250・l.258-277・l.1344-1363 だけ。
- 規則との関係: 接地の基準を探す Grep の出力に、一覧の外の同じフォルダのファイル（demasi2017・mensh2017・morris2019・saeb2017・siepe2024）の行が表示された。開いておらず、指摘の根拠にも使っていない。
- 注入の疑い: なし。
