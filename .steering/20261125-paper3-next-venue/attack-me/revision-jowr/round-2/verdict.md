# verdict（revision-jowr round 2・stage revision・投稿先 JoWR・対象 commit e4767740）

## 1. 判定: minor revision

- 各役: R1 minor・R2 minor・R3 minor・E「査読に回す」（round 1 は「直してから回す」）・Codex は第 2 節の別枠（推奨 major）。
- 判定の推移: round 1 major → round 2 minor。
- 有効な査読: R1〜R3・E の 4 本（全員が接地に入った）。判定を出す条件を満たす。E が「回す」なので R1〜R3 から決めた。
- 接地の逐語: メインが tmp/sources を正規化して 14 件を引いた。すべて本文にあった（R1 pohle "additional states in an HMM can capture neglected structure in the data"・singer・monaco "template aging"、R2 duxspeltz "This similar-genre caveat is clearly necessary"・conijn "we distinguish four different types of segmentation approaches"・"Only in 31% of the sessions"・ulasik、R3 varma "is always negative"・liumeng "The quality of our model limits the degree of individualization"、E mensh "Focus on a single message" ほか。monaco と duxspeltz の 2 件は PDF の抽出で語がつながっていた〔"astemplate"・"similar -genre"〕だけ）。捏造は無し。
- 指摘の引用した対象物の位置は、メインが jowr.tex・outline.md・kit を開いて確かめた（54・69・78・80〜81・155・194・234・235・242・307・356・361・370・374・376・384・388・519・543・556・725 行、outline 11・19 行、kit `symbolizer.py` の f4・`adapters/coauthor.py` の cursor）。すべて在った。
- 指摘の出どころ: 中心の 3 件（推奨 (2) の 1%・貢献 (3) の検出・序論の "Such a margin shows"）は、round 1 の直し（判断 40）で私が書いた文から出た。直しが新しい言い過ぎを生んだ。新しい計算を求める指摘は無い（Codex ④ の CS1 の時間の重なりは、公開データで確かめるか、言い方を限るかのどちらか）。

## 2. 一致した指摘（分母 4: R1・R2・R3・E。監査役と Codex は別に書く）

| # | 指摘 | 一致 | 監査役 | Codex | 裏取り |
|---|---|---|---|---|---|
| A | 推奨 (2)（376 行）が約 1% の回収を「平滑を他の書き手で選び両側に当てる比べ」に帰すが、1% は固定の基準の平滑での値（361 行・S16）。限界 384 行 "the symmetric refit was checked neither against synthetic writers" と直接に矛盾 | 2/4（R1-1・R3-1） | D1・C4【重】 | ① | 真。判断 40 で私が足した句 |
| B | 5.3（361 行・約 400 語）が数の塊で、本文の流れを止め、UB の枠の空きを食う。本文には「持ち越す差で得が出る」「約 1%」「比が大きくても安定した差が無いとは言えない」の 2〜3 文を残して S16 へ | 3/4（E-E2・R1-5・R2-7） | — | — | 真 |
| C | 370 行 "with our non-overlapping windows the direction of a per-writer gain returned" が読めない／取り違え（変わったのは HMM3 と本人の連鎖の比べ・242 行） | 2/4（R1-4・R2-9） | — | ⑤ | 真 |
| D | 用語表の "Drop of the gain"（194 行）が付録へ移した節の語で、参照先（discussion）も古い | 3/4（R1-6・R2-8・E-E2） | — | — | 真 |
| E | per-writer の統一の残りと行き過ぎ: 234 行の見出し "fitted per person"・58・68・375・397 行 "the person's own"。逆に 80〜81 行は書く研究の外の参加者まで "per-writer gains" | 3/4（R1-8・R2-2・R3-9） | — | ⑦ | 真 |
| F | 記号の 2 つの軸が書く過程の何に当たるかが本文に無い（155 行 "combined into two composite values"）。付録 S3（543・548 行）に "burst" が残る | 3/4（R2-3・R3-10・E-E3） | — | ③ の一部 | 真 |
| G | 374 行 "They apply to any coding of keystroke logs" が直後の "These practices come from one exploratory panel" と食い違う → "can be applied to" | 2/4（R2-10・R3-7） | — | — | 真 |
| H | CoAuthor の書く条件の帰結を書いていない: 提案の受け入れは経過時間として記号に入るので提案の使い方の差がリズムの差に見えうる（R1）・ジャンルの混在は安定した差を見えにくくする向きに働きうる（R2） | 2/4（R1-3・R2-4） | — | — | 真（記述の不足） |

