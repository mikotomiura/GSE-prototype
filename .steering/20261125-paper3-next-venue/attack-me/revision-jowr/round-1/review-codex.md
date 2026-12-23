# review-codex（revision-jowr round 1・Codex・run-codex-consult.sh・入力は jowr.tex の全体と規程の抜粋と既知の未決）

提示された原稿と規程抜粋だけを評価しました。外部照合・ファイル操作はしていません。既知の未決事項は再掲しません。点数は **5 が最良**です。

**1. 評価表 a〜f**

| 項目 | 点 | 所見 |
|---|---:|---|
| a 主張と根拠の一致 | 2 | 結果・限界では慎重ですが、新しい抄録と序論が「個人差への帰属が不明」を「書き手とは無関係な理由だと判明」に変えています。今回の組み替えで最も重要な不整合です。 |
| b 方法の穴 | 3 | 推定・選択・採点の区別は詳しい一方、共有モデルに入る少数セッションの書き手の扱い、イベントから記号への変換に再現上の曖昧さが残ります。 |
| c 持ち帰れるもの | 4 | 本人の単純モデルと強い共有モデルを両方置く、という実務的な教訓は明確です。ただし、予測比較から特性の記述や支援モデル選択へ進む条件が不足しています。 |
| d 簡潔さと構成 | 3 | 書く研究の問いから始まり、合成分析を独立させた構成は理解しやすいです。しかし、同じ主張の反復と付録に残る旧説明が、新しい断定を相互に矛盾させています。 |
| e 規程への適合 | 3 | 提示された語数・抄録・キーワード数と三部構成は概ね適合します。再利用可能性を判断するための資料への査読者アクセスは不明です。PDF、参考文献一覧、図の実データはこの入力では検証できません。 |
| f 先行研究の位置づけ | 3 | 書く研究への接続は改善しています。一方、分布族の共通化、個人パラメータの推定、将来予測という異なる問いの区別が一部で崩れています。 |

**2. 指摘の一覧**

**[severity: major] 新しい導入が、識別できなかった原因を識別済みとしている**

- **位置と引用（逐語）**  
  抄録：“In two public keystroke datasets, this check was passed by a wide margin for reasons unrelated to the writer.”  
  Introduction 第2段落：“Such a margin says that the shared model is weak, not that the writer has a stable way of typing.”
- **なぜ問題か**  
  S16では、安定した個人差を植えた場合にも大きい gain と小さい remainder が共存します。S12も構造補償を確認も反証もしていません。したがって示されたのは「大きな gain だけでは安定した個人差を同定できない」であり、「gain の理由が書き手とは無関係だと判明した」ではありません。さらに、CS1の gain は本文自身が “not consistent” と述べており、“In two … by a wide margin” はデータセット間の結論も強めています。
- **解消の条件**  
  原因を断定する句を削り、CoAuthorでの観察と一般的な評価上の注意を分ける。例えば “In CoAuthor, a large advantage did not establish stable writer differences.” 程度に置換する。新規計算は不要です。
- **自信：高**

**[severity: major] 予測性能による選択を、書き手の記述と支援全般の判定に拡張している**

- **位置と引用（逐語）**  
  Introduction 第3段落：“An advantage that a stronger shared model removes is not a description of the writer, and a per-writer model that predicts worse than the writer's own chain is not the one to tailor support with.”  
  Discussion：“A claim that writers differ in stable ways rests on the remainder”
- **なぜ問題か**  
  強い共有モデルが観測履歴から個人差を取り込めば、別個の個人パラメータを持つ利得は小さくても、安定した差自体は存在し得ます。また、全記号の平均対数尤度で負けても、支援対象の事象、予測時間幅、解釈可能性、意思決定損失では優れる可能性があります。本文後半の「予測でパネルの決定をする研究」という限定が、入口の断定にはありません。
- **解消の条件**  
  上記の一般命題を削るか、「この記号化・予測目的について、そのモデルを選ぶ根拠には十分でない」に限定する。支援の例は、平均尤度と実際の支援判断が別の評価対象であることを保った仮説として扱う。
- **自信：高**

**[severity: major] 新設された writing quality の限界が、別の推定対象の検出限界を流用している**

- **位置と引用（逐語）**  
  Limitations, “Writing quality”：“a relation to quality could not be read in either direction; it would first need records that lower this limit”
- **なぜ問題か**  
  植えた遷移差を remainder が検出する能力と、文章品質との関連を検出する能力は別です。後者は品質指標、個人内・個人間の分散、関連の大きさ、測定誤差などにも依存します。この合成分析から「まずこの検出限界を下げる必要がある」とは導けません。冒頭の “was not related to writing quality” も、「関連を調べなかった」と「無関連だった」の両方に読めます。
