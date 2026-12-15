# review-R2（round 2・推奨 minor）

（メインの注: 写しの分量を抑えるため文を短く整えた。位置・逐語・解消の条件は応答のまま。）

## 1. 接地

- M1 Mantwill（mantwill.txt:68-70）「discriminatory fingerprinting signatures and inter-individual variability in behaviour have consistently been interpreted or assumed to be related」・(:83-85)「a detailed, multi-layered statistical analysis is necessary to investigate if such a relationship can be verified empirically」
- M2（:375-378）「edges selected in prediction need to covary with behaviour, whereas fingerprinting is impartial to the source of edge variability」
- M3（:331-333）「To address the many degrees of freedom in the design of the analysis, we also show that our findings are highly robust against varying methodological choices」
- M4（:328-330）「as a positive control, we directly used the edges with the highest discriminatory potential for the prediction of behaviour」
- T1 Taylor（taylor.txt:32）「Bolded entries represent significant improvements over the STL model」・(:26)「the personalized models significantly outperformed ( p < .05) both the STL and MTL - moods approaches」
- T2（:1）「a generic, omnibus machine learning model trained to predict mood is inherently limited in the performance it can obtain」
- T3（:1）「making reasonable personalized predictions even in the absence of any labeled training data for a new person」

## 2. 評価表

a 4（主張を地図に絞り、操作上と実質の分かれを分けた。副の地図は実際には揃えていない）・b 3（U は 5 種のままで地図の全体がこの U に乗る・R の FA_vol の門が非対称）・c 3（予測の主の量を実データとつなぐ逆の引きが前もって無い）・d 3・e 点なし・f 4（先行を検証も反証もしないと明記・中身は範囲外）・g 4（停止・削る順・回し直し・欠けがコードと一致。残るのは削った後の分母と FA ≤ 0.1 の確率の前提）。

## 3. 指摘

- N1 [major] 予測の U（と Ue）が陰性対照 5 種だけで決まり、その揺れが地図の全体にかかるのに、区間にも確率にも入っていない
  - 位置: conditions.md l.233・l.245「1/6 なら約 0.329 である」・l.237・summarize.py l.87-98
  - 理由: U を条件にした偽陽性率はおよそ Beta(1,5)（平均 1/6）の幅で揺れ、地図 20 種・FA 20 種・FA_vol 15 種が同じ U を共有する。Clopper–Pearson と MCSE はこの共有の揺れを含まない。U の揺れを混ぜると FA ≤ 0.1（20 種で 2 種以下）を満たす確率は約 0.50（Σ_{x≤2} C(20,x)B(x+1,25−x)/B(1,5)）。M3。
  - 解消: (a) U の揺れを開示し l.245 の確率を書き直す、または (b) U を 2 本作って交差させる（例: 種 0〜4 と 5〜9）。「DR の区間は U を条件にしたもの」と一文足す。
  - 自信: 高
- N2 [major] 「名目をそろえた」副の地図は、予測の良い側の条件を見分けに課していないので揃えていない
  - 位置: l.234・l.235・l.247・summarize.py l.74-75
  - 理由: 副の見分けの偽陽性率は 1/6 に近く、予測は良い側の条件で 1/6 より下がる。副の地図は見分けを有利にしすぎ、見分けの側の FA ≤ 0.1 の篩で「見分けだけ」が落ちやすい。「揃えると種類が変わる」は作りと篩の結果になりうる。M2。
  - 解消: 「中央値の条件の上限をそろえた副の読み」と呼び直す。l.247 の文の型に両方の実際の FA（点と区間）を必ず添える。種類が変わったセルは両方の FA の区間が重なるときだけ「名目の違いで生じうる」と書く、などの規則を前もって決める。
  - 自信: 高
- N3 [major] R の FA_vol を門に使う規則は、全体の短さに対して 2 つの物差しで非対称に働く
  - 位置: l.109・l.236・l.264・summarize.py l.136-141・196-201
  - 理由: 見分けの p ≤ 0.05 は全体の短さに影響されないが、予測の U は長い記録の陰性対照で作るので短い記録と比べてずれる。l.264 が「同じ意味で並べない」としながら同じ値を門に使うのは食い違い。FA_vol は 15 種で「≤ 0.1」は 1 種以下（20 種の FA より厳しい）ことも書かれていない。
  - 解消: R の分かれる領域では FA_vol を門に使わず並べるだけにする、または全員を同じ倍率 0.5 で切った陰性対照から U を作る。15 種で「≤ 0.1」がいくつまでか・満たす確率を書く。
  - 自信: 中
- N4 [minor] 実務家の問いへの橋が前もって決まっていない
  - 位置: l.29・l.246
  - 解消: 記述（判定に使わない）として「予測の主の量の種の範囲が 5×10⁻⁴ を含むセルの一覧」とそのセルの見分けの DR を並べる規則を足す。分かれる領域の文に λ と目安の印を添える。主張にしないと書く。
  - 自信: 中
- N5 [minor] 「両方」と「境い目」には偽陽性率の篩がかからない（summarize.py l.192・conditions.md l.245）
  - 解消: それぞれの側の FA と FA_vol の超えの印を付ける規則を足す（数え方は変えない）。P-RULE に境界を入れる。自信: 高
- N6 [nit] 削る順 (4) で FA の分母が 10 種になるのに文の型は「/20」（l.219・l.246・l.245）
  - 解消: 「<a>/<n>」にし、10 種のときの確率を併記。自信: 高

## 4. 引き継ぎの判定

1 解消（副の地図に新しい穴: N2）・2 解消（注記で）・3 解消・4 解消・5 一部（U は 5 種のまま: N1）・6 解消・7 解消・8 解消・9 解消・10 一部（約束のみ・凍結のコミットで確かめる）・11 解消・12 解消。

## 5. 総合の推奨

minor。major の 3 件は読みの規則の文と summarize.py の小さな変更で直せる。設計・停止・削る順はコードと一致。N1・N2 は分かれの核の読みに直結し、凍結の前に文と P-RULE に入れる。N3 はどちらの扱いかを 1 つ決めればよい。

## 6. 読めなかった範囲

読んだ: conditions.md 全体・summarize.py と run_plan.py の全体・rep.py は Grep の一部・mantwill.txt l.1-140 と l.325-424・taylor.txt は Grep の断片。読んでいない: SEED・run.sh・ほかの scripts・results の JSON・固定して読み込むファイル。注入の疑い: なし。
