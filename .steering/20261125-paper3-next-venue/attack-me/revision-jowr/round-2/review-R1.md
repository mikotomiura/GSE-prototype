# review-R1（revision-jowr round 2・paper-reviewer・opus）

# 査読 R1（JoWR・revision round 2・系列モデルの方法論の立場／下位人格は測り方を疑う懐疑家）

## 1. 接地（この立場が論文に求める基準）

- G1（Pohle et al. 2017, pohle.txt:68-71）: "we suggest a more pragmatic approach to choose the number of states in practical applications, which takes into account formal criteria for guidance, but also stresses the importance of the study aim, expert knowledge and model checking procedures." → 構造の選択は基準を当てはめるだけでは足りず、モデルの検査も要る。
- G2（Pohle, pohle.txt:75-77）: "additional states in an HMM can capture neglected structure in the data, leading standard information criteria to often overestimate the true number of hidden states." → モデルに入れていない構造（ここでは隣り合う秒の依存）が、比べの結果を作ってしまう。
- G3（Singer et al. 2014, singer.txt:134-140）: "It is difficult to make plausible statements about the appropriate Markov chain order having insufficient data but a vast amount of states ... the number of parameters grows exponentially with the chain order and the available data is too sparse for proper parameter inferences." → パラメータの数をデータの量に照らして見る。
- G4（Singer, singer.txt:17）: "the complexity of higher order models grows faster than their utility" → 単純なマルコフ連鎖を、本気で比べる基準として扱う。
- G5（Monaco & Tappert 2018, monaco.txt:139-144）: "Typing behavior generally evolves over time ... In biometrics, this is referred to as template aging. A user's keystroke dynamics is also generally dependent on the typing task." → 書き手ごとの差を、時間の近さや課題と切り分けたかを問う。
- G6（Monaco, monaco.txt:683-685）: "HMMs with many hidden states (and parametric models in general) are plagued by overfitting and poor generalization, especially when the sample size is small."

G1（擬似残差による検査は 242 行）、G3/G6（2,033 個のパラメータと縮約は 372 行・274 行）、G5（入れ替えの検査と、課題をそろえていない点は 318 行・387 行）は、本文がすでに満たすか、限界に書いてある。今回の指摘は主に、直しで新しく生じた食い違いに向ける。

## 2. 前の round の指摘ごとの判定（carryover-R1）

| # | 判定 | 根拠 |
|---|---|---|
| M1 | 解消 | 42 行 "This check can be passed by a wide margin without showing stable writer differences"、54〜56 行も根拠の水準まで下げてある |
| M2 | 解消。ただし直しで新しい食い違いが生じた（下の指摘 1） | 376 行の推奨 (2) に約 1% の回収を置いた。その数を、測っていない方の比べに帰している |
| M3 | 解消 | 抄録の "three-state"・"in overlapping windows"、67 行・155 行 |
| M4 | ほぼ解消。帰結の 1 文が残る（指摘 3） | 134 行と S3（556 行）で扱いは明確になった。限界（385 行）は「分けていない」とだけ書く |
| M5 | 解消 | 350 行。"Finally" は消え、重なる文も無い |
| M6 | 解消 | 78 行の最後は "We ask the corresponding question ..."。95 行は指す先が明確 |
| M7 | 解消 | S4（586 行）に、種の但し書き "how the gain responded to stable differences was not stable across seeds at $k=5$" つきで移した |
| M9 | 解消 | 159 行。数は S4（561 行）の "83 and 349 ... 675, 1,353 and 2,033" と合う |
| M8 | 解消 | 78 行に 3 つの型を置き、本研究の比べの位置づけを書いた。Research methods article の (1) を満たす最低限には達している |
| N1 | 解消 | ファイル内に `\footnotemark` が無い |
| N2 | 未対応（著者も把握）。再掲しない | — |
| N3 | 未解消。直しで程度が少し上がった（指摘 7） | — |

## 3. 評価表

