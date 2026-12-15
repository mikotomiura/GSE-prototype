# review-R1（立場: 打鍵の記録の手法〔書きの過程の研究と打鍵の生体認証〕・下位人格: 差の入れ方と記号化を疑う懐疑家）

（メインの注: 写しの分量を抑えるため文を短く整えた。位置・逐語・解消の条件は応答のまま。）

## 1. 接地

- C1 Conijn conijn.txt:183-185「Cognitive load, or planning and revising processes in general, are commonly related to duration features, such as the number of, length, and location of interkeystroke intervals or pauses」・:191-194「Several studies also distinguish between different pause locations, such as between words or between (sub)sentences, or between and within words. Pauses before words are considered to reflect planning ... while pauses within words are considered to be related to typing skills」
- C2 Conijn :201-203「The number of deletions is argued to be related to revision processes (Van Waes et al., 2014), but also to lower-level aspects such as keyboard efficiency (Grabowski, 2008).」
- C3 Conijn :808-810「caution should be taken when generalizing the effect of these features across tasks, because these features might differ merely as a result of the task, rather than as a result of the variable of interest」・:786-789「Keystrokes are found to be sensitive to other factors, such as handedness, keyboard type ... typing and writing experience and abilities, environmental conditions」
- C4 Teh teh.txt:38「Both dwell time (DT) and flight time (FT) are often extracted as feature vector for static authentication.」
- C5 Teh :16「More importantly keystroke dynamics are to behavioral biometrics where variability of typing is expected appear across different sittings」・:36「A solution is needed to compensate the changes of legitimate user's gradual typing cadence over time.」
- C6 Teh :38「Uniqueness associated with how dissimilar an intruder's input pattern compared to the reference template while consistency implies to what degree a user's typing pattern matches the enrolled template during registration.」

## 2. 評価表

- a 4: 主張を地図に絞る（:15-22・D8）。D8:229「記号化を通る量が小さい」は差の入れ方が原因の可能性を切り分けていない。
- b 2: 休止の面が f5（休止の数）と直交する。R で袋を書き手の間で使い回し、評価のセッションが他人の学習に入る（P-SPLIT は検査しない）。面の間の漏れ。
- c 3: λ に実際の個人差の目安が無い。
- d 3: 規則が詰め込まれ D8 まで長い。面の操作の定義を示す 1 行が無い。
- e なし: 投稿先未定。
- f 3: 3 つの面の作りを打鍵の記録の文献（休止の位置・削除・dwell と flight）に結びつけていない。
- g 4: 種・鍵・段・二分法・削る順・境界・届かない段は 1 通り。mutations.json の ok=false の回し直しと、P-CENTER の閾値を値を見た後に決めたこと（:316・開示済み）。

## 3. 指摘の一覧

1. [major] 休止の面は長さしか変えず、記号化の休止の量（f5 は数）と直交する。届かないことを記号化のせいとは読めない
   - 位置: conditions.md:78・:77・:229・symbolizer.py:137「f5 = float(sum(1 for a, b in zip(presses, presses[1:]) if max(0, b[0] - a[0]) >= pause))」（pause_threshold_ms = 2000）
   - 理由: 2 秒以上の間隔の数と位置が変わらず、速さは 1999 で止めるので新しい休止も生まれない。届く経路は無音の tick の数と α の段だけ。開示 3（:317）の休止の得の小ささもこれで説明がつく。C1。
   - 解消: (i) 休止の面に頻度の成分を入れる（2 秒未満の間隔を確率で 2 秒以上へ・頻度を exp(c) 倍）、または (ii) 面を「既にある休止の長さ」と名乗り直し、D8:229 の読みを「この変換と記号化の組み合わせを通る量が小さい」に改める。速さの 1999 の上限が設計の選択であることを明記する。
   - 自信: 高
2. [major] R では袋のセッションを書き手の間で使い回すので、w の評価のセッションの土台が、他人の学習と w を除く共有・神託の比べの連鎖に入る。P-SPLIT は単位の番号しか見ない
   - 位置: conditions.md:40「書き手の間の使い回しは許す」・:121（2,085 本は袋 875 件の約 2.4 倍）・selftest.py:261-267・oracle.py:73-82・conditions.md:105
   - 理由: λ = 0 では U と g_w(0) が吸収しても、λ > 0 では漏れの効き方が λ に依る。袋が小さい R でだけ起き、D8:224 の R と P の比べに混ざる。:41 の重なりの記述は門ではない。
   - 解消: (a) 評価の単位の袋の番号を、その複製の他の書き手の単位と神託の他人の記録から除く（875 件で足りるか数える）、(b) できないなら漏れの割合を複製ごとに出力し、交絡として D8 に書く。P-SPLIT を袋の番号の水準で検査し、変異で赤になることを確かめる。
   - 自信: 高（rep.py と eye.py は読んでいない）
