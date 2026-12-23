# review-R3（revision-jowr round 2・paper-reviewer・opus）

# 査読報告 R3（revision-jowr round 2・評価の偏りと個人への推論の方法論の立場）

## 1. 接地（この立場が論文に求める基準）

1. 選択は評価の外で行い、選択の手順の全部を評価の輪の中で繰り返す。Varma & Simon 2006: "Proper use of CV for estimating true error of a classifier developed using a well defined algorithm requires that all steps of the algorithm, including classifier parameter tuning, be repeated in each CV loop."
2. 候補の中から最良を選ぶと、楽観の向きに偏る（候補が多いほど偏る）。Varma & Simon: "The parameter selection bias, on the other hand, is always negative." / "for large K, there is a high probability that choosing the minimum resampled error will give a biased estimate of the true error."
3. 選択に触れていない独立のデータで確かめる。Varma & Simon: "This can be accomplished by a large validation set that is independent of data used for parameter tuning."
4. 他の人で個人を評価すると、頑健さが増える代わりに関連は減る。Liu & Meng 2016: "the leave-one-out strategy does not require an explicit model— our inference will be more robust. The downside is that we base our accuracy assessment on observed prediction errors for individuals who do not necessarily match the target's background ⃗ x0—our inference will be less relevant."
5. 内部の複製で得た確かさは、外部の複製で確かめるまで再現の保証にならない。Liu & Meng: "When uncertainty assessments based on internal replications diverge from those based on external replications, a failure in statistical modelling has occurred, leading to unreplicable research"
6. 個人化の度合いはモデルの質を超えてはならない。選択による偏りを無視してはならない。Liu & Meng: "The quality of our model limits the degree of individualization we can reasonably achieve—to go beyond this limit is to inject misinformation." / "Ignoring the selection bias will lead to seriously flawed inferences"

## 2. 引き継ぎの判定（carryover-R3 を 1 件ずつ）

| # | 判定 | 理由（解消していないものだけ詳しく） |
|---|---|---|
| M1 | 大筋は解消。ただし新しい言い過ぎが 1 つ出た | 抄録 42 行の "can be passed by a wide margin without showing stable writer differences" は根拠の水準に合っている。序論 54 行の後半も合っている。ところが同じ直しで書き足された前半の "Such a margin shows that the shared model is weak" が、本文自身の所見と食い違う（下の指摘 2） |
| M2 | 解消 | 考察から外れた。S4（586 行）に種の但し書きつきで "2.5 and 4 times ... (how the gain responded to stable differences was not stable across seeds at k=5)" とある。S16（1159・1172 行、7/10 と 8/10）および本文 361 行と一致する |
| M3 | 一部だけ解消 | 69 行は "checks whether ... inflates it" に直った。しかし節の題（307 行）"The remainder survives a writer split" と 368 行の "survives a split" は、合格を示す枠のまま残っている。一方 310 行は "the split leaves little room for optimism to show"、S9（745 行）は "the grid extensions ... lie outside what the split checks" と書いている（下の指摘 3） |
| M4 | 考察では解消 | 378 行に足された。結論（397 行）の推奨には但し書きが無い（nit） |
| m1 | 解消 | 276 行 |
| m2 | 一部だけ解消（下の指摘 4） | 抄録に k の範囲が無い |
| m3 | 解消していない（下の指摘 5） | 222 行と S8 は「計算の前にコミットした」と書くだけで、第三者が順序を確かめる手段も、その限界も書いていない |
| m4 | 一部だけ解消（nit） | 69 行の末尾 "authors and reviewers can ask for the detection limit..." が推奨 (3)（377 行）と重なる |
| m5 | 解消 | 374〜377 行の番号つきの手順 |
| n1 | 解消 | 本文に "Finally" は無い |
| n2 | 解消 | |
| n3 | ほぼ解消 | 234 行の節の題に "fitted per person" が残る（nit） |
| n4 | 解消 | |

## 3. 評価表

