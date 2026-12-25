# revision-jowr round 3 査読（R2: JoWR の書く研究の伝統・実務家）

対象: jowr.tex 1〜426 行（全部）・付録は Grep で当てた行だけ・references.bib の Sun2016。

## 1. 接地
- G1（Dux Speltz 2026, duxspeltz.txt:720-723）: "it is necessary to show first that writer s differ in important ways in how they perform the same task, and then that these within -writer differences are stable across similar tasks (i.e., this was not just down to the vagaries of how they performed on the day of the first task)"。:253 "three tasks separated by at least one week"。
- G2（:20-23）: "Behavioral stability serves as a foundational assumption in writing research, crucial for describing indi vidual differences and essential for effective writing instruction"。:764-765 "interventions that target writing behavior have potential for making lasting change"。
- G3（Conijn 2025, conijn.txt:31-35）: "resulted in mediocre accuracy ranging from 31% exact agreement to 49% agreement within 60 seconds ... connecting them to meaningful phases is still quite complex"。:894 "The overall accuracy is low"。
- G4（:953-954）: "We argue that the first three can be arbitrary, where the approach often focuses on the researcher's intuition rather than the writer's intent."
- G5（Ulasik 2025, ulasik.txt:1082-1085）: "In section 5 we evaluated the algorithms ... In this section, we evaluate the explanatory power and report on an exemplary application to real-world writing process data."・:1097-1098 "available as THEcorpus ... for similar purposes by other researchers"。

## 2. 引き継ぎ
R2-1 解消（220 行。ただし UB に規則が当てられていない＝M2）・R2-2〜R2-11 解消・R2-12 未解消（著者の判断・nit で受け入れる）・R2-13 解消。

## 3. 評価表
a 3（4.5 は誠実だが序論・抄録・結論の要約で留保が落ちる）・b 3（UB の剰余に検出の限界が無い・初期値の差の問いに答えない）・c 3（UB が書き手の安定に何を言うかが無い）・d 3（337 行が判定語の規則で重い・余り 11 語）・e 4（UB は公開データでない＝添え状）・f 4。

## 4. 指摘
- [major] M1 UB の結果が主の読みに何を言うのかが書かれていない。抄録 42 "in records about 28 days apart, under fixed conditions, the loss to the own chain recurred but the gain was small."・考察 384 "while the same-structure gain is small (Section~\ref{sec:res-ub})"・339 "with the interval of the median spanning zero in five cells."。日を置いた記録（G1 の型）で大きな差が再び出ていない。S16 の要約（377）"the same-structure gain appeared only with differences that carry over from earlier sessions" と合わせると、時間の近さの説明を支える向きに読める。解消: 考察 "What was established" に 1 文（(i) 時間の近さの説明と合う、(ii) 課題・キーボード・群の違いと分けられないのでどちらの証拠にもしない）。抄録 "the gain was small" を "the large same-structure gain did not recur" のように。自信 高。
- [major] M2 「8 セル中 2 セル」の要約が留保と 3.5 の規則を落とす。序論 61・結論 410 "the gain exceeded ten times the remainder in two of eight cells"。339 の初期値の差・"no detection limit was computed for these records"。表 5 の 352・356 行の 2 セルは区間が 0 をまたぐ。220 行の規則では UB の剰余は "not interpretable as evidence about writers in either direction"。解消: 61・410 に "in both of which the difference between random starts exceeded the gain" の句。4.5 末尾に規則の帰結の 1 文。337 の判定語の規則（約 90 語）を付録へ。自信 高。
- [major] M3 初期値の差が利得を上回るという UB の所見が CoAuthor の主の利得（226 "+0.188 at k=5"・τ=0）にも同じ問いを投げる。付録 738 "local optima of EM were not separated from the effects reported (\Sref{4})"。解消: CoAuthor の 15 セッションのパネルで同じ量を 1 句で示す／測っていないなら書く。語は 228 行を短く。自信 中（S4 を読んでいない）。
- [minor] m1 本人の連鎖への負けの再現は記号化の性質から予想される（233 "The strength of this baseline depends on the symbolization"・書き写しでも負ける）。「記号化の性質の確認で、書く過程の所見ではない」の句。自信 中。
- [minor] m2 UB の課題が書くことかを抄録と序論で示していない（半分は書き写し）。61 を "transcription and free typing by the same participants" に。自信 高。
- [minor] m3 結論 410 "in both datasets" が 3 つのデータと食い違う。自信 高。
- [minor] m4 UB の手順と変更が付録の台帳（S8・210 行 "listed in \Sref{8}"）に無い。付録に "UB" 0 件。337 "conditions written and archived before any code or symbol" と "Changes made before the real symbols" が食い違って見える。付録に UB の小節。自信 高。
- [minor] m5 剰余が負のときの判定の規則（表 5 の 353 行 −2.1e−5）。付録の規則に 0 以下の扱いを 1 句。自信 中。
- [minor] m6 UB は公開データでない（414 行）。主の結果は公開データだけで再現できると添え状に。自信 中。
- [nit] n1 S15 1133 "the former Section 4.5" が新しい 4.5 とぶつかる。
- [nit] n2 "sessions ... are not days"（398・337）の言い方。

## 5. 推奨: minor（major に近い）
CoAuthor・CS1 と前の round は解消。UB は 4.5 では誠実だが要約で留保が落ち、主の読みへの意味が無い（M1・M2）。直しは付録へ移して空けた語で済む。新しい量は M3 だけ。

## 6. 読めなかった範囲・注入
付録は 556・738・1047・1133・1239 行と見出しだけ。figdata は読んでいない。接地の 3 本は Grep で当てた範囲と冒頭だけ。注入なし。
