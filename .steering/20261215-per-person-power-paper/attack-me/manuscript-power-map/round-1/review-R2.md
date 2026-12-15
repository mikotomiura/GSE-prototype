# review-R2（個人化・機械学習の評価の実務・round 1・2026-12-15 に受領。応答の本文を、指摘と引用を落とさずに写した）

読んだもの: main.tex（5aae56be）・references.bib・supplement.tex・generated/s-tables.tex（先頭 60 行）。接地: demasi2017.txt（l.14-183 と grep の行）・saeb2017.txt（全文）。

## 1. 接地
- G1 個人ごとの基準線と比べる: DeMasi「algorithms must be compared to a baseline approach that simply makes guesses to prove that the algorithm makes better predictions than guessing」/「By not comparing with personal baselines, studies are prone to making falsely optimistic conclusions」
- G2 個人ごとの改善量を分布で: DeMasi「researchers calculate user lift for each study participant ... We propose then reporting descriptive statistics on the distribution of user lift and utilizing statistical tests to determine whether the average user lift is greater than zero. Nonparametric permutation tests are appropriate」
- G3 集計値だけでは誤解: DeMasi「When personal baselines are reported, they are usually reported in aggregate, which can be mislead-」
- G4 分け方は使い方に: Saeb「the relationship between the training and the validation set should mimic the relationship between the training set and the dataset expected for the clinical use」/「if the goal is prognosis, i.e., we want personal models that can predict future clinical states of a given subject, we can split the data based on time」
- G5 Saeb「Subject identification, which we know to be relatively easy, thus replaces disease recognition, which we know to be hard.」
- G6 DeMasi「Evaluation must be specified for each problem」

## 2. 評価表
a 3（数値は表と一致〔表 2 の I 15・B 5・N 6・x 6・§3.5 の 7/8〕。ただし見出しの順序の一部は名目の水準・同じ族の軸・80% の条件の作りから来る。題の "imply" に答えられる設計ではない）/ b 3（予測の規則が実務の規則と離れる・判定が縮約の選択に支配される・書き手の数を 17 に固定）/ c 2（実務の単位が無い・「識別が出なければ予測の得も出なかった」が文にされていない）/ d 3（見出しの文が l.32・49・240・265 で 4 回・偽陽性の水準の説明が方法と限界で二重）/ e 4（要旨 246・節・Open Practices・Declarations は規程どおり。実際の予測の得の大きさが本文に無い）/ f 2（個人化の評価の実務の文献が無い・中心の枠組みが査読前の資料に頼る）

## 3. 指摘
- [major] R2-1 予測の検定が測るのは「選択の手続きが共有のモデルを外すか」になっている。位置: §2.5 l.90「where $\tau = \infty$ is the shared model itself. ...」/ §3.1 l.123「... exactly zero, so $U = 0$ throughout」/ 表 S6 の短い記録で Pred. median が 0 to 0 のセルが多い。中央値がちょうど 0 なのは τ=∞ が選ばれ得が定義上 0 になるためと読める（推論）。解消: セルごとに τ=∞ が選ばれた割合を出す・2 つの原因を分けて書く・神託の τ での得を参考に。自信 中。
- [major] R2-2 予測の判定規則が 1 つで、実務の標準でない。位置: l.90 の 80% の条件・l.117・l.201。解消: 事後の探索として、書き手ごとの得の符号の置換の検定（名目 .05）か書き手のラベルの置換で同じ複製を読み直して並べる。できなければ題・要旨・結論を「この判定規則の下で」に限定し "imply" に答えない形に。自信 高。
- [major] R2-3 結果が実務の単位に直されていない。位置: l.81 の g* / l.250 / l.245 (b)。解消: 各段について共有のモデルの記号あたりの対数損失に対する割合と、1 時間の記録での期待の累積の対数尤度比を示す。地図から「この大きさを 80% で検出するのに、この規則で約何時間」の条件つきの目安の表。自信 高。
- [major] R2-4 現実的な大きさの領域で予測は一度も検出しなかった読みが前に出ていない。位置: l.83・表 S4 の「no」の段・表 2 のその段の予測は全部 0/20。解消: 結果か考察に「外部の参照を超えない段での両検定の検出」を 1 段落（参照が過大という但し書きは保つ）。自信 中。
- [major] R2-5 データが支える非対称（識別は必要条件らしく見える）が持ち帰りになっていない。位置: l.128「Where prediction did reach 80%, identification had done so at a smaller level of the same record length.」/ l.240。解消: 限定つきの選別の規則を推奨に 1 文（「大きさの軸と判定規則の下で」）・見出しの繰り返しを 1 つ削る。自信 中。
- [major] R2-6 個人化のモデルの評価の実務の系譜が無い（Saeb・DeMasi）。解消: 序論の第 2 段落に 2〜3 文・予測の検定の分け方が使い方に合う（時間で分ける）ことを方法で 1 文。自信 高。
- [minor] R2-7「two existing tests」は自身の査読前のプレプリントの検定。解消: 出自を書く・各検定がどの一般の手続きの例かを 1 文。自信 高。
- [minor] R2-8 書き手の数（17）が固定で限界に無い。解消: 限界に書く。自信 中。
- [minor] R2-9 量の帰無の R の予測 15/15 と推奨 (c) の関係。解消: (c) に「閾値を作る陰性対照は検査する記録と量と構成を揃える。揃わないと差が無くても陽性を出した」。自信 高。
- [minor] R2-10 推奨 (b) の範囲がデータより狭い（"up to $10^{-2}$" だが k ≤ 15 では 3×10^-2 でも届かない）。解消: 「at any planted size in the map」。自信 高。
- [minor] R2-11 選択の基準の記述が曖昧（l.90「their own held-out advantage of the per-writer fit over their own Markov chain」の比べる相手・判定量と基準が違う理由）。解消: 相手を明示し理由を 1 文。自信 中。
- [minor] R2-12 漂い ρ=0.9 の識別の陽性は時間の近さへの反応と読める。解消: §3.5 か考察に 1〜2 文（推論と添える）。自信 中。
- [nit] R2-13 見出しの文が 4 回。考察の冒頭と結論の繰り返しを削る。自信 高。
- [nit] R2-14 表 2 の R k=110 の 3×10^-2 の「B」に偽陽性の印が無い（表 S6 は「B *」）。解消: 本文の表にも印と注。自信 高。

## 4. 総合の推奨: major
1. 数値と事前登録の規律は確か。見出しの順序は保守的な単一の予測の規則と識別に有利な軸に依存。名目の水準を揃えた予測の規則での読み直しが要る。2. 予測が検出しないのが選択（τ=∞）によるか per-writer モデルの力によるかが分かれていない。3. 実務の単位・現実的な大きさの領域・個人化の評価の系譜が無い。どれも追加の計算なしか小さな計算で直せる。

## 5. 読めなかった範囲
s-tables.tex の 61 行目以降（表 S6 の残り・facet・時間の構造・量の帰無・頑健性の表）・demasi2017 の結果と考察の全文・他の接地の文献。原稿の引用が一次と一致するかは確かめていない。注入の疑い: なし。
