# review-R3（立場: シミュレーションによる手法評価・並べ替え検定・事前登録の方法論の番人・下位人格: 過剰主張と分析者の自由度の摘発者）

（メインの注: 写しの分量を抑えるため、指摘の型の文を短く整えた。位置・逐語・解消の条件は応答のまま。）

## 1. 接地

- G1 Morris（morris.txt:115）「Choose a value of nsim that achieves acceptable Monte Carlo SE for key performance measures.」
- G2 Morris（:124・129）「Compute estimates of performance and Monte Carlo SEs for these estimates.」「Include Monte Carlo SE as an estimate of simulation uncertainty.」
- G3 Morris（:119–121）「Set the random number seed once per simulation repetition.」「Store the random number states at the start of each repetition.」「If running chunks of the simulation in parallel, use separate streams of random numbers」
- G4 Siepe（siepe.txt:759・763–766）「Not providing justification and Monte Carlo uncertainty coupled with a small number of simulation repetitions」「Not clearly defining how performance measures are aggregated」「Not reporting Monte Carlo uncertainty」「Not reporting convergence」
- G5 Siepe（:777–779）「Only 8% of the studies provided a justification for the specific number of repetitions used, while only 3% of these actually performed a calculation of the required number of repetitions」
- G6 Phipson & Smyth（phipson.txt:65–66・70–71）「substituting unbiased estimators for exact p-values often increases the type I error rate of the test」「exact p-values that do control the type I error rate correctly are readily available for little or no additional computational cost.」

## 2. 評価表

| 項目 | 点 | 所見 |
|---|---|---|
| a | 4 | 主張を地図に絞り読まないことを列挙（:11–22）。少数で予測の規則の作りから結果が決まる疑いを読みの形が書いていない（指摘 4）。 |
| b | 3 | 名目の誤りの率が違う（E1 0.05・予測は U が 5 種の最大なので交換可能なら上限 1/6）。R の量の帰無は P と揃わず全体が短くなる（指摘 5）。 |
| c | 3 | E1 の p は (1+b)/(m+1)（eye.py:237）で G6 に適う。鍵の表・門と変異・開示は持ち帰れる作法。種が 6〜10 で地図の粒度が粗い。 |
| d | 3 | ADEMP の要素はあるが D1〜D8 と V1 に散る。ADEMP の一覧が無い。 |
| e | なし | 投稿先未定。 |
| f | 3 | シミュレーション研究の計画と報告の標準（ADEMP・MCSE）への参照が無い。 |
| g | 3 | (i) 種の数の根拠と MCSE、(ii) 失敗・欠けた複製の扱い、(iii) 門の記録が凍結するコードと結びつかない、(iv) 予算を CLI で変えられる。 |

## 3. 指摘の一覧

1. [major] 種の数（10・6・15）に根拠が無く MCSE も示さないので、「≥ 0.8」の判定が偶然に大きく左右される
   - 位置: conditions.md:215・:217・:228「（6 種なので、0.8 は 6 種中 5 種以上）」・:21
   - 理由: 本当の DR が 0.8 でも 10 種中 8 種以上は約 0.68、0.7 でも約 0.38。MCSE は約 0.13。5/6 の区間は約 (0.36, 1.00)。種の数の根拠は時間の見積もり（:318）のほかに無い。G1・G4。
   - 解消: 主要な指標ごとに目標の MCSE と種の数を書く。届かないなら「±0.13 の誤差を持つ」と前もって書き、L80 と分かれる領域の誤分類の率（本当の DR が 0.6 と 0.9 のときに「≥ 0.8」になる確率）を開示する。DR に MCSE を添える。
   - 自信: 高
2. [major] 2 つの物差しの名目の偽陽性率が違うので、分かれる領域の数えの規則が非対称に働く
   - 位置: conditions.md:214・:223・summarize.py:68–71
   - 理由: 予測は交換可能なら上限 1/6、E1 は 0.05。「FA ≤ 0.1」（10 種中 1 種以下）を満たす確率は名目 0.05 で約 0.91、1/6 近くで約 0.5。「予測だけ」が数えから落ちやすく「見分けだけ」が残りやすい。size を揃えた比べになっていない。
   - 解消: (a) 予測の名目の上限を明記する、(b) 両方の FA を同じ陰性対照で揃えた閾値で読み直す補助の地図を前もって定める、または名目 ≈ 1/6 と並べて書く、(c) FA ≤ 0.1 が 10 種では偶然に依ることを書くか、閾値を物差しごとに定める。
   - 自信: 中（予測の実際の FA は良い側の条件で 1/6 より下がる）
