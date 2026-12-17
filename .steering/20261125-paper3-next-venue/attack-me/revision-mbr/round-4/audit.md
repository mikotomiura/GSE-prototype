# audit（revision-mbr round 4・意図の監査役・対象 562a081d）

読んだ: mbr.tex・supp の S9（327〜403 行）と S16 の末尾〜S17（795〜836 行）と Grep の当たり・outline.md の指定の節（1〜47 行）・decisions.md の判断 15〜22・context-A/B・carryover-audit。

## 0. 引き継ぎの判定
| # | 判定 | 根拠 |
|---|---|---|
| 1-A | 解消・新しい問題 2-2 | mbr.tex:286 "Nor does this design separate differences carried over from earlier sessions from differences in symbol frequencies as sources of the gain." |
| 1-B | 解消・新しい問題 2-1 | :290 "As a hypothesis not tested here, the same appearance may arise in multilevel HMMs: ..."。キーストロークの外への一般化は序論（:52）だけ（承知の上） |
| 1-C | 解消 | :241 "the reading of their lower ends by a rule fixed before computation; \Sref{9}"・supp:385 |
| 1-D | 解消（5e-4 は戻った） | 抄録 :35 "was about $5\times10^{-4}$"。序論の第 1 段落は承知の上 |
| 2-A | 解消 | :46 "can be weak when that structure misses the dependence" |
| 2-B | 一部 | 考察の第 1 段落（:284）の順は直った。:286 の凍結の文 "mainly because the per-person \hmmthree{} loses to the own chain, not because of this ratio alone." が残る（3-1） |
| 2-C | 4.3 は解消・S17 に残り | 2-4 |
| 2-D | 解消 | :57 "Here neither remainder could be attributed ... in the second null at the fixed base smoothing" |
| 2-E | 解消・強さに残り | 2-6 |
| 2-F | 解消 | :123 "on a grid of 0 and 10 to $10^7$"・supp:806 "Grid: $0$ and $10^{j/4}$" |
| 3 | 解消 | outline.md:25 の訂正の行・context-B の上書きの宣言 |
| 2-3・2-4 | 未対応（承知の上） | — |

## 1. 意図にあって対象物に無いもの
- 1-1（持ち帰り 1・序論）序論の第 4 段落（:50）"In the median these are more than an order of magnitude below the gain, also when the per-person and shared \hmmthree{} are refitted with the same smoothing multiplier" は比を結果として出すが、比は記述で安定した差の不在を示さないという留保が序論のどこにも無い（抄録・貢献 (1)・考察・結論にはある）。段落の頭 "Most of the gain is not recovered by a stronger comparison." が (ii) で、(i) の本人の連鎖への負けは段落内に従属（"but loses to the writer's own Markov chain for every writer"）し、根拠の順が見出しの位置で逆。(i) の意味づけ（構造が予測で競えていない）もこの段落に無い。
- 1-2（持ち帰り 1・抄録）抄録は "yet lost to every writer's own first-order Markov chain" と事実だけ。「同じ構造の得は人ごとの系列構造が要る証拠にならない」の結論の文が無い（最後の文 "Before crediting per-person modeling, studies should compare ..." は推奨）。200 語の制約で承知の上の範囲かもしれない。
- 1-3（持ち帰り 3・軽）「予測の得が残らないことと書き手を見分けられないことは別の問い」は :286 "which asks a different question (a ranking of writers, not a predictive gain)" に暗に示されるだけ。

