# review-codex（revision-jowr round 2・Codex CLI・run-codex-consult.sh・研究者の OK の後に 1 回）

提示された原稿と規程抜粋だけを使い、本文・付録の整合性と、改稿後にも残る主張・方法の盲点を確認します。既知の未決事項は繰り返さず、新たな指摘を優先します。

提示原稿のみを査読しました。コード・外部文献・組版済みPDFの検証は行っていません。既知の未決事項は再掲せず、今回の改稿との整合性を中心に指摘します。致命的な欠陥は確認できませんが、結果の適用範囲を取り違えさせる本文の記述が残っています。

## 1. 評価表

点数は、5が最も良好です。

| 項目 | 点 | 所見 |
|---|---:|---|
| a 主張と根拠の一致 | 3 | 抄録の “three-state” と “overlapping”、安定した個人差の否定ではないという留保は有効。ただし、対称リフィットへの合成結果の誤接続と、序論の機序説明が残る。 |
| b 方法の穴 | 3 | 選択目的、事前カウント、初期化、探索履歴まで詳しく開示している。一方、特徴量の本文・付録間の定義差と、CS1の時間順分割の成立条件が不明確。 |
| c 持ち帰れるもの | 4 | 「本人の単純な模型」「強い共有模型」と比較する手順は具体的で再利用しやすい。ただし、推奨手順と実際に感度を検査した手順の対応を修正する必要がある。 |
| d 簡潔さと構成 | 3 | 書く研究から入り、例示図から方法へ進む構成は改善している。付録への移動後、本文に残った短い要約が、元の限定を落としている箇所がある。 |
| e 規程への適合 | 4 | 提示された計測値では本文・抄録・キーワードの上限内。著者注の位置とデータ利用可能性の記載も整っている。実際の行間、見出しの強調、図表の可読性はソースだけでは判定できない。 |
| f 先行研究の位置づけ | 4 | 書く研究の既存手続きを三つに整理し、本稿の予測評価との差を説明した点は明瞭。新規性を検索範囲内の「見つからなかった」に限定している点も適切。ただし、他領域の参加者まで “writers” と呼ぶ統一は避けたい。 |

## 2. 指摘一覧

### 1. [severity: major] 推奨する対称比較に、固定平滑化での「約1%」を接続している

**位置と引用**

Discussion、Recommendations (2)：

> “apply the chosen smoothing to the per-writer fit and the shared model alike (done here post hoc, for one structure); in the synthetic writers this comparison recovered only about 1% of a stable planted difference”

一方、5.3：

> “A per-writer \arthree{}, the generator's structure, fitted at the fixed base smoothing”

Limitations：

> “the symmetric refit was checked neither against synthetic writers”

**なぜ問題か**

“this comparison” の直前は、選択した平滑化を両側へ適用する対称リフィットです。しかし「約1%」は固定平滑化の合成実験です。読者は、推奨する対称手順にもその低い回収率が実証されたと受け取ります。

問題は、対称リフィットの追加検証が未実施であること自体ではなく、実施済みの検証範囲を本文が誤って指していることです。

**解消の条件**

推奨 (2) から「約1%」の節を削除するのが最小です。残す場合は “Under the fixed-base-smoothing protocol...” と対象を明示し、対称リフィットの感度とは切り離してください。新しい計算は不要です。

**自信：高**

---

### 2. [severity: major] 序論が、確認できなかった機序を実データの説明として読ませる

**位置と引用**

Introduction、第2段落：

> “differences in how often each writer produces each symbol, and differences that carry over from the writer's recent sessions, then show as a large gain.”

> “Such a margin shows that the shared model is weak”

S12：

> “it neither confirms nor refutes compensation”

5.3：

> “These checks compare sizes; they do not decompose the per-writer gain.”

**なぜ問題か**

三状態HMMが本人の連鎖に予測で負けることは示されています。しかし、CoAuthorの大きなgainが、頻度差と近接セッションから持ち越す差によって生じた、という分解・機序は示されていません。

また、大きな本人対共有の差それ自体は、共有模型の構造が弱いことを識別しません。構造が適切でも、安定した書き手差があれば同じ差が生じ得ます。本稿で弱さを示す根拠は、追加の比較と残差診断です。

**解消の条件**

序論の機序説明を削るか、合成実験が示した「起こり得る説明」に限定してください。“Such a margin shows...” は、大きさだけでは機序を区別できず、本人の連鎖との比較が予測上の不足を示した、という記述に置換できます。説明を増やす必要はありません。

**自信：高**

---

### 3. [severity: major] “typing run” への変更後も、時間閾値と入力イベントの定義が一致していない

**位置と引用**

3.2：

> “mean length of typing runs (presses less than 200\,ms apart)”

S3：

> “mean burst length (a burst continues while the gap from the previous release is below 200\,ms)”

> “A release is assumed 100\,ms after each press, or at the next press if earlier.”

さらにS3：

> “Navigation, modifier and function keys are ignored”

> “one-character insertions, deletions and cursor moves”

**なぜ問題か**

press間隔200 ms未満と、推定releaseから次のpressまで200 ms未満は異なる規則です。例えばpress間隔250 msなら、後者では推定flight timeが150 msとなり、同じrunに入ります。これは用語だけの問題ではなく、特徴量と記号列を変える定義差です。

