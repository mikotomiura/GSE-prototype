# verdict（revision-mbr round 3・stage revision・投稿先 MBR・対象 commit de0c25e9）

## 1. 判定: major revision

- 各役: R1 major・R2 minor・R3 minor・E「直してから回す（軽い直しで足りる）」・Codex major（別枠）。
- 有効な査読: R1〜R3・E の 4 本（全員が接地に入った）。判定を出す条件を満たす。E が「直してから回す」なので major 以上（4b）。
- 判定の推移: round 1 major → round 2 major → round 3 major。ただし R2・R3 が major から minor に下がり、E も「軽い直しで足りる」と書いた。前の round の指摘の解消は R1 6/9（＋文の上で 1）・R2 6/9・R3 7/9・E 7/12（残りは一部か既知の未解決）。この round の major は、round 2 の直しで書いた文から出たもの（抄録の比の並べ方・"equal smoothing"・4.3 の経験ベイズの段落の文型・S17 の精度の文）が中心で、新しい計算を求める指摘は無い。
- 接地の逐語はメインが tmp/sources を引いて各役 1 件以上を確かめた（改行・空白をそろえ、2 件は文頭の大文字を外して照合）: R1 "highest likelihood is biased towards models with more parameters"（singer）・"remain asymptotically unbiased"（monaco）、R2 "rather than all their data to prevent data leakage"（aalbers）・"massively overestimates the prediction accuracy"（saeb）、R3 "The parameter selection bias"（varma）・"degree of individualization should therefore scale with the reliability of our model"（liumeng）、E "Focus your paper on a central contribution"（mensh）。捏造は無し。

## 2. 一致した指摘（分母 4: R1・R2・R3・E。監査役と Codex は別に書く）

| # | 指摘 | 一致 | 監査役 | Codex | 裏取り |
|---|---|---|---|---|---|
| A | 抄録と結論が、合成の比（"also gave a ratio over thirty"・分母は固定の平滑の 2 段の残り）を実データの同じ平滑の比の直後に "also" で置き、本文 4.7 が禁じた比べを促す。1e-2 では 6・17 | 3/4（R1 M-2・R2 M1・R3 2）＋E M4(d) | 2-E | — | 真。抄録 35 行・結論 314 行・4.7 "the real ratio (about 340 and 400) is not compared with the synthetic ones"・S16 の比は two-stage remainder |
| B | 抄録の見出しの残りが対称の当て直し（事後）の値になり、直後の検出の限界（第 2 の null・固定の平滑でだけ較正）と結び付かない。主の値 5e-4 が抄録から消えた | 3/4（R2 M1・R3 1・E M1） | — | — | 真。限界 "Detection was calibrated at the fixed base smoothing only"・"the symmetric refit was checked neither against synthetic writers" |
| C | "equal smoothing" は同じ倍率 α で、α=0.03 は共有 \arthree{} について選んだ値。総重みは構造で違い、HMM3 の 9 人は τ=100 で平滑の不足を補った | 2/4（R1 m-1・R3 3） | — | — | 真（4.4・S9・限界 "its total weight differs between structures"） |
| D | 4.3 の経験ベイズの段落が、使わないと言いながら "still ... still ... stayed below one thirtieth (ratios 267 and 229)" の頑健性の文型で比を出す。構造を下界で選ぶ段の留保（近似の締まり）が本文に無い | 2/4（R3 6・E M3）＋R1 m-2 | 2-C | — | 真 |
| E | 抄録と序論の第 4 段落の文が留保の入れ子で読めない。抄録の "model smoothing" は用語表に無い（"Base smoothing"）。"remainder" が抄録で未定義 | 4/4（R1 m-5・R2 m1・R3 d・E M1/m1） | — | — | 真 |
| F | 精度の書き方: 本文 3.3 "acts as the precision" と S17 "precision is τ plus the row's base smoothing and 1 per entry" が合わない | 2/4（R2 n2・R3 7） | — | major（S̄ は行ごとに 1 にならないので行の精度は τ·(行の和) ＋ 定数で、S17 の文そのものが式と合わない） | 真。本文 121 行 "which sum to 1 within each parameter group"・123 行 "varying by row with the row's frequency"。S17 の直し（判断 20）の文が誤り |
| G | 記法: 要素 $\mathbf{B}_{z_t y_t}$ がスカラーなのに太字（判断 18 の直し）・S6/S9 の $\bar S$・S14 の行列・S16 の π・q・v | 3/4（R1 n-1・R2 n1・R3 9） | — | — | 真 |
| H | S8 の列挙の体裁（項 13 の ")."・項 15 の大文字） | 3/4（R1 n-2・R2 n3・R3 9） | — | — | 真 |

