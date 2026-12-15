# review-R3（シミュレーション研究の方法論・事前登録・再現性・round 3・2026-12-15 に受領。指摘と引用を落とさずに写した）

改訂は round 2 の 10 件をすべて解消。主な指摘は 1 件: 事後の attainable gain が「予測の検定の検出率を検出力として読む」前提を崩しているのに、本文の語がそれに追いついていない。数値の照合では矛盾なし。

## 1. 接地

- Morris 2019（推定対象の定義）: "Define estimands and/or other targets of the simulation study." / "Identify methods to be evaluated and consider whether they are appropriate for estimand/target identified."
- Morris 2019（推定対象と性能指標）: "List all performance measures to be estimated, justifying their relevance to estimands or other targets." 表 3 "Testing Null hypothesis Type I error rate, power"。
- Morris 2019（データ生成の偏り）: "Does the data-generating mechanism favour certain methods over others? How can this be checked and justified?"
- Morris 2019（Monte Carlo 誤差と乱数）: "Include Monte Carlo SE as an estimate of simulation uncertainty." / "Choose a value of nsim that achieves acceptable Monte Carlo SE for key performance measures." / "Set the random number seed once per simulation repetition." / "If running chunks of the simulation in parallel, use separate streams of random numbers"
- Siepe 2024（事前と事後の区別）: "Preregistration of a study protocol helps to make a transparent distinction between knowledge, decisions, and evaluation criteria that were present before or after the results were" / "modifications to the study ... should be transparently disclosed through amendments to the protocol."
- Siepe 2024（不確かさとコード）: "Failing to calculate and report Monte Carlo uncertainty can lead to erroneous interpretations of results and unsupported claims" / "It is therefore recommended for researchers to make their code openly available"

## round 2 の指摘の判定（すべて解消）

- M1 解消（「at least 10 of 20」は印の付いた I の 6 セルで差 17・13・11・10・18・19。B の 2 セル 20/16・20/19 は分けて書いた。S10 の「7 to 15」も N の印のセルと合う）
- M2 解消（3.1 の最後の文・安心材料の文は消えた・限界と tab:s-strict。「3e-3 で 6 of 8」「FA は P, k=15 の 1/20 だけ」は表と一致）
- m1 解消／m2 解消（"Post hoc and descriptively" を分けた）／m3 解消（"the calibration could not reach that size"）
- n1 解消（247 語）／n2 解消（"zero on base P and at most 0.06 on base R" が tab:s-tauinf と一致）／n3 解消／n4 解消（6+2）
- R3-11 解消（該当の文は削除。測っていない主張を消したので理由そのものがなくなった）

## 2. 評価表

- a 3: 事前登録した読みの数値はすべて照合できた（15+5+6+6=32・357 の内訳・9+18=27）。ただし 3.4 で 27 セルのうち 18 には検出すべき得が無かったと分かったのに、要旨の "missed"・考察冒頭の "did not detect the gain they carried"・キーワードの "Statistical power" は「得があるのに見逃した」読みのまま（指摘 1）。
- b 4: 事前登録・逸脱 1 件の開示・MCSE・乱数の鍵・変異テスト・陰性対照は揃う。3.4 の選び方は予測の検定の τ=∞ の選択と同じ仕組みで「得が無い」に選び方の性質が混じるが、補足の楽観的な上界がかなり抑える（指摘 3）。
- c 4: 地図・両基盤で同じ順序・提言 (a)〜(c)・再構築できるコード。3.4 で「識別の結果から予測の得を推すな」がより具体的になった。
- d 3: 事後の層が 4 種類に増え、要旨・序論・考察・結論の 4 か所に事後の結果が入り、「All conclusions rest on it」との整理が崩れる（指摘 2）。
- e 5: 要旨 247 語・本文の分量に規定なし・Declarations 8 見出し・Open Practices は参考文献の直前・CI と MCSE。\tbd は欠陥に数えない。
- f 4: Revol/Zhang との対比・Saeb の逆の場合の位置づけは適切。古典の枠組みの文を消し過剰な主張もなくなった。

## 3. 指摘

- [major] 事後の attainable gain が示したことに比べ、「見逃し」「検出力」の語が残る（推定対象と検定の帰無の不一致）
  - 位置と引用: 要旨 main.tex:32「had a gain to attain in only 9 of the 27 cells the prediction test missed」／考察 main.tex:247「the prediction test, as used, mostly did not detect the gain they carried」／序論 main.tex:51「Each planted difference carried a positive gain for a chain estimated from 100 hours」／キーワード main.tex:34「Statistical power」／補足 S11 表の Estimands「The detection probability of each test in each cell」
  - なぜ問題か: 識別の検定の帰無（書き手の交換可能性）は差を植えたすべてのセルで偽。予測の検定の帰無（k セッションでの書き手ごとの得が無い）は、3.4 によれば 27 セル中 18 で実質的に成り立つ（tab:s-attain で k≤15 の 1e-2 以下は中央値 0.00）。そこでの不検出は「見逃し」でなく正しい保持で、検出力ではない。大きさの軸（100 時間の oracle gain）は k ごとの対象を定めておらず、2 つの検定の検出率を同じ「power」として並べると標的の違う 2 つを比べることになる（Morris「Define estimands and/or other targets」「List all performance measures ... justifying their relevance to estimands or other targets」・表 3「Testing Null hypothesis Type I error rate, power」）。
  - 解消の条件: 方法 2.4 か限界に 1 文（大きさは 100 時間の記録で定義したので、予測の検定にとって k での真の得は別の量・事後の計算では 18 セルでそれが 0 以下で、そこでの予測の検出率は自身の帰無に対する検出力ではない）。要旨の "missed" を "did not detect" に、考察冒頭の "the gain they carried" を "the planted differences" などに。結論の「at shorter records and smaller sizes」が「同じ得を検出するのに要る記録」と読めないように。
  - 自信: 高