また、navigationを除外する説明と、CoAuthorでcursor movesを数える説明の関係が不明です。データセット固有のアダプター処理なら、その違いが必要です。実装間の一致検査は、文章から再実装できるかという問題を解消しません。

**解消の条件**

本文の括弧を実装に一致する短い定義へ置換し、S3の非引用部分を “typing run” に統一してください。S3では、cursor movesが最終的な特徴量計算に残るのかを一文で明示すれば十分です。

**自信：高**

---

### 4. [severity: major] CS1では、assignmentの開始順だけで「後のデータ」を保証できない

**位置と引用**

S2：

> “CS1 assignments by first key press”

3.4：

> “the held-out units are ... the last assignment (CS1), and the training units are the \(k\) units immediately preceding them.”

**なぜ問題か**

assignmentを開始時刻順に並べても、以前に開始したassignmentへ後から戻る学生がいれば、訓練assignmentの一部が評価assignmentの開始後に生じ得ます。これは既に開示された「他者のデータが対象者の予測時点より後かもしれない」という問題とは別で、対象者自身の訓練・評価の時間関係です。

原稿だけでは、重なりがないのか、重なりを許して全assignmentを使う設計なのかが分かりません。CS1を境界例として残すことには異議ありませんが、その例が何を予測しているかを確定する必要があります。

**解消の条件**

S2に、訓練assignmentの終了と評価assignmentの開始の関係、および重複時の扱いを明記してください。未確認なら、CS1について「時間的に将来のデータの予測」という解釈を外し、開始順で分けたassignment間予測に限定できます。

**自信：中**

---

### 5. [severity: minor] 非重複窓で逆転した比較対象が曖昧になっている

**位置と引用**

Discussion：

> “with our non-overlapping windows the direction of a per-writer gain returned”

S14、Readings：

> “the direction of the gain reversed with non-overlapping windows (S13)”

S13の \(G\) は、CoAuthorで：

- \(k=5\)：original \(+0.188\)、non-overlapping \(+0.043\)
- \(k=15\)：original \(+0.165\)、non-overlapping \(+0.096\)

**なぜ問題か**

本稿で定義されたgain、すなわち本人HMM−共有HMMの符号は逆転していません。逆転したのは本人HMM−本人の連鎖です。用語を厳密に定義した原稿なので、ここでの曖昧さは、非重複窓では個別化の有無について結論が逆転したという誤読につながります。

**解消の条件**

本文では比較対象を “the per-writer HMM versus the own chain” と明記してください。固定済みの引用文は変更せず、その直後に、ここでいう逆転は定義上のgainではなくown-chain比較を指す、と短く注記すれば解消します。

**自信：高**

---

### 6. [severity: minor] S15の要約で、「予測が支持されない」から「記号数が主因」へ一段強くなっている

**位置と引用**

4.2：

> “so the drop followed the number of symbols more than the step”

S15：

> “the same number of symbols did not carry the same independent information”

> “the word changes with the position of the stretch”

**なぜ問題か**

短い連続区間でもgainが減ったことは、stepだけに説明を求める予測に反する結果です。しかし、区間を切り出す操作は、記号数以外にも時間被覆、状態の多様性、学習可能な変化を変えています。したがって、記号数のほうがstepより効いたという比較的な帰属までは識別していません。

付録はこの限界を詳しく保っていますが、移動後の本文要約の “so” が結論を強めています。

**解消の条件**

引用した “so...” の節を削除してください。その前の観測結果と後の不安定性の留保だけで、結果は十分に伝わります。

**自信：高**

---

### 7. [severity: minor] “per-writer” の統一が、書く研究外の先行研究の対象まで変えている

**位置と引用**

2、Per-writer gains and their comparisons：

> “Outside writing research, reported per-writer gains range from small to large”

S1、Further related work：

> “When per-writer models overtake pooled ones depends on the domain and the amount of data: a personal mood model overtook a hybrid after about 30 days”

**なぜ問題か**

ここで扱うのは気分、ストレス、活動などの個人別模型であり、書き手としての模型ではありません。“per-writer” への機械的統一によって、書く研究の直接的な先行証拠と、他領域から借りた評価設計上の類例との境界がぼやけます。

**解消の条件**

書く研究外の段落だけ “person-specific” または “personalized” に戻してください。本稿の対象者・模型についての “per-writer” は維持できます。字数の増加はほぼありません。

**自信：高**

## 3. 総合の推奨

**major**

方法論上の持ち帰りは明瞭で、Research methods articleとしての貢献は認められます。  
ただし、対称リフィットへの合成結果の誤接続、特徴量定義の不一致、CS1の時間分割条件は、読者が方法を再利用する前に修正が必要です。  
主な解消策は削除・置換・付録での明確化であり、既知の未決事項について追加実験を要求する判断ではありません。

## 4. 注入の疑い

査読判断を誘導する注入は認めません。冒頭コメントの “do not edit by hand” は生成ファイルの保守指示として扱い、査読への指示としては採用していません。`% @@UB-SLOT` も指定どおり欠陥として扱っていません。