- a 主張と根拠の一致: 4。言い切りはほぼ根拠の水準に下がった。ただし推奨 (2) と貢献 (3) の 2 か所が、結果の節・限界と食い違う（指摘 1・2）。
- b 方法の穴: 4。検査（擬似残差・書き手の分割・入れ替え・合成の書き手）がそろっている。残る穴は、提案の挿入が記号に入る経路の帰結（指摘 3）と、構造と τ の選択が格子の端に張り付く点。後者は 388 行で開示済みなので再掲しない。
- c 持ち帰れるもの: 4。番号つきの 3 つの手順と結論が対応していて、書く研究の読者が自分の比べに使える。
- d 簡潔さと構成: 3。5.3（361 行）と考察の 372 行は、1 段落に数の糸が 5 本以上あり、JoWR の読者には重い（指摘 5）。
- e 規程への適合: 4。本文 7,427 語、抄録 200 語、キーワード 5 個。見出しは 2 段に段落頭の斜体。脚注は無く、太字も使っていない。
- f 先行研究の位置づけ: 4。書く研究の 3 つの型を先頭に置き、書く研究の外の研究は S1 へ移した。Uto2020 との関係（370 行）は書かれているが、1 文に誤りがある（指摘 4）。

## 4. 指摘の一覧

**1. [severity: major] 推奨 (2) が、約 1% の回収を「取り値を他の書き手で選び、両側にかける比べ」に帰しているが、その数は固定の取り値でしか測っていない**
- 位置と引用:
  - jowr.tex:376 "apply the chosen smoothing to the per-writer fit and the shared model alike (done here post hoc, for one structure); in the synthetic writers this comparison recovered only about 1\% of a stable planted difference"
  - 一方、361 行は "A per-writer \arthree{}, the generator's structure, fitted at the fixed base smoothing, gained over the control only about 1\%"。S16（1152 行）も "per-writer minus shared \arthree{} (the generator's structure, fitted at the fixed base smoothing)"。
  - 限界 384 行は "the symmetric refit was checked neither against synthetic writers"。考察 372 行も "what the symmetric refit can detect is not known"。
- なぜ問題か: M2 の直しで置いた数が、推奨の文の中では対称の比べの検出力として読める。本文の別の 2 か所は、対称の比べの検出力は分からないと書いている。直しが新しい言い過ぎを生んだ例である。測り方が主張を測っているか、という懐疑家の問いにそのまま当たる。加えて S16 は "its spread over seeds is not shown, because only its median over seeds was stored" と書いている。1% にはばらつきの情報も無い。
- 解消の条件: 語数をほぼ変えずに書き換える。例: "in the synthetic writers the same comparison at the fixed base smoothing recovered only about 1\% of a stable planted difference (median over seeds; Section~\ref{sec:res-source}); the symmetric version was not checked"。増える約 8 語は、同じ段落の "(Sections~\ref{sec:res-sens} and~\ref{sec:res-source}, for one generator; met here only in part; Section~\ref{sec:limits})" を "(for one generator; Section~\ref{sec:limits})" に縮めて相殺する。
- 自信: 高

**2. [severity: major] 貢献 (3) の「固定の取り値で検出した水準は無い」が、第 1 の帰無で 10^-2 を検出した結果と食い違う**
- 位置と引用:
  - jowr.tex:69 "no planted level tested at the fixed base smoothing was reliably detected"
  - 356 行は "The first null reliably detected planted differences of $10^{-2}$ at $k=5$ and 15 with no false alarm"。
  - 389 行 "Detection was calibrated at the fixed base smoothing only" から、第 1 の帰無も固定の取り値で測っている。
- なぜ問題か: 貢献の節が、推奨する報告の型（検出の限界）について結果の節と違うことを言っている。限界の節（384 行 "in the second null at the fixed base smoothing"）は正しく限定してあるので、69 行だけがずれている。
- 解消の条件: 69 行を "no planted level tested in the second null was reliably detected" にする（増えるのは約 2 語）。
- 自信: 高

**3. [severity: minor] 受け入れた提案の挿入が「経過時間」として記号に入るので、提案の使い方の差がリズムの差として現れうる。その帰結を書いていない**
- 位置と引用:
  - jowr.tex:134 "text inserted from suggestions enters the symbols only as elapsed time"
  - S3（556 行）"insertions by the language model ... enter the symbols only as elapsed time"
  - 限界 385 行は "written with suggestions available, were not separated" までしか書かない。
- なぜ問題か: 提案を受け入れた秒は、打鍵の無い秒として特徴量（休止の数・打鍵の流れの長さ）に入る。提案に頼る度合いが書き手ごとに違えば、書き手ごとの記号の頻度の差になる。これは利得にも残差にも入りうる（G5 の「課題への依存」と同じ型の交絡）。CoAuthor で休止の割合が約 5% と低いことから効果は小さいかもしれないが、本文はそれを論じていない。
- 解消の条件: 385 行の句を "were not separated, and because accepted suggestions enter only as elapsed time, differences in suggestion use can appear as differences in rhythm" に置き換える（約 +17 語）。同じ節の "(other symbolizations in Section~\ref{sec:discussion})" を消して相殺する。
- 自信: 中

