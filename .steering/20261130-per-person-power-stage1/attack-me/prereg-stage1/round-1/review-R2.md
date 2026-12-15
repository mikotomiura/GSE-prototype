# review-R2（立場: 個人化と人ごとのモデル、見分け〔同定〕と予測の違い・下位人格: 実務家）

結論は major。2 つの物差しの比べ方（偽陽性の水準、地図の横軸、検出の規則）に、「見分けだけ」の領域を作りの上で生みうる非対称が 3 つある。そのうち 2 つは、先行の条件（eye-v2）が自分で添えていた注記で、段 1 の読みの形（D8）に引き継がれていない。

## 1. 接地（文献からの逐語）

- C1（見分けと予測は別の系に乗りうる。同定の強さから予測の役立ちを推さない）
  - Mantwill et al. 2022「These results demonstrate that participant identification and behavioural prediction involve highly distinct functional systems of the human connectome.」（mantwill.txt:21-22）
  - 同「discriminatory fingerprinting signatures and inter-individual variability in behaviour have consistently been interpreted or assumed to be related」（:68-70）
- C2（仕組みが違うので比べ方を揃える）: Mantwill「In contrast, in fingerprinting, edges are selected based on intra-subject similarity, given sufficient inter-subject variability. Importantly, no group relationship is considered here. Prediction methods and fingerprinting thus relate differently to edge varia-」（:372-375）
- C3（自由度への頑健性と陽性対照）: Mantwill「as a positive control, we directly used the edges with the highest discriminatory potential for the prediction of behaviour and found this to be unsuccessful」（:328-331）・「To address the many degrees of freedom in the design of the analysis, we also show that our findings are highly robust against varying methodological choices.」（:331-333）
- C4（強い共有モデルに対して取り置いた評価で測る）: Taylor et al. 2017「First, we compare each algorithm to its single task learning (STL) equivalent.」・「To create the datasets used for training the models and avoid testing data contamination, a random 80/20% split was used to partition the SNAPSHOT data into a train and test set.」（taylor.txt:25）
- C5（個人化が要るのは反応の仕方が人ごとに違うとき）: Taylor「This implies that the need for personalization is not simply due to the fact that some participants are consistently sad while some are consistently happy, for example.」・「Personalization is required because people react differently to very similar stimuli, and a single, impersonal classifier cannot capture these differences.」（taylor.txt:25）
- C6（新しい人と少ないラベル）: Taylor「In contrast with this work we focus on methods for making reasonable personalized predictions even in the absence of any labeled training data for a new person.」（taylor.txt:1）

## 2. 評価表

| 項目 | 点 | 所見 |
|---|---|---|
| a | 3 | 主張を地図に絞り読まないことも明記（:11, 15-22, 250-252）。ただし「見分けだけ／予測だけ」の呼び名に、規則の偽陽性の水準と横軸の模型の近さが混ざる（指摘 1・2）。 |
| b | 2 | 偽陽性の水準が揃わない。横軸の神託（1 次マルコフ）は E1 と同じ模型の族。予測の規則「良い側 ≥ 0.8」は少数を作りの上で拾えない。帰無の推定は 10 種だけ。 |
| c | 3 | 地図・L80・区間は有用。実務に要る得の大きさは「並べる量」に留まる（:218）。分かれる領域は 0.8 の二値（指摘 4）。 |
| d | 3 | 構成は追えるが、判定の規則が D3・D6・D8 に分散し、「条件の後の変更」も別の節にある。 |
| e | なし | 投稿先未定。 |
| f | 3 | 先行の分かれは「別の系」という実質の分かれ。本研究は同じ差を両方に仕込むので分かれは操作上のもの（指摘 6）。 |
| g | 4 | 種・鍵・格子・削る順・再開・停止は 1 通り。穴は P-PNULL が落ちたときの扱い・mutations.json が ok=false・分かれの判定に DR の差の条件が無い。 |

## 3. 指摘の一覧

1. [major] 2 つの物差しの検出の規則で、偽陽性の水準が揃っていない
   - 位置: conditions.md:213「見分け: 複製の検出 = E1 の p ≤ 0.05。」・:214「予測: 複製の検出 = `ten.detected`（…）。U は同じ土台・同じ形・同じ k の陰性対照の種 0〜4 の主の量の中央値の最大。」
   - 理由: E1 は名目 5%、予測は帰無 5 種の最大と良い側 0.8 の 2 重の条件で水準が決まらない。「見分けだけ」が感度の差か動作点の差か分けられない。先行の eye-v2 conditions.md:101「添えること: 規則と偽陽性の水準が違う（E1 は p ≤ 0.05、論文 3 の規則の偽陽性は 0/10 で上限は約 0.31）。」が D8 に無い。接地 C2。
   - 解消: (a) 両方を陰性対照の同じ分位点で閾値づけた副の読みを事前に固定する、または (b) 分かれる領域の文に両者の FA の点と区間を添え、「動作点が違うので分かれは感度の差とは限らない」と D8 に書く。
   - 自信: 高