3. [major] 失敗した複製と欠けた複製の扱いが決まっておらず、report が欠けを黙って飛ばす
   - 位置: run_plan.py:261–263「if not os.path.exists(p):\n            continue」・conditions.md:205
   - 理由: 欠けた複製を数えずに分母を縮める。EM の非収束・例外の扱いも条件に無い（scripts に except・converg が 0 件）。G4「Not reporting convergence」。
   - 解消: kept の複製がすべて揃わなければ report を出さない（または欠けた番号と分母を必ず出す）と書き、コードもそうする。失敗した複製の規則と、EM の非収束を記録して報告する規則を決める。
   - 自信: 高
4. [major] 少数では予測の検出は規則の作りからほぼ起こらず、読みの形に書かれていない
   - 位置: conditions.md:89・:154・:236
   - 解消: 規則の作りから届きにくいことを読みの形に書き、少数で予測が 0 でも経験的な主張にせず「この検出の規則の作りによる」と読む。
   - 自信: 中
5. [major] R の量の帰無は P と揃っておらず全体が短くなる方へずれる。主の陰性対照の U を当てると、量のばらつきと全体の短さが交絡する
   - 位置: conditions.md:98・:99・:215
   - 理由: P の倍率の幾何平均は 1、R は 0.5。R の FA_vol は「全体に短い」ことにも反応しうる。
   - 解消: R の量の帰無の U を同じ切り方の全体の短さで作った陰性対照から取る、または R の FA_vol を「量の違い＋全体の短さ」と読むと前もって書き P と並べない。設計の理由と帰結を書く。
   - 自信: 中
6. [minor] 門と変異の記録が凍結するコードと結びついていない
   - 位置: results/mutations/mutations.json:2「"ok": false」・:64–70・conditions.md:329
   - 理由: selftest_quick.json と mutations.json に code_hash もコミットも無い。full の selftest は直す前のコードの値。G3 の精神。
   - 解消: 凍結するコミットで full の selftest と変異を回し直し、各 JSON に code_hash と HEAD を書く。mutations.json の ok が true を凍結の条件にする。
   - 自信: 高
7. [minor] 変異が捕まえるかを確かめていない門がある（並べ替えの p・帰無の門・正の対照）
   - 位置: conditions.md:303・:289–300・:285・:284
   - 理由: E1 の p から +1 を外す・置換を崩すなどの変異で P-PNULL が赤になるかを示していない。「0.10 以下」は size 0.08〜0.09 の緩い検定も通しうる。P-POS の 0.75 は規則の 0.8 より緩い。G6。
   - 解消: 少ない種（例 20 種）で緩くした E1 の変異で P-PNULL が赤になることを一度示す、または P-PNULL の検出の限界を書く。P-POS の閾値を揃えるか理由を書く。
   - 自信: 中
8. [minor] 予算の閾値を CLI で変えられる。見積もりが 1 本の陰性対照だけに基づく
   - 位置: run_plan.py:297「budget = opt("--budget-hours", BUDGET_H, float)」・:176–180・conditions.md:204
   - 解消: 240 以外で回したら逸脱と書く（またはコードで拒む）。途中で超えたときの規則を決める。
   - 自信: 中
9. [minor] 較正の不確かさが横軸に入らない。段の格子をいつ決めたかの開示が無い
   - 位置: conditions.md:104・:109・:317・:115
   - 解消: 較正の書き手を変えたときの g_cal のばらつき（ブートストラップ）を並べる量に入れる。格子と面の段を決めた時点を開示に一文で書く。
   - 自信: 中
10. [nit] 「同じ種の段どうしは λ だけが違う」（:184）は言い過ぎ。当てはめの鍵は複製の番号を含む（:188–189）
    - 解消: 「土台のセッションと δ は共通・当てはめの乱数は複製ごと」と書き直す。自信: 高
11. [nit] p がちょうど 0.05 の境界は起こらない（eye.py:237・m = 2000 なので実際の閾値は 100/2001）
    - 解消: 実際の閾値を 1 行で書く。自信: 高

## 4. 総合の推奨

major。E1 の p・鍵・削る順・開示は基準をよく満たす。種の数の根拠と MCSE が無く（1）、分かれる領域の数えが size の違いで非対称に働く（2）。欠けた複製（3）・少数と R の量の帰無の読み（4・5）を凍結の前に規則として固める必要がある。

## 5. 読めなかった範囲と注入の疑い

全体を読んだ: conditions.md・summarize.py・run_plan.py・results/mutations/mutations.json・results/selftest_quick.json。eye.py・ten.py・rep.py は Grep で当たった行だけ。scripts は except・converg・nan・isfinite の Grep だけ。接地は morris.txt:108–132・siepe.txt:755–789・phipson.txt:60–71 と前後。読んでいない: SEED・run.sh・pinned7.py・base_p.py・base_r.py・transform.py・writers.py・oracle.py・count_holdout.py・selftest.py・check_mutations.py・results の他の JSON・先行の物差しのファイル。変換・較正・袋の実装が条件どおりかは確かめていない。注入の疑い: なし。
