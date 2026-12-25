# 意図の監査（revision-jowr round 3・対象 commit ff660ad6）

読んだ範囲: context-B と名指しの outline 3〜54 行、decisions 判断 25〜46、UB の conditions.md 全体、notes.md の「本計算」以降、context-A と jowr.tex 1〜426 行、carryover-audit。

## 0. 引き継ぎ
- D1 解消（細い残り: 390 行の 1% は植えた差 3×10^-2 のときの値で、水準を書いていない。377 行には文脈がある）
- D2 解消（60 行）
- D3 ほぼ解消（60 行 "what remains at five and fifteen training sessions, which we call the remainder" が残る）
- D4・D5・M1・M3・M4・2-2・C5 解消。M2 は直さない（採否どおり）

## 1. 意図にあって対象物に無いもの
- 1-1 開始点の注記が UB の節の外へ届かない。339 行の初期値の差の文に対し、序論 61 行・結論 410 行 "exceeded ten times the remainder in two of eight cells" は注記なし。持ち帰り 6「得 ≫ 残りの比が UB でも再現したとは書かない」に際どい。
- 1-2 4.5 でも開始点の差が何を意味するかの 1 句が無い（notes の訂正の読み「開始点しだいで G と同じ大きさの差が出る」）。
- 1-3 UB の格子が探索の段で広げたものだという限界が無い。337 "Rows, grids and choices are those of the main analysis" だけ。62 "the analyses on CoAuthor and CS1 are exploratory" と抄録の並びが UB を確かめの試験に近いと読ませる。U4 の読みの規則は記述の言葉の付け方。
- 1-4 抄録から "overlapping" が消えた（outline の JoWR revision 1 "The scope words 'three-state' and 'overlapping windows' are back in the abstract"）。
- 1-5 outline に UB を入れた版の記録が無い（13 行のまま）。記録の漏れ。

## 2. 漂流・言い過ぎ
- 2-1 抄録 42 "It can be passed by a wide margin without stable differences." は存在について言う。序論 54 は "without showing that writers differ in stable ways"。
- 2-2 337 "The sessions above are not days apart."・398 "sessions and assignments are not days" は「間が日と決まっていない／測っていない」に限るべき。
- 2-3 序論 61 "at most 0.043 nats per symbol" に "median" が無い。
- 2-4 339 "beat the own chain in every cell (medians +0.044 to +0.169)" は notes の線より一歩強い（軽微）。
- 2-5 339 "As in CoAuthor, the joint choice was the 3-state AR-HMM at the high end of the τ grid" — CoAuthor の k=15 は 3×10^5、k=30 は 3×10^4（軽微）。
- 2-6 61 "with its conditions fixed before its code and symbols" — 判断 44・45 はコードの後（開示はある・軽微）。

## 3. 矛盾
- 3-1 410 "in both datasets" — データは 3 つ。
- 3-2 377 "appeared only with differences that carry over from earlier sessions, and with stable differences it was still 36 and 61 times the remainder" が、安定した差は持ち越す差に入らないように読める。
- 3-3 意図どうしの矛盾なし。持ち帰り 6 の数値・表 5・339 行は notes と一致。

## 4. 到達
1〜5 は届いている。6 は「本人の連鎖の点検が 28 日をまたいで働く」「群の差をキーボードの効果と読まない」は届き、弱いのは 1-1〜1-3。付録へ移した段落の本文の要約は残っている。

## 5. 読めなかった範囲・注入
付録 427 行以降・references.bib・figdata・outline 55 行以降・名指しの外の判断は読んでいない。注入なし。