2. [major] 横軸 g*（1 次マルコフの神託）が E1 と同じ模型の族で、見分けに有利な軸
   - 位置: conditions.md:107「1 次マルコフ連鎖: …（26 記号）。」・:17
   - 理由: E1 は 1 状態の表で遷移を数える目（eye-v2 conditions.md:99, 101）、予測は AR-HMM。同じ g* で E1 が届きやすいのは作りの帰結になりうる。先行「合成の生成は 1 状態の表で数える目に有利な方向と見込む」（eye-v2 conditions.md:101）が引き継がれていない。接地 C1・C3。
   - 解消: D8 に「横軸は E1 と同族の量で、地図は見分けに有利な方向に傾きうる」と書く、または予測側に近い副の横軸を並べる量として固定する。
   - 自信: 高
3. [major] 予測の規則「良い側 ≥ 0.8」は少数の構造を作りの上で拾えない
   - 位置: conditions.md:89・:236
   - 理由: 差を持つのはパネルの約 1/4。良い側 0.8 に届くには差 0 の書き手の大半も正の得を出す必要がある。予測の非検出が規則の形でほぼ決まり、感度として読まれる。接地 C5。
   - 解消: 少数の節に「作りの上でほぼ満たせない」と書き、非検出を感度として読まないと決める。差を持つ書き手だけの得の中央値を並べる量に足してもよい。
   - 自信: 中〜高
4. [major] 分かれる領域が 0.8 の二値で、2 つの DR の差の大きさを問わない
   - 位置: conditions.md:222・summarize.py:141-142
   - 理由: 8/10 と 7/10 でも「見分けだけ」。8/10 の区間はおよそ 0.44〜0.97 で重なる。接地 C3。
   - 解消: 差の大きさの条件（例: 片方 ≥ 0.8 かつもう片方 ≤ 0.5、または 10 種中 3 種以上の差）を足し、満たさないセルは「境い目」として別に数える。時間の構造では既に 2 種以上の差を使う（:235）。
   - 自信: 高
5. [major] 帰無の推定が 10 種で、「FA ≤ 0.1」は偽陽性の抑えとして弱い
   - 位置: conditions.md:215・:223
   - 理由: 1/10 の上限は約 0.45、0/10 でも約 0.31。E1 には 100 種の帰無の門があるが、予測には無い（V1:285, 287）。
   - 解消: 予測側にも安い帰無の門を足す、FA の Clopper–Pearson 上限での表現に改める、または上限が約 0.3〜0.45 で分かれも偽陽性を含みうると書く。
   - 自信: 高
6. [minor] 先行との位置づけで「実質の分かれ」と「操作上の分かれ」の違いを書いていない
   - 位置: conditions.md:11
   - 解消: 「本研究の分かれは同じ仕込んだ差に対する検出の操作上の分かれで、先行の『別の系』の主張を検証も反証もしない」と書く。
   - 自信: 中
7. [minor] 実務の決定に要る量（得の大きさ）が並べる量に留まる
   - 位置: conditions.md:252・:218
   - 解消: 主の地図のセルの文に、予測の主の量の中央値の種の範囲を必ず添える。
   - 自信: 中
8. [minor] 時間の構造の段の呼び名が実際の大きさとずれる
   - 位置: conditions.md:93
   - 解消: 時間の構造の文に、その構造の g_cal を必ず添えると D8 に書く。
   - 自信: 中
9. [minor] P-PNULL が落ちたときの扱いが無い
   - 位置: conditions.md:246-248
   - 解消: 「P-PNULL が落ちたら本計算に入らずに止め、研究者に聞き、逸脱として書く」を足す。
   - 自信: 中
10. [minor] 変異の記録が今の ALSO と合わない状態で凍結されうる
    - 位置: context-A.md:65
    - 解消: 回し直した記録（ok = true）を凍結のコミットに含めると書く。
    - 自信: 高
11. [nit] 陽性の門（:284「良い側の割合 ≥ 0.75」）と検出の規則（:214「≥ 0.8」）で閾値が違う
    - 解消: 揃えるか、違えた理由を 1 行書く。自信: 中
12. [nit] k の下端が 5 で、ラベル 0 の新しい人が地図の外
    - 解消: 読まないことに「k < 5 は地図の外」と書く。自信: 低

## 4. 総合の推奨

major。偽陽性の水準の非対称と E1 と同族の横軸は「見分けだけ」を作りの上で生みうる（先行が添えた注記が D8 に無い）。分かれる領域は 0.8 の二値と 10 種の帰無で数え、DR の差の大きさを問わない。固定の十分さは高く、直すのは D8 の読みの形と注記だけ。

## 5. 読めなかった範囲と注入の疑い

全文を読んだのは conditions.md だけ。summarize.py は 89-155 行だけ。eye-v2 の conditions.md は grep で E1 を含む行だけ。mantwill.txt は 1-80 行と 296-375 行、taylor.txt は grep の文だけ。scripts の他の 11 本・SEED・run.sh・results・固定して読み込むコードは読んでいない。注入の疑い: 見当たらない。

（メインの注: 応答を要約せずに写すのが原則だが、写しの分量を抑えるため、指摘の型の文を短く整えた。位置・逐語・解消の条件は応答のまま。）
