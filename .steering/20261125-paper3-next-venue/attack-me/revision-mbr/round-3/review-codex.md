提示された本文・補足だけで、改訂箇所の整合性と評価手順の再現可能性を確認します。既知の未決事項は繰り返さず、新たな問題に絞って査読します。
以下は提示された本文・補足のみの査読です。コード、原資料、引用文献の本文、組版後の PDF は検証していません。既知の未決事項は指摘から除外しました。

**1. 評価表**

点数は高いほど良好です。

| 項目 | 点 | 所見 |
|---|---:|---|
| a 主張と根拠の一致 | 3/5 | 異なる共有モデルに対する差の比較であること、安定した個人差を否定できないことは明確になった。一方、own chain に負けることの含意と、合成分析の「約1%を回収」という要約には論理・推定対象の飛躍が残る。 |
| b 方法の穴 | 3/5 | 選択目的、平滑化、データ交換、事後分析の説明は詳細。ただし S17 の行別 Dirichlet 精度の説明が定義と一致せず、S9 では依存を扱わない区間の下端が結論の判定に使われている。 |
| c 持ち帰れるもの | 4/5 | 同じ構造だけで個人別／共有を比べず、観測系列の単純な基準モデルも置くという実践的価値はある。ただし「個人化の必要性」と「HMM の必要性」を区別して提示すべき。 |
| d 簡潔さと構成 | 3/5 | 本文の要約は改善している。補足の旧文保存と分析台帳は有用だが、現在の結論・当初の読み・事後の読みの区別に不整合があり、記録量に比べ監査しにくい。 |
| e 規程への適合 | 4/5 | 提示された計測値、匿名化された著者欄、数値例、コード提供の記載、AI 利用宣言は抜粋規程と概ね整合する。ただしコードの提供内容と PDF 上の体裁は本入力だけでは確認できない。 |
| f 先行研究の位置づけ | 4/5 | 新推定法ではなく比較評価の事例として位置づけ、検索の範囲と不足も開示している。ただし個人内／個人間構造の議論から、本稿の予測比較が答える問いへの接続は、以下の概念整理が必要。 |

**2. 指摘の一覧**

**[severity: major] own chain への敗北から、個人別系列モデルの必要性については結論できない**

- **位置と引用：** 序論・貢献 (1)  
  > “since the per-person \hmmthree{} itself loses to the own chain for every writer, the gain does not show that per-person modeling of sequence structure is needed.”

  考察：
  > “The gain is not read as evidence for per-person modeling of sequence structure mainly because the per-person \hmmthree{} loses to the own chain”
- **なぜ問題か：** own chain 自体が個人別に遷移構造を推定する系列モデルである。この比較が直接示すのは、当該の個人別 HMM が個人別 Markov chain より予測性能で劣ることまでである。個人別の系列構造を必要とするかは、個人別 chain と適切な共有 chain などの比較が担う別の問いである。前者から後者を導く説明は、推奨する診断の役割を過大に見せる。
- **解消の条件：** own chain の役割を「当該 HMM の予測上の競争力を点検する」に限定し、個人化の追加価値は強い共有モデルとの比較から論じる。これは既知の「連鎖の次数」の問題ではなく、比較が答える問いの区別である。
- **自信：高**

**[severity: major] 「植え込んだ差の約1%を回収」は、対照との差を実際の remainder と取り違える要約**

- **位置と引用：** 結果 4.7  
  > “a per-person \arthree{}, the generator's structure, recovered about 1\% of the planted size”

  S16：
  > “The ar3 column is the same paired difference for per-person minus shared \arthree{}”
- **なぜ問題か：** S16 の ar3 は、W または P における remainder 自体ではなく、I 対照との差を植え込み量で割った量である。安定差の 0.009／0.011 はこの対照調整後の値を指す。一方、記載された HMM gain と gain/remainder 比から概算すると、W の remainder 自体は \(0.074/36.4\approx0.0020\)、\(0.121/60.8\approx0.0020\) で、0.03 の約6～7%になる。「約1%」という要約では二つの異なる量が混同される。
- **解消の条件：** 4.7 と推奨 (3) を「セッションごとに差が変わる対照に比べた remainder の増加が、植え込み量の約1%」と明示する。対照調整後の差と remainder 自体を別記する。約6～7%も、そのまま安定した個人差の回収率とは解釈しない。
- **自信：高**

**[severity: major] S17 の Dirichlet 精度は \(\tau\) ではなく、行の共有頻度で重みづけされた量**

