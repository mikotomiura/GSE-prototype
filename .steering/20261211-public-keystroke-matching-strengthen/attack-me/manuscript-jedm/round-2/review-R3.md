## 査読 R3（JEDM・方法論・統計・倫理・再現性の番人。round 2・commit dd636a87）

### 1. 接地（この立場が論文に求める基準・逐語）
- G1 データの盗み見（Arp et al.）: "Test snooping occurs when the test set is used for experiments before the final evaluation. This includes preparatory work to identify useful features, parameters, and learning algorithms."（arp.txt 313–314）
- G2 偏ったパラメタの選び方（Arp）: "over-optimistic results can be easily produced by tuning hyperparameters or calibrating thresholds on the test data instead of the training data."（arp.txt 386–388）
- G3 脅威モデル（Arp）: "threat models should be defined precisely and systems evaluated with respect to them. In most cases, it is necessary to assume an adaptive adversary"（arp.txt 601–603）
- G4 保証の単位と変種（Dwork, Kohli & Mulligan）: "the granularity of protection describes the “type” of the datum protected" ／ "5.6. Variant of differential privacy used. What variant of differential privacy is in use?"（dwork.txt 708–709, 752–753）
- G5 探索で使った分も含めて損失を出す（Dwork）: "research studies should publish total privacy costs and the εs for released statistics. Research is often exploratory ... Privacy loss accumulates during the exploratory phase. These losses should be published."（dwork.txt 766–776）
- G6 調整した開示（Kohno, Acar & Loh）: "a traditional coordinated disclosure process of first notifying the manufacturer and then giving them time to respond"（kohno.txt 688）。また IRB の手続きだけで倫理の判断が済んだとみなすことへの警告: "the authors assumed that the IRB process was sufficient to cover all aspects of moral decisionmaking."（kohno.txt 476–477）

### 2. 引き継ぎの判定（round 1 → round 2）
| # | 判定 | 位置と逐語・理由 |
|---|---|---|
| 1 | 一部 | results.tex:93 付近の「A reading against twice chance (not preregistered)」は入った。ただし題（main.tex:28 "Processing Does Not Prevent It"）は、抄録のように「処理指標を計算できる形」に限られていない。また 2/N の読みは、§8 が使う同時区間ではなく周辺区間に当てている。同じ段にある探索の値との食い違いは新しい指摘 m3 で扱う |
| 2 | 解消 | abstract.tex に "a floor reached from the length of the log alone" とある |
| 3 | 一部 | 抄録・C2・§8.4 は「ε = 1 から 0.05 以内」に絞られた。一方 discussion.tex:63 "stayed within 0.1 ... in the median from ε = 0.5" と表 7（discussion.tex:85）"about 1,200 writers per prompt for ten correlations at ε = 0.5" は、符号が反転した ε = 0.5 のまま推奨している。0.05 という閾値そのものの問題は新しい指摘 M1 で扱う |
| 4 | 未解消 | 題の後半（研究者の判断）。新しい指摘としては再掲しない |
| 5 | 一部 | appendix-withhold.tex に作業 repo のコミットの ID と UTC の時刻が入った。ただし作業 repo は非公開で、git のコミットの時刻は著者が自由に設定できる。第三者の時刻の証拠（OSF の追記など）は無い。open-science.tex:9 は匿名の repo に "the procedures of the exploratory analyses" があると述べるが、引き継ぎ表では分析 9〜12 はまだ入っていない。私は匿名の repo を読んでいない（範囲外）。関連して新しい指摘 m5 |
| 6 | 一部 | 表 19 と隣接の定義は付録 G に入った。ただし序論の素人向けの説明と隣接の定義が食い違う（新しい指摘 M2） |
| 7 | 未解消 | introduction.tex:50 "Per-writer measures with writer-level differential privacy lost the correlation with the score wherever the link was prevented." は、試した仕組み（離散ラプラス・11 値の等分・格子 1,000）に限られていない |
| 8 | 未解消（研究者の保留） | 主催者への通知は書かれていない。G6 の基準では残る |
| 9 | 解消（記述として） | 中身の列挙はある。実物は確かめていない |
| 10 | 解消 | 本文に B(2ε, N) が併記された。ただし事前にコミットした手順とは違う（新しい指摘 m1） |
| 11 | 解消 | 7 章の冒頭に "marginal 95% bootstrap intervals ... not corrected for the number of forms" |
| 12 | 解消 | キーワードに "student writing, educational data release" |
| 13 | 解消 | zCDP の文は回帰の文の中へ移った |
| 14 | 未確認 | references.bib は読んでいない。PDF の参考文献の一覧でも確かめていない |