1 人だけの指摘（すべて裏取りした）:
- R1-2: 貢献 (3)（69 行）"no planted level tested at the fixed base smoothing was reliably detected" が、第 1 の null が 10^-2 を検出した結果（356 行）と食い違う — 真。限界 384 行は "in the second null" と限っている。監査 D2・C1 と同じ。
- R3-2: 序論 54 行 "Such a margin shows that the shared model is weak" は、植えた安定した差でも得が増えた所見（361・372 行）と食い違う — 真。判断 40 で私が足した文。監査 D5 と Codex ② も同じ所を突く。
- R3-3: 書き手の分割の見出し（307 行 "The remainder survives a writer split"）と 368 行 "survives a split" が合格の枠のまま（310 行 "leaves little room for optimism to show"） — 真。round 1 の R3 M3 の残り（69 行だけ直した）。
- R3-4: 抄録に k の範囲が無い（17% は k=5、k=1 では +0.012） — 真。抄録は 200 語ちょうど。
- R3-5: 「計算の前にコミットした」（222 行・S8）を第三者が確かめる手段と、時刻が第三者の証明でないことが書かれていない — 真。付録 S8 に 1 文で直る。
- R3-6: 242 行 "so the drop followed the number of symbols more than the step" が S15 の固定した読み（1118 行 "was not supported; the same number of symbols did not carry the same independent information"）より強い — 真。Codex ⑥ も同じ。
- R3-8: 54 行 "Two inexpensive comparisons" の一方（他の書き手で選ぶ AR3、2,033 個の母数）は安価でない — 真。
- R3-11: 結論の推奨に確認の検査の但し書きが無い — 真（nit）。
- R2-1: 手順に従った読者が検出の限界に届かなかったとき何を結論してよいかの規則が無い — 真。手順 (3) の末尾の 1 文で直る。
- R2-5: 78 行 "automated keystroke analyses have been reported to agree only modestly with human annotation" は、Conijn 2025 の 1 つの手続き（下書きから推敲への移りの選択・31%）を一般化している — 真（conijn.txt で確かめた）。
- R2-6: 同じ書き手の安定を確かめた書く研究の古典（課題の間の相関など）が無い — 真（references.bib に無い）。Dux Speltz 2026 の §1.1 がそれらを要約している。
- R2-11: 休止の閾値（2 s）と typing run の閾値（200 ms）が固定値である根拠が無い — 真（nit・付録 S3）。
- R2-12: 付録の名前 S1〜S17 と規程の例 "Appendix A, Appendix B"・表の番号 A1… が揃わない — 真（nit）。
- R2-13: 78 行と 370 行の Hall 2024 の描き方が少しずれる — 原典は手元に無いので確かめられないが、本文の中の 2 か所の言い回しのずれは真（軽）。
- E-E1【Major】: 方法の記述が本文だけで再利用できない（3.3 は値を付録に回す〔159〜171 行で `\Sref{4}` 4 回など〕・手順は考察にだけあり但し書きが混じる） — 真。案: 方法の節に既定値つきの手順の短い小節を置き、考察の推奨はそれを指す 2〜3 文に（移すので語数は増えない）。
- E-E3: 本文の値が nats と "e-4" のまま。造語（prior mode・smoothing effect・first/second null・shared-only/symmetric refit など）が多い — 真。判断 40 で「nats の言い換えはしない」と決めたが、E の案は表 3・表 4 の題に換算の 1 句を置くだけ。
- E-E4: 但し書きの繰り返し（「安定した差かは分からない」8 回・「比は記述」5 回・「格子を広げた」4 回・「対象の単位が他の書き手の共有モデルに入る」4 回・"overlapping, smoothed" 5 回） — 真（数か所を開いて確かめた）。
- E-E5: 序論の後半（62・64・66〜69 行）で貢献が 3 回言い直される。58 行の 1 文の段落（検索の主張）が流れを切る — 真。まとめると約 150 語空く。
- E-E6: 推奨が他の記号化・他の書きのデータに持ち込めることを、序論で 1 文で前に出す（desk reject の文への備え） — 真の指摘。G（"can be applied to"）と同じ向きで書ける。
- E-E7: 副題 — 既知（判断 28・40 で変えない）。E-E8: 抄録 200 語ちょうど — 真（直すたびに測る）。E-E9: 274 行の 1 文が 3 つの事実をつなぐ — 真。
- 316 行の HMM の再当てはめ・318 行のデータの入れ替え・242 行の最後の文を付録へ（E-E2 の一部） — 真の提案。入れ替え（4.4）は前の決定で本文に残す。

