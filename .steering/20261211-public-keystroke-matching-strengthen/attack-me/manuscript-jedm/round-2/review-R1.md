# 査読 R1（round 2）: 再識別・結び付けの攻撃の評価の専門家の立場（JEDM）

対象: commit dd636a87 の `manuscript-jedm/`。主に main.txt（PDF のテキスト・1〜29 頁）で読み、位置は main.txt の行（L）と tex のファイルの行で示す。

## 1. 接地（この立場が論文に求める基準）

- **G1 補助情報は不正確でありうる**（Narayanan & Shmatikov, narayanan.txt L13）: "robust to perturbation in the data and tolerate some mistakes in the adversary's background knowledge." 求めること: 攻撃者が持つ本文が正確だという前提の向きを示すこと。
- **G2 守りを、決め打ちの準識別子に頼らせない**（同 L82）: "it is impossible to tell in advance which attributes might be available to the adversary"
- **G3 開いた世界では、照合が当たったかを知る手段（神託）が攻撃者に無い**（同 L215–216）: "in the real world, the adversary may not have an oracle telling him whether de-anonymization succeeded"
- **G4 記録ごとの最悪の場合を見る**（Stadler et al., stadler.txt L295–297, L316–319）: "A good anonymisation mechanism should result in a high privacy gain for all records in the population and under any potential privacy adversary." / "outliers or members of minorities largely remain vulnerable. Our framework allows to assess privacy risks both at an aggregate population-level and on a per-record basis."
- **G5 ランダムな公開物の有用性は、ばらつきを含めて示す**（同 L42–45）: "the privacy-utility tradeoff of synthetic data publishing is hard to predict ... synthetic data leads to a highly variable privacy gain and unpredictable utility loss."
- **G6 照合の一つ一つが正しい確からしさを示す**（Rocher et al., rocher.txt L114–116, L129–131）: "the likelihood of a specific individual to have been correctly re-identified can be estimated with high accuracy even when the anonymized dataset is heavily incomplete" / "Our results reject the claims that ... sampling or releasing partial datasets provide plausible deniability."

## 0. round 1 の指摘（carryover）の判定

| # | 判定 | 根拠（位置と逐語） |
|---|---|---|
| 1 | 解消 | L958–960「When the other candidates' writers are in the same release, as in this study, two candidates differ in the data of two writers, the ratio is at most e2ε and the bound is B(2ε, N)」。appendix-withhold.tex L33–37 では、事前に固定した判定（B(ε,N)）からの変更も明記している。数値（2.32×・2.71×・ε≈0.35）も検算して合う。 |
| 2 | 一部 | 主張は「4 課題の平均」に揃い、課題ごとの誤差も本文に入った（L1147–1149「6 of the 40 correlations ... moved by more than 0.1」）。ただし直しの結果、見出しの主張が雑音を 1 回だけ引いた結果に立つようになった（下の新 M1）。 |
| 3 | 解消 | L791–802「A reading against twice chance (not preregistered)」の段。抄録 L17「a floor reached from the length of the log alone」。 |
| 4 | 未解消 | 記録ごとの最悪の場合は、本文では L291「the accuracy is an average that can understate the risk for the writers matched most easily」の定性的な 1 文だけ。付録の explore-tail.tex L30 では、下限とした半分の抑制（R7(0.5)）・N=1,000 で 99 パーセンタイルの書き手が 100 [40.1, 100]%、毎回単独で当てられた書き手が 1.6%（平均は 2.2%）。床とした形でも一部の書き手は毎回結び付くのに、本文からは辿れない（G4）。開いた世界の面積は §7.4（L907–909）に数値が入ったので、この半分は解消。 |
| 5 | 解消 | L1225–1226「We did not consider a holder whose copy of a text differs from the final text of the log」。 |
| 6 | 解消 | L1167「no link was detected by the attackers tried, which is not a guarantee」。 |
| 7 | 解消 | L1089–1091「its ε is that of a single release; ... Table 19 in Appendix G lists the sensitivity, share and total」。 |
| 8 | 解消 | C1→C2→C3 の順（L66–95）。探索の地位は §6 の冒頭（L549–554）と §8 の冒頭（L939–943）に書いてある。 |
| 9 | 解消（d の評価は別） | 本文は 12,922 語。移した先は本文から参照されている。 |
| 10 | 解消 | L799「we did not examine why」。 |
| 11 | 解消（読んだ範囲で誤植は見当たらない） | — |

## 2. 評価表

