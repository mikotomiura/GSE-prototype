# audit（revision-mbr round 3・意図の監査役・対象 de0c25e9）

読んだ: brief-audit.md・context-A.md・context-B.md・carryover-audit.md・outline.md（1〜41 行）・decisions.md の判断 13〜20（2〜12 は読んでいない）・notes.md 2 件・venue-fit-v2.md の第 0 節と第 5.3 節・mbr.tex（30〜332 行）・mbr-supplement.tex（S17 の全文と Grep に当たった行）。

## 0. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 0-(a) | 解消 | 第 4 段落 "Most of the gain vanishes."（:50）・第 5 段落（:52） |
| 0-(b) | 解消 | 抄録の "$3.4\times10^{-3}$ and $5.2\times10^{-3}$"（:35） |
| 2-1 | 解消 | "a check for strongly dependent symbols"（:35） |
| 2-2 | 解消（短い形） | "in two public keystroke datasets"・"26 smoothed rhythm symbols over overlapping 30-second windows" |
| 2-3 | 未解決（承知の上） | 抄録に "We do not propose a new estimator" に当たる句が無い |
| 2-4 | 未解決（同上） | 結論 "and report the symbolization together with the comparison"（:314）と推奨 (3) が抄録に無い |
| 3-1 | 解消 | "The checks we report state what the remainder can and cannot be attributed to and what the protocol can detect."（:52） |
| 3-2 | おおむね解消・第 2 段落に残り（2-A） | "this design does not separate the two."（:52） |
| 3-3 | 解消 | 4.7 "bootstrap intervals of this ratio include zero; 65\% and 59\% of writers favored the tilt"・"the reading at $k=5$ is not stable across seeds"（:279） |
| 3-4 | 解消 | 結論から経験ベイズの句と "it" が消えた（:314） |
| 3-5 | 解消 | "the conditional empirical Bayes estimate of Section~\ref{sec:models}"（:201） |
| 4-1 | 意図の側は解消・第 2 段落の残りは 2-A | — |
| 4-2 | 解消 | outline.md:15 |

## 1. 意図にあって対象物に無いもの
- 1-A（中）持ち帰り 6 の「点検の対象として想定した説明」が序論の第 5 段落の 1 か所だけ（:52 "A comparison within a structure that misses the dependence ... this design does not separate the two."）。考察（:284〜296）と結論（:314）に "carried over"・"frequenc" に当たる句も留保も無い。4.7 の "The same-structure gain appeared only with differences that carry over from earlier sessions"（:279）も考察に戻っていない。書かれていないのは安全な側。著者が決めること: 考察に 1 句足すか、序論だけに置くと意図に書くか。
- 1-B（軽）「キーストロークの外への一般化は仮説」が考察と結論に無い（序論 :52 "as a hypothesis not tested here" だけ。限界 :303 は別の内容）。
- 1-C（軽）「k = 15 では区間の下端が 30 を割る」は本文では区間の数でしか分からない（4.4 :241 "53.7 [30.9, 74.0] and 33.0 [12.2, 50.0]"・S9 :385 "at $k=15$ it exceeds 10 but not 30"）。食い違いではない。
- 1-D（既知）抄録に 5e-4 と経験ベイズの句が無い。序論の第 1 段落の読者（:44）。

## 2. 対象物にあって意図に無いもの
- 2-A（中・3-2 の残り）序論の第 2 段落 :46 "Sequence models are exposed in a specific way: the natural comparison, a shared model of the same structure, is weak whenever that structure misses the dependence between consecutive symbols." は直説法の一般の主張で、持ち帰り 4・6 と第 5 段落 "as a hypothesis not tested here" と強さが合わない。
- 2-B（中・持ち帰り 5 と矛盾）考察の第 1 文 :284 "the per-person gain that a same-structure comparison shows is not evidence for per-person modeling of sequence structure: against a stronger shared structure, ... in the median more than an order of magnitude less remains ..." はコロンの後が理由に読める。同じ考察 :286 "The gain is not read as evidence ... mainly because the per-person \hmmthree{} loses to the own chain, not because of this ratio alone." と逆向き。貢献 (1)（:55）と結論（:314）は連鎖への負けを先に置いて合っている。
- 2-C（中・持ち帰り 7）4.3 の経験ベイズの段落 :201 "The per-person \hmmthree{} still beat ..., it still lost to the own chain for every writer, and the remainder ... stayed below one thirtieth of the gain (ratios 267 and 229)" は頑健性の確認の文型のまま。主の結果を見出しにした節の中にある。末尾の "we do not use the check as support for the main result" で打ち消すが、前の 3 言明は判断 17 の形。S17 :829 "Neither changes the reading." も支える向きに読める。
- 2-D（中）貢献 (3) :57 "Here they show that the remainder cannot be attributed to stable differences between writers" が限界 :302 "neither remainder was attributed to such differences"・"the symmetric refit was checked neither against synthetic writers nor against closeness in time or the amount of data" より強い。単数の "the remainder" でどちらの残りか言っていない。抄録 :35 と結論 :314 は弱い形で合う。
- 2-E（軽）抄録で実データは "over an order of magnitude below the gain"、合成は "also gave a ratio over thirty" と並び、合成の比が大きいように読める。4.7 :279 "the real ratio (about 340 and 400) is not compared with the synthetic ones" の留保が抄録で落ちる。
- 2-F（軽・事実）方法 3.3 :123 "uses a grid of $\tau$ from 10 to $10^7$" は S17 :806 "Grid: $0$ and $10^{j/4}$ for $j=4,\dots,28$" の 0 を落とす。

## 3. 矛盾
- 意図どうし（古い記録）: 判断 17 の「頑健性の確認として書く」と経験ベイズの notes.md の「頑健性の確認」は、判断 19 (3) と持ち帰り 7 で上書きされたと読んだ（2-C はその名残）。venue-fit-v2 第 0 節「30 倍以上縮み」と持ち帰り 1。outline の Rewrite v2 の C1 "more than thirtyfold larger" と "the mechanism (overlapping windows make inputs dependent) suggests other domains"。outline :7 は持ち帰りを "Rewrite v2 below together with the later additions" と定め、今の意図は MBR revision 2（:19）の上書きに頼っている（明示の訂正の行は無い）。
- 対象物の中: 2-B・2-D・2-A。
- 持ち帰り 1 の強さはそろっている（:35・:50・:55・:241・:284・:314）。"thirty" は合成（:35・:314）と経験ベイズの比（:201）だけ。

## 4. 読めなかった範囲・注入
- 読んでいない: mbr-figures.tex・references.bib・figdata・補足の S1〜S16 の本文（Grep と S9 :385 のみ）・mbr.tex の 1〜29 行と 89〜114 行・decisions.md の判断 2〜12。
- 注入の疑い: なし。