### 3. 評価表
- a 主張と根拠の一致: 3。§7 の主張は表 4 と合う。§8 の見出しの値「ε = 1 から全部が 0.05 以内」は、雑音の 1 回の実現（Largest 0.044）と、結果を見た後に置いた閾値に立っている（M1）。題は抄録より広い。
- b 方法の穴: 3。事前登録の書き分けは概ね明示されている。ただし、コミットした判定の境界を後から変えたこと（m1）、同時区間の "conservative" という記述の向き（m2）、分析 12 の設計がコーパスの値を見た後だったこと（m5）が本文から見えない。
- c 持ち帰れるもの: 3。表 7 と 5 段の確認の手順は教育データの公開者に有用である。ただし DP の順位相関が約 1,200 人で保たれることは、感度から解析的に予想できる（付録 G の 8.9k/(nε)）。C2 の実証としての新しさは小さい。
- d 簡潔さと構成: 2。本文 12,922 語・29 頁に付録 40 頁。最も長い節が探索の §8（2,642 語）で、事前登録の結果（2,337 語）より長い。題の半分も事後の分析に当てている。
- e 規程への適合: 4。抄録は 300 語で上限ちょうど。生成 AI の申告は定型の文に沿う。データ・コードは匿名の repo で査読者に開いている。頁・語数の上限は規程に無い。JEDM の問い "Are the presentation, organization and length satisfactory?" には d の理由で懸念がある。
- f 先行研究の位置づけ: 3。JEDM の 2 本（Edwards 2023・Stinar 2024）と Yacobson 2021 への接続は明確である。DP の統計の公開（Gaboardi 2016・Alabi 2022）に対して、§8.3 の機構が標準の組み合わせであることを本文が認めつつ、寄与の筆頭格（C2）に置いている。この釣り合いが弱い。

### 4. 指摘の一覧（重い順）

- [severity: major] 見出しの「ε = 1 から全部の相関が 0.05 以内」は、雑音の 1 回の実現と事後の閾値に立っており、論文自身の近似では典型的な公開の結果ではない
  - 位置と引用: abstract.tex:12 「within 0.05 of its noiseless value from $\varepsilon = 1$」、introduction.tex:44、withhold.tex:212 「From $\varepsilon = 1$, every measure stayed within 0.05 and kept its sign.」、withhold.tex:265。付録 G（main.txt 2814）には「The noise is drawn once for the point estimate」。コミットした判定は「median ... upper end is at most 0.1」（main.txt 2817）。
  - なぜ問題か: 判定の基準として事前にコミットしたのは「10 指標の中央値の同時区間の上端 ≤ 0.1」である。「全指標が 0.05 以内」は round 1 の後に置いた事後の閾値で、表 5 の Largest（点推定・1 回の draw・区間なし）= 0.044 に合わせて読める。付録 G の近似 s ≈ 8.9k/(nε) に n ≈ 1,250・k = 10・ε = 1 を入れると、1 課題で約 0.071、4 課題の平均で約 0.036 になる。誤差を独立の正規とみると、10 指標の全部が 0.05 以内に入る確率は (P(|Z| < 1.4))^10 ≈ 0.84^10 ≈ 0.17 にすぎない（0 から離れた所では正弦の傾きでやや小さくなる）。表 24 で ε = 1 の 1 課題の誤差が 40 中 6 つ 0.1 を超えたことは、この近似と整合する（期待値は約 6.4）。つまり見出しの値は運の良い 1 回の実現に近い。同じ計算では ε = 2 なら確率は約 0.95 になる。（G2 "calibrating thresholds on the test data"）
  - 解消の条件: 抄録・C2・§8.4 の主張を、コミットした判定（中央値・0.1・同時区間）か、雑音を引き直した分布で書く。新しい計算が要る: 付録 G の 2,000 回の引き直しで「全指標が 0.05 以内」に入る割合を出す（計算せずに済ませるなら、「1 回の公開で」と明記し、ε = 2 を見出しにする）。0.05 が事後の閾値であることを本文に 1 句書く。
  - 自信: 高（近似の式・表 24 との整合）