Codex（別枠・推奨 major。既知の未決の一覧と重なるものは数えない）:
- ① 推奨 (2) の 1% — 真。一致 A と重なる。
- ② 序論 54 行の機序の文と "Such a margin shows" — 真。R3-2・監査 D5 と重なる。
- ③ typing run の定義が本文と実装で違う: 本文 155 行 "presses less than 200 ms apart"、付録 S3（543 行）と kit（`symbolizer.py` の f4: "a burst continues while the gap from the previous release is below burst_gap_ms"・離鍵は押下の 100 ms 後か次の押下）。また S3（556 行）は CoAuthor の cursor moves を key presses に数えると書くが、同じ S3 は "Navigation ... keys are ignored" で、kit は cursor を navigation にして記号化で無視する — 真（Codex だけ）。本文の括弧を実装どおりにし、S3 の 556 行を「cursor moves は navigation として記号化で無視される」に直す。計算は変わらない。
- ④ CS1 は課題の最初の打鍵の順に並べる（519 行）だけで、前に始めた課題へ後から戻ると訓練の単位の一部が評価の単位の開始より後になりうる。原稿から重なりの扱いが読めない — 真（記述の不足・Codex だけ）。案: S2 に「単位は最初の打鍵の順に並べ、時間の重なりは除いていない」と書き、CS1 の予測を「開始の順で後の課題」と言う。重なりの有無は公開データで数えられる（新しい結果ではなく記述の値）。
- ⑤ 370 行 — 真。一致 C と重なる。
- ⑥ 242 行 — 真。R3-6 と重なる。
- ⑦ 80〜81 行の per-writer — 真。一致 E と重なる。

監査役（別に書く・すべて裏取りした）:
- D1【重】推奨 (2) の 1% — 真（一致 A）。
- D2【中】貢献 (3) の検出 — 真（R1-2）。
- D3【中】"does not survive a stronger comparison"（64 行）・"how much of the gain survives"（270 行）・"fell to"（抄録）・"far less of an advantage remained"（54 行）が、得を分けて一部が残ったと読ませ、220 行 "descriptive"・361 行 "they do not decompose the per-writer gain" と合わない — 真。題の "What remains of the gain" は研究者が選んだ語なので問わない（監査役もそう書いた）。
- D4【中】抄録の冒頭 "Such models are credited when they predict a writer's later sessions better than a model fitted to other writers." が、本文に根拠の無い分野のやり方を断定する（序論 52 行は "a natural test ... is whether" の形）・関連研究 78 行と食い違う — 真。
- D5【軽】序論 54 行の仕組みの文 — 真（R3-2・Codex ②）。
- M1【中】抄録に "smoothed" が無い（持ち帰り 2 の範囲の語） — 真。
- M2【軽〜中】抄録に検出の限界と推奨の残り 2 つが無い — 真。200 語の上限での選択。
- M3【軽】「人ごとの系列モデル一般の否定ではない」が序論 56 行だけ — 真。考察の冒頭（366 行）か結論（397 行）に句を足す案。
- M4【軽】付録 S8 へ移した "a larger shared structure may absorb between-person heterogeneity"（725 行）が本文 388 行から消えた — 真。
- 2-2 の残り: 結論 397 行に「選んだ平滑を両側に当てる」と「記録の長さで」が無い — 真。
- C5: outline 11 行 "remainders far below the detection limit" と判断 35 の理由 1 に訂正の印が無い（outline 19 行の revision 1 が優先し、対象物 386 行は revision 1 に合う） — 真。記録の直し（outline と decisions に印）で、原稿は変えない。

## 3. 直す順（案・メインの裏取りの後。研究者の承認待ち）

fatal: なし。