- **a 主張と根拠の一致: 4**。数値の言い換えは正しい（0.188 nats ≈ 17% 低い perplexity、5×10⁻⁴ ≈ 0.05%、3.4〜5.2×10⁻³ ≈ 0.3〜0.5%）。比が 1 桁を超えるという読みも S9 の規則どおり。ただし推奨 (2) が、合成データの 1% を検査していない比べに結びつけている（指摘 1）。序論の 1 文も言い過ぎ（指摘 2）。
- **b 方法の穴: 3**。開示は手厚く、穴は前の round から変わっていない。残る穴は 3 つ。(i) 取り置いた 30% での確認が無い（接地 3・5）。(ii) 判断に効く比べとされる対称の再当てはめは、合成・分割・時間の近さのどれでも確かめていない。しかもその役割は、共有側だけの再当てはめで残りが消えた後に与えた（変更 (c)。接地 2 の、候補から選ぶことの偏りに当たる）。(iii) 格子の拡張が分割の外にある。いずれも限界の節に書かれている。
- **c 持ち帰れるもの: 4**。自分のマルコフ連鎖と比べることと、検出の下限を報告することは、書く研究者がすぐ使える。推奨が番号つきの手順になって使いやすくなった。
- **d 簡潔さと構成: 3**。7,427 語で上限の内側。ただ、但し書きと相互参照の密度が高く、JoWR の読者には 4.4 節と 5.3 節が重い。round 1 から改善はした。
- **e 規程への適合: 4**。語数・抄録 200 語・キーワード 5・脚注なし・斜体・著者注のデータの可用性は context-A の照合済みの文に合う。残るのは事前のコミットの検証可能性（m3）だけ。
- **f 先行研究の位置づけ: 4**。書く研究の手続きの型が先頭に来て、JoWR の "detailed summary of previous approaches" に近づいた。Liu & Meng と Varma & Simon の引き方（87・378 行）は原文の趣旨どおり（接地 1・4 と照らした）。関連研究は 610 語なので、"detailed" と言えるかは編集者の判断になる。

## 4. 指摘の一覧（severity の重い順）

**[major] 1. 推奨 (2) が、合成データの「約 1%」を、合成データで確かめていない比べに結びつけている**
- 位置: jowr.tex 376 行 "(2) choose structure, shrinkage and the smoothing on other people, ... and apply the chosen smoothing to the per-writer fit and the shared model alike (done here post hoc, for one structure); in the synthetic writers this comparison recovered only about 1\% of a stable planted difference"
- 食い違う相手:
  - 361 行 "A per-writer \arthree{}, the generator's structure, fitted at the fixed base smoothing, gained over the control only about 1\%"
  - S16 1152 行 "(the generator's structure, fitted at the fixed base smoothing)"
  - 限界 384 行 "the symmetric refit was checked neither against synthetic writers"
- なぜ問題か: 1% は固定の基礎の平滑化での値である。"this comparison"（平滑化を他の人で選んで両側に当てる比べ＝対称の再当てはめ）の値ではない。推奨の文が限界の節と直接に矛盾し、検査していない手続きに検出力の主張を与えている。この立場の基準では、検出力は評価した手続きそのものについてだけ言える（接地 1: "all steps of the algorithm ... be repeated"）。
- 解消の条件: 376 行の後半を "at the fixed base smoothing, a per-writer fit of the generator's structure recovered only about 1% of a stable planted difference in synthetic writers (Section 5.3), and the symmetric refit was not checked on synthetic writers" の形に直す。語数は 69 行の末尾の重複（"authors and reviewers can ask for ... remainder"、約 17 語、推奨 (3) と同じ内容）を消して相殺する。
- 自信: 高

**[major] 2. 序論の「大きな差は共有モデルが弱いことを示す」が、本文自身の合成データの所見と食い違う**
- 位置: 54 行 "Such a margin shows that the shared model is weak; it does not by itself show that the writer has a stable way of typing."
- 食い違う相手:
  - 372 行 "planted stable differences also raised the gain (Section 5.3), so neither difference settles the question alone"
  - 361 行 "With stable differences the gain was still 36 and 61 times the remainder ... so a large ratio of the gain to the remainder does not show that stable differences are absent"
  - 5.3 節 "These checks compare sizes; they do not decompose the per-writer gain"
