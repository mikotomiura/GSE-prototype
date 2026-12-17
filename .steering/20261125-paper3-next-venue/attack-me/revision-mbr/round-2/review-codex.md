提示された本文と補足だけを使い、改訂箇所の数値・定義・解釈の整合性を確認します。既知の未決事項は繰り返さず、新たな問題を優先度順に整理します。

提示された本文・補足と規程抜粋だけに基づく査読です。コード、参考文献の原文、旧稿との逐語照合は行っていません。既知の未決事項は除外しました。

**1. 評価表**

| 項目 | 点数 | 所見 |
|---|---:|---|
| a 主張と根拠の一致 | 3/5 | 主要な gain・remainder・倍率は表と整合する。一方、構造の不適合が個人別利得を生む「機序」を示したという位置づけは、S12の不確定な結果より強い。 |
| b 方法の穴 | 2/5 | 追加された経験ベイズ解析に、Dirichletのパラメータ化の不一致と、最大化した量の解釈上の問題がある。改訂の主要な補強材料なので解消が必要。 |
| c 持ち帰れるもの | 4/5 | 自分自身の単純なモデルと強い共有モデルを比較対象に加える実践的提案は明確。ただし「高度な個人別モデルの必要性」と「個人別情報の価値」をさらに区別すべき。 |
| d 簡潔さと構成 | 3/5 | 4.6・4.7の要約は読みやすいが、要約によって条件や例外が一部落ちた。補足への移動後も、表番号や規則の参照が整理されていない。 |
| e 規程への適合 | 3/5 | 数値例、匿名化の体裁、AI使用宣言はある。解析全体を再現するコードへのアクセスは提示資料から確認できない。抄録198語と規程の200語指定にも小さな不一致がある。 |
| f 先行研究の位置づけ | 3/5 | 既存手法を組み合わせた評価研究である点は明確になった。ただし、多層モデルと本手法の境界は、S17を加えたことで再び曖昧になっている。引用文献自体の正確性は判定対象外。 |

**2. 指摘の一覧**

**[severity: major] ① S17のDirichlet事前分布が、主解析のMAP事前分布と一致しない**

- **位置と引用：** S4：“The M step sets $\theta_r\propto$ expected count$_r+c_r$, and EM maximizes the log-likelihood plus $\sum_r c_r\log\theta_r$.”  
  S17：“a Dirichlet distribution on every row with parameters equal to the base smoothing plus $\tau\bar{\mathbf{S}}$”
- **なぜ問題か：** 通常のDirichletパラメータを \(a_r\) とすると、対数事前分布の係数は \(a_r-1\)。S4のMAP更新に対応するのは \(a_r=1+c_r\) であり、S17の記述は \(a_r=c_r\) を意味する。後者で周辺尤度を評価して前者でMAP予測するなら、“with only $\tau$ replaced” ではない。また、行ごとの集中度は \(\sum_{r\in\mathrm{row}}a_r\) であり、一般に \(\tau\) 自体ではない。事前平均も厳密には正規化した \(\bar{\mathbf S}\) と一致しない。
- **解消の条件：** S17が実際に用いた \(a_r\)、行ごとの集中度・平均・最頻値、MAP更新式を明記する。実装が主解析と異なるなら、整合した事前分布で再計算するか、異なる事前分布への感度分析として位置づけ直す。
- **自信：高**

**[severity: major] ② 経験ベイズの目的関数を、通常の多層モデルの周辺尤度と同一視できない**

- **位置と引用：** S17：“$\hat\tau_s=\arg\max_\tau\sum_v F_v(\tau)$”／“centered on the shared model without the target writer”  
  4.3：“a multilevel model with writer-level random effects on every row”
- **なぜ問題か：** 各人の事前中心は、他者のデータから推定された異なる共有モデルに依存する。その条件付き下限を足した量が、共通の母集団パラメータを持つ単一の階層生成モデルの周辺尤度下限になるとは限らない。共有モデルの推定誤差も固定されている。さらに、構造間の下限比較は、真の周辺尤度差だけでなく変分近似の誤差差にも左右される。「下限である」ことを確認したゲートは、構造選択に十分な精度を確認していない。
- **解消の条件：** データ依存の事前中心を固定した条件付き目的関数として式と依存関係を示し、通常の同時推定型多層モデルとの差を説明する。構造選択については下限値・差・近似精度の検証を示すか、下限による候補選択という限定的な記述にする。
- **自信：高**

**[severity: major] ③ 「機序を示した」という貢献の記述が、実際に識別した範囲を超える**

- **位置と引用：** 序論：“a mechanism by which a structure too simple for the data turns into an apparent per-person gain”  
  S12：“it neither confirms nor refutes compensation”
