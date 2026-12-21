# 意図の監査役の報告（attack-me・manuscript・round 3・対象物 f2abb0bf）

最も重い食い違いは 4 つ。
- (A) 縮めた本文は、補遺 S4・S10 にあった限定を落とした。考察で "property of the rules" と言い切り、"In the primary scope" と "mainly" が消えた。
- (B) 方法の節は値を "never typed by hand" と書く。S4 の "copied ... or computed" や「層を名指す文は手で書いた」と矛盾する。
- (C) 結論に軸の芯を足した。round 2 の #24 で研究者が「足さない」と決めたことの逆で、理由の記録が無い。
- (D) 論の軸の "bounds" は根拠より強い。

## 1. 意図にあって対象物に無いもの

1-1. S10 にあった但し書きが本文に届いていない。補遺 full-discussion.tex:39-42 "so disagreements that the registration listed remain among these trials, and this study did not separate them from any that it did not list." 本文 discussion.tex:17-18 は Tab を含めて "The registration listed these as consequences of the rules, and the prediction located them." と書く。「located」は S10 より強い。
1-2. 限界の「ブロック内の依存で near-chance が甘くなる」の向きが消えた。本文 limitations.tex:34-35 "the Wilson interval of the near-chance rule, treat trials as independent"。S12 full-limitations.tex:106-108 "so with positive dependence within a block the rule can be met more easily than it should be"。考察 discussion.tex:30-31 の探索の主張にかかる。
1-3. 方法の除外が 1 つ消えた。本文 method.tex:103-104 は carry-over と時計の跳びだけ。S4 full-method.tex:306-309 と事前登録 §6.2 の `log_truncated`（参照のログの終わりで開いたままのセッション）が無い。
1-4. 「書き手の特定は判定しない」は limitations.tex:40-42 で明示されていない。逸脱の番号: limitations.tex:36 は数だけで D10〜D13 を名指さない。

## 2. 対象物にあって意図に無いもの

2-1. discussion.tex:18-19 "Agreement on macOS is therefore a property of the rules rather than of their implementation"。S10 full-discussion.tex:65-67 は "In the primary scope, the agreement ... was thus set mainly by how its rules delimit sessions ... rather than by the implementation"。予測とロガーの区間の下端は 0.845（off）と 0.815（on）で、S12 で離れる（results-agreement.tex:98-100）。"no arithmetic relation between them is claimed"（results-agreement.tex:98・事前登録 §6.4 l.735）とも釣り合わない。結果の節自身も "thus lies mainly where ..., not in how it carries the rules out"（l.96-98）と後半を否定で言い切る。
2-2. 評価の語が戻った。discussion.tex:15 "Its rows followed those rules closely"。outline.md の Scope "no estimate is described with evaluative words"、S4 full-method.tex:359-360。round 2 #1 の再発。
2-3. 観測できるものの限定が落ちた。discussion.tex:13-14 "On macOS, where none of the documented interfaces examined reports a conversion of another application" は、observability.tex:47-52（アプリ自身の実装は marked range と通知を出せる）と矛盾。S10 full-discussion.tex:63-64 は "Among the documented interfaces examined that do not depend on the application ... the logger, which is meant to work in any application" と限定していた。
2-4. 論の軸 "bounds" が根拠より強い。introduction.tex:23-24・discussion.tex:8-9・見出し discussion.tex:13。測ったのは 1 つのロガーの 1 組の規則の一致で、上限は推定していない。"better agreement requires other rules"（l.19）は一致が規則で動くことを認める。アプリに依る口は存在する（2-3）ので、制約は「アプリを問わず働く設計の下で」の話。Windows の窓が最良という主張もデータに無い。見合う言い方は「アプリを問わない口の範囲では、記録する構成概念が系で決まり（Windows）、規則で推すしかない（macOS）」まで。
2-5. main.tex:128 "Omitting text thus settles neither validity nor privacy."・conclusions.tex:59 "therefore ..."。抄録の値から「妥当性が決まらない」は導けない。"thus" が推論の形を装う。§6.1 と Rule は明文では禁じていない。
2-6. 抄録で (ii) を外した条件（outline.md l.125-126 "If the abstract does not fit 250 words under this rule, item (iv) and then item (ii) are left to the main text"）が満たされているか疑わしい。244 語のうち規則の外の文（軸の文・"nor did two that drop run lengths (exploratory)"・"lowest where ..." の 2 句）が語を使う。main.tex:96-99 のコメント "because the abstract does not fit 250 words with them" は軸の文を入れた後の判断に見える。
2-7. プールした値にプールの印が無い。results-agreement.tex:89-96 の層の外の値は層ごとにプールした診断の値（事前登録 §6.4 l.743-744 "pooled and per speed"）。Scope "A pooled value is labelled as pooled" に反する。
2-8. discussion.tex:31-33 "The lengths of the runs ... thus carry most of what identified the phrases here" に探索の印が無い。