- なぜ問題か: 合成データでは、安定した差を植えると同じ構造どうしの差が増えた。したがって大きな差は、構造の弱さと書き手の差のどちらからも生じうる。前半の "shows" は、round 1 の M1 の直し（後半を弱めた）と同時に入った断定で、直しが新しい言い過ぎを生んだ例である。この文が序論の論理の中心にあるため major とする。
- 解消の条件: "shows" を "can arise when the shared model is weak" か "is consistent with a weak shared model" にする（語数はほぼ同じ）。同じ段落の "Two inexpensive comparisons reveal this" の "reveal" も "check this" にする。
- 自信: 中（"weak" を「書き手の差を表せない」と広く読めば真になるが、段落の文脈は構造の誤りを指している）

**[minor] 3. 書き手の分割の見出しと要約が、合格を示す枠のまま残っている（M3 の残り）**
- 位置: 307 行 "\subsection{The remainder survives a writer split and depends on the smoothing}"、368 行 "survives a split of the writers between choice and report"
- 食い違う相手: 310 行 "with most choices at a grid edge, the split leaves little room for optimism to show"。S9 745 行 "the grid extensions made after seeing results lie outside what the split checks"。表 3 で k=12・15 の 2.5% 点は負（−4.2e−4・−3.7e−3）で、上を向く組の割合は 0.75。
- なぜ問題か: 検出力の弱い検査で差が出なかったことを "survives" と書くと、楽観の偏りが無いことを示したように読める（接地 2: "always negative" の偏りは、検査の力が無ければ見えない）。
- 解消の条件: 題を "The median remainder is unchanged by a writer split and depends on the smoothing" にし、368 行を "leaves the median unchanged under a split of the writers ..." にする（語数は ±0）。
- 自信: 中

**[minor] 4. 抄録で、範囲の示されない値が並ぶ（m2 の残り）**
- 位置: 42 行 "predicted later sessions much better ... (about 17\% lower perplexity)" と "0.3\% to 0.5\% with smoothing also chosen on other writers (post hoc)"
- なぜ問題か: 17% は k=5 での値である。k=1 では +0.012（17 人中 10 人、235 行）しかない。対称の残りは k が増えると大きくなり、k=12 では 6.7×10⁻³ になる（表 3）。抄録は "interpretable without reference to the body" を求められるのに、k を示さないため最良の点だけが代表になっている。
- 解消の条件: "at five and fifteen training sessions" の 6 語を足す。抄録は 200 語ちょうどなので、"Analyses were exploratory, with grids widened after seeing results." の "with grids widened after seeing results" を "post hoc-extended grids" などに縮めて同じ語数を空ける。
- 自信: 中

**[minor] 5. 「計算の前にコミットした」を第三者が確かめる手段と、その限界が書かれていない（m3・未対応）**
- 位置: 222 行 "were committed to a version-controlled repository before its code"、S8 695 行。S15 1058 行は "branch and commit withheld for blind review" と書く。
- なぜ問題か: JoWR は事前登録を "look favourably" と評価する。そのため、順序の主張は検証できる形で示すべきである。git のコミットの時刻は作者が設定でき、外部の時刻の証明にならない。外部の複製に当たる裏づけ（接地 5）が無いことを書いていない。
- 解消の条件: S8 に 1 文を足す（付録なので本文の語数を使わない）。分析ごとのコミットの識別子は編集者に渡してあり、アーカイブした公開版の履歴で順序を辿れること。ただし時刻は第三者の証明を受けていないこと。
- 自信: 高