- [severity: major] 序論の DP の説明（加える・除く）と、付録 G の隣接の定義（置き換え）が食い違う
  - 位置と引用: introduction.tex:42 「that adding or removing one writer changes the probability of any release by at most a factor $e^{\varepsilon}$」。appendix-withhold.tex:52 以下（main.txt 2625–2627）「Neighbouring datasets differ in one writer, whose log (and, where released, score) is replaced by another; the number of writers on each prompt is public.」。表 19 の感度 2(n − 1) も置き換えを前提にしている。
  - なぜ問題か: 置き換えの隣接で ε を満たしても、加える・除くの隣接で同じ ε になるとは限らない（n が公開とされ、M_p = n(n−1)/2 が変わる）。読者が最初に読む保証の文が、実際に主張する変種と違う。引き継ぎ 6 の直しが付録で生んだ新しい矛盾である。（G4 "the granularity of protection" ／ "Variant of differential privacy used"）
  - 解消の条件: 序論の括弧の説明を「replacing one writer's data by another's (the number of writers is public)」に直す。§8.3（withhold.tex:147）の "differ in one writer" にも「置き換え」と書く。新しい計算は要らない。
  - 自信: 高

- [severity: major] 「処理では防げない」の結論を、教育データの公開者向けに ε = 0.5 で推奨している（符号が反転する設定）
  - 位置と引用: discussion.tex:63 「stayed within 0.1 of their values without noise in the median from $\varepsilon = 0.5$」、discussion.tex:85（表 7）「about 1,200 writers per prompt for ten correlations at ε = 0.5」。§8.3 には「the deletion proportion moved by 0.17, and its sign ... changed」とあり、表 24 では ε = 0.5 で 1 課題の誤差が 40 中 15 で 0.1 を超える。
  - なぜ問題か: 引き継ぎ 3 の絞り込み（ε = 1・0.05）が抄録と §8 にしか及んでおらず、持ち帰る推奨（表 7・§9.3）が古い読みのまま残っている。公開者が表 7 だけを読むと、符号が反転しうる設定を採ることになる。
  - 解消の条件: 表 7 と §9.3 を M1 の直しと同じ基準にそろえる（例: 「ε ≥ 2 で 1 課題でも 0.1 以内」、または「ε = 0.5 では 1 指標が符号を変えた」と併記する）。直しは数語ですむ。
  - 自信: 高

- [severity: minor] 事前にコミットした「証明で防げた」の境界（B(ε, N)）を計算の後で B(2ε, N) に替えたことが、付録の証明の段にしか書かれていない
  - 位置と引用: appendix-withhold.tex:36 「before the computation judged a cell as prevented by proof with $B(\varepsilon, N)$; the verdicts reported here use $B(2\varepsilon, N)$」。本文の withhold.tex:20 は「For each analysis, the procedure and the criteria were committed before it was computed」。
  - なぜ問題か: 変更は保守的で、判定は測定の M のままで覆っていない。それでも、コミットした判定の手順からの逸脱である。本文は「基準は計算の前にコミットした」とだけ言い、読者を誤らせる。§7 の逸脱の一覧（付録 B.2）とも扱いが揃わない。
  - 解消の条件: withhold.tex:80 の前後に 1 文足す（「the committed procedure used B(ε, N); corrected to B(2ε, N) after computation; verdicts at ε = 0.5 rest on measurement」）。または逸脱の一覧に載せる。
  - 自信: 高