3. [major] 面の間に漏れがあり、面の間の比べが 1 つの面の効果を測っていない
   - 位置: conditions.md:81・:82・:230・P-FACE（:270）
   - 理由: c < 0 で連なりを除くと後の 2 秒以上の間隔も詰められて f5 が減る。c > 0 で足す押下の間隔は次が休止なら 1999 になり f1 を大きくする。C2。c > 0 は Geom(0.5) で短い連なりしか足さず記号 25 の割合が c の符号で非対称。q は min(1, ·) で頭打ち（λ = 2 で r · (e^4 − 1) が 1 を超えうる）。
   - 解消: P-FACE に、直しの面が 2 秒以上の間隔の数と 2 秒未満の分布を変えない（または変える量を出す）検査を足す。c < 0 では連なりの後の休止を保つ。足す押下の間隔は土台の削除の間隔の分布から取る。頭打ちと非対称を開示する。
   - 自信: 中
4. [major] λ の範囲と段 g* に、現実の個人差の大きさの目安が無い
   - 位置: conditions.md:71・:15
   - 理由: λ = 2 では書き手の 95% が約 1/55〜55 倍に散らばる。C6。
   - 解消: 取り置きと袋の外の公開の値（文献の書き手の間の対数 IKI の SD など）を記述として添え、λ をその倍数でも並べる（判定に使わない）。または目安を超える段に印を付ける規則を D8 に書く。
   - 自信: 中
5. [minor] P の流れの flight が f1 の正規化の下端に張りつき、速さの面の効き方が向きで非対称
   - 位置: conditions.md:329「f1 の中央値 146」・constants.json:14「"beta": {"f1": 150.0, ...}」・symbolizer.py:45-49
   - 解消: 速さの面で δ の符号ごとの g_w^net を並べる、または P-CENTER の f1 の条件を「中央値が β より上」に改める。自信: 中
6. [minor] 記号化が落とすものの一覧が条件に無い
   - 位置: symbolizer.py:52-56（dwell は synthetic_release_ms = 100 に固定）・:5-7「No key identity or text is used」・conditions.md:72-73
   - 解消: 「読まないこと」に、記号化は時刻とキーの区分だけを使い dwell・キーの組・語や文の境界の位置を持たないので、この地図はそれらの個人差について何も言わない、と書く。自信: 高
7. [minor] 速さと休止の変換はセッションの時間を変え、記号の数（1 秒 1 記号）が δ と共変する
   - 位置: conditions.md:76・symbolizer.py:309-310
   - 解消: 学習の記号の数と δ の相関を並べる量に足す。自信: 中
8. [minor] R の袋が課題の違う記録を混ぜているなら、書き手ごとに課題の構成が偶然で揺れる
   - 位置: conditions.md:16。C3。
   - 解消: 課題の区分があれば書き手ごとの課題の構成を記述として出す。自信: 低
9. [nit] mutations.json の ok=false（context-A.md:65）
   - 解消: 凍結のコミットに回し直した ok=true を含める。自信: 高

良い点: 揺れと漂い（:88-92）は C5 に応える。U を種 0〜4・FA を種 5〜14 に分けた作り、届かない段の扱いを先に決めたこと、開示（:311-318）は凍結の作法として十分。

## 4. 総合の推奨

major。休止の面が記号化の休止の数と直交し「記号化を通る量が小さい」を切り分けられない。R で評価のセッションの土台が他人の学習と比べの連鎖に入り P-SPLIT が検査しない。直しの面が休止と速さに漏れ、λ に現実の目安が無い。

## 5. 読めなかった範囲と注入の疑い

conijn.txt は 170-229・760-819 行と grep の行だけ。teh.txt は grep の文だけ。通しで読んだのは conditions.md・transform.py・symbolizer.py・constants.json。selftest.py は 116-127・252-268 行、oracle.py は 60-85 行と grep、writers.py・check_mutations.py は grep だけ。読んでいない: SEED・run.sh・pinned7.py・base_p.py・base_r.py・rep.py・summarize.py・run_plan.py・count_holdout.py・results の JSON・D5 の固定の物差し。注入の疑い: なし。