major（言い回し・移し。計算は無し）:
1. 推奨 (2) の 1% を「固定の基準の平滑での値」と明示し、対称の当て直しは合成で確かめていないと 1 句（A・D1・Codex ①）。語数は 69 行の末尾の重複（推奨 (3) と同じ）を消して相殺。
2. 貢献 (3)（69 行）を "in the second null" に限る（R1-2・D2）。
3. 序論 54 行 "Such a margin shows that the shared model is weak" を "can arise when the shared model is weak" の形に、仕組みの文を「切り分けていない可能な説明」に、"inexpensive" と "reveal" を外す（R3-2・R3-8・D5・Codex ②）。
4. 得を分けたと読ませる語（64・270・54 行・抄録の "fell to"）を「違う共有モデルに対する差」の言い方に（D3）。抄録の冒頭の "Such models are credited when" を本文の 52 行と同じ仮定の形に（D4）。
5. 方法の手順（E-E1・R2-1）: 方法の節に既定値つきの手順の短い小節（記号化・3 つのモデル・他の書き手での選択と平滑を両側に・合成の書き手で検出の限界）を置き、考察の推奨はそこを指す 2〜3 文に縮める（移すので語数はほぼ変わらない）。手順 (3) に「検出の限界が残りより大きければ、残りは書き手について解釈できないと報告し、主張は同じ構造の比べと本人の連鎖の比べに限る」を 1 文。
6. 語数の空き（B・E-E2・E-E5）: 5.3 を本文 2〜3 文に縮めて S16 へ、316 行の HMM の再当てはめを 1 文に、242 行の最後の文を S15 へ、序論の 62・64・66〜69 行を 1 段落にまとめ、58 行を関連研究の終わりへ。目安は 7,427 → 6,900 前後（UB の枠の空きを約 1,100 語に）。
7. typing run の定義を実装どおりに（Codex ③）: 本文 155 行の括弧を「前の離鍵から 200 ms 未満で続く押下」に、S3 の "burst" を "typing run" に、S3 556 行の cursor moves の扱いを kit のとおりに（F・R3-10 と同時に）。155 行に 2 つの軸が書く過程の何に近いかを 1 句（F・E-E3）。
8. CS1 の単位の順（Codex ④）: S2 に「最初の打鍵の順・時間の重なりは除いていない」を書き、本文の CS1 の予測の言い方を「開始の順で後の課題」に限る。重なりの数を公開データで数えるかは研究者に問う（下の 6）。

minor:
9. 370 行を "the HMM3 beat the own chain" に（C・Codex ⑤）。242 行の "so the drop followed ..." を消すか固定した読みに（R3-6・Codex ⑥）。
10. per-writer の残り（234 行の見出し・"the person's own" → "the writer's own"）と、80〜81 行を "per-person"／"person-specific" に戻す（E・Codex ⑦）。
11. 用語表の "Drop of the gain" と "Step; coarser grid / contiguous stretch" の行を S15 へ（D）。
12. 374 行 "They apply to" → "They can be applied to"。序論に、手続きが記号の作り方に依らず他の書きのデータに持ち込めることを 1 文（G・E-E6）。
13. CoAuthor の条件の帰結を限界の "Data and symbolization"・"Panels" に 1 句ずつ（H）。
14. 書き手の分割の見出し（307 行）と 368 行を「中央値は分割で変わらなかった」の形に（R3-3）。
15. 抄録に "smoothed" を（M1）。k の範囲（R3-4）は語数の余りしだい（抄録は 200 語ちょうど）。
16. 考察の冒頭か結論に「人ごとの系列モデル一般の否定ではない」の句（M3）、結論に「平滑を両側に」「記録の長さで」（2-2）、結論に確認の検査の但し書き（R3-11）。
17. 388 行に "a larger shared structure may absorb between-person heterogeneity" の句を戻す（M4）。
18. 78 行の Conijn 2025 を具体的に（R2-5）。古典は Dux Speltz 2026 §1.1 の要約を指す 1 句で（R2-6・新しい書誌は足さない）。Hall の 370 行の言い回しを 78 行にそろえる（R2-13）。
19. 但し書きの繰り返しを、抄録・考察・限界・結論の 4 か所に寄せる（E-E4）。表 3・表 4 の題に nats の換算の 1 句（E-E3）。274 行の 1 文を 2 文に（E-E9）。
20. 付録: S8 に事前のコミットの確かめ方と時刻の限界を 1 文（R3-5）。S3 に閾値の根拠を 1 句（R2-11）。
21. 記録: outline 11 行と判断 35 に revision 1 の訂正の印（C5）。
- 直さない（既知）: 副題（E-E7）・付録の名前の付け方（R2-12。添え状で説明）・入れ替え（4.4）を本文に残す。