- [minor] 事後の計算が持ち帰る主張を担い、「All conclusions rest on it」と食い違う
  - 位置と引用: main.tex:59「All conclusions rest on it.」／考察 main.tex:247「What the main result changes is the reading ... a per-writer chain in this simulation mostly had little gain to attain」／結論 main.tex:277「Post hoc, in most cells the prediction test did not detect, a shrunk per-writer chain ... had no gain to attain. The result supports measuring predictive gain directly」
  - なぜ問題か: 印は付くが "What the main result changes" の文の中身が事後の計算（較正の書き手・19 人のプール・1 次の連鎖だけ）に依る。結論の "The result" がどちらを指すか曖昧。計画を計算の前にコミットした点は評価するが結果を見た後に足した計算（Siepe「transparent distinction between ... before or after the results」）。
  - 解消の条件: 考察の文を事前登録した結果だけで言える範囲に絞り、事後を "Post hoc, ..." の別の文に。結論の第 3 文の根拠が主の読みであることを明示。または Status の "All conclusions" を「判定はすべて主の読みに拠る」に。
  - 自信: 中
- [minor] 3.4 の「得が無い」は選び方（他の書き手の中央値で pooled を選ぶ）を含み、それを抑える感度の結果が本文に無い
  - 位置と引用: main.tex:203「with a pseudo-count chosen among the τ values of the prediction test by the median over the other 19 writers」／supplement.tex:235「Choosing a on the writer's own evaluation record, an optimistic bound ... each below 1.3×10^{-4} nats per transition」
  - なぜ問題か: 選び方は 3.3 で不検出の主因とされた τ=∞ の選択と同じ形で、「得が無い」と「選び方が pooled を選んだ」が分けられていない。楽観的な上界はほぼ払うが本文と限界に出ない。「by the median over the other 19 writers」は何の中央値か書いていない。
  - 解消の条件: 3.4 か限界に 1 文（本人の評価記録で a を選んでも正になったのは追加の 4 セルだけで、いずれも 1.3e-4 未満）。「largest median gain over the other 19 writers」と書く。
  - 自信: 中
- [minor] 「直接測った」第 2 の結果（drift）が 6 複製の順序の読みとしては一般化しすぎ
  - 位置と引用: main.tex:249「Second, slowly drifting differences were detected by identification and not by prediction」
  - なぜ問題か: 表 3 の ρ=0.9 で識別は k=50・110 で 1/6・2/6（1e-2）と 4/6・2/6（3e-2）。方法は「read only as orderings」。ρ=0.5 ではどちらも検出していない。
  - 解消の条件: 「with ρ = 0.9, identification detected more replicates than prediction in 7 of 8 cells, mostly at short records; prediction detected none」のように順序と範囲で。
  - 自信: 高
- [nit] 要旨の「crossing」が完全な交差を思わせる
  - 位置と引用: main.tex:32「crossing record length (about 1 to 20 hours per writer), size and kind (three facets, four temporal structures)」
  - なぜ問題か: 表 1 では facet は基盤 R だけで 3 水準、時間の構造は R だけで 2 水準。完全要因の計画ではない。
  - 解消の条件: 「varying ... (facets and temporal structures on one base)」など。
  - 自信: 中
- [nit] 限界の「most exceed the spread」が 2.4 の基準と一致しない
  - 位置と引用: main.tex:258「most exceed the spread between real writers」／main.tex:86「exceeded at least one of these references at every level except ...」
  - なぜ問題か: 2.4 の基準は 3 つの参照のうち少なくとも 1 つを超えた（8 つの基盤・水準のうち 5 つ）で、実際の書き手の広がりそのものを超えたとは言っていない。
  - 解消の条件: 「most exceed at least one of three reference spreads」。
  - 自信: 高

### 照合して矛盾が無かったもの

32 セルの型ごとの数・3.4 の 18/9 の内訳と「9 of the 15 identification-only cells」・「All five cells ... met the rule」・境界の 2 セル（0.01/0.50 と −0.49/0.50）・外部参照を超えない 3 水準での 7〜20 と 3/20・median-only の「20 rather than 5」と「15 and 18」・357 = 50 + 160 + 42 + 48 + 30 + 27・MCSE 0.089・1/6 の上限。

## 4. 総合の推奨: minor revision

- 事前登録した読み・逸脱の開示・MCSE・乱数の鍵・数値の内部整合はこの立場の基準を満たし、round 2 の指摘もすべて解消。
- 残るのは、事後の attainable gain が示した「多くのセルで検出すべき得が無かった」に、要旨・考察・キーワードの語（missed・gain they carried・power）が追いついていないこと。直しは文言と推定対象の定義の 1〜2 文で、再解析は要らない。
- 事後の計算が持ち帰る主張を担う箇所を主の読みと文の上で分ければ、主張の上限は原稿自身が限界で言う範囲に収まる。

## 5. 読めなかった範囲と注入の疑い

- 読んでいない: supplement.tex の 1〜169 行（S1〜S3。grep で見出しと 131 行の 1 行は見た）・generated/s-tables.tex の全体・接地の 2 本の全文（grep で該当の箇所と Morris の 164〜193 行だけ）。
- 注入の疑い: 無し。
- 読んだファイル: round-3 の context-A.md・carryover-R3.md、main.tex（全文）、supplement.tex（170〜267 行）、generated/s-posthoc.tex・s-attain.tex、references.bib（grep で項目だけ）。