## 2. 対象物にあって意図に無いもの
- 2-1（持ち帰り 6）:290 "As a hypothesis not tested here, the same appearance may arise in multilevel HMMs: if the shared structure misses the dependence between consecutive observations, person-specific random effects may take it up and look like differences between persons"。"the same appearance" はこの論文で同じ現象（取り逃した依存を人ごとの母数が吸い人の差に見える）が示されたことを前提にする。意図（持ち帰り 4・6・outline MBR revision 2 "Not claimed: a mechanism by which a too-simple structure turns into a per-person gain"）では仕組みは確かめていない。仮説の印は「多層の HMM に及ぶか」にしか掛からない。直前の文は "the answer depended on the comparison" で "appearance" の指す先も曖昧。
- 2-2（持ち帰り 6）:286 "... as sources of the gain."・序論 :52 "...as a large gain that a stronger comparison does not recover as a difference; this design does not separate the two."。"as sources of the gain" は 2 つが源であることを前提にし配分だけを未決にする。意図では点検の対象として想定した説明。合成で持ち越す差のときだけ得が出たこと（4.7）は実データの得の源を示さない。「想定した説明」がどちらの文にも無い。序論の第 2 段落 :46 "or because fitting to the person repairs a structure that is too simple for the data" は "can look strong because" の可能性の形で軽微。
- 2-3（持ち帰り 1・5）題 :31 "most of the gain over a shared model is not recovered against stronger comparisons"・表 2 のキャプション :206 "falls from a gain of about $0.2$ to a remainder far below it"・図 3 のキャプション :333 "the margin over the shared model shrinks by over two orders of magnitude"。比は違う 2 つの共有モデルに対する差の中央値どうしの比（限界 :302 "Comparisons of medians are not per-writer decompositions"）だが、"is not recovered"・"falls from ... to"・"shrinks" は同じ量が減ったと読ませる。本文 :241・:284 には但し書きがあるが、題と 2 つのキャプションには無い。図 3 の "over two orders of magnitude" は固定の平滑について事実だが、本文の見出しの強さより強い比をキャプションの主文に置く。
- 2-4（持ち帰り 7）supp:829 "Reading (rules fixed before computation): in both cells, the per-person \hmmthree{} at the estimated $\tau$ beats the shared \hmmthree{}, loses to the own chain for every writer, and leaves a remainder below one thirtieth of the gain." は本文の 3 言明を再現する形で頑健性の確認として読める。表（:823）にも "Gain / remainder (ratio of medians) 267 / 229"。直後の "As stated in Section 3.3 of the main text, the check is not used as support for the main result." で打ち消すが、規則の文が主張の 3 点と同じ語で並ぶ限り補強の読みを誘う。本文 3.3（:123）と 4.3（:201）は意図どおり。
- 2-5（持ち帰り 3）supp:831 "writers were distinguishable in such tables in the exploratory ranking check (S14)" は S14 を経験ベイズの推定への反証の材料に使う。本文 :290 "the ranking of writers in \Sref{14} is not read as evidence of such individuality"・:286 "is not used to deny or support the predictive results" より強い。
- 2-6（抄録の合成の比）抄録 "With stable planted differences, synthetic ratios stayed large, so the ratio does not show their absence."。4.7（:279）では 3e-2 で 36・61、1e-2 で 6・17、k=5 の 3e-2 と 1e-2 の両方の k で読みの語が seed 間で不安定。1e-2 の k=5 の 6 は実データの「一桁を超える」より小さい。"stayed large" は一律に言い過ぎ（数を外した直しの副作用）。
- 2-7（貢献 (1)）:55 "as the stronger comparison returned little even of stable differences planted in synthetic writers"。判断 21 は「約 1% は対照との差で残りそのものではない」と訂正し、4.7 と推奨 (3) は "over the control" / "over a control whose differences changed with every session" と限定する。貢献 (1) では "returned little" が残りそのものの小ささとして読める。「比は大きいままだった」の半分も無い。
- 2-8（軽）抄録 "the second was unchecked" は単独では 4.4 のデータの入れ替え（:243）も無かったように読める。限界 :302 は "checked neither against synthetic writers nor against closeness in time or the amount of data"。

## 3. 矛盾
- 3-1 考察の第 1 段落（:284）は (i) と (ii) を根拠に並べる "...loses to the writer's own chain, ... and a stronger shared structure ... does not recover the gain"。2 文後の :286 "The gain is not read as evidence ... mainly because the per-person \hmmthree{} loses to the own chain, not because of this ratio alone." は (ii) を「比」に置き換えて主でない根拠に格下げし、"not ... alone" は比が部分的には理由と読ませる。持ち帰り 1 ではどちらとも強さが合わない。凍結の文として残した記録（判断 22）はあるが、「比が理由として読める文」が 1 か所残る。根は意図の側にもある（context-B の「凍結の文は語を変えない」と「比は記述」がこの 1 文で両立しない）。
- 3-2 抄録・結論・序論は固定の平滑の残り（約 5e-4）を先に置き検出の限界もこちらに付くが、考察 :288 "The comparison that bears on the decision is the symmetric refit" で判断に使う残りは post hoc で合成で確かめていない方。推奨 (3) の "met here only in part" と限界で開示されているので矛盾ではないが、抄録だけの読者は判断に使う残りに検出の限界が無いことに気づきにくい（"the second was unchecked" だけ）。
- 3-3（記録）経験ベイズの notes.md :48 は「頑健性の確認」のまま。context-B の上書きで意図の矛盾としては解消。ただ supp:829 の読みの規則の文型（2-4）が古い意図に沿って残る。

## 4. 指定の 6 か所の順と強さ
- 題: (ii) だけで分解の読み（2-3）。
- 抄録: (i)→(ii)→比は記述で意図の順。持ち帰り 1 の結論の文が無い（1-2）。5e-4 が先・post hoc が後、検出の限界が固定の平滑の残りに付くことは限界（:302・:305）と一致。
- 序論の第 4 段落: 頭が (ii)、比の留保が無い（1-1）。
- 貢献 (1): 順は意図どおり・"The ratio is descriptive" あり。対照の限定が無い（2-7）。
- 考察の第 1 段落: 順は意図どおり。:286 に比を理由とする文（3-1）。
- 結論（:314）: (i)→(ii)→比→"a large ratio does not show their absence" で意図どおり。

## 5. 読めなかった範囲・注入
- 読んでいない: 補足の S1〜S8・S10〜S16 の本体（Grep の当たりのみ）・mbr-figures.tex・references.bib・figdata・decisions.md の判断 2〜14。
- 注入の疑い: なし。