## 4. 意図の監査役

意図にあって対象物に無い: M1（抄録の smoothed）・M2（抄録の検出の限界・推奨の残り）・M3（一般の否定ではないが序論だけ）・M4（大きな共有構造が個人差を吸う留保）・2-2 の残り。
対象物にあって意図に無い（漂流）: D1【重】・D2・D3・D4【中】・D5【軽】。D1・D2・D5 は round 1 の直しで私が足した文から出た。

### 4b. 編集者 E
判定: 査読に回す。理由: 最初の 2 段落で貢献を 1 文で言える・前回の Major-2 は解消し Major-3 は著者の判断として受け入れた・残りは見せ方と分量で移す・まとめるで直る。ただし Research methods article の (2)（E1）と語数の余り（E2）は査読者がまず突く点で、UB の結果を入れる前に直すことを強く勧めた。→ 1 の判定は R1〜R3 から（minor）。

### 4c. 本文の分量
- この round の版（e4767740）: 7,427 語（count_jowr.py）。
- 前の round の版（54d76886）: 7,977 語（同じ定義・round-1 の verdict 4c）。増減 −550。
- 抄録 200 語・49 頁・エラー 0（2026-12-24 にメインが組み直して確かめた）。

## 5. 逸脱・注入の疑い
- 注入の疑い: どの役からも無し。Codex は jowr.tex 冒頭の "do not edit by hand" を生成物の注記として扱った。
- 失敗した役: 無し（5 本とも 1 回で返った）。Codex は研究者の OK（2026-12-24・AskUserQuestion）の後に 1 回。
- 機械の検査: 6 本とも secrets-filter が 0、応答の絶対パスは一覧・tmp/sources・引き継ぎの中だった（Codex は絶対パス 0 件）。
- 依頼の渡し方: 5 本には依頼文のファイル（brief-*.md）を Read させた（依頼文の本文は round 1 と同じ作り。読み取りの許可を起動の文に書いた）。

## 6. 研究者に問うこと
1. 直す一覧（第 3 節の 1〜21）の承認。推奨: 承認。どれも言い回し・移し・記述の不足で、凍結した結果と主張は変えない。1〜4 は round 1 の直しが生んだ言い過ぎを戻すもの。5（方法の手順の小節）と 6（5.3 などを付録へ）は E が UB の前に直すよう強く勧めた所で、UB の枠の空きを約 1,100 語にする。
2. CS1 の時間の重なり（Codex ④）。推奨: 言い方を「開始の順で後の課題」に限り、S2 に重なりを除いていないと書く（公開データで重なりを数えるのは、UB の本計算と同じく後でよい）。
3. 直した後に round 3 を回すか。推奨: 回さずに閉じる（Step 5: revision の minor は直して投稿へ。直しは主張を根拠の水準へ戻す方向で、新しい主張は足さない）。直しの確かめはメインが verdict の末尾に 1 行ずつ書く。

