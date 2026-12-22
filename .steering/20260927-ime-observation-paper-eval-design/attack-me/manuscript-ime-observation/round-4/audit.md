# 意図の監査役 — round 4（対象物 `c0a60606`）

（届いた応答の要旨と逐語の引用を保った写し。体裁を詰めた。パスは manuscript\ から先。）

## 1. 意図にあって対象物に無いもの
- 1-1（中）走らせる前に記録した「読み方」が守られていない（分析 2）。判断 244: 「`no_time` が長さをそろえて近い偶然になれば『主に読みの長さの手がかりによる』と書く。ならなければ『長さの手がかりを除いても残る』と書く」（判定は K=10 と K=100 の両方）。結果は K=100 で近い偶然でない → 記録に従えば「残る」。本文は前者: recoverability.tex:76 "Most of the accuracy therefore came from the length of the reading"・discussion.tex:34 "Two exploratory analyses locate most of this in the length of what was typed"・conclusions.tex:18。declarations.tex:116-117 "what each compares and how its result would be read were recorded before it was run" は記録どおりに読んだように受け取れる。開示が無い。
- 1-2（中）対象でない層が下がったことを書いていない（判断 244「対象でない層が下がった場合もそのまま書く」）。explore-alt-rules.tex:43,45-46,57: live off の S6 の recall が R_punct で 0.476→0.448、R_tab で 0.476→0.438、"received carry" が R_punct で 0.234→0.187。本文 results-agreement.tex:107-108 "Each change raised the recall of the scenario or layer that it addresses" だけ。
- 1-3（小〜中）登録が挙げた 4 つ目の不一致（ライブ変換が入で 2 回の Return・Escape の最初で閉じる）を評価しなかったことと理由が本文にも補遺の手順にも無い。
- 1-4（小）S10 の但し書きが半分（full-discussion.tex:39-42 は Tab とライブ変換の 2 つ。本文は Tab だけ）。
- 1-5（小）比例誤差の限界が本文に無い（context-B は限界に書くもの・判断 241 は書き足していない）。

## 2. 対象物にあって意図に無いもの
- 2-1（中）discussion.tex:21 "Agreement on macOS was therefore set by the rules rather than by their execution" が full-discussion.tex:65-67 の "mainly" と "relative to those of the reference" を落とした。discussion.tex:23-24 "The agreement of sessions inferred from keys is thus a property of the rules that infer them" は範囲の無い一般の現在形（示したのは規則と参照の組の性質）。全試行では R_all でも 0.690→0.792（explore-alt-rules.tex:19,23）で消えたのは約 3 分の 1 なのに、discussion.tex:22-23 "removed most of the disagreement" の文に主の範囲の限定が無い。limitations.tex:40-41 "they show that the rules set the agreement" にも範囲が無い。
- 2-2（中）"shows this directly" は論理の取り違え。別の規則の評価は規則の行と参照だけ（R0 は gt_pred）。「実行ではなく」は pred_obs が示す。
- 2-3（中）評価の語の後退: discussion.tex:17 "the logger carried its rules out closely"（値の参照なし）。
- 2-4（中）discussion.tex:37-38 "A log that writes no text can still reveal which of a few known texts was typed, as when the reader of a log holds the candidate texts, for example those of a copy task." 登録 §6.8 "matching a log against known final texts, is not evaluated"・full-recoverability.tex:108-109 と同じ。限界 45-47 にもこの項目が無い。
- 2-5（小）introduction.tex:23-24 の軸の文に「アプリを問わない口のうち」の限定が無い。コメント introduction.tex:2 に "bounds" が残る。

## 3. 矛盾
- 3-A 意図どうし: outline-shortened.md が判断 241・242 と context-B に反したまま（"新しい解析は足さない"・"bounds how closely" ほか）。context-B の比例誤差と判断 241。抄録の pooled と §6.1 "estimates are given as the ranges of their intervals"・主は層ごと・pooled は下限。
- 3-B 対象物の中: declarations.tex:103 "the rule by which the abstract and the conclusions select their estimates beyond section 6.1" と 113-115 "within section 6.1 ... the conclusions quote no estimate" が食い違う（103 は古い）。declarations.tex:109-110 "the accuracies ... at K = 10 and K = 100 in the abstract and the discussion" だが抄録は K=10 だけ。Code availability 38-42 は表と値の生成のスクリプトがアーカイブにあると書くが、表 5 と新しい値は 1.0.2 より後の results_tables.py で生成（50 行は探索の 2 本だけ）。OPS 93 行に例外が無い。results-agreement.tex:108-109 "excluded zero except for the recall of R_punct with live conversion off" は全試行でも R_punct の off の recall が 0 を含む（[−0.001, +0.006]・explore-alt-rules.tex:20）ので範囲があいまい。補遺 explore-alt-rules.tex:5 "four variants" と本文 "Three variants"。補遺 S7・S12 は「囮は長さをそろえていない」（写しなので矛盾ではないが、頭書きの関係づけが見つからない）。declarations.tex:75-76 "the author checked and approved it"・71-72 は今も事実でない。

## 4. 引き継ぎの判定
1-1 一部（ライブ変換の 2 回の Return・Escape が落ちた）／1-2 解消／1-3 解消／1-4 解消／2-1・2-2 後退した／2-3 解消（序論の軸の文は 2-5）／2-4 解消／2-5 解消／2-6 一部（103 行の古い文・pooled の解釈）／2-7 解消／2-8 一部（1-1）／3-1 解消／3-2 解消／3-3・3-6 一部（outline-shortened が古い）／3-4 解消／3-5 一部（承認の文）。

## 5. 見てほしいことへの答え
強めた軸は 2-1・2-2・2-3 で根拠より強い。登録の判定が探索で変わったようには読めない（recoverability.tex:64・discussion.tex:61-62・conclusions.tex:17-18）。長さの 3 つの読みは復元の結果に並ぶが、考察と結論では 2 つが落ちる。開示: 生成の道具の未アーカイブが漏れ、「照合を改めた」は §Status に無い。

## 6. 読めなかった範囲・注入の疑い
読んでいない: related・observability・logger・cost・components.tex・表 5 以外の生成の図表・references.bib・補遺の大半・title-page・BUILD・README・deviations・notes・data.md・data.windows.md・pilot・kit・preregistration §10.3・§10.11・main.txt・supplement.txt。注入の疑い: なし。