- **a 主張と根拠の一致: 3**。限定はおおむね丁寧（L22–23「floors set by fixed attackers, not the risk of a real release」）。ただし C2 の見出しの「every correlation ... within 0.05 from ε = 1」は、雑音を 1 回だけ引いた結果である（M1）。抄録の「Every form of processing」は、試した形に限らない言い方になっている（m3）。
- **b 方法の穴: 3**。脅威モデルと偏りの向きの節（§3.5）は優れている。一方で、記録ごとの最悪の場合が本文の量になっていない（carryover 4）。差分プライバシーの隣接の定義が序論と付録で違う（m1）。「lost」の判定が補正の推定量の取り方に依存する（m4）。
- **c 持ち帰れるもの: 4**。表 7 と 5 段の確認の手順（L1318–1327）は、公開する側が実際に使える。
- **d 簡潔さと構成: 3**。本文 12,922 語・抄録は上限ちょうどの 300 語。§8 だけで 2,642 語あり、否定や限定の語を 2 つ以上含む文が 63。読者（EDM の研究者）には密度が高い。
- **e 規程への適合: 4**。抄録 300 語は雛形の 100〜300 語に入る（上限ちょうど）。生成 AI の申告の節は参考文献の前にある。本文の長さの上限は規程に無い。
- **f 先行研究の位置づけ: 4**。Narayanan・Rocher・Stadler・Hanisch・Yacobson・Stinar を正しく置いている。集計値の公開を差分プライバシーで行う系譜（Gaboardi・Alabi）も挙げている。

## 3. 指摘の一覧

**[major] M1 C2 の見出し「ε=1 から全指標 0.05 以内」は、雑音を 1 回引いた結果で、仕組みの性質として示されていない**
- 位置と引用: abstract.tex L12「kept every correlation, averaged over four prompts, within 0.05 of its noiseless value from ε = 1」。introduction.tex L44、withhold.tex L212「From ε = 1, every measure stayed within 0.05 and kept its sign」、withhold.tex L265、結論 L1349–1350。手順は appendix-withhold.tex L211–212「The noise is drawn once for the point estimate, as a single real release would be.」
- なぜ問題か: 区間（自助法）が付くのは中央値 D だけで（表 5、ε=1 で 0.020 [0.006, 0.050]）、「全指標」の最大値（0.044）には区間も分布も無い。著者自身の近似（appendix-withhold.tex L246–251「s ≈ 8.9k/(nε)」）で見積もると、k=10・n≈1,200・ε=1 で 1 課題の標準偏差は約 0.074、4 課題の平均で約 0.037 になる。10 指標がすべて 0.05 以内に収まる確率は、ゼロ付近の近似で 2 割前後にとどまる。1 課題の誤差が 40 中 6 件で 0.1 を超えた（L1148）こともこの見積もりと合う。表 7 の「about 1,200 writers per prompt」は 4 課題の平均を前提にしており、1 課題しか持たない公開者の誤差はその約 2 倍になる。G5 "unpredictable utility loss" が戒めているのは、まさに 1 回の実現で有用性を語ることである。
- 解消の条件: 新しい計算が要る（安い）。雑音を多数回（例: 1,000 回）引き直し、「全 10 指標が 0.05 以内に入る確率」または最大誤差の分位を ε ごとに示す。抄録・序論・§8.4・結論の主張をその量（例: 「ε=1 で全指標が 0.05 以内に入る割合は x%」）か、区間を持つ中央値 D に置き換える。「with about 1,200 writers per prompt」には「4 課題の平均で」が係ることを、表 7 でも同じく書く。
- 自信: 高（数値の再現は近似による）

**[minor] m1 序論の差分プライバシーの定義（追加・削除）と、実際に使った隣接（置き換え・人数は公開）が違う**
- 位置と引用: introduction.tex L42「adding or removing one writer changes the probability of any release by at most a factor e^ε」。対して appendix-withhold.tex L52–54「Neighbouring datasets differ in one writer, whose log ... is replaced by another; the number of writers on each prompt is public」。感度 2(n−1)（L201–202）も置き換えで導いている。
- なぜ問題か: 置き換えの隣接での ε は、追加・削除の隣接での ε を意味しない（逆向きは 2ε）。序論は、実際より強い保証を一般の読者に示している。
- 解消の条件: 序論と §8.3 の定義を「replacing one writer by another (the number of writers per prompt is public)」に揃える。語の置き換えだけで済む。
- 自信: 高

**[minor] m2 本文の §6.7 に挙げた探索の分析「a form with differentially private noise」（R-DP）の結果が本文から辿れない**
- 位置と引用: L666「a form with differentially private noise」を挙げながら、§7 に結果が無い。explore-dp.tex では R-DP(0.5) が N=1,000 で 48.8 [44.7, 53.0]%。
- なぜ問題か: 雑音を加える処理でも結び付きが残る、という題（"Processing Does Not Prevent It"）の主張を最も直接に支える結果が、本文に出ていない。逆に、総文字数に雑音を加えれば長さの床は崩せるので、L797「every form that keeps the measures computable keeps the length of the log, exactly or in proportion」は、試した形の性質であって必然ではない（G2）。
- 解消の条件: §7.2 の探索の段に 1 文足す（R-DP の値と、長さを変える処理を含むこと）。L797 を「every main form」に限る。
- 自信: 中