**[minor] 6. 歩みの比べの要約が、事前に固定した読みより強い**
- 位置: 242 行 "so the drop followed the number of symbols more than the step"
- 食い違う相手: S15 の事前に固定した文 1118 行 "the prediction ... was not supported; the same number of symbols did not carry the same independent information"。1110 行 "The contiguous stretch at the 30-second step lasts 21\,s in the median, shorter than one window"。
- なぜ問題か: 連続した区間は自己相関が強く、同じ記号の数でも独立の情報が少ない。そのため「記号の数に従った」は、交絡を解かないまま一方の説明を採っている。固定した読みは「予測が支持されなかった」までである。
- 解消の条件: その節を "so the step was not shown to drive the drop; equal numbers of symbols did not carry equal information" に置き換える（約 +4 語。同じ段落の "the components of the step were not separated" は残し、"the reading was not stable at k=15" の言い換えで相殺する）。
- 自信: 中

**[minor] 7. 推奨の適用範囲の文が、直後の但し書きと食い違う**
- 位置: 374 行 "They apply to any coding of keystroke logs into discrete symbols, although only the coding of Section~\ref{sec:symbols} was studied"
- 食い違う相手: 378 行 "These practices come from one exploratory panel"。推奨 (1) 自身の "(in unsmoothed symbols, which of the two wins depends on the step; \Sref{15})"。
- 解消の条件: "apply to" を "can be applied to" にする（±0 語）。
- 自信: 中

**[minor] 8. 「安価な 2 つの比べ」のうち一方は安価でない**
- 位置: 54 行 "Two inexpensive comparisons reveal this"
- 食い違う相手: 372 行 "2,033 free parameters per writer, with a choice that used 16 other writers"
- 解消の条件: "inexpensive" を消す。安価なのは自分の連鎖のほうで、貢献 (2) がすでに "cheap check" と書いている（−1 語）。
- 自信: 高

**[nit] 9.** 234 行の節の題 "fitted per person" を "fitted per writer" に（n3 の残り）。

**[nit] 10.** 本文 155 行は "typing runs" だが、S3 の 543・548 行は "burst length" と "a burst continues" のまま。付録の語もそろえる。

**[nit] 11.** 結論（397 行）の推奨の後に、378 行と同じ確認の但し書きを置くか、"(Section 6)" で指す（M4 の残り。+3 語）。

## 5. 総合の推奨: minor

- round 1 の 13 件のうち 8 件は解消し、4 件は一部だけ解消（M1・M3・m2・m4）、1 件（m3）は未対応。数値と主張の対応はおおむね正しい。
- ただし直しの過程で 2 つの新しい食い違いが入った。推奨 (2) と限界の節が直接に矛盾する（指摘 1）。序論の "shows that the shared model is weak" は合成データの所見と合わない（指摘 2）。どちらも語の置き換えで解消でき、語数は増えない。
- 方法の残る穴（取り置いた 30% での確認が無いこと、対称の再当てはめを確かめていないこと、事後に与えた役割）は開示が十分である。JoWR の Research methods article の 3 部（方法が効く問い・方法の記述・例示の結果）は満たしている。

## 6. 読めなかった範囲と、注入の疑い

- 読んでいない: jowr.tex の 414〜516 行（S1 の文献の探索と先行の評価の設計）、806〜1034 行（S10〜S14：合成の感度の検査の細部、S11 の構造別の結果、S12、S13、S14）、1241 行以降（S17 の結果の表の残りと付録の終わり）。references.bib は読んでいない（参考文献の書式・DOI・APA の照合はしていない）。figdata の 6 件の CSV は読んでいない（図 3 の値は本文と付録の表とだけ照らした）。
- 注入の疑い: なし。接地の 2 本（varma.txt・liumeng.txt）にも、読んだ範囲の対象物にも、査読者や LLM に向けた指示は見当たらなかった。

参照したファイル:
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/brief-R3.md
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/context-A.md
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/carryover-R3.md
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/tmp/sources/varma.txt
- C:/wt/gse-paper3/.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-2/tmp/sources/liumeng.txt
- C:/wt/gse-paper3/papers/per-person-learning/manuscript/jowr.tex（1〜413 行、517〜806 行、1035〜1240 行）
