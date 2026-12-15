# review-R1（round 2・推奨 minor）

（メインの注: 写しの分量を抑えるため文を短く整えた。位置・逐語・解消の条件は応答のまま。）

## 1. 接地

1. Conijn（conijn.txt:80-83）「Keystroke features may be multiply determined, and are sensitive to a variety of factors. In addition, keystroke features are not independent, and will, at least to some extent, overlap in the cognitive processes they are representing.」
2. Conijn（:183-185）「…such as the number of, length, and location of interkeystroke intervals or pauses」・(:192-195)「Pauses before words are considered to reflect planning, retrieving, verifying, or editing processes, while pauses within words are considered to be related to typing skills」
3. Conijn（:201-203）「The number of deletions is argued to be related to revision processes (Van Waes et al., 2014), but also to lower-level aspects such as keyboard efficiency (Grabowski, 2008).」
4. Conijn（:26-27）「keystroke features are sensitive to small differences in the writing tasks at hand.」・(:808-810)「caution should be taken when generalizing the effect of these features across tasks」
5. Teh（teh.txt:16）「keystroke dynamics are to behavioral biometrics where variability of typing is expected appear across different sittings」・(:13)「Typing pattern of a human may gradually change following the accustomization towards a password, maturing typing proficiency, adaptation to input devices, and other environmental factors.」
6. Teh（:38）「suitable timing resolution is important so that the keystroke timing vector generated can characterize user typing cadence in the right precision.」・「[ 3 ] suggested that the combination of both DT and FT produced a better result than using them independently.」

## 2. 評価表

a 4（読みを改め主張は根拠に見合う。D2 :90 の「休止を消さない」は両側が休止のとき成り立たない）・b 3（c < 0 の休止の数への漏れが 1 つ残る・λ の目安が同じ物差しでない・1999 と 2000 への溜まり・直しの符号で削除の種類が違う）・c 4・d 3・e なし・f 4・g 4（λ の目安の印で、混ぜの面と土台 P でどの目安と比べるかだけ決まっていない）。

## 3. 指摘

1. [minor] 直しの c < 0 で、両側が休止の連なりを除くと休止が 1 つ減る。「休止を消さない」と書いてあるが門が無い
   - 位置: conditions.md:90「…大きい方にする（…）。こうして連なりの前後の休止を消さない。」・transform.py:78「`keep = max(pr[i][0] - t_prev, pr[j + 1][0] - pr[j][0])`」・conditions.md:296（P-FACE は c > 0 だけ）・selftest.py:97・:108-109（両側が休止の列が無い）
   - 理由: 両側が 2 秒以上なら f5 が 1 減る。連なりの中の休止も消える。「止まる → 消す → 止まる → 打ち直す」は典型の形。Conijn:183-185。
   - 解消: D2 の文を「大きい方を残す。両側が休止なら休止は 1 つ減り、連なりの中の休止も消える」に直す。c < 0 で減る休止の割合を記述として並べる。P-HAND に両側が休止の列を 1 本足す。
   - 自信: 高
2. [minor] λ の目安が、入力の λ と実際の記録の統計の標準偏差を比べており同じ物差しでない。偏りの向きと、混ぜの面・土台 P の規則も無い
   - 位置: conditions.md:129・anchor.py:47-57
   - 理由: (a) 変換で実際に入る差は λ より小さい（1999 の上限・2000 の下限・q の頭打ち・足した押下が分母も増やす）。(b) 目安は書き手の中の揺れと課題の構成を含み大きめに出る（Teh:16・Conijn:26-27, 808-810）。(a)(b) とも印が付きにくい向き。(c) 混ぜの面でどの目安と比べるか、P を R の目安と比べるかが決まっていない。
   - 解消: 較正の書き手に変換をかけた後の記録に anchor.py と同じ統計を当て、決めた λ での書き手の間の標準偏差から λ = 0 の値を引いたもの（実際に入った差）を目安と並べる。目安は上限寄りと明記する。混ぜは「どれか 1 つの成分が目安を超えれば印」などと 1 通りに決める。P の扱いも書く。
   - 自信: 高（(a)(c)）・中（(b)）
3. [minor] 上限 1999 と下限 2000 で間隔がその値に溜まり、どれだけ溜まるかが記録されない
   - 位置: conditions.md:86・:87
   - 理由: λ = 2・δ = 1 で a ≈ 7.4、ためらいの間隔の大半が 1999 に張りつく。b < 1 では休止が 2000 に溜まる。記号化が拾う差の一部がこの人工の塊から来うる。Teh:38。
   - 解消: 較正の組と複製ごとに、上限と下限に止められた間隔の割合を並べる量に足し、面の文に添える。
   - 自信: 高
4. [minor] 直しの面は増やす向きと減らす向きで変える削除の種類が違う（開示は長さだけ）
   - 位置: conditions.md:91・:92
   - 理由: c > 0 は休止を伴わない流れの速さの誤字の直しだけを足し、c < 0 は推敲の連なりも除く。Conijn:201-203。打ち直す字が alphabetic でカテゴリの分布も少し動く。
   - 解消: 「c > 0 は休止を伴わない短い誤字の直しだけを足す。c < 0 は推敲の連なりも除く。直しの面の DR はこの非対称を含む」と D2 の開示と読まないことに書く。
   - 自信: 中
5. [minor] 土台 R の「押下」は CoAuthor のエディタの出来事で、休止には言語モデルの提案とのやり取りの時間が入る
   - 位置: adapters/coauthor.py:4-8「…Suggestion events and insertions by the language model are not key presses.」・conditions.md:18
   - 解消: 読まないことに「R の押下はエディタの出来事で、休止には言語モデルの提案とのやり取りの時間が含まれうる。休止と直しの面の R の結果はその環境に条件づく」と足す。
   - 自信: 中
6. [nit] 小さい食い違い: transform.py:88 の r は連なりが 0 本のとき足し算の効き方になる。anchor.py:24-25 の gaps は頭の間隔を含まず、transform.py は含む。
   - 解消: D2 に一文ずつ書く。自信: 高

## 4. 引き継ぎの判定

1 解消・2 解消・3 一部（c < 0 の両側が休止: 指摘 1）・4 一部（指摘 2）・5 解消・6 解消・7 解消・8 解消（書く範囲として）・9 解消（文として。凍結のときに確かめる）。

## 5. 総合の推奨

minor。round 1 の 3 つの major は構造として塞がった。新しい major は無い。残るのは指摘 1・2 で、文の訂正と判定に使わない記述で閉じる。指摘 3〜5 は開示と記述だけ。再査読は要らないと見る。

## 6. 読めなかった範囲

読んだ: 依頼文・context-A・carryover-R1・conditions.md 全体・transform.py・anchor.py・oracle.py・writers.py・adapters/coauthor.py。読んでいない: conijn.txt 843〜1036 行・teh.txt は Grep の一部・base_p・base_r・rep・summarize・run_plan・count_holdout・pinned7・check_mutations は一致行だけ・selftest は 89〜122 行と一致行・SEED・run.sh・results・固定の物差しのファイル。注入の疑い: なし。