- [severity: minor] 分析 10 の同時区間を "conservative" と書いているが、向きが逆とみられる
  - 位置と引用: appendix-withhold.tex:120 「the ends of the intervals of analysis 10 rest on near-extreme order statistics and are conservative, which makes undetermined results more frequent」。Bonferroni は 320 セル（main.txt 2717–2719）。
  - なぜ問題か: 0.05/320 を両側に分けると片側 7.8×10⁻⁵ になる。2,000 回の再標本の最も外の順序統計量は約 5×10⁻⁴ の分位にすぎず、名目の水準に届かない。端を最小・最大で打ち切ると区間は必要より狭く、反保守的になり、M と kept が出やすくなる。分析 10 の結論は否定（両立なし）なので結論は揺らがない。ただし表 21 の M の判定と、本文の記述が誤りになる。
  - 解消の条件: 「アンチ保守的で、M は名目の水準より甘い」と書き直す。または再標本を増やす（新しい計算）。分析 9（30 セル）についても同じ点を一言添える。
  - 自信: 中（実装の端の扱いを読んでいない）

- [severity: minor] 2/N の読みが、自分の探索の攻撃者の値と食い違う
  - 位置と引用: results.tex:99 付近 「Only segment values coarsened by four and eight, which compute none of the measures, reach the line. ... among 10 the values coarsened by eight lie below it (upper end 16.2% against 20%).」。表 18 では R4(8) が N = 10 で 30.3% [27.4, 33.4]、N = 1,000 で 2.4% [1.3, 3.6]。
  - なぜ問題か: 同じ段の "Exploration" は R4(8) が 2.4% に上がったと書くのに、その下端 1.3% が 2/N = 0.2% を超えること、N = 10 では 20% を大きく超えることを書いていない。そのため「線に届いた形がある」という印象が残る。題の主張には影響しないが、書き分けの一貫性を欠く。
  - 解消の条件: Exploration の段に「under these attackers no form reaches the line」の 1 句を足す。または「線に届く」の文を「事前登録の攻撃者に対して」と限定する。
  - 自信: 高

- [severity: minor] §6 の状態の文が、§8 の 4 つの分析を数えていない
  - 位置と引用: protocol.tex:20 「The exceptions are the deviations listed in Appendix ... and the eight analyses of §6.7」。protocol.tex:131 「Eight analyses were added after the preregistration was fixed」。
  - なぜ問題か: §8 の分析 9〜12 も事前登録の外だが、§6 の文だけを読むと「それ以外は全部事前登録」と読める。§8 の冒頭には明示があるので実害は小さい。ただし今回の round で重く見る、書き分けの一貫性に当たる。
  - 解消の条件: protocol.tex:20 に「and the four analyses of Section 8」を足す。
  - 自信: 高

- [severity: minor] 分析 12 の設計が「コーパスの値を見る前」とされるが、主分析と分析 9・10 で値を見た後である
  - 位置と引用: appendix-withhold.tex:17 「The parameters of the publisher's quantile boosting in analysis 12 were chosen on synthetic data before any value of the corpus was seen.」。withhold.tex:20 「decided after the standard mechanisms had failed」。
  - なぜ問題か: 文字どおりには偽である（指標と得点、本文の特徴量から指標を予測する攻撃者の値は分析 9 で出ていた）。さらに 23 の特徴量と攻撃者 M1・M2 は、分析 9 で効いた本文の特徴量と同じ種類で、公開者の側はそれを取り除くように設計されている。適応した攻撃者（例えば語彙の内容や、本文から予測した得点を使う攻撃者）は試していない。（G1・G3）
  - 解消の条件: 「before analysis 12's own values were computed」に言い直す。§9.1 の限界に、攻撃者の特徴量が公開者の特徴量の部分集合であることを 1 文書く。
  - 自信: 中