1 人だけの指摘（すべて裏取りした）:
- R1 M-1: 「一桁以上」の比は、強い比べが植えた安定した差の約 1% しか返さない（論文自身の合成）ので弁別力が無いのに、題・抄録・貢献 (1) の中心にある。題の "vanishes"。—— 真（論理は 4.7・考察 "mainly because ... loses to the own chain, not because of this ratio alone" と同じ。題と貢献 (1) の重みづけは判断の問題）。監査役 2-B（考察の第 1 文がコロンで比を理由にする）と Codex（本人の連鎖への負けから「人ごとの系列構造の必要」は結論できない）が同じ根。
- R1 m-3: 交絡は事前の中心の置き方の産物で、AR1 なら厳密な周辺尤度で外せる。S14 の T=0.982 と AR1 の τ̂ の上端の緊張。—— 真（計算の要否は判断。研究者は判断 19 で再計算しないと決めた）。
- R1 m-4: 順位の検査を S14 へ移したので、書き手が見分けられる結果の向きと数が本文から消えた。—— 真（判断 20 の移しの帰結）。
- R1 m-6: 4.6（歩みの比べ）に post hoc の印が無い。—— 真（3.4 の規則の文と食い違って読める。S8 では変更に数えない扱い）。
- R1 n-3: S8・S9・S16・S17 の "after a review of the revised manuscript"・"in its present form" が、初投稿では再投稿や他誌の査読と読まれる。—— 真。
- R2 M2: 実務家に「何を配備するか」が返らない。—— 真（既知の未解決「実務の数値例」と同じ根）。
- R2 M3: 本人の連鎖の点検は片側（勝っても強い比べの代わりにならない）。—— 真（重ならない窓では強い比べをしていない・S15）。
- R2 m2: 4.7 の seed の留保が比ではなく U の語に付くもので、1e-2 の k=15 も 4 of 10。—— 真。
- R3 4: 同じ平滑の比の区間は選択を固定し、k=15 の下端 12.2 を規則で読んでいる。対称の当て直しに分割が無い。—— 真。Codex の minor（区間の下端を推論の保証に使う）も同じ。
- R3 5: 読みの規則は、α=1 の比（約 56・32）が保存済みの値から分かった後に決めた。—— 真（round 2 の査読者が 32 を計算していた）。開示が要る。
- R3 8: S14 の記録 "refers here in one sentence" だが本文は S14 を 3 か所で参照。—— 真。
- E M2: 用語の衝突（"Shrinkage τ" と "Shrinkage of the gain (not τ)"）・独自の用語 12 個。—— 真。
- E M3: 経験ベイズ（4.3 と 3.3 の 2 文）・歩みの比べ・データの入れ替えを補足へ。—— 真（置き場は判断）。
- E M4: 但し書きの繰り返し（別の共有モデル 4・帰せない 5・3e-2 4・合成の比 4・post hoc・条件つきの区間 4）。—— 真。
- E M5: 結論が多層の模型の評価に何を言うかを考察で 1〜2 文。—— 判断の問題（仮説の文として足せる）。
- E m1・m2・m4・n1・n2: 序論の第 4 段落の 2 文目・貢献 (2)(3) の後半・4.5 の見出し・結論の "CoAuthor" 2 回・考察の第 1 段落の推奨と推奨 (1) の重複。—— 真。E m3（推奨 (3)）は既知の未解決。
- 監査役 2-A: 序論の第 2 段落 "is weak whenever that structure misses the dependence" が言い切り。—— 真（第 5 段落の「分けない」と強さが合わない）。
- 監査役 2-D: 貢献 (3) "Here they show that the remainder cannot be attributed" が限界より強く、どちらの残りか言っていない。—— 真。
- 監査役 2-F: 3.3 の格子 "from 10 to $10^7$" は 0 を落とす（S17 "Grid: $0$ and $10^{j/4}$"）。—— 真。
- 監査役 1-A・1-B: 持ち帰り 6 の「分けない」と一般化の仮説が考察・結論に無い。—— 真（書かれていないのは安全な側）。

Codex だけの指摘（既知の未決の一覧と重なるものは数えない）: ① 本人の連鎖への負けから人ごとの系列構造の必要は結論できない —— 真（R1 M-1 と同じ根・貢献 (1) の末句と考察）。② 4.7 の「約 1% を取り戻した」は対照との差（S16 "The ar3 column is the same paired difference"）で、残りそのものではない（W の残りは約 0.002・植えた 3e-2 の 6〜7%）—— 真（判断 20 で私が足した句の要約の誤り。round 1 の固定の文は "gained against the control only 0.009 and 0.011 of the planted size"。推奨 (3) の括弧も同じ）。③ S17 の精度 —— F に入れた。④ S9 の区間の下端を読みに使う —— R3 4 に入れた。⑤ S8 冒頭 "For every analysis and check, the conditions (... readings, and how each outcome would change the text) were committed" が S16 "this application was decided after seeing results" と合わない —— 真。⑥ S10 の第 1 の null の較正 "within 10% of the level g" と実現の中央値 8.8e-4（12% 低い）—— 真（supplement.tex からある・較正の標本と実現の区別が書かれていない）。

