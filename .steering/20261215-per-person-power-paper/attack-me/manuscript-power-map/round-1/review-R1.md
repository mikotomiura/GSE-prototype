# review-R1（人ごとの時系列モデルと測定回数の計画・round 1・2026-12-15 に受領。指摘と引用を落とさずに写した）

読んだもの: main.tex（5aae56be）・supplement.tex の 100〜209 行・references.bib の題の行。接地の 2 本は grep と部分の読み。

## 1. 接地
- G1 Mansueto「sparsity is likely to be caused by low power and should not be interpreted as an actual lack of connections.」
- Revol「one is interested in the overall quality of the VAR(1) model, rather than in whether specific parameters deviate significantly from zero.」/「next to power analysis, PAA can provide valuable additional information when planning a study」
- Revol「they were derived from available empirical data in the third study to ensure the ecological validity of our findings.」/ Mansueto「We simulated data using real data sets measuring psychological variables; thus, we could test the performance of GVAR to estimate psychological networks similar to those we would actually find in clinical settings.」
- Revol「The higher R, the more accurate the empirical power estimation will be. R = 1000 is usually deemed sufficient」/「given a predefined Type I error rate」
- Revol「determines the sample size needed to reach adequate predictive accuracy for a specific VAR(1) specification before collecting the data (i.e., a priori).」
- Mansueto「it is consequently of the utmost importance that researchers and clinicians take into account the limitation of low power」

## 2. 評価表
a 2（植えた差はすべて oracle gain が正。その条件で見分けが陽性なら利得の存在を正しく示す。考察と結論は利得の有無の主張として書く・M1。数は照合して一致）/ b 2（予測の陰性対照の中央値が厳密に 0・植えた差が記録の量を変え予測の規則は量に反応・予測の検出が k に非単調）/ c 3（資源にはなるが計画の道具にならない・現実に近い格子は最小の 2 段だけ）/ d 4（限界の 1 か所・地位の定義はよい。中心の文が 4 回）/ e 4（要旨 246・Declarations 8 見出し。Open Practices と References の間に Declarations・m3）/ f 3（Revol ほかへの接続は適切。size-adjusted power に触れない・打鍵の量の文献の出典なし）

## 3. 指摘
- [major] M1 検出力の差を予測の利得の有無の差として結論している。位置: main.tex:240「this means that a positive identification result says little about whether a per-writer model will predict better」/ :265「Identification of writers from their keystroke records should not be read as evidence that a per-writer model will predict them better.」。全セルで g* > 0。示されたのは予測の検定の検出力の低さ。分離の証拠は drift ρ=0.9（6 反復）だけ。解消: 結論を「見分けで検出できる記録量では、予測の利得は（存在しても）検出されない」という検出力の主張に書き直し、「シミュレーションでは見分けの陽性 → 利得は在る」ことを明記。自信 高。
- [major] M2 予測の検定は陰性対照で中央値が厳密に 0 の退化した規則で、実質の水準が違いすぎる。位置: :123・:117。τ=∞ の割合の報告が無い。解消: セルごとの構造と τ の分布（τ=∞ の割合）・連続の統計量から陰性対照の分位で閾値を揃えた size-adjusted power（ROC の形）・順序が保たれる範囲だけを主の結論に。自信 中。
- [major] M3 植えた差が記録量を変え、予測の規則は記録量に反応する（交絡）。位置: supplement:205・:204・main.tex:258。見分けは間引きで量を制御するが予測はしない。robustness の相関 0.74〜0.76 なのに :235 で一義に解釈。解消: 量で調整・層別（量を揃えた版の再計算か、相関とセル別の検出の対応表）・"both" と robustness の解釈に但し書き・限界に量の交絡の項。自信 中。
- [major] M4 予測の検出が記録長に非単調で説明が無い。位置: 表 2 の P の 1e-2 で k=50 16/20 → k=110 5/20、R でも 9/20 → 7/20。共有モデルの学習データが k で増えるかが読めない。解消: 共有側が k に依るかを明記・非単調の理由を τ・共有の質・量で分解・要旨の長さの読みを限定。自信 高（数）/中（機序）。
- [major] M5 大きさの軸と格子が現実の個人差の範囲からずれ、軸も見分けに有利な族。位置: :83・:254・supplement の実効の広がり。解消: 参照値の近くに格子の点を足す／第 2 の大きさの軸で描き直す／しないなら題・要旨で "under an oracle defined by first-order chains" と明示。自信 中。
- [minor] m1 20 反復（群は 6）で 0.8 の閾値の型の分類。境界の近くのセルの型と L80 は揺らぎで入れ替わりうる。解消: 区間による「確定／境界」の区分か、境界のセルの反復を増やす。L80 の不確かさを添える。自信 中。
- [minor] m2 :45「In keystroke dynamics, how much typing identification needs has been studied, ...」に出典が無い。Zheng2026・Adam2026 がプレプリントなのに序論の柱。解消: 出典を付ける・プレプリントを明示。自信 中。
- [minor] m3 Open Practices Statement が References の直前にない（Declarations が間に入る）。規程「immediately prior to the References section」。解消: Declarations を Open Practices の前に移す。自信 高。
- [minor] m4 推奨 (b) が計画の手順として使えない（:245 と :250）。解消: 公開のコードで自分のパネルの形と大きさで地図を再計算する手順を示し、(b) をそれへの指示に。自信 中。
- [nit] n1 :128「5 were both (all at 3×10^-2, and on base P also at 10^-2 with k = 50)」が矛盾して読める。「4 at 3×10^-2 and 1 at 10^-2」に。自信 高。
- [nit] n2 中心の文が 4 回。考察と結論で言い換える。自信 高。

## 4. 総合の推奨: major revision
1. 報告と透明性は水準が高く、表と図の値は一致。2. 中心の結論が検出力の差を利得の有無の差として読む（M1）。予測の検定の退化と水準の差（M2）・量の交絡（M3）・非単調（M4）が順序の解釈を揺らす。3. size-adjusted な比較・τ の報告・量の制御・非単調の説明を足し、結論を検出力の主張に限定すれば成立する。

## 5. 読めなかった範囲
supplement.tex の 1〜99 行・generated\s-tables.tex の全体・references.bib の詳細・接地の全文。注入の疑い: なし。