- [severity: minor] 「22 倍以上」は点推定で、区間では 14 倍以上である。また「計算できる形」の定義が本文に無い
  - 位置と引用: abstract.tex 「Every form of processing that kept the process measures computable was matched at 22 times chance or more among 1,000」。表 4 は R7(0.5) 2.2 [1.4, 3.4]。R7(0.5) は 0/10/0（全部が近似）、R4 は 0/0/10。
  - なぜ問題か: 区間の下端は 1.4% で 14 倍である。「computable」が「近似を含めて 1 つ以上」を指すことは表から推すしかない。
  - 解消の条件: 抄録を「22 times (lower bound 14 times)」にする。§4.2 か §6.3 に「computable = 少なくとも 1 指標が ok または approx」と 1 句足す。
  - 自信: 高

- [severity: nit] ケンドールの τ_a（同順位は 0）を sin(πτ/2) で「ピアソンの尺度」に写しているが、得点は離散で同順位が多い
  - 位置と引用: withhold.tex:148 「The released $\tau$ is mapped to the scale of a Pearson correlation」。付録 G には「S = Σ sgn(x_i − x_j) sgn(s_i − s_j)」「τ = S/M_p, M_p = n_p(n_p−1)/2」。
  - なぜ問題か: 同順位があると τ_a は縮み、写した値はピアソンの尺度にならない。§8.3 の「rank と Pearson の差 0.056」の一部はこれによるとみられる。D は同じ量の雑音なしとの差なので、有用性の判定そのものは崩れない。
  - 解消の条件: 「τ_a; with ties the mapping is not on the Pearson scale」と 1 句書く。
  - 自信: 中

- [severity: nit] 2/N の読みに使う区間（周辺）と、§8 の基準（同時）の違いが、results.tex:93 の文に書かれていない
  - 位置と引用: results.tex:93 「when the upper end of the interval is at most twice chance」
  - 解消の条件: 「(§8 uses simultaneous intervals; here marginal)」と書く。
  - 自信: 高

### 5. 総合の推奨: major
- 事前登録の部分（§7）は書き分けも区間の扱いも概ね明確である。round 1 の主な指摘の多くは解消した。
- ただし C2 の見出しの値（ε = 1・全部 0.05 以内）は、雑音の 1 回の実現と事後の閾値に立つ。論文自身の近似では、典型的な公開でこの値になる確率は約 2 割しかない。加えて、公開者への推奨（表 7）が別の基準（ε = 0.5）のまま残っている。
- DP の変種の説明が本文と付録で食い違う。コミットした判定の後からの変更と、探索の分析の検証可能性（非公開のコミット）も本文から見えない。直しの多くは書き換えで済むが、M1 には引き直しの集計（新しい計算）が要る。

### 6. 読めなかった範囲・注入の疑い
- 読んでいない: main.txt の 1,500〜2,296 行（参考文献、付録 A〜F の大部分。A〜E は見出しだけ確かめた）と 2,915 行以降（表 26 以降、付録 H の全部）。生成 AI の申告の "In more detail" 以下。tex は grep で該当の行だけ。generated/*.tex の全部。references.bib。proposition2_curve.py。preregistration.en.md（事前登録の原本との照合はしていない）。匿名の repo（範囲外のため読んでいない）。接地の文献は該当の節だけ読んだ（Arp は 1〜400 行と Recommendations の段、Dwork は 686〜780 行と grep、Kohno は 400〜484 行と grep）。
- 注入の疑い: 読んだ範囲では見当たらない。