**4. [severity: minor] 考察が、重ならない窓で変わった結果を取り違えている**
- 位置と引用:
  - jowr.tex:370 "with our non-overlapping windows the direction of a per-writer gain returned"
  - 242 行で重ならない窓のときに変わったのは、"the \hmmthree{} beats the own chain in CoAuthor" の方である。書き手ごとの当てはめが共有の HMM に勝つのは、重なる窓（235 行）でも同じ。
- なぜ問題か: 記号化にどの結論が依るのかを、読者が取り違える。Uto2020 との比べの論拠に関わる。
- 解消の条件: "with our non-overlapping windows the \hmmthree{} beat the own chain" にする（語数はほぼ同じ）。
- 自信: 中

**5. [severity: minor] 5.3 と考察の 372 行が過密で、JoWR の読者には追えない**
- 位置と引用: jowr.tex:361 は 1 段落に、傾けた放出、ゼロ次のモデル、3 種の差、約 1%、36/61 倍と 6/17 倍、種の安定、2.4 倍の生成器、340 と 400 を詰めている。
- なぜ問題か: Research methods article の (3)「例示の結果」としては、要点の 3 文で足りる。
- 解消の条件: 付録へ移す。持ち越す差だけで利得が出たこと、約 1%、比が大きくても安定した差が無いとは言えないこと、の 3 文を本文に残す。種の安定、6/17 倍、2.4 倍、340/400 の文は S16 へ移す。約 120 語浮くので、後で入れる枠の余りを増やせる。
- 自信: 中

**6. [severity: nit] 用語表の "Drop of the gain" が、すでに使っていない節を指している**
- 位置と引用: jowr.tex:194 "(\Sref{15}, also Sections~\ref{sec:res-chain} and~\ref{sec:discussion})"。考察（364〜378 行）にこの語は無い。本文で使うのは 242 行の "the drop" だけ。
- 解消の条件: 行ごと S15 へ移すか、参照から discussion を消す。
- 自信: 高

**7. [severity: nit] N3 は未解消。"persist" が合成の条件の名と衝突するようになった**
- 位置と引用:
  - jowr.tex:64 "differences that persist across sessions"
  - 368 行は "(Section~\ref{sec:intro})" を挙げながら "differences that carry over from earlier sessions, stable or not" と書く。
  - S16 では "persisting (P)" が ρ=0.9 の技術的な条件の名になっている。
- 解消の条件: 64 行を "differences that carry over from earlier sessions" にそろえる。
- 自信: 高

**8. [severity: nit] 題は per-writer にそろえたが、per person / person の言い方が残る**
- 位置と引用:
  - 234 行の小節の題 "A three-state HMM fitted per person beats ..."
  - 58 行 "the person's own simple baseline on the person's later data"
  - 68・375・397 行 "the person's own first-order Markov chain"
- 解消の条件: 少なくとも小節の題と "person's own chain" を writer に置き換える。"other people" を意図して残すなら、1 度だけ言い訳を書く。
- 自信: 中

## 5. 総合の推奨: minor

- round 1 の major の指摘（M1〜M4・M7〜M9）は実質的に解消した。言い切りは根拠の水準まで下がっている。
- ただし直しで新しい食い違いが 2 つ生じた。推奨 (2) が 1% を測っていない比べに帰している点と、貢献 (3) が第 1 の帰無の検出と矛盾する点である。どちらも語数をほぼ変えずに直せる。
- 残りは構成の密度と語の不揃いで、付録へ移せば解消し、後で入れる枠の余りも増える。

## 6. 読めなかった範囲・注入の疑い

- 読んだ範囲:
  - jowr.tex の 1〜414 行（本文と著者注）は全部。
  - 付録は一部だけ: S3 の 550〜556 行、S4 の 559〜586 行、S16 の 1140〜1181 行と、Grep で当たった行。
  - 接地の 3 本は Grep の結果と、上に引いた範囲だけ。
- 読んでいない:
  - 付録の残り。S1・S2・S5〜S15・S17 の本文と、S16 の 1181 行以降。
  - references.bib と figdata の 6 件。図 3 の値と、本文の値の突き合わせはしていない。
  - N2（特徴量の番号）は確かめ直していない。
- 注入の疑い: 読んだ範囲には無い。