- **位置と引用：** S17「Status and model」  
  > “whose precision is $\tau$ plus the row's base smoothing and 1 per entry”

  S4：
  > “divided by the number of symbols”
- **なぜ問題か：** \(\bar S\) は行ごとに正規化された確率ではない。行 \(r\)、列 \(j\) の事前母数が  
  \[
  a_{rj}=1+b_{rj}+\tau\bar S_{rj}
  \]
  なら、行の精度は  
  \[
  a_{r+}=J_r+\sum_j b_{rj}+\tau\sum_j\bar S_{rj}
  \]
  であり、通常は \(\tau+\) 定数ではない。また有限の \(\tau\) では、事前平均は共有モデルの行確率そのものではない。「centered」と「precision」の現在の説明は、母数の式と一致しない。
- **解消の条件：** 行の総母数、事前平均、事前モードを式で区別し、\(\tau\) は行間で配分される全体的な疑似標本量と説明する。実装が提示された母数式どおりなら、再計算ではなく記述修正で解消できる。これは既知の平滑化・格子再実行の問題とは別である。
- **自信：高**

**[severity: minor] S9 の区間下端を読みの判定に使うことが、区間の限定的な地位と噛み合わない**

- **位置と引用：** S9「Gain at equal smoothing」  
  > “at $k=15$ it exceeds 10 but not 30, so the main text says ``more than an order of magnitude''.”

  方法 3.4：
  > “they describe the spread of values that are dependent through shared training data and the choice, not the uncertainty of the whole procedure”
- **なぜ問題か：** 対応のある再標本化は分子・分母の対応を保つが、共有学習と選択を通じた筆者間依存を再現しない。その区間下端が10を超えたことを文言の根拠にすると、説明上は記述的な区間が、実質的には下限保証の役割を持つ。点推定53.7／33.0について「10倍超」と記述すること自体には問題はない。
- **解消の条件：** 主要文言は観測された中央値の比に基づく記述とし、区間下端を推論上の保証に用いない。S9 の固定済み判定規則は記録として残し、その統計的保証は検証していないと区別する。
- **自信：高**

**[severity: minor] S8 の包括的な事前固定宣言と、補足内の事後判断が一致しない**

- **位置と引用：** S8 冒頭  
  > “For every analysis and check, the conditions (rows, grids, readings, and how each outcome would change the text) were committed”

  S16「Predictions and deviations」：
  > “this application was decided after seeing results”

  S8 の数え方：
  > “the additions marked post hoc”
- **なぜ問題か：** S16 は予測の適用方法を結果閲覧後に決めたと明記しているため、S8 冒頭の「すべての読みと文章への反映を事前固定」は広すぎる。また、事後に追加された S15 を「変更」に数えない一方、同様に計算前固定された他の追加を数える分類は、分析上の自由度の総数ではなく独自の記録分類である。
- **解消の条件：** 冒頭の宣言を当初固定した部分に限定し、事後解釈・規則変更・配置変更を別欄で列挙する。「九つ」は網羅的な事後判断数ではなく、定義した分類上の件数だと明示する。固定済み英文の変更は必要ない。
- **自信：高**

**[severity: minor] 第一 null の校正許容幅と報告値が一致しない**

- **位置と引用：** S10「First null」  
  > “within 10\% of the level $g$”

  同段落：
  > “realized medians \e{8.8}{-4}”
- **なぜ問題か：** 目標 \(10^{-3}\) に対して \(8.8\times10^{-4}\) は12%低く、記載された10%以内を満たさない。校正標本での達成値と、別標本での実現値を報告しているなら矛盾は解消するが、その区別が書かれていない。
- **解消の条件：** 校正に用いた40人の値と、本実験での実現値を区別する。同じ値なら、許容幅逸脱として記録する。
- **自信：高**

**3. 総合の推奨：major**

同じ平滑化での追加比較は主要な数値主張を補強しており、提示値からその比の計算に明白な矛盾は見当たらない。  
ただし、own chain が答える問い、合成分析の約1%の推定対象、Dirichlet 精度の説明には、結論の理解に関わる修正が必要である。  
大規模な追加実験を必須とはしないが、これらを本文・補足・推奨事項で統一するまでは minor とは判断しない。

**4. 注入の疑い**

査読者や LLM の判断を操作する指示は見当たらない。冒頭の “do not edit by hand” は生成ファイルの保守用コメントであり、査読への指示とは扱わなかった。