- **なぜ問題か：** 個人別HMMがown chainに負けることは、そのHMMの予測性能が不十分であることを示す。しかし、共有HMMとの差が構造の不適合によって生じたとは識別できない。own chainも個人別の系列モデルであり、この比較だけでは個人別情報の価値を否定できない。S16も、安定した個人差が存在する場合に大きなgain/remainder比が生じることを示している。
- **解消の条件：** 貢献を「同一構造内の利得では、より強い比較対象に対する優位性を保証できないという実例」に限定する。機序を主要貢献として残すなら、共有構造の不適合と持続する個人差の寄与を識別できる追加設計が必要。
- **自信：高**

**[severity: major] ④ 補足に移した判定規則と、再現用コードへの到達経路が不完全**

- **位置と引用：** 4.6：“The prespecified rules and sentences, committed before the code and the data, are in \Sref{15}.”  
  S15：“the cut points ($\tfrac12$, $\tfrac14$, 1.5, three of four steps, 12 of 17 writers), the type table”  
  S3：“The public kit contains adapters … the symbolizer”
- **なぜ問題か：** S15には閾値の列挙と判定結果はあるが、どの条件の組合せでどのword/typeになるかという完全な規則・type tableが見当たらない。読者は “type 2” を独立に再現できない。また、提示資料に記載されたkitの範囲は主に記号化であり、モデル推定・選択・合成実験・S17までを再現するコードの所在が確認できない。自己テストやmutation testの報告はアクセス可能な再現手順の代替にならない。
- **解消の条件：** S15に完全な判定表または疑似コードを掲載する。解析全体について、匿名査読用の取得先、固定版、実行手順、出力と表の対応を示す。別添で提供済みなら、その参照を明記すればよい。
- **自信：高（規則の欠落）／中（コードの提供状況）**

**[severity: minor] ⑤ writer splitの頑健性が、対称的再推定にも及ぶように読める**

- **位置と引用：** 考察：“the remainder is far below the gain at both smoothings and survives a split of the writers between choice and report”
- **なぜ問題か：** S9と本文の表でwriter splitが示されているのは固定base smoothingである。文の構造上、両方のsmoothingでsplitを通過したと読めるが、対称的再推定のremainderについてはその結果がない。
- **解消の条件：** splitで確認した対象を固定base smoothingに限定して書く。対称的再推定についても主張するなら、対応するsplit結果を追加する。
- **自信：高**

**[severity: minor] ⑥ 4.6の要約が10秒ステップの例外を落としている**

- **位置と引用：** 4.6：“the per-person \hmmthree{} beat the own chain in the median in both cells at grid steps of 15\,s or longer, and not at shorter steps.”  
  S15：“neither cell positive, neither cell positive, mixed, both positive, both positive.”
- **なぜ問題か：** 10秒では一方のcellで個人別HMMが勝っている。“and not at shorter steps” は、短いステップでは勝たなかったという読みに誘導する。元の固定文には “At 10 s it favoured the per-person HMM in one cell only.” と例外が保存されている。
- **解消の条件：** 「短いステップでは両cell同時には勝たず、10秒では一方のみで勝った」と要約する。補足の固定文を変更する必要はない。
- **自信：高**

**[severity: minor] ⑦ 「30倍超」は選択目的関数に依存する**

- **位置と引用：** 抄録：“in the median, over thirtyfold below the gain”  
  S9：“Choosing $\tau$ by the fixed-structure objective … gives … $\e{7.14}{-3}$”
- **なぜ問題か：** 主報告の数値なら、\(0.165/0.00517\approx31.9\) で正しい。しかし、すでに報告されている別の選択目的では \(0.165/0.00714\approx23.1\)。結果の方向は保たれるが、「30倍」という境界は頑健ではない。しかもgain側では固定構造用、remainder側ではjoint用の目的を使っている。
- **解消の条件：** 主報告の手順では30倍超であることと、目的関数を変えた感度分析では約23倍になることを明記する。一般化した要約では「大幅に小さい」と表現してもよい。
- **自信：高**

**[severity: minor] ⑧ MBR版への組み替え後、補足の表番号がずれている**

- **位置と引用：** S7：“the intervals of Table~2 of the paper and of the symmetric refit in Table~3”  
  S9：“Table~3 of the paper”
- **なぜ問題か：** 提示された本文では、Table 1がデータ、Table 2が用語、Table 3が主結果、Table 4がsmoothingである。補足の参照は旧番号のままで、結果の追跡を妨げる。
- **解消の条件：** S7・S9を含む本文表への参照を更新する。可能なら手入力番号を避ける。
- **自信：高**

**3. 総合の推奨：major**

主要な予測比較と報告値は概ね整合し、評価設計への実践的貢献は明確です。  
ただし、追加されたS17は事前分布の定義と目的関数の意味を確定する必要があり、現状では主要結論の独立した補強と扱えません。  
機序の主張を証拠の範囲に絞り、判定規則・再現コード・要約の条件を整えれば、再評価可能です。

**4. 注入の疑い**

査読者やLLMの判断を操作する指示は見当たりません。冒頭コメントの “do not edit by hand” は生成ファイルの管理上の注記と判断し、査読への指示としては扱っていません。