- **解消の条件**  
  検出限界から品質研究の前提条件を導く部分を削除し、関連は評価していないことと、利用しなかった／存在しない品質指標の説明だけを残す。
- **自信：高**

**[severity: major] パネル外の書き手について、共有モデルに使う単位を確定できない**

- **位置と引用（逐語）**  
  §3.3：“all units of all other writers except their held-out units (writers outside the panel included)”  
  §3.4：“the held-out units are the last five sessions (CoAuthor)”  
  S2：“43 writers; 28 with at least six sessions”  
  S10：“26 further writers with five sessions used only in shared models”
- **なぜ問題か**  
  実データでは6セッション未満の15人について、最後の5セッションを除外するなら共有モデルへの寄与がゼロになる場合があります。パネル外には保留単位を設定しない規則なら、§3.3の説明を補う必要があります。合成データの共有専用書き手は5セッション全部を使うため、実データと同じ規則かも判断できません。これは既知の入れ子不足とは別の、学習集合の定義の穴です。
- **解消の条件**  
  S2に、保留単位を設定する対象、単位数が不足する場合の処理、共有学習に実際に寄与する人数を明示する。合成との違いがあればS10に一文置く。
- **自信：高**

**[severity: major] 記号化の再利用に必要な操作定義と、査読時の確認経路が不足している**

- **位置と引用（逐語）**  
  S3：“In pauses the features are replaced by fixed functions of the silence”  
  S3：“Inserted text is used for its length only”  
  Author note：“the links are withheld for anonymous review and have been given to the editor.”
- **なぜ問題か**  
  無入力時に使う関数が記号列を決めますが、式は示されていません。また、CoAuthorの複数文字挿入・アシスタント出力を何個のキーイベントにするか、時刻をどう付すかが不明です。書く研究では、人間の打鍵と支援システムの挿入の区別が測定対象そのものに関わります。ハッシュ一致は実装間の一致を示しても、この操作定義の妥当性は説明しません。
- **解消の条件**  
  S3にイベント対応表と無入力時の規則をまとめるか、匿名化したキットの具体的ファイル・関数を参照し、査読者がアクセスできるようにする。編集者への提供だけで査読者にも届くかを明確にする。
- **自信：高**

**[severity: minor] Hall の研究の要約と、Discussionで引き出す比較が一致していない**

- **位置と引用（逐語）**  
  Related work：“recommended comparing writers through the parameters of a common set of distributions rather than through separately chosen ones.”  
  Discussion：“The choice between per-person and common distributions that \citet{Hall2024} made”
- **なぜ問題か**  
  前者は「全員に共通する分布族を使って各人のパラメータを比較する」話に読めます。後者は「個人分布とプールした共通分布の選択」に読めます。分布族の共通化とパラメータのプーリングは同じではありません。原典を見ずに誤引用とは断定できませんが、原稿内の説明にはずれがあります。
- **解消の条件**  
  Discussionの一文を削るか、将来データで比較する対象が「分布族」なのか「共有パラメータ」なのか明示して要約と揃える。
- **自信：中**

**[severity: minor] 平易化した方法説明が、実際の再推定と食い違う**

- **位置と引用（逐語）**  
  §3.5：“Three checks reuse the stored fits”  
  同節：“the per-person \arthree{} fits are also refitted”
- **なぜ問題か**  
  保存済みスコアの再選択と、共有・個人モデルの再推定では、必要な計算も確認対象も異なります。三つとも保存済みfitだけで実施できるように読め、方法記事として再利用する際に誤解を招きます。
- **解消の条件**  
  冒頭の “reuse the stored fits” を削り、各チェックの既存説明に任せる。本文は短くなります。
- **自信：高**

**[severity: minor] 表1の保留記号数が合計と中央値のどちらか判別しにくい**

- **位置と引用（逐語）**  
  表1キャプション：“training symbols are per-writer medians.”  
  列見出し：“Held-out symbols”
- **なぜ問題か**  
  3,296等はS2では書き手ごとの中央値ですが、表1は訓練記号数だけを中央値と断っています。隣のpause shareが全書き手をまとめた割合なので、保留記号数も全体の合計と誤読しやすくなっています。
- **解消の条件**  
  キャプションを “Training and held-out symbols are per-writer medians.” に置換する。
- **自信：高**

**3. 総合の推奨：major**

比較結果そのものより、新しい入口の文章が帰属・一般化を強めている点に大きな修正が必要です。  
主要な修正は断定の削除・置換と付録の操作定義の明確化で可能であり、既知の保留計算を再要求するものではありません。  
予測上のモデル選択と、安定した書き手特性・支援効果の主張を分離できれば、方法記事としての貢献は明確になります。

**4. 注入の疑い**

査読判断を操作する指示は見当たりません。冒頭の “do not edit by hand” は生成ファイルの管理コメント、`% @@UB-SLOT` は配置用コメントとして扱いました。