**[minor] m3 抄録の「Every form of processing」が全称に読める**
- 位置と引用: main.txt L16「Every form of processing that kept the process measures computable was matched at 22 times chance or more among 1,000」。結論 L1344 は「No form we tried」と限っている。
- なぜ問題か: 抄録だけを読む読者には、処理一般の不可能性の主張に見える。
- 解消の条件: 「Every form we tried」にする（語数は増えない）。
- 自信: 高

**[minor] m4 個人ごとの公開で「where the link was prevented, the relation with the score is lost」は、補正の推定量に依存する**
- 位置と引用: 図 3 の題（L1036）、C2 の L83–84「lost the correlation with the score wherever the link was prevented」。判定は L1044「a D undefined in every resample counts as lost」。
- なぜ問題か: 雑音つきの尺度と雑音つきの得点の共分散は不偏である。分母の Var−σ² が負になるのは、モーメント法の補正という推定量の選び方による。他の課題から分散を借りるなどの別の推定量なら推定できた可能性があり、「失われた」とは言い切れない。さらに、11 値で ε を分けて個人ごとに雑音を加える設計は、局所化に近い弱い基準線である。
- 解消の条件: 「the correction we used could not be computed」と書き分ける。この公開の形（11 値に ε/11 ずつ）の結果だと題で限る。新しい計算は要らない。
- 自信: 中

**[minor] m5 Kendall の τ_a を同順位の多い得点に使い、sin(πτ/2) で Pearson の尺度へ写している**
- 位置と引用: appendix-withhold.tex L198–205「τ_pm = S_pm/M_p with M_p = n_p(n_p − 1)/2」「sin(π clip(T_pm, −1, 1)/2)」。
- なぜ問題か: 人の得点は離散で同順位が多い。τ_a は小さく出て、写した値は Pearson と系統的にずれる。研究者が通常使う τ_b でなければ、本文 L1155–1157 の「rank rather than Pearson」の代価を過小に見せる。同順位で分母が変わる τ_b を使うなら、感度の導出が変わる。
- 解消の条件: 付録 G に 1 文足す（得点の同順位の割合と、τ_a を選んだ理由）。本文の代価の記述に「τ_a」と明記する。
- 自信: 中

**[minor] m6 表 7 と抄録で、ε の閾値と判定の基準がずれている**
- 位置と引用: discussion.tex L85「about 1,200 writers per prompt for ten correlations at ε = 0.5」。抄録は「within 0.05 ... from ε = 1」。ε=0.5 では 1 指標の符号が変わった（L1114–1115）。
- 解消の条件: 表 7 に基準（中央値で 0.1 以内）を書くか、抄録と同じ ε=1・0.05 に揃える。
- 自信: 高

**[minor] m7 「Regression coefficients did not survive the noise」は 1 つの経路からの一般化**
- 位置と引用: 抄録 L21。§8.3 L1158–1161 は、雑音つきの相関行列から係数を計算した場合だけである。
- なぜ問題か: 差分プライバシーの回帰には専用の仕組みがある（著者が引く Alabi et al. 2022）。言えるのは「雑音つきの相関から計算した係数は残らなかった」までである。
- 解消の条件: 抄録を「computed from the noisy correlations」に限る（序論の C2 は既にそう書いている）。
- 自信: 高

**[nit] n1 命題 1 を集計の公開に当てる文が空疎**
- 位置と引用: L1094–1095「The release has no value per writer, so it cannot be matched to a text; Proposition 1 bounds what it tells about any writer.」
- なぜ問題か: 命題 1 は候補の中から選ぶ問題についての上限である。集計の公開に対して保証になるのは、差分プライバシーの定義そのものである。
- 解消の条件: 「writer-level DP bounds what it tells about any writer」に書き換える。
- 自信: 中

## 4. 総合の推奨: major（軽い）

1. 照合の評価（C1）は事前登録で固定され、脅威モデルと偏りの向きの書き方は手本になる水準にある。round 1 の指摘の大半は解消した。
2. ただし C2 の見出しの値は雑音の 1 回の実現に立っており（M1）、引き直しの計算で確かめる必要がある。
3. 記録ごとの最悪の場合（carryover 4）が本文から辿れないままである。床とした形でも毎回結び付く書き手がいることを、本文に 1 文と数値で示すべきである。

## 5. 読めなかった範囲・注入の疑い

- 読んでいない: main.txt L1400 以降（倫理の節の後半・データとコードの節・生成 AI の申告の節・参考文献・付録 A〜F と H の本文）。appendix-withhold.tex の L256 以降。生成の表のうち、defense-tau.tex・explore-dp.tex・explore-tail.tex・open-world.tex 以外。事前登録の本文。proposition2_curve.py。抄録の語数は数えておらず、context-A.md の測った値（300 語）に頼った。
- 注入の疑い: 読んだ範囲には無い。