## 3. 矛盾

3-1. method.tex:136-137 "Result values are copied from the result files by a script released with the code, never typed by hand." と、S4 full-method.tex:371-376 "copied from the result files, or computed from them ... Statements that name strata or compare values ... are written by hand"、declarations.tex:73-74 "copied into the text, or computed from the result files"。
3-2. method.tex:104-105 "Every estimate in the primary scope is given with the fractions that the scope and carry-over set aside and with the estimate over all trials." は無条件。S4 full-method.tex:317-319 は "in the text or in the supplement"。本文 6.5 の問 3 に全試行の値も外した割合も無い。round 2 #26 の後退。
3-3. 意図そのもの（context-B の持ち帰り 2「よく一致し」「だから規則の性質」・outline-shortened の C2「よく一致し」）が評価の語と言い切りを含む。2-1・2-2 は意図の側から来ている。
3-4. conclusions.tex:8 "On macOS the logger's rows followed the rows that its rules specify, and its disagreement with the reference lay mainly in how the rules delimit a session" は round 2 #24 の研究者の決定（足さない）の逆。判断 238〜240 と context-B に逆転の記録が無い。
3-5. AI 宣言 declarations.tex:69-70 "the author checked and approved it" は判断 240 の時点で事実でない。Open Practices declarations.tex:103-106 が開示していない作業: 抄録の最後の文の差し替え・結果の節に新しく立てた小節 "Where the disagreement arises on macOS"（S10 の段落を結果へ移した）・結論から pooled の値を外したこと。
3-6. outline-shortened の C2 は live on の 0.815〜1.000 だけを挙げる（live off は 0.845〜1.000）。意図の資料だけの不正確さ。

## 4. 引き継ぎの判定

| # | 判定 | 理由 |
|---|---|---|
| 1 | 一部（再発） | discussion.tex:15 "followed those rules closely" |
| 2 | 未解消（後退） | discussion.tex:18-19 から「主の範囲で」「mainly」が消えた |
| 3 | 解消 | 値は結果の節 |
| 4 | 一部 | 方法は段階を書くが、きっかけ（模擬の査読）は Open Practices だけ |
| 6 | 縮めて本文から消えた | 尺度の段落から両 OS の値の列挙が消えた |
| 12 | 一部（本文で後退） | method.tex:136-137 "never typed by hand" |
| 21 | 一部 | "the author checked and approved it" は事実でない |
| 22 | 解消（縮めた形） | 番号は名指さない |
| 23 | 一部 | 向きが消えた |
| 24 | 逆転 | conclusions.tex:8・記録が無い |
| 25 | 解消 | dataset.tex:25 |
| 26 | 未解消 | method.tex:104-105 が無条件 |
| 27 | 解消 | method.tex:123-136 |
| 40 | 縮めて本文から消えた | 表 1 は S2 へ |

## 5. 観点への短い答え

- 観点 1: 根拠より強い（2-4・2-5・2-3）。
- 観点 2: 結果の節は "mainly" と断りを持つ。考察・結論は落とすか否定で言い切る。釣り合う値: 参照と予測の最低の層が参照とロガーと同じ S6・S10、層の外では参照とロガー・参照と予測が同値（0.960・0.973）、予測とロガーは 1.000。ただし S10 の Tab は層で分けられていない（1-1）。
- 観点 3: 範囲・照合・区間・地位は本文にある。欠けるのは log_truncated・「本文か補遺で」・手書きの開示。補遺へはほぼすべて \ref{S-...} で辿れる。
- 観点 4: introduction.tex:39-40 "These estimates of agreement are the primary, registered outcome"。主として読める。
- 観点 5: 区間・外した割合・全試行の値は守っている。問題は 2-5・2-6・3-4。
- 観点 6: 3-5。

## 6. 読めなかった範囲と注入の疑い

読んでいない: related・logger（grep だけ）・cost・components・generated の表と図・main.txt・supplement.txt・references.bib・補遺の大半（full-method は l.300-389、full-limitations は l.95-115、full-discussion は全文、full-recoverability は grep）・事前登録は §6.1〜§6.5 の冒頭だけ・deviations.md・BUILD.md・title-page.tex。values.tex は引いた key だけ。注入の疑い: 無し。