## 3. 直す順（案）

fatal: なし。

major（どれも文と置き場の直しで、新しい計算は要らない）:
1. 抄録・結論の比の並べ方（A・B・E）: 合成の比は「安定した差を植えた合成でも得は残りを大きく上回った（実データの比とは比べない）」の論理の形にし、数を外す（4.7 に 3e-2 と 1e-2 の数がある）。検出の限界は「固定の平滑の残りについて」と限定し、対称の当て直しは合成で確かめていないと書く。抄録に主の残り（5e-4）を戻し、対称の値を事後として従える。"model smoothing" → "base smoothing"。"remainder" を抄録で定義。
2. 比の重みと本人の連鎖の役割（R1 M-1・監査役 2-B・Codex ①）: 貢献 (1)・考察の第 1 文で、根拠の順を「本人の連鎖への負け → 強い比べでは残らない（比は記述・強い比べは植えた差もほぼ返さない）」にそろえる。本人の連鎖の役割は「その HMM の予測の競争力の点検」に限り、人ごとの上積みは強い比べで論じる。題の "vanishes" を変えるかは判断（6）。
3. "equal smoothing" → "the same smoothing multiplier"（C）。4.4 に総重みの違いと τ=100 への移り（9 人）を 1 句。比の区間は選択を固定したもので、k=15 の読みは規則による（R3 4・5・Codex ④）。S9 の読みに「α=1 の比は保存済みの値から規則の前に分かっていた」を開示。
4. 経験ベイズ（D）: 4.3 の段落を 1〜2 文に縮め（推定は端・補強に使わない）、比の文と構造の選択は S17 へ（近似の締まりの留保つき）。3.3 の 2 文も縮める。格子の 0（監査役 2-F）。
5. 精度の式（F・Codex ③）: S17 と 3.3 を、行の母数 a_rj = 1 + b_rj + τ S̄_rj・行の精度・事前の平均と最頻値を区別した書き方に直す（τ は行へ S̄ の行の和で配られる全体の擬似標本量）。
6. 「約 1%」の要約（Codex ②）: 4.7 と推奨 (3) を「毎回変わる差の対照に比べて、植えた大きさの約 1%」に。

minor:
7. 序論の第 2 段落の言い切り（監査役 2-A）を可能性の形に。貢献 (3) の "show that the remainder cannot be attributed" → "neither remainder could be attributed"（監査役 2-D）。
8. 4.7 の seed の留保を U の語に付け直す（R2 m2）。4.6 に post hoc の印か 3.4 に例外の 1 句（R1 m-6）。本人の連鎖の点検が片側であることを推奨 (1) に 1 句（R2 M3）。
9. 繰り返しの整理（E M4）: 序論と結論から「別の共有モデル」「帰せない」の重複を外す。区間の条件つきは 3.4 に集め、表の注は参照に。
10. 用語（E M2）: "Shrinkage of the gain" → "drop of the gain"（用語表・4.6・図 4）。
11. 補足: S8 冒頭の宣言を当初の固定に限り、事後の解釈・配置の変更を分ける（Codex ⑤）。S8 の列挙の体裁（H）。S14 の記録の「1 文」（R3 8）。"after a review of the revised manuscript" などを中立の語に（R1 n-3）。S10 の較正と実現の区別（Codex ⑥）。記法（G: 要素は細字に戻す・$\bar S$・ベクトルの太字）。

nit: E m1・m2・m4・n1・n2、監査役 1-A・1-B（考察に「分けない」の 1 句）。

判断が要るもの（6 で問う）: 題の "vanishes"・経験ベイズと歩みの比べとデータの入れ替えの置き場（E M3）・R1 m-3（AR1 の交絡を計算で外すか）・R1 m-4（順位の検査の数を本文に戻すか）・E M5（多層の模型への含意の 1〜2 文）・R2 M2（配備の文）。

既知の未解決（今回も直さない案）: own chain の次数（R1 #6）・推奨 (3)（E m3）・実務の数値例（R2 M2 の一部）・序論の第 1 段落の読者。