## 7. 研究者の採否と直しの確かめ（round 3 は回さずに閉じた）
- 採否（2026-12-24・判断 41）: 1〜21 を承認・CS1 は言い方を限る・round 3 は回さない。
- 直した版: to_jowr.py の節「attack-me revision-jowr round 2 (decision 41)」で生成した jowr.tex（commit はこの記録と同じ commit）。本文 7,221 語（前 7,427・−206）・抄録 198 語・50 頁・エラー 0・未定義の参照 0。数の集合は e4767740 と比べて加わった数が 31（Conijn 2025 の公表値）だけ、消えた数は 0。
- 1 つずつ（jowr.tex を grep と目で確かめた）:
  1. 直った。推奨 (2) を推奨の段落の 2 文目に移し "at the fixed base smoothing a per-writer fit of the generator's structure recovered only about 1%" と "the symmetric refit was not checked on synthetic writers" を書いた。旧 69 行の "authors and reviewers can ask ..." は消えた（0 件）。
  2. 直った。貢献 (2) は "no planted level tested in the second null at the fixed base smoothing was reliably detected"。
  3. 直った。"A large margin can arise when ..."・"the design does not separate these accounts"。"shows that the shared model is weak"・"inexpensive"・"reveal" は 0 件。
  4. 直った。"does not survive"・"how much of the gain survives"・"fell to"・"credited when" は 0 件。序論の "far less ... remained" は "its advantage was far smaller" に。抄録の冒頭は "A natural test is whether they predict ..."。図 3（fig:k）の題の "gains far less over its own shared model" は「違う共有モデルに対する差」の但し書きつきで残した（項目の対象の行ではない）。
  5. 直った。3.5 "The comparison as a procedure"（sec:procedure）を方法の末尾に置き、既定値と判断の規則（"not interpretable as evidence about writers in either direction"）を書いた。考察の推奨は手順への参照つきの 3 文に縮めた。
  6. 直った。5.3 は本文 4 文（約 150 語）で、全文は S16 の "Both checks in full" に移した。HMM の当て直しは本文 1 文で、全文は S9 の "Gain at the multiplier of the symmetric refit"。4.2 の歩みの文は 1 文に（S15 の要約に同じ内容がある）。序論は所見と貢献を 1 段落にし、検索の文を関連研究の末尾へ。語数は目安の約 6,900 に届かない（7,221）。手順の小節で増えた分を差し引いた結果。
  7. 直った。本文 3.2 は "a run continues while the gap from the previous key release is below 200 ms" と 2 つの軸の句。S3 の "burst" は 0 件（"typing-run length" に）。S3 のカーソルの移動は "kept as navigation keys, which the symbolization ignores"（kit の adapters/coauthor.py と symbolizer.py に合う）。
  8. 直った。S2 に "Units were not checked for overlap in time ... the one started last"。本文 3.1 は "ordered by their first key press"、3.4 は "the last assignment started (CS1)"。
  9. 直った。考察は "the \hmmthree{} beat the own chain"。4.2 の "so the drop followed ..." は 0 件。
  10. 直った。4.1 の見出しは "fitted per writer"。本文の "person's own" は 0 件（付録の S1 の表と S16 の 1 か所は人一般の文脈で残る）。関連研究の段落は "Person-specific gains and their comparisons" と "person-specific gains"。
  11. 直った。用語表の 2 行は 0 件で、S15 の冒頭に "Terms." の段落。
  12. 直った。推奨は "can be applied to any coding"・序論の末尾に "The procedure can be applied to other codings ... although only one coding was studied here"。
  13. 直った。限界の "Data and symbolization" に提案の使い方の句、"Panels" にジャンルの句（Dux Speltz 2026 を引く）。
  14. 直った。見出しは "The median remainder is unchanged by a writer split ..."、考察は "is unchanged in the median by a split"。"survives a split" は 0 件。
  15. 直った。抄録に "smoothed rhythm"。k の範囲は語数の余りが 2 語なので入れていない。
  16. 直った。考察の第 1 段落に "This does not speak against per-writer sequence models in general."、結論に "with the smoothing applied to both models"・"at the panel's record length"・"await a confirmatory test on the writers set aside before the analysis"（考察の同じ文は結論へ寄せた）。
  17. 直った。限界の "Status of the analyses" に "a larger shared structure may absorb between-writer differences"。
  18. 直った。Conijn 2025 は "reached 31% exact agreement with human annotation (49% within 60 seconds)"（論文の抄録の逐語に合わせた）。古典は "reviewed by \citet{DuxSpeltz2026}" の 1 句（§1.1 の要約を本文で確かめた・新しい書誌なし）。Hall は 78 行と考察とも "compared"。
  19. 一部。図 2（fig:scheme）の題の格子の拡張の但し書きと序論の範囲の文を消し、考察の重なった 2 文と多層の分析の文を消した。表 3・表 4 の題に "$10^{-3}$ nats is about 0.1% more probability per symbol"。274 行は 2 文に分けた。但し書きは 4 か所だけにはなっていない（事後の印は数を出す場所ごとに要る）。
  20. 直った。S8 に "The order of these commits can be traced in the repository history (link given to the editor); commit times are recorded by the authors' machine and are not certified by a third party."、S3 に "not tuned on these data"。
  21. 直った（記録）。outline の JoWR 版の段落の末尾と判断 35 の理由 1 に訂正の印。
- 新しい矛盾: 見つけていない。手順の小節は 3.3〜3.4 の既定値（τ の格子 0〜10^6・自分の連鎖の 0.5・基準の平滑は S4）と同じ値を書き、新しい数を足していない。S9 と S16 に移した段落は語を変えずに移した（S9 の段落の最後の参照だけ "given below" に）。
- 回さなかった round 3 の資料は作っていない。tmp/ は投稿の材料を作った後に消す。
