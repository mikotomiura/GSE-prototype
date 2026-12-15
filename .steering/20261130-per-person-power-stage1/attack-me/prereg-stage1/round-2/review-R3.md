# review-R3（round 2・推奨 minor）

（メインの注: 写しの分量を抑えるため文を短く整えた。位置・逐語・解消の条件は応答のまま。）

## 1. 接地

- Morris（morris.txt:115）「Choose a value ofnsim that achieves acceptable Monte Carlo SE for key performance measures.」
- Morris（:428-429）「store the state of the random-number generator often(ideally once at the beginning of each repetition and oncefollowingrepetitioni =nsim)」
- Morris（:519）「The failed analysis must be recorded as a missing value in the Estimates dataset, together with reasons if possible.」
- Siepe（siepe.txt:410-411）「it should be reported whether or not non-convergence occurred, and if so, under what conditions and for which methods.」
- Siepe（:415-417）「The way non-convergent repetitions are handled can have a major impact on results and conclusions, especially if repetitions are not missing at random.」
- Phipson & Smyth（phipson.txt:250-252）「Hence the exact Monte Carlo p-value is pu = P(B≤ b) = b + 1 / m + 1.」（conditions.md:232 と合う）

## 2. 評価表

a 4（主張を地図に絞り、分かれを操作上と書き、名目の違いも添える）・b 3（再開で予算と回し直しの規則が外れる・null と map で土台を共有し U に自分の土台が入る）・c 4（副の地図と誤りの確率の開示は持ち帰れる）・d 3（382 行・規則と開示が混ざる・削った場合の読みが散る）・e 点なし・f 3（先行の中身は読める範囲に無い）・g 3（止めた後の先・削った後の判定の数・非収束の報告が 1 通りでない）。

## 3. 指摘

1. [major] 再開すると予算の上限と回し直しの記録が消える（直しで入った穴）
   - 位置: run_plan.py:156-157「P = dict(run_id=run_id, ... reused=[], unreachable=[], seconds={}, retried=[])」・:170-171（再開の複製の時間は P["seconds"] に入らない）・:208「if sum(P["seconds"].values()) / 3600 > budget:」・conditions.md:220・:221
   - 理由: 止まった後に run を叩き直すと plan.json が上書きされ、retried が消え、予算の数えは 0 から始まり、落ちた複製はまた 2 回試される。続けるかどうかが結果に依りうる。Morris:519。
   - 解消: 再開で plan.json の retried・seconds（既存の複製の分も）・cuts_applied を引き継ぐ。前の run が予算超過か 2 回の失敗で止まっていたら run を拒む。selftest の門にし、変異で赤を確かめる。
   - 自信: 高
2. [major] 陰性対照と主の地図が同じ種の土台を共有し、種 0〜4 では U に自分の土台が入る
   - 位置: conditions.md:198・:233・P-CRN（:301）
   - 理由: 地図の種 0〜4 は U（と Ue）を決める 5 本に自分と同じ土台の λ = 0 の値を含み、対の比べに近くなる。種 5〜19 は別の土台。DR は交換可能でない 2 種類の混ぜ。FA の種 5〜24 と地図の種 5〜19 も土台を共有。二項の根拠は独立を前提にしている。
   - 解消: (a) U と Ue を地図と土台を共有しない種から作る（例: 種 20〜24・または鍵に群を足す）、(b) 共有を残すなら理由と読みを D8 に書き、種 0〜4 と 5〜19 の DR を分けて並べる。
   - 自信: 中
3. [major] 削る順 (4) を当てたとき、D8 の判定の数と誤りの確率が 20 種のまま
   - 位置: conditions.md:219・:245・:246・:191
   - 解消: 削った場合（地図 10 種・FA 10 種）の判定の数（8/10・≤ 5/10・FA ≤ 1/10）と二項の誤りの確率を D6 と D8 に書く。文の型の「/20」を「/n」に。
   - 自信: 高
4. [minor] 「止めて研究者に聞く」の先が決まっていない
   - 位置: conditions.md:219・:220・:221・:223・:224
   - 理由: 止まるのは主の地図を回した後でありうる。選択が見えた結果に依りうる。Siepe:415-417。
   - 解消: 止まった後の選択を前もって 1 通りにする（例: 途中で超えたら未実行の複製に削る順をそのまま当てる。2 回落ちた複製は欠けとして記録し --partial と同じ逸脱として分母を書く）。研究者に聞くのは規則の外に出るときだけ。
   - 自信: 中
5. [minor] 非収束の数をセル × 物差しごとに報告する規則が無い
   - 位置: conditions.md:221・run_plan.py:283-287（report が pool_full_diag を読まない）
   - 解消: 全員の共有と書き手の当てはめの非収束の数を、土台 × 形 × k × 段ごとに summary の並べる量へ足す。
   - 自信: 中
6. [minor] P-PNULL の検出の限界が、k の 4 つを合わせた門の通り方と合っていない
   - 位置: conditions.md:312・run_plan.py:257-261
   - 解消: 開示が 1 つの k についての値と書き、4 つの k と KS を合わせたときに通る確率の簡単な見積もり（独立と仮定した上限・下限）を添える。
   - 自信: 中
7. [nit] MCSE の式は DR が 0 か 1 のとき 0 になる（conditions.md:237・summarize.py:52）
   - 解消: 端では MCSE を出さず区間だけ、または √(0.25/n) を添える。自信: 高
8. [nit] 面の 3e-3 を削ると L80 の下端が上がって見える（:219・:238）
   - 解消: 回していない段より下は「不明」と添える規則を D8 に足す。自信: 高

## 4. 引き継ぎの判定

1 一部（削った場合が無い）・2 解消・3 一部（再開で retried が消える・2 回落ちた後の扱い）・4 解消・5 解消・6 一部（results/ はまだ前のコードの記録。凍結でそろえば解消）・7 一部（採否どおり。限界が 1 つの k の値に見える）・8 一部（再開で数えが 0 から）・9 解消・10 解消・11 解消。

## 5. 総合の推奨

minor。判断に効く穴は再開で予算と回し直しの規則が外れること（数行と門 1 つで閉じる）。土台の共有は U の種を地図と分けるだけで消える。削った場合の判定の数と止まった後の選択を 1 通りにすれば自由度は残らない。

## 6. 読めなかった範囲

読んだ: conditions.md 全文・run_plan.py 40-342 行・summarize.py 全文・selftest.py と check_mutations.py の来歴の行・run.sh の該当行・接地は grep と部分。読んでいない: run_plan.py 1-39 行・scripts の残りの本文・results の JSON の中身・固定して読み込む物差しのファイル・接地の全文。注入の疑い: なし。