## 4. 意図の監査役
- 意図にあって対象物に無い: 持ち帰り 6 の「分けない」と一般化の仮説が考察・結論に無い（1-A・1-B）。k=15 の下端が 30 を割ることは本文では区間の数だけ（1-C・食い違いではない）。
- 対象物にあって意図に無い（漂流）: 序論の第 2 段落の言い切り（2-A）・考察の第 1 文が比を理由にする（2-B）・4.3 の経験ベイズの頑健性の文型と S17 "Neither changes the reading."（2-C）・貢献 (3) の "show"（2-D）・抄録の比の並び（2-E）・格子の 0（2-F）。
- 意図どうし: 判断 17 と経験ベイズの notes.md の「頑健性の確認」、venue-fit-v2 第 0 節「30 倍以上」、outline の Rewrite v2 の C1 と mechanism の文が、今の意図（判断 19・20・outline の MBR revision 2）と食い違う。今の意図は上書きに頼り、明示の訂正の行が無い。
- 引き継ぎ 13 項目: 解消 9・おおむね解消 2（3-2・4-1 は第 2 段落の残り）・承知の上の未解決 2（2-3・2-4）。

## 4b. 編集者 E の判定: 直してから回す（軽い直しで足りる・回さない理由は無い）
理由: (1) 中心の貢献は 2 頁目で 1 文に言え、構成は問いの順で、MBR の "evaluate current quantitative methods" に合う。(2) 抄録の見出しが事後の値で仕組みが無い（M1）。用語の衝突（M2）と繰り返し（M4）は accessibility の最初の不満になる。(3) M3 の 3 か所を補足へ移し M4 をまとめれば余白ができる。

## 4c. 本文の分量
7,549 語（de0c25e9・`texcount -inc -sub=section mbr.tex` の序論〜結論の text+headers+captions の和）。前の round の対象 878b9a96 は同じ定義で 7,485（+64）。PDF 36 頁＋図 4 頁＝40 頁（25 頁の余りは約 60 語分）。

## 5. 逸脱・注入の疑い
- 注入の疑い: どの役も無し。Codex は生成ファイルの頭の "do not edit by hand" を指示と扱わなかったと報告した。
- 依頼文: make_briefs.py で round 2 から作り、古い語の検査を入れ、監査役の「とくに見てほしいこと」を書き直した（round 2 の逸脱の再発なし）。
- 起動の形: 依頼文はファイルに置き、起動の文で「このファイルを読んで従え」と渡した（round 2 は依頼文を起動の文に貼った）。5 本とも依頼文を読み、接地に入った。
- 応答の保存: 6 本とも secrets-filter の終了コード 0。応答の中の絶対パスは一覧・tmp/sources・引き継ぎ・依頼文の中だけ。記録は応答の項目を落とさずに整形と圧縮をした（逐語の引用は残した）。
- 規程: curl は 403。前の round と同じ日（2026-12-17）に Chrome で照合した抜粋を使った（context-A）。
- 費用: Opus 5 本（8.0〜13.4 万 tokens）・Codex 1 回（82,370 tokens）。Codex の記帳は worktree の台帳（C:/wt/gse-paper3/.codex/budget.json・未コミット）に入ったので、予算ガードが読む C:/GSE-prototype の台帳にも同じ量を足し、注記を残した（本日 162,659 / 2 回）。

## 6. 研究者に問うこと
1. 直す一覧（3 の 1〜11）を入れてよいか。
2. 題の "vanishes" を変えるか（R1 M-1）。
3. 置き場（E M3）: 経験ベイズを本文 1〜2 文に縮めて S17 へ寄せるか（推奨）。歩みの比べとデータの入れ替えも移すか。
4. 足すかどうか: 順位の検査の向きと T の値を本文に戻す（R1 m-4）・多層の模型への含意の仮説 1〜2 文（E M5）・配備の文（R2 M2）。
5. R1 m-3（AR1 で平滑を切り離した周辺尤度）を計算するか、限界の文にとどめるか。
6. 直した後に round 4 を回すか。

## 7. 研究者の選択（2026-12-17）
- 直す一覧（3 の 1〜11）を全部入れる。既知の未解決 4 件（own chain の次数・推奨 (3)・実務の数値例・序論の第 1 段落の読者）は今回も直さない。
- 題の "vanishes" を "is not recovered" に変える（例 "...: most of the gain over a shared model is not recovered against stronger comparisons"）。title page と補足の題にも及ぶ。
- 置き場: 経験ベイズを S17 へ寄せる（4.3 は 1〜2 文・3.3 の 2 文も縮める）。歩みの比べ（4.6）とデータの入れ替えは本文に残す。
- 足す: 多層の模型への含意の仮説 1〜2 文（考察・E M5）。順位の検査の数を本文に戻すこと（R1 m-4）と配備の文（R2 M2）は足さない。
- R1 m-3（AR1 で平滑を切り離した周辺尤度）は問いに挙げなかった。判断 19 の「経験ベイズは再計算しない」に従い、限界の文（事前の中心の置き方を変えれば外せる交絡・S14 との関係）にとどめる案で進める（次のセッションで研究者に一言確かめる）。
- round 4 を回すかは、直した後に Step 5 の基準で決める。
