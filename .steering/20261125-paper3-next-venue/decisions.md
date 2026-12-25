# 判断

## 判断 1: 次の一手（2026-11-25・研究者の選択・推奨案）
- UMUAI の不採録（"lack sufficient depth"・コメントなし）を受け、まず「原稿は変えずに誌を目的から選び直す」を選んだ。

## 判断 2: 論文 3 は浅いか（2026-11-25・研究者の問い「weight-eye なども一因か・客観的に浅いか」）
- weight-eye は原稿に入っていないので、編集者の判断の直接の原因ではない。ただし weight-eye が扱う「本人ごとの差はどこにあるか」は、まさに原稿が答えられていない問い。
- 原稿（main.tex・7,676 語）を読んだうえでの評価。方法は慎重で透明だが、UMUAI の基準では浅いと読める点:
  1. 中心の問いへの答えが「分からない」: 残りは 5×10^-4（固定の平滑）と 3.4〜5.2×10^-3（両側の平滑・事後）、埋めた差は 3×10^-2 まで確実に検出できない（Conclusion）。差が無いのか測れないのかを分けられない。
  2. データは実質 CoAuthor 1 つと記号化 1 つ。窓を重ねないと得の向きが戻る（Discussion）。CS1 は 72% が休止の秒。
  3. 解析は結果を見ながら順に設計。設計者の判断に効く数（両側の平滑）は事後・1 構造・1 パネル・格子の端の乗数・合成で未確認。τ=10^6 と 3 状態も格子の端。
  4. 新しい手法はない（"assembled from established parts, which we do not claim as new"）。寄与は注意を促す発見。
  5. 適応の得（下流）を測っていない。nats の差が利用者への適応にどう効くかの橋がない（UMUAI は user-adapted interaction の誌）。
  6. 要旨と結論が但し書きで埋まり、持ち帰る 1 文が見えない。
- 5 と 6 は数値を変えずに直せる（6 は書き方、5 は限界と位置づけ）。1〜3 は誌を替えても残る。
- 研究者の選択（推奨案）: 数値を変えずに直してから誌を選ぶ。持ち帰りの 1 文（弱い比べで見える得はほぼ消える・本人の 1 次マルコフ連鎖と比べれば安く確かめられる）で要旨・序論・結論を組み直し、但し書きは限界の節と補足へ移す（paper-write）。1 は限界として正直に残す。誌の調べは並行。
- 判断 1 を改める（原稿を変えない → 数値は変えずに書き直す）。

## 判断 3: 重みを見る目は別の論文か統合か（2026-11-25・研究者の選択・推奨案）
- 統合の基準を、目の合成の本計算の結果を見る前にコミットした: 枝 exp/gse-per-person-weight-eye の `experiments/20261122-per-person-weight-eye/conditions.md` 追記 3（commit 49a90d8b・origin に push 済み）。
- 要旨: (a) 選んだ案の 55 の門がすべて通り、(b) 12 の判定のうち 1 つ以上が「拾った」なら、実データの結果を有無にかかわらず論文 3 に入れる。満たさなければ限界の 1 文と補足の 1 節だけを入れ、別の論文にはしない。
- 理由: 別の論文だと同じデータ・パネル・問いで切り分けと読まれ、合成だけでは薄い。結果を見てから決めると選んだと読まれる。
- 進め方: 数値を変えない書き直しと誌の調べは先に進める（どちらに転んでも要る）。目の結果が出たら基準を当て、統合するなら書き直しの上に目の節を足す。統合するなら投稿は実データの段の後になる。

## 判断 4: 次の投稿先と進め方（2026-11-25・研究者の選択・推奨案）
- 書き直し v2（3e49aad7・数値は不変・本文 6,984 → 6,215 語）の後、`paper-write/venue-fit.md` で 11 誌を比べた。無料・AI の門・範囲の門 1 と 3 を通るのは TMLR・Behavior Research Methods・Machine Learning（Springer）。推奨は TMLR（規程が "novelty of the studied method is not a necessary criterion" と "even if the contribution or significance of the work is modest" を明言しており、答えが決着しない今の論文の性質に合う）。
- 研究者の情報: TMLR は年内は投稿できない状態。研究者の選択: TMLR の再開を待つ。
- 研究者の問い「weight-eye を統合する場合でも TMLR か」への答え: TMLR のまま。目は年内に終わる見込みで再開に間に合い、統合すると「本人ごとの差はパラメータのどこにあるか」が加わって TMLR の範囲の一句（学習の振る舞いに新しい洞察を与える実験的な研究）に入る。ただし統合した版で venue-fit の範囲の門を当て直してから確定する（一言の分類が変われば BRM・Machine Learning を見直す）。
- 待つ間に行うこと: 目の結果に判断 3 の基準を当てる → 統合するなら目の節を Results の後に足す → TMLR の LaTeX への移しと匿名化 → attack-me（Codex を加える・E は TMLR の一次で接地）→ プレプリントの新しい版にするかを研究者に問う。
- TMLR の注意（研究者に伝えた）: 査読は OpenReview で公開（"papers, reviews, and discussion are visible to the public"）・二重盲・既存のプレプリントは残してよい。

## 判断 5: 重みを見る目 v2 の実データの結果を補足 S14 と本文の 1 文に入れる（2026-11-27・研究者の選択・推奨案）
- 根拠: 枝 exp/gse-per-person-weight-eye の v2（探索の版）の「論文 3 への入れ方」（v1 の追記 3 に代わる）。v2 の D6 で選んだ案 E1 の 55 の門がすべて通り、12 の判定で 8 つ拾った（判断 50）ので、実データの結果を事前に条件をコミットした探索の分析として補足に入れ、本文は 1〜2 文。実データの読みの基準は追記 1（凍結 b0f5821a）、結果は判断 53（f11d86c3・notes の「D7 実データ」）。
- 入れたもの: 補足 S14「Identification in one-state transition tables (exploratory)」（問いと地位・v1 が門で止まったこと・v2 が v1 の結果を見てから作られたこと・表と近さ・選びと較正・9 セルの表・追記 1 の文の型の英訳・論文 3 との対比・「本人」の範囲・書き手の水準）。本文は限界の第 1 項の末尾に主のセル（CoAuthor k = 5）の 1 文だけ。S8 の後からの確かめを 12 → 13 に、S1〜S13 の言及を S1〜S14 に。文献 2 本（Dehling2024 = [V277]・Wang2021 = [V562]）を bib に足した。
- 研究者への問い（AskUserQuestion）で、頻度だけの基準線が CoAuthor で同じくらい強い（T = 0.94〜0.99）ことを伝えた。追記 1 によりその差の文は書かず、表に並べるだけにした。査読者が「止まりの割合の差を拾っただけ」と読む余地は、S14 の「本人」の範囲の項（止まりの割合と続き方を含む）で述べた。
- 照合: S14 の表の 9 行を本計算の出力（main.json）と機械で照らし、食い違い 0。
- 残り: 公開の repo（per-person-keystroke-models）に v2 のコードと集計の値を入れるかは未決。入れるなら、書き手ごとの値（並べ替えた AUC_v・G_v の列）は出さず要約だけにする（本文の Data availability の約束）。attack-me（統合した版）と venue-fit の当て直しは tasklist のまま。

## 判断 6: S14 を入れた版の attack-me（revision-integrated round 1）と、深さへの答え（2026-11-27・研究者の選択・推奨案）
- 記録: `attack-me/revision-integrated/round-1/`（verdict.md）。判定 major。R1・R2・R3 major、E「直してから回す」（"lack sufficient depth" への応えは「一部」）、Codex major（別枠）。E は TMLR の一次（curl で照合）で接地。
- 4 人が一致した 2 点: (A) 本文 325 行の S14 の 1 文が S14 の限定（頻度だけの基準線がほぼ同じ T・時間の近さと分けない・「本人」に機器と作業の仕方・順位であって予測の得でない）を落とし、「書き手は安定して違う」の証拠と読まれる。(B) S14 は深さに答えず論点を増やした。深さは仕組み（重なる窓が入力を従属させ、弱い構造の共有を負かして個人化を良く見せる・307 行は推測のまま）で示すべき。
- 凍結との関係: 査読者の直し案「頻度だけでも同じくらい順位づいた」は、追記 1（b0f5821a）の「E1 と基準線の差についての文は書かない」に触れるので採らない。凍結の範囲（基準線の T と p を並べる・時間の近さと分けない・「本人」の範囲・順位と予測の得は互いを否定も裏付けもしない・確認に使わない）で直した。監査役の「604 行は後から足した文か」は追記 1 の 80 行の英訳で凍結の範囲（解消）。
- 研究者の選択: (1) 深さへの答えは仕組みの計算を足す（窓の重なりの用量反応。条件を先にコミット。S12・S13 の結論も本文へ）。書き方だけで閉じない（論文 1・2 と同じ型を避ける）。(2) 325 行の文は限定を付けて考察の "What was established and what was not" へ移す。(3) S14 のコードと集計の値を公開 repo に入れる（書き手ごとの値は出さない）。(4) 書き方の直しを一括で承認。
- この判断で直したもの（commit は下）: S14 の文を限界から考察へ（凍結の範囲の限定と基準線の T・p）・313 行に S14 との両立の 1 句・勧め (1) に「少なくとも 1 次」・177 行の「検定を使わない」を S14 を除いて限り、S14 の作り直しは実データの前で 6 つに数えないと 1 句・AI の文を Declarations へ移す・取り置き 30% は使っておらず確認に使える状態と 1 句・貢献 (1) に「格子は結果の後に広げた」と「別々の共有モデルに対する差で、得の大半は同じ構造の共有モデルの弱さ」・方法の細部 3 か所を補足の参照に縮め、回顧的な評価の 1 句を S2 へ・用語の表（Table 2）。本文 6,272 → 6,366 語（paper-write/length-log.md）。数値は S14 の表の値（T = 0.982・p = 0.0005）を本文に写しただけで、新しい数は無い。
- 残り: 窓の重なりの用量反応の計算（別の実験として条件を先にコミット）→ 本文に仕組みの節と図 → attack-me round 2（同じ dir・carryover）→ venue-fit の当て直し（判断 4・手順 7。attack-me を閉じた後）。S14 のコードと集計の値を公開 repo へ。監査役の (c)（判断 3 と 5 の入れ方の食い違い・判断 4 の TMLR の根拠が今の版で成り立たない）は venue-fit の当て直しで扱う。

## 判断 7: 窓の歩みの用量反応の結果を本文と補足に入れる（2026-11-30・Opus・凍結の条件 D5 のとおり）
- 結果: 型 2（この比べでは、記号の数をそろえると同じ程度に縮み、差が残るという予測を支えない形）。記録は枝 `exp/gse-per-person-window-overlap` の `experiments/20261127-window-overlap-dose/notes.md`（HP Z2・全部の門が通った・判断 12〜14 の逸脱と /cross-review を含む）。
- 本文に入れたもの（英文は `readings.json` から逐語・"Section X" は新しい節 4.6、"Supplement S<n>" は S15）: 新しい節 4.6（最初の段落は S12・S13 の結論・次の段落から凍結の文と留保と重みの文）と図 4（条件の図の形: 上に G の中央値を列 A 実線・列 C 破線・列 C′ 細線、下に作りの確かめの量と灰色の R_ar3）・要旨の置き換え・貢献 (1) の句と留保・136 行と 337 行の句・223 行の削りと足しと留保・考察の第 1 段落の置き換え・勧め (1) の後の境の文。数え方を合わせた（後からの確かめ 13 → 14・S1--S14 → S1--S15・S8 の一覧に 14 本目）。
- 補足 S15 を足した（設計・型の表・1 人抜きと区間・作りの確かめの表・重み・勧め (1) の歩みごとの分類・逸脱 2 つ）。
- 書式だけ変えたもの（意味と語の強さは変えない）: 数の負号と指数を LaTeX の形に、"three-state HMM / AR-HMM" を本文のマクロ（3-state HMM / AR-HMM）に、勧め (1) の項の終わりの ";" を "." に（境の文を続けるため）。
- 図の元の値は HP Z2 の summary.json から Mac で作り直した（`analyze.write_figure_csv` と同じ規則・中央値だけ・`figdata/fig_step_k5.csv`・`fig_step_k15.csv`）。
- 埋め合わせと分量は length-log（本文 7,194 語・+828）。残りの埋め合わせは attack-me round 2 の後に決める。

## 判断 8: attack-me revision-integrated round 2（major）への対応（2026-11-30・研究者の選択・推奨案 3 つ）
- 記録: `attack-me/revision-integrated/round-2/verdict.md`。R1〜R3 major・E「直してから回す」・Codex major（別枠）。4 人一致: 凍結の括弧の 3 か所と未定義の "word"・節 4.6 の長さと図 4 の下段・貢献 (2) の記号化の限定・深さへの答えは「一部」。
- 研究者の選択:
  1. 凍結の置き場: 英文の語・読みの規則・型は変えず、置き場だけを変える第 8 版として条件を凍結し直す（括弧は節 4.6 の 1 か所・貢献 (1) と節 4.2 は節 4.6 への参照・境の段と重みの文は節 4.6 か S15 へ・勧め (1) には 1 句）。結果を見た後の置き場の変更として、逸脱を S15 と notes に記録する。
  2. 深さの計算を両方足す: (R1) 本人と共有の 0 次（頻度だけ）のモデルの差を HMM3 の得の横に並べる、(R3) 書き手の差を植えない合成の書き手（第 2 の null）で HMM3 の得を測る。どちらも条件を先にコミットし、事後の印を付ける。
  3. 凍結の外の直す一覧（verdict の 4 の 2〜4・6〜10）を一括で承認。
- 判断 8 の 1 と 3 を入れた（2026-11-30）: 括弧は節 4.6 の 1 か所・重みの文は S15・境の段は節 4.6 の最後へ（"At that step" を括弧の前に）・勧め (1) には 1 句。見出しを "A comparison of steps at an equal number of symbols did not support a remaining gap" に弱め、最初の段落に予測・学習と評価の作り・語と型の定義・shrinkage の意味・k=15 の不安定さ（区間の位置で語が割れる）を足した。図 4 を対応のある差の中央値（shrink・stay）の 1 段に。貢献 (1) の "The two" → "The gain and the remainder"・貢献 (2) に記号化の限定・貢献 3 の言い方・用語の表 3 行・3.5 に分析の地位・388 行の S14 の句・Code availability（S14・S15 は投稿前に入れる）・要旨と考察の「30 倍」の限定・図 2 と表 3 のキャプション・S4 の正規化の文（実装 hmm2.sbar_of に合わせた）。S15 に第 8 版の逸脱と、移した重みの文を逐語で。本文 7,316 語。
- 判断 8 の 2（深さの計算 2 つ）は別の実験として引き継ぐ（`handoff-gain-source-computations.md`）。
- 判断 8 の 2 を閉じる（2026-12-03）: 別の実験 gain-source（枝 exp/gse-per-person-gain-source・条件 v6 df786b59 で凍結）として計算し、本文の節 4.7 と補足 S16 に入れた（commit f1ef5084）。設計は判断 8 の 2 の 2 つから変えた: (R1) の 0 次の差は S16 の次数の軸の表に語を付けずに並べ、主の比べは共有 HMM の放出を書き手の頻度へ傾けたモデル（頻度の傾け）にした。(R3) は差を植えない合成（N）に加えて、安定な差（W）・持ち越す差（P）・持ち越さない差（I・対照）を植えた。変更の理由と条件は gain-source の `.steering/20261130-gse-paper3-gain-source/decisions.md` にある。結果: 傾けの得は本人の HMM3 の得の 0.26 / 0.63 倍。対照に対して、安定な差は植えた大きさの 2.47 / 4.04 倍、持ち越す差は 1.08 / 0.73 倍。attack-me round 3 の判定は major（判断 9）。

## 判断 9: attack-me revision-integrated round 3（major）への対応（2026-12-03・研究者の選択・推奨案 4 つ）
- 記録: `attack-me/revision-integrated/round-3/verdict.md`。R1〜R3 major・E「査読に回す」（round 2 の「直してから回す」から上がった）・Codex major（別枠）。3 人が独立に挙げた中心: S16 の合成では、安定な差 3e-2 を植えても得と 2 段の残りの比が 36 / 61 で、30 倍を超える縮みは差の有無を見分けない。それなのに本文に無い。ほかに 4 人一致で、節 4.7 に問いと持ち帰りの一文が無い。
- 研究者の選択:
  1. 節 4.7 の最初の段落（凍結の外）を書き直し、minor を直す。
  2. 題は残し、比が差の有無を診断しないことを本文（節 4.7 と考察の凍結の外の文）で限る。
  3. 凍結した英文は凍結し直さない（要旨の文・考察の第 1 文・合成の段の置き場は、査読者の指摘として受けてから扱う）。
  4. 直して round 4（同じ立場・同じ文献・範囲を変えた所に絞る）。minor になれば閉じる。
- 入れた直し（凍結の外だけ）:
  - 節 4.7 の最初の段落: 問いを 1 つ（同じ構造の得は何に反応するか）にした。S16 の数を写した: N の得はほぼ 0、W の比 36 / 61（実データ 約 340 / 400 は直接比べない）、AR3 の対の差 0.009 / 0.011、傾けが勝つ書き手 65% / 59%、比の区間が 0 をまたぐこと、0 次の差 0.217 / 0.223。あわせて、書き手の割合を証拠と読まないこと、種で安定な語は k=15 の stable だけで最大の縮みに拠る語は無いこと、傾けは 1 つの型で合成は 1 つの生成であることを書いた。
  - 節 4.6 と 4.7 の見出しを中身の言い方にした。要旨の "mimic" を "approach" にした。用語の表の shrinkage の範囲を 4.2・4.6・考察に広げた。限界の Status に、節 4.6 の地位と、基の平滑の総量が構造で違い個人側と共有側で別々に調整していないこと（Codex 3）を足した。考察の "What was established" に、縮みの大きさは開いた問いを決めない（W の比 36 / 61）の 1 文を足した。
- 入れなかったもの: 204 行の長い 1 文の S8 への移し・226 行の第 3 文（窓の歩みの凍結の置き場）・考察の S14 の段の移し（S14 の凍結）・貢献 (2) の "strongly dependent" の言い方（監査役 2-ii）・Codex の新しい計算（独立に調整した平滑・放出だけの再推定）。round 4 の結果を見て決める。
- 本文 8,053 語（+293）・25 頁。

## 判断 10: attack-me revision-integrated round 4（minor）への対応と、attack-me を閉じる（2026-12-03・研究者の選択・推奨案 2 つ）
- 記録: `attack-me/revision-integrated/round-4/verdict.md`。R1〜R3 minor（R3 は major との境目）・E「査読に回す」・Codex major（別枠）。推移 major → major → major → minor。4 人一致: 私が節 4.7 と考察に足した "shrinkage" が τ と歩みの意味とぶつかる・第 1 段落の答えの文が数に埋もれ定義の前に語を使う。Codex: 見出しは「大きな比は安定な差の不在を示さない」までに限る・目標量と実現量で語の帯が変わりうる。
- 研究者の選択: 直す一覧を全部入れる。直して attack-me を閉じる（round 5 は回さない）。
- 入れた直し（凍結の外だけ）: 節 4.7 第 1 段落を問い → 答え → 数の順に組み直した（傾けと対照を先に定義・語は "the ratio of the gain to the remainder"・区間の限定・語の帯は中央値だけ・目標量での規格化と実現量で割り直すと P k=5 だけ帯が変わること・凍結の選言の後半は当てはまらないこと・0 次の比べの文は外した〔S16 の次数の軸に残る〕・S12 の再掲は 1 文に）。節 4.7 の見出しを "a large ratio of the gain to the remainder also arose with stable differences between synthetic writers" に。考察に根拠の順の 1 文（own chain への負けが主で、比だけではない）。推奨 (3) に AR3 の約 1% の句。要旨と結論に、この大きさの比は安定な差を植えた合成でも出た、の句。S16 の τ の列は HMM3 の選びと明記し、実現量で割り直した U を「review の後に決めた・事前に定めていない」として足した（summary.json の U と realized_median から。種ごとの実現量は残っていないのでセルの中央値で割った近似）。round 4 の context-B の持ち帰り 5 に、この 1 つの読みを足した。
- 入れなかったもの: 凍結の英文（考察の第 1 文・要旨の "Two further checks..."・凍結の選言の文）・204 行の S8 への移し・貢献 (2) の "strongly dependent"（監査役 2-ii）・Codex の識別の性能の評価（独立の種での比の分布）と新しい計算。
- 本文 8,177 語（+124）・25 頁。補足 22 頁。

## 判断 11: TMLR の様式へ移し、匿名化し、門 3 の言い換えを入れる（2026-12-04）
- 様式: TMLR の公式の様式ファイル（github.com/JmlrOrg/tmlr-style-file の main・tmlr.sty / tmlr.bst / fancyhdr.sty）を原稿の dir に置いた。`tmlr.tex` は `paper-write/to_tmlr.py` が main.tex と supplement.tex から作る（置き換えはどれも 1 回だけ当たらなければ止まる）。sn-jnl の main.tex・supplement.tex は語の元として残す。
- 補足の置き場: Author Guidelines の原文（2026-12-04 に取得）は "The submission PDF may include an Appendix, after the references" と "Looking at the Appendix is at the discretion of the reviewers."、別の補足（PDF か ZIP・100MB まで）も "Looking at supplementary material is at the discretion of the reviewers." で、読まれ方は同じ。本文から S1〜S16 への参照がハイパーリンクで生きる付録（参考文献の後・同じ PDF）にした。節は S1〜S16 の番号のまま、付録の表と図は S1… に番号を振り直した。"Online Resource~1, S<n>" は "Appendix~S<n>" に。付録の頭に元の目次（付録だけ）を置いた。ZIP の補足は匿名化したコードの写しに使う（下の 4）。
- 匿名化: 著者・所属・メールを外し（tmlr.sty の既定の "Anonymous authors"）、Code availability の GitHub と Zenodo の URL を「リンクは匿名の査読のため伏せる・匿名の写しを補足に付ける」に。"the author" を "the authors" に（本文の AI の文・付録 S1・S3 の 3 か所）。付録の誌名の行（UMUAI の時の残り）と補足の題（旧い題）は付録にしたので消えた。参考文献に自分の論文は 0 本、本文と付録に自分の過去の論文への言い及びは無い（grep）。PDF のメタデータ（Author・Title）は空。プレプリントは残してよい（"allowed to upload their submissions to arXiv or other preprint servers at any time" ・ただし著者名のある版へリンクしない）。
- 宣言: Springer の書式だけの項目（Funding: None・Competing interests・Consent for publication）は外した。中身のある 3 つ（倫理・データとコード・AI の利用）を TMLR のテンプレートの形（\subsubsection*・参考文献の前）で残した。
- 凍結の句の逸脱: Code availability の文は gain-source の凍結の句を含む。変えたのはリンクの部分（"are available at <URL> and archived at <DOI>" → "are available in a public repository with an archived release (links withheld for anonymous review; an anonymized copy is provided as supplementary material)"）だけで、"will be added to the same repository before submission" は残した。匿名化の規程が求める変更として記録する。
- 門 3 の言い換え（2026-12-03 の研究者の選択・問いは曲げない）: 要旨の第 1 文 "Adaptive systems that read behaviour logs often fit a model to each person, and the case for doing so ..." → "Machine-learning systems that read behaviour logs are often personalized by fitting a model to each person, and the case for such personalization ..."。序論の第 1 段の第 1 文 "Adaptive systems ... often model each person separately" → "Machine-learning systems ... are often personalized by modelling each person separately"・第 2 文 "Whether this is worth" → "Whether such personalization is worth"。keywords は TMLR の LaTeX に欄が無く OpenReview のフォームで入れる。案は "personalization, machine learning, evaluation protocol, baselines, hidden Markov models, keystroke logs"（"user modelling" は外した・tmlr.tex の冒頭の注に書いた）。
- 書式だけの変更: TMLR の本文幅 6.5in（補足は 6.7in・sn-jnl は字が小さい）に合わせ、表 1 の最後の列 2.0 → 2.6cm、S1 の先行研究の表と S11 の 15-session の表の列の間隔（4pt・1.6pt）、付録の目次の番号の幅。語と数は変えていない（下の照合）。
- 照合: main.tex と supplement.tex の本文と tmlr.tex を語の単位で差分した。違いは上の言い換え・匿名化・参照の名前・宣言の組み替え・列の間隔だけ。ビルドの警告（未定義・はみ出し）0。PDF を目で見た（1・4・8・16・19・31 頁）。
- 研究者の選択（2026-12-04・推奨どおり）: (1) S14〜S16 のコードと集計の値の公開は次のセッションで点検してから行う（同時に TMLR の補足に付ける匿名の ZIP を作る）。(2) プレプリント（Zenodo 24402361）は投稿と同じ時期に tmlr.sty の [preprint] で新しい版にする（投稿先は書かない）。(3) 様式を移した後の確かめは /cross-review だけ（attack-me は閉じた後の書式の変更なので回さない）。
- /cross-review（2026-12-04・Claude と Codex・範囲 5ebb18b7..cb2e7abd・tmlr.tex 全体は Codex に送らず to_tmlr.py と記録だけ）の指摘を一次で確かめて直した: (a) 付録 S15 に枝名 `exp/gse-per-person-window-overlap` とコミット 298d56e7 が残っていた（Claude のみ）→ "(in a version-controlled repository; branch and commit withheld for anonymous review)" に置き換えた（匿名化の変更）。(b) 匿名化の検査が付録の案内（supp_info）を通らない（両者一致）→ 出力全体に検査をかけ、禁止語に `exp/gse`・`gse-per-person`・`\Sref` を足した。(c) 宣言を 1 行目しか拾わない（Codex）→ 段落の終わりまで取るように（今の出力は変わらない）。(d) 付録の表の PDF のリンク先が本文の表と重複（Codex・ログに duplicate ignored 4 件を確認）→ `\theHtable`・`\theHfigure` を足した。警告 0・39 頁のまま。却下: 様式ファイルが diff に無い（誤り・追跡済み）。残し: "same repository" の時制（公開の後に Code availability を直すときに扱う・handoff-public-repo-and-anon-zip.md の 3）。

## 判断 12: S14〜S16 のコードと集計の値を公開 repo の v1.1.0 に入れ、Code availability を現在形にする（2026-12-04）
- 研究者の決めたこと（handoff-public-repo-and-anon-zip.md・聞き直さない）: 公開は点検の後・push の前に点検する。README と Zenodo に投稿先と状態を書かない。プレプリントは今は出さない。attack-me は回さない。
- 組み立て: `public-repo/assemble.sh`（v1.0.0 の `20261120-gse-paper3-public-repo/assemble.sh` の写しに足した）。足したのは 4 つの実験（S14: `20261122-per-person-weight-eye`・`20261126-per-person-weight-eye-v2` は枝 exp/gse-per-person-weight-eye、S15: `20261127-window-overlap-dose`・S16: `20261130-gain-source` は枝 exp/gse-per-person-gain-source。窓の歩みの木は exp/gse-per-person-window-overlap と同じ 8c7dcb83）。v1.0.0 の 18 の実験の木はどの枝でも同じ。
- 写さないもの: 重みを見る目 v2 の `results/realdata/` の main.json・main_before_fix.json・pre.json・pre_before_fix.json。実データの書き手ごとの値（並べた AUC_v と得・書き手ごとの単位の数）が入っている（check_release が 17・23・26 の配列で見つけた。値は開いていない）。Data availability の約束どおり出さない。同じ dir の check.json と provenance は集計だけで残す。
- 書き換え: 重みを見る目 v1・v2 の selftest.json と mutations/w*.json（30 ファイル・96 か所）に作業機の絶対パス（Mac と HP Z2 の利用者名を含む）があった。頭を `<checkout>`・`<DATA_DIR>` に置き換える（assemble.sh に明記・README に書く）。どの provenance もこの 30 ファイルの SHA-256 を記録していない（check_pins で確かめた）。
- 検査の道具: check_release.py に名指しの許可を理由つきで足した（合成の書き手・セル・種・門・ラグ 1〜10・21 列の summary・図のデータ `fig_step_*`・本文の用語の表・新しい表のファイル）。check_pins.py は results/ の下のディレクトリの provenance も読むようにし（54 ファイル）、後の書き足しを 2 つ足した: 重みを見る目 v1 の d9.py（走らせた後に docstring の引く順の説明だけを直した・判断 46 のコミット 21990969）、窓の歩みの conditions.md（結果の後の第 8 版・置き場だけ・逸脱として記録済み。記録の SHA-256 は 41d2acda の版）。
- 投稿先と状態の記述: 公開物の全ファイルを誌名と状態の語で grep し、新しいファイルでは重みを見る目 v1 の conditions.md の 2 か所だけが当たった（3 行目「論文 3（投稿済み）」・241 行目の誌名と不採録と査読の一言の引用）。公開の写しではこの 2 か所を「［公開の写しでは投稿先と査読の状態の記述を外した］」に置き換える（assemble.sh に明記・README に書く）。この conditions の SHA-256 は provenance の鍵 "conditions" に記録されているが、check_pins は拡張子のない鍵を照合しないので検査は変わらない。README で「その SHA-256 は元の版のもの」と書いた。他の当たり（JEDM は文献の誌名・Springer は様式の名・「査読」は内部のプレ査読の回で v1.0.0 にも同じ型・「デスク」はデスクワーク）は残す。
- 条件の英語の要約（docs/conditions-summary.md に 4 節）: Sonnet 4 本が下書きし、Opus 3 本が原文と全文を照合して直した（S14 v1 12 件・v2 10 件・S15 10 件・S16 9 件。例: 下書きにあった投稿先の状態の句を外す・P-G3 の帰属・複製の数 40 の内訳・C' の区間の式・空いたセルの読み）。内部の名（論文 3・attack-me・判断の番号の一部・ADR）は外すか「internal review rounds」に。
- Zenodo: 24395569 の新しい版の下書き 24817852 を API で作り、DOI 10.5281/zenodo.24817852 を予約した（RDM の pids で確かめた・未公開）。
- 逸脱（Code availability の凍結の句）: gain-source の conditions（124 行）が定めた Code availability の 2 文（"other than \Sref{14} to \Sref{16}" と "The code and aggregate values of \Sref{14} to \Sref{16} will be added to the same repository before submission."）を、公開の後に合わせて現在形の 1 文に替えた: "the code of the later checks listed in \Sref{8}, and the aggregate and synthetic values, are available at <GitHub> and archived at <DOI 24817852>." 約束を果たした後の時制の直しで、読みと数は変えていない。to_tmlr.py の "anon code links" の旧い文（DOI 24395569）も 24817852 に直し、tmlr.tex を作り直した（警告 0・39 頁）。main.tex も組めた（警告 0・25 頁）。
- 公開（2026-12-04・研究者の選択「今公開する」）: GitHub main 83df4d3・タグ v1.1.0・release。Zenodo 24817852 を publish（v1.1.0・git archive の zip 16,333,290 バイト・md5 57b1dbd7…2b42。publish の前に unsubmitted・版・ファイルと md5 を assert）。公開の後、token なしで記録を取り、zip を落としてタグとファイル単位で同じ（1,252 ファイル）・私用の一覧つきの漏れの検査 0 件・doi.org が 302。全版の DOI は 24395568 のまま。公開前の verify.sh（私用の一覧つき）は全部通過（鎖: 一致 859・CRLF 16・後の書き足し 4・外 26・失敗 0／漏れ 1,252 ファイル 0 件）。写しの原稿は build.sh で誤り 0・はみ出し 0。
- 匿名の ZIP（TMLR の補足・研究者の選択「名と URL だけ外す」・GSE と gse-replay の名は残す）: `public-repo/make_anon_zip.py` がタグ v1.1.0 から作る。頂のフォルダは `code/`（repo の名は検索できるので使わない）。外す: README.ja.md・CITATION.cff・.zenodo.json・原稿の LaTeX と組み方。書き換え: README（著者名・DOI の札・別の公開物へのリンク・引用の段・"Online Resource 1" を appendix に・匿名の写しである旨と verify.sh の前に git init する旨）・LICENSE の著作権者・check_release の著者のアドレス・ロゴの title（repo の名）。著者を示す語の grep は 0（残る当たりは検査の規則の `.zenodo.json` の型だけ）。1,245 ファイル・16.1 MB。ZIP を展開し、査読者と同じ手順（git init してから tools/verify.sh）で全部通過（鎖の失敗 0・漏れ 0・陽性対照）。1 回目は赤だった: 著者のアドレスを消した後の PUBLIC_EMAILS が 1 要素の括弧式（文字列）になり、検査が本文から 1 文字ずつ消して 40 桁のハッシュを 32 桁に見せていた。末尾のカンマでタプルにし、タプルであることを make_anon_zip.py で assert する。置き場: `papers/per-person-learning/manuscript/tmlr-supplement-code.zip`（追跡しない・SHA-256 625849255ebb11a8…・スクリプトで作り直せる）。
- TMLR の投稿の時期: 判断 4（27 行目）のとおり年内は投稿できない（保存した TMLR のページの告知では毎年 12 月 2 日〜1 月 5 日ごろに新規の投稿を止める）。今回の引き継ぎに書かれておらず、私は判断 4 を見ないまま進めた（研究者の指摘で確かめた）。ZIP と tmlr.tex は投稿できる日まで置いておき、プレプリントの新しい版も投稿と同じ時期（年明け）。

## 判断 13: 論文 3 の投稿先を MBR にする（2026-12-17・研究者の選択・推奨案）

- 経緯: 12-16 に研究者が「TMLR は本当に合うか」と問い、`paper-write/venue-fit-v2.md` で母集団 70 誌 → 1 次の篩い 15 誌 → 基準 A〜I（当てる前に 5630a038 で固定）を当てた。
- 基準 C（OpenAlex・2022〜2026・題を読み直した数）: 同じ問いの論文は MBR 3・Meta-Psychology 1・TMLR 0。同じ手法（行動の記録の HMM）は Psychological Methods 3・BRM 2・TMLR 0。
- 第 4 節の規則（A〜D をすべて満たす誌から選ぶ）では該当が無かった（D を満たす Meta-Psychology・TMLR は読者が弱いか証拠が無く、読者が強い MBR・Psychological Methods は D を明言しない）。第 0 節の目的に戻り、読者に届く方を優先して並べた。
- 推奨は MBR、次点は Psychological Methods、第 3 は Meta-Psychology、TMLR は外す（desk reject の理由「査読者の専門の不足」に当たる危険が最も大きい）。研究者は MBR を選んだ。
- 残る弱さ: MBR の Regular は新しさ（innovativeness）を判定の基準に挙げる。判断 2 の弱さ（新しい手法なし）がここで問われる。上限は 40 頁（二重の行間・参考文献込み）で、本文を縮め付録を補足へ移す。
- 段 1 の論文への波及: 段 1 の推奨（BRM）とは重ならない。次点（MBR）とは重なる。段 1 が次点に回るときに、段 1 の側で次点を見直す（今は決めない）。
- TMLR の様式（判断 11）と匿名の ZIP は使わなくなる。消さずに残す。

## 判断 14: MBR の様式へ移した版（2026-12-17・to_mbr.py）

- 作り: TMLR のとき（判断 11）と同じく、`main.tex` と `supplement.tex` を語の元として変えず、`paper-write/to_mbr.py` が決めた置き換えだけで 4 つのファイルを作る。置き換えはどれも 1 回だけ当たることを確かめ、外れれば止まる。`mbr.tex`（本文・匿名）・`mbr-titlepage.tex`（著者・資金・利益相反・データの所在）・`mbr-figures.tex`（図を本文から分ける）・`mbr-supplement.tex`（S1〜S16・匿名）。組みは apa7 の man（12pt・二重の行間・1 インチの余白）と biblatex-apa（APA 第 7 版）。MBR は "apa6" を案内するが、"may consider" で求めてはいない。apa7 で APA の今の版に合わせた。
- 匿名にした理由: 規程の全文（venue-fit-v2 第 5.3 節）が本文のファイルを "suitable for blind review" とし、著者の情報など 4 つを title page に分けるよう求めている。引き継ぎの「匿名化は要らない」（第 5.2 節の単盲だけを見た書き方）は改めた。リンクは title page に置き、本文には「公開の repo と保存の版があり、匿名の写しを補足に付ける」とだけ書いた。匿名の写しは TMLR 用の ZIP（判断 12）を使える。ただし README が "Online Resource 1 → appendix" の書き換えを含むので、投稿の前に MBR 向けに作り直すかを確かめる（未決）。
- 語を変えた所（数は変えていない。抄録の数は main.tex の抄録にある数だけであることを to_mbr.py が確かめる）:
  1. 抄録を 200 語に書き直した（PDF の空白で数えて 198・スクリプトの数え方で 192）。外したもの: 17% の困惑度・後から足した分析の列挙（「探索的」と「(post hoc)」は残した）・合成での「3e-2 まで確実には検出されない」。最後の一文は main.tex の結論と同じ推奨。
  2. 序論の第 2 段落の後に 1 段落を足した（約 140 語）。MBR の判定の基準のうち "potential to change the field" と "innovativeness" に答える段落で、新しさを手法ではなく評価に置く（判断 2 の「新しい手法なし」はそのまま書く: "We do not propose a new estimator"）。引用は Molenaar (2004)〔V107〕と MBR の 2 本（Park ら 2024 の 2 本〔V646・V647〕）。2 本はどちらも、人をまたいで情報を束ねる手法を模擬データでの下位群の回復で比べている（抄録を E-utilities の XML でメインが読み、本文に out-of-sample・held-out・cross-valid が 0 件であることを数えた）。C1 で当たった 3 本目（58(1):154–155・2 頁の短報）は 2 本目の短縮版なので引かない。
  3. 匿名化: 生成 AI の宣言の "the author checked" を受け身に、補足の S1・S3 の "the author" を外し、S15 の枝名とコミットを伏せた（TMLR と同じ）。"Online Resource 1, S<n>" は "Supplementary Material, S<n>" に。補足の題が古い題（"what remains of the gain ..."）のままだったので今の題にした。
- 形だけ変えた所: 行列を太字に（本文の 2 か所と補足の S4。S14・S16 の A・B は単位の集合か別の記法なので触らない）。節に番号を付けた（APA の見出しは番号なしだが、本文の "Section~\ref" が空になるため。組版で直されてよい）。表は 1 頁に 1 つ・本文は 1 行の行間で一段小さい字（APA 第 7 版は表の本文を 1 行の行間にしてよい）。表 3 の列の幅だけ広げた（sn-jnl の狭い版面で決めた幅で、man では 85pt はみ出した）。図は別のファイルにし、本文の末尾にキャプションの一覧を置いた（図の番号とラベルは元の位置に残すので参照は生きる）。鍵語は MBR の読者に合わせた（idiographic modelling, personalization, model comparison, evaluation design, hidden Markov models, keystroke logs）。
- 頁: `mbr.pdf` 37 頁（題の頁 1・抄録 1・本文 25・参考文献 5・表 4・キャプションの一覧 1）。図 4 頁は別のファイル。補足 22 頁・title page 3 頁。40 頁の内で、余りは 3 頁。本文を補足へ移す必要は今は無い。
- 引用の番号: V646・V647 は 12-17 に全枝の最大（docs/per-person-power-paper の V645）の次に取った。この枝では V539〜V645 が欠番に見える（check_citations の違反。V388〜V495 の欠番は前からあり、枝の分かれ方による）。main へ入れるときに埋まる。
- 未決（研究者が決めるか、投稿の直前に確かめる）: 綴り（英国式の behaviour・modelling のまま。T&F の APA で米国式を求めるかは規程に文が無い）・acknowledgments の節を置くか（今は無し）・匿名の ZIP の作り直し・Submission Portal で図と title page をどう上げるか。

## 判断 15: MBR 版の attack-me round 1（major）への対応の方針（2026-12-17・研究者の選択）

- 判定: major revision（R1〜R3 major・E「直してから回す」）。記録は `attack-me/revision-mbr/round-1/verdict.md`。
- 研究者の選択: (1) 直す一覧（verdict 第 3 節の 1〜9）を全部入れる。(2) 節 4.6・4.7 の凍結の逐語は一字も変えずに補足の S15・S16 へ移し、本文は平叙の要約と参照にする（凍結の置き場の変更として逸脱に記録する）。(3) 綴りは MBR 版だけ米国式にそろえる（main.tex は変えない）。(4) マルチレベル HMM は「客観的に見て強いほう。計算の方が強いなら計算する」。
- (4) の判断（メイン）: 計算する方が強い。理由: MBR の読者にとって、個人ごとと共有の間の標準の中間はマルチレベル（個人の乱数の効果つき）模型で、R1 と E が最初に問うと書いた。この論文の τ は「部分的な束ねの強さを他の人で選ぶ」形で、束ねの強さをデータから推す形（マルチレベル・経験ベイズ）と並べると、比べの相手の選び方が結論を変えるという主張そのものを、MBR の読者の標準の相手で確かめられる。記述だけでは「なぜ推さずに選ぶか」に答えられない。範囲は 15 セッションのパネルの k=5 と 15（R1 の (a)）。分析は事後で、条件を計算の前に凍結する。
- 順: (a) マルチレベルの計算（条件の凍結 → 計算）→ (b) 系譜の段落のための文献の探索（無料の版・citation-ssot）→ (c) 原稿の直し（一覧 1〜9・綴り・4.6/4.7 の移し・(a) の結果）を 1 回で → 測る → attack-me round 2（Codex を加える）。直しを先にすると (a) の結果で同じ段落を 2 度直すことになるので、文の直しは最後にまとめる。
- 記録の訂正（監査役 C1・C2・A4、R3 M3）: 判断 14 の「最後の一文は main.tex の結論と同じ推奨」は不正確だった（結論は "and report the symbolization together with the comparison" を含み、抄録の最後の文は含まない）。抄録から外した句は、後から足した分析の列挙・17% の困惑度・3e-2 の検出の句に加えて、「重なる 30 秒の窓」（記号化の限定）・「候補の格子を結果を見た後に広げた」・持ち帰り 4（節 4.6 の否定の結果）もあった。どれも (c) で抄録に戻すか、戻さない理由を書く。outline の "MBR version" の "unchanged from Rewrite v2" も (c) で直す。

## 判断 16: マルチレベルの比べの方法を経験ベイズ（τ を周辺尤度で推す）にする（2026-12-17・メイン・研究として強い方）

- 候補: (1) R の mHMMbayes によるベイズのマルチレベル HMM（Aarts & Haslbeck 2025 の tutorial の形・放出と遷移に多項ロジットの乱数の効果）。(2) 今の事前の族（基の擬似度数 + τ·S̄ の Dirichlet）のまま、τ を他の人の予測で選ぶ代わりに学習の単位の周辺尤度（変分の下界）で推す経験ベイズ。
- (2) を採る。理由: (a) 比べが 1 点に絞れる。事前・中心（w を除く共通）・推定量（MAP-EM）を本文と同じにし、束ねの強さを「選ぶ」か「推す」かだけを替えるので、差が出ればその 1 点に帰せる。(1) は乱数の効果の形・中心・推定量が同時に変わる。(b) 主の構造に当てられる。本文の残りは 2 段の選びが全セルで採る AR3 で出ている。mHMMbayes はカテゴリの放出の HMM だけで AR-HMM を扱えず、(1) では得（hmm3）の比べしかできない。(c) 本文と同じ評価で回せる。(1) を書き手ごとに当て直すと 17 人 × 2 セルのギブスの当てはめになり、R の後ろ向きの抽出の速さでは数十時間かかる。1 回の当てはめにまとめると、標的以外の書き手の学習の量が本文の共通と違ってしまう。(d) R の導入（download）を要しない。
- (2) の弱さ: MBR の読者のいう「マルチレベル HMM」はふつう (1) の形（ロジットの正規の乱数の効果・完全なベイズ）で、(2) は Dirichlet の乱数の効果と経験ベイズの点推定。本文ではその違いを 1 文で書き、(1) は限界に残す。副として変分の事後平均の予測も並べる（点推定と事後の平均の違いを見るため）。
- 条件は `experiments/20261217-paper3-empirical-bayes-shrinkage/conditions.md`（コードと計算より前にコミット）。当て直しの門（P-REPRO）が外れれば止めて研究者に聞く。

## 判断 17: τ を周辺尤度で推す比べの結果と、本文での扱い（2026-12-17・メイン）

- 結果（`experiments/20261217-paper3-empirical-bayes-shrinkage/notes.md`）: 門（合成 V1〜V5・変異 e1〜e4・P-REPRO 15,365 項目一致）を通った。τ̂ は hmm3 で 18 と 56、AR-HMM はすべて格子の上の端（10^7）。事前に決めた読みは両セルで L1 勝つ・L2 全員で負ける・L3 残りは得の 1/30 より小さい（R_EB 267・229）。推した τ の残り（+7.0e-4・+7.2e-4）は τ = 10^7 の参照と同じで、本文の平滑の効き方（+7.4e-4）とほぼ同じ大きさ。
- 本文での扱い（(c) で入れる）: 方法の節に 3〜4 文（Dirichlet の乱数の効果を置いたマルチレベル模型・経験ベイズで τ を推す・Beal 2003 の変分の下界）、結果 4.3 の末尾に D5 の形の文、表は補足の新しい節 S17。限界の "Multilevel HMMs ... were not fitted" は「多項ロジットの正規の乱数の効果をもつ完全なベイズのマルチレベル HMM（Altman 2007・Aarts & Haslbeck 2025）は当てていない。Dirichlet の乱数の効果の経験ベイズは当てた」に直す。AR の τ̂ が格子の端であることも限界に書く。
- 論文の主張は変えない。この結果は「束ねの強さを推しても、得・r1 への負け・得と残りの比の 3 つの言明は変わらない」という頑健性の確認として書く。

## 判断 18: MBR 版の attack-me round 1 の直しを to_mbr.py に入れた（2026-12-17・メイン・判断 15 の方針どおり）

- 入れたもの（verdict 第 3 節の 1〜9 と判断 17）: 序論の第 3 段落を結果の要約の後へ移して組み直した（一般性は「強い系列の依存と同じ構造の比べ」の条件の仮説・"this paper shows how much" を外す・比は違う共有モデルに対する差の中央値どうしの比・合成は検出の限界を言うためだけ）。関連研究に系譜の段落（Bringmann 2013・Asparouhov 2018・de Haan-Rietdijk 2017・Altman 2007・Aarts & Haslbeck 2025・Park 2024 の 2 本・Gelman 2006）。考察の "Relation to earlier findings" に 1 文。抄録を直した（重なる 30 秒の窓・格子を後から広げた・3e-2 の「否定もされない」・比の中身・"usually" → "often"・"the protocol chose the shared model itself"・合成の比の向き）。結論も同じ向き。貢献 (1) と考察の冒頭と結論の範囲を "on CoAuthor, for overlapping, smoothed rhythm symbols" にそろえた。"Data and code" の節を本文から外した（title page に残る）。貢献 (3) と限界に "in the second null"。$\bar{\mathbf{S}}$ を太字に（本文 3 か所）。貢献 (2) の "before deciding to collect per-person data" を「同じ学習のデータから・per-person の模型に投じる前に」に。方法に MAP の縮小とマルチレベル HMM の違いと EB の 1 文。結果 4.3 の末尾に EB の文（条件 D5 の形を notes.md で埋めた文。"centred" は綴りの一括で "centered" になる。語と判定は変えていない）と、残りが平滑の効き方と同じ大きさである 1 文。補足に S17（模型・門・表・読み・副の行・解釈）。限界の "Multilevel HMMs ... were not fitted" を「ロジットの正規の乱数の効果の完全なベイズのマルチレベル HMM は当てていない・EB は Dirichlet の乱数の効果・AR の τ̂ は格子の上の端で下界はその先でも増えうる」に。米国式の綴り（to_mbr.py の SPELLING の一覧・references.bib は触らない）。references.bib に 6 項目（V648〜V653）。
- 逸脱（凍結の置き場の変更・結果を見た後）: 窓の歩みの比べ（条件第 7・8 版）が本文に固定した文のうち、貢献 (1) の句・節 4.2 の文・節 4.6 の結果の段落と境の段落・考察の第 1 段落の 2 文を、語を一字も変えずに S15 の新しい段落 "Main-text sentences moved here in the MBR version" へ移した。得の大きさの 2 つの確かめ（gain-source 条件第 6 版）が固定した節 4.7 の 3 段落も同じく S16 へ移した。本文はそれぞれ平叙の要約と S15・S16 の参照にした。移した文は綴りも英国式のまま（to_mbr.py の FROZEN が綴りの一括から守る）。相互参照は "Section 4.6" のような本文の節番号の文字に替えた（語は変えていない）。移さずに残した凍結の文: 考察の "Relation to earlier findings" の 10 秒の句・貢献 (1) の "since the per-person ... (Section 4.7)"・考察の第 1 文の言い換え（gain-source の句）・推奨 (1) の括弧。条件の第 8 版の「留保の句は節 4.6 の 1 か所」は、S15 の移した段落の 1 か所になる（S15 の段落にそう書いた）。研究者の選択（判断 15 の (2)）の範囲で、MBR 版だけの変更（main.tex は変えない）。
- 範囲の言い方の変更: 考察の第 1 文の頭 "In sequence models of keystroke behaviour" を "On CoAuthor, for overlapping, smoothed rhythm symbols" に替えた。この文の後半は gain-source の条件が決めた句で、そこは変えていない。
- 頁: 本文 36 頁＋図 4 頁 = 40（verdict F）。足した後に 41 頁になったので、重なる文を削って収めた（length-log）。
- 抄録に EB の句は入れなかった（200 語に余裕が無い）。結論と考察に 1 句ずつ入れた。
- 残したもの（直していない）: 監査役 C4（序論の第 1 段落の読者は適応系の設計者のまま）・E M7（考察の p 値と「有意性検定を使わない」）・R2 6（3.4e-3 の実務の数値例）・R1 6（own chain の次数）。どれも verdict 第 3 節の一覧の外。round 2 で再び出れば扱う。
- 組みと測りは scratchpad（`mbr-build/`）。repo には生成した .tex だけを置く。

## 判断 19: MBR 版の attack-me round 2（major）への対応の方針（2026-12-17・研究者の選択・推奨案 3 つ）

- 判定: major（R1 major・R2 minor・R3 major〔軽め〕・E「直してから回す」・Codex major）。記録は `attack-me/revision-mbr/round-2/verdict.md`。抄録の `\times` がタブに化けていた欠陥（4/4 一致）は 1209f6f7 で直し、to_mbr.py に制御文字の検査を足した（原因: 判断 18 の作業で抄録を heredoc 経由の python で書き換え、非 raw の文字列の "\t" がタブになった）。
- 研究者の選択: (1) verdict 第 3 節の直す一覧 1〜10 を全部入れる。(2) 30 倍の比は新しく計算する: α=0.03（対称の当て直しで選ばれた基の平滑）での hmm3 の得を出し、残りと同じ平滑どうしの比にし、書き手の復元抽出で比の区間を付ける。事後の分析で、条件を計算の前に凍結する。(3) 経験ベイズは再計算せず、文を直して脇に置く（補強に使わない）。
- 意図の訂正（監査役 4-1）: context-B の持ち帰り 6 の「構造の誤りが見かけの個人の得に化ける仕組み」は、示した知見ではなく点検の対象として想定した説明である。S16 の差を植えない合成では得がほぼ 0 で、得は持ち越す差があるときだけ出た。原稿では「同じ構造の比べは持ち越す差や頻度の差を大きな得として見せうるが、強い比べはそれを差として取り戻さない。どちらの寄与かはこの設計では分けない」の形に言い換える。
- 順: (a) 比の計算（条件の凍結 → コード → 計算）→ (b) 直し 1〜10 と (a) の結果を to_mbr.py に 1 回で → 測る（頁 40・抄録 200・語数）→ round 3 を回すかを Step 5 で決める。

## 判断 20: MBR 版の round 2 の直し（verdict 第 3 節の 1〜10 と同じ平滑どうしの比・to_mbr.py の置き換え）（2026-12-17）

- 入れたもの（to_mbr.py に「decision 20」の注で印を付けた）: (1) 序論の「仕組み」を、強い比べが取り戻さない大きな得の例と安い点検に言い換え、持ち越す差と頻度の差のどちらの寄与かはこの設計で分けないと書いた。"synthetic writers serve only ..." を外した。4.7 に 0 次の得（0.217・0.223）・差を植えない合成の得（約 6e-5）・生成器の構造の本人の当てはめの率（約 1%）を 1 句ずつ。(2) 実データの比の言い方を「一桁を超える」（同じ平滑どうしでも）に改め、4.4 に条件 D5 の文（数は notes.md）、補足 S9 に表（主の比・τ 他人の残りに対する比・今の比の区間）と読みを足した。"over thirtyfold" は固定の平滑（約 340・400）と合成（植えた 3e-2 で 36・61）だけに残した。抄録に「植えた 3e-2」と「第 2 の null」。(3) EB: 方法の文を正確に（条件つきの目的・標的を含む・構造も下界で選ぶ・格子 10〜10^7・α=1）。"a multilevel model" の括弧を外した。4.3 に格子の端と基の平滑との交絡を書き、補強に使わないと明記。考察と結論の EB の文を外した。S17 の Dirichlet の母数を「基 + τS̄ + 1」に（条件 D2・実装の MAP の事前と同じ）し、条件つきの目的と変分の近似の締まりの違いを書いた。限界に「固定の平滑だけ」。(4) 4.6 に区間・"In the median"・10 秒の片方、4.7 に傾けの比の区間が 0 をまたぐこと・65%/59%・1e-2 の比 6・17・seed の不安定。図 4 のキャプションに "in the median"。(5) 貢献 (1) を発見と範囲（と本人の連鎖への負け）の 1 文に。(6) 3.4 の地位の段落を 3 文に縮め、帳簿と数え方の規則を S8 へ（EB と同じ平滑の比を後の検査 16・17 と変更 (h)・(i) に数え、順位の検査と歩みの比べを変更に数えない理由を書いた）。(7) 考察の "per-person data" → "models"・書き手の分割は固定の平滑だけ・結論の "it" を外した。(8) 用語表の "Word / type" の行を外した・補足の表番号（2→3・3→4）・S16 の太字・S15 の記録の見出しの重複と判断 18 で足した文。(9) 抄録の範囲（"in two public keystroke datasets"・"smoothed rhythm symbols"）と本人の連鎖が効く条件（"a check for strongly dependent symbols"）。outline.md に MBR revision 2 と訂正の記録。(10) 末尾の補足の段にコードの所在の 1 文（盲検を保つ）。S15 に読みの規則と type の表（凍結した条件 D5 の英訳）。
- 頁を 40 に収めるために移したもの（逸脱として記録）: 考察 "What was established" の順位の検査の 3 文（判断 5 で置いた文）を語を変えずに S14 の末尾へ引用で移し、本文は 1 文の参照にした。4.2 の shrinkage-only の段落を表 3 の注にした（値は表にある）。序論の新しい段落の合成の句を縮めた。抄録から固定の平滑の値（5e-4）を外した（E-R2-10 の「残りの値を 1 つ」・本文の序論と結論にはある）。
- 抄録の「新しい数は main.tex の抄録にある数だけ」の検査はそのまま通った（新しい数を抄録に入れていない）。全出力の制御文字の検査を足した。
- context-B（round 2）の持ち帰り 6・1・7 の訂正を同じファイルの末尾に足した（元の文は残した）。
- 直さなかったもの（研究者の選択どおり）: own chain の次数・推奨 (3)・実務の数値例・序論の第 1 段落の読者。nit の E-R2-5（繰り返しの削り）と R2 9（記法）は入れていない。

## 判断 21: MBR 版の attack-me round 3（major）への対応の方針（2026-12-17・研究者の選択）

- 判定: major（R1 major・R2 minor・R3 minor・E「直してから回す（軽い直し）」・Codex major）。記録は `attack-me/revision-mbr/round-3/verdict.md`。指摘の中心は判断 20 の直しで書いた文（抄録と結論の比の並べ方・検出の限界と対称の残りの結び付け・"equal smoothing"・4.3 の経験ベイズの文型・S17 の精度の式・「約 1%」の要約）で、新しい計算を求めるものは無い。
- 研究者の選択: verdict 第 3 節の 1〜11 を全部入れる。題の "vanishes" → "is not recovered"。経験ベイズを S17 へ寄せる（4.6 とデータの入れ替えは本文に残す）。多層の模型への含意の仮説 1〜2 文を考察に足す（順位の検査の数・配備の文は足さない）。
- 私の誤り（記録）: 判断 20 で S17 に書いた「precision is τ plus the row's base smoothing and 1 per entry」は、S̄ が行ごとに 1 にならない（本文 "sum to 1 within each parameter group"）ので式と合わない。4.7 に足した「recovered about 1% of the planted size」は対照との差（S16 の ar3 の列）で、残りそのものではない。
- Codex の記帳: worktree の台帳に 82,370 が入ったので、C:/GSE-prototype の台帳にも足した（本日 162,659 / 2 回・注記あり）。

## 判断 22: MBR 版の round 3 の直し（verdict 第 3 節の 1〜11 と第 7 節の選択・to_mbr.py の置き換え）（2026-12-17）

- 入れたもの（to_mbr.py に「decision 22」の注で印を付けた）: (1) 抄録に主の残り（約 5e-4）を戻し、対称の値を post hoc として従えた。"remainder" を抄録で定義し、"model smoothing" を "base smoothing" に。検出の限界は「1 つ目の残り（固定の平滑）について」と限定し、2 つ目は合成で確かめていないと書いた。合成の比は数を外し「安定した差を植えても比は大きいままで、比はその不在を示さない」の形に。"a check for strongly dependent symbols" と "though against another shared model" は外した。抄録は to_mbr.py の数え方で 199 語。(2) 題を "... is not recovered against stronger comparisons" に（title page・補足の題にも及ぶ）。序論の第 4 段落の頭 "Most of the gain vanishes." も "is not recovered by a stronger comparison." に。貢献 (1) と考察の第 1 段落を「本人の連鎖への負け（HMM の構造が予測で競えるかの点検）→ 強い比べが得を取り戻さない（比は記述）」の順に組み直した。考察の第 1 段落の最後の推奨の文（推奨 (1) と重なる・E n2）は外した。(3) "equal smoothing" → "the same smoothing multiplier"（序論・貢献 (1)・4.4・考察・結論・限界・S8・S9）。4.4 に「倍率は \arthree{} について選んだ・総重みは構造で違う・9 of 17 人が τ=100 に移った」と、比は 2 つの違う共有モデルに対する差の中央値の比であること、区間は 3.4 のとおりで下端は計算前に固定した規則で読むことを 1 文に。S9 の読みに「下端は規則でだけ読み、推論の保証は無い」「α=1 の点の比（55.6・31.9）は保存済みの値から規則の前に分かり得た。新しく計算したのは α=0.03 の得だけ」を開示した。(4) 経験ベイズ: 3.3 は 1 文（τ の意味）＋ 1 文（事後の推定は S17・格子 0 と 10〜10^7・補強に使わない）。4.3 は 1 文（AR-HMM の推定は格子の端・平滑と交絡・補強に使わない）。比（267・229）と構造の選択は S17 にある（近似の締まりの留保も S17 にある）。S17 の "Neither changes the reading." は「副の行は読みの規則に入っていない・補強に使わない」に。R1 m-3 は研究者に確かめて（この日・「限界の文にとどめる」）、限界に 1 句（事前の作り方から来る交絡で、平滑した共有モデルから作れば外せたがしていない）、S17 の解釈に 2 文（AR1 なら厳密な下界で安い・AR1 の推定が格子の端でも書き手の表が違わない証拠ではない・S14 では見分けられた）。(5) 精度の式: S17 を a_rj = 1 + b_rj + τ S̄_rj・行の精度 a_r+ = J_r + Σ b_rj + τ Σ_j S̄_rj・この Dirichlet の最頻値（∝ b + τS̄、S4 の M step の事前の数）と平均（∝ a）は有限の τ で違い、どちらも共有モデルの行ではない・S̄ は母数の群の中で和が 1 で行ごとではないので τ は行の割合で配られる全体の擬似標本量、に書き直した。用語表の "Prior mode"（τ→∞ の極限）と衝突しないよう「この Dirichlet 分布の最頻値」と書いた。3.3 も「行へ S̄ の割合で配られる擬似標本量」に。(6) 4.7 と推奨 (3) の「約 1%」を「毎回変わる差の対照に比べて」に。(7) 序論の第 2 段落 "is weak whenever" → "can be weak when"。貢献 (3) "Here they show that the remainder cannot be attributed" → "Here neither remainder could be attributed"、検出の限界に "at the fixed base smoothing"。(8) 4.7 の seed の留保を「安定した差への得の応答の読みの語が、3e-2 の k=5 と 1e-2 の両方の k で seed 間で安定しない」に（S16 の表: 7/10・4/10・4/10）。4.6 に "(post hoc)"（本文と見出し）、S8 の数え方に「歩みの比べは変更に数えないが本文では post hoc の印を付ける」。推奨 (1) に「本人の連鎖に勝っても強い共有モデルとの比べの代わりにならない」。(9) 序論と結論から「別の共有モデル」と「帰せない」の重複を外し（結論は「開いたまま・大きな比は不在を示さない」の 1 文）、区間の条件つきは 3.4 に集めて表 3・4 の注は参照に。結論の "in CoAuthor" の重複（E n1）。貢献 (2) の例外の列挙を「粗い歩みでは効かない（4.2・4.6）」に（E m2）。(10) "Shrinkage of the gain" → "Drop of the gain"（用語表・4.2・4.6・図 4 の凡例とキャプション）。S15 に「引用した凍結の文は drop を shrinkage と呼ぶ」の 1 文。4.5・4.6 の見出しを短く（E m4）。(11) 補足: S8 冒頭の宣言を「行・格子・読み」に限り「結果を見た後の判断（変更・S16 の予測の当てはめ・S14〜S16 の置き場の変更）は起きた所に書く」を足した。「9 つは規則による数え方で、結果を見た後のすべての判断の数ではない」。S8 の列挙の体裁（項 13・14 の ")."・項 15 の大文字）。S14 の記録 "in one sentence" → "instead"。"after a review of the revised manuscript"・"in its present form" を "after all other results had been seen" に（S8・S9・S16・S17）。S10 の較正（40 人の較正の書き手の中央値 1.00e-3・3.03e-3・9.97e-3・3.00e-2、すべて ±10% の内・`experiments/20261110-per-person-sensitivity/results/calibration.json` で確かめた）とパネルの合成の書き手での実現（8.8e-4 ほか・`experiments/20261112-sensitivity-ten-seeds/notes.md`）を分けて書いた。記法: 要素 B_{z_t y_t}・A^{(z_t)}_{…}（本文）と B_{j y_t}（S4）を細字に戻した。初期分布 π を太字（S4・S16、補足の 12 か所）、S4 の Π・πB・πH、S6・S9 の S̄、S14 の表 N・S・P（p^A_w は行列なので P^A_w に）、S16 の q・A・B（要素 B_k(s)・v(s) は細字）。
- 足したもの（研究者の選択）: 考察の "Relation to earlier findings" に多層の HMM への含意の仮説 1 文（共有の構造が依存を取り逃せば、人ごとの乱数の効果がそれを吸って人の差に見えうる・各人の 1 次の連鎖と比べられる）。"What was established" に「この設計は持ち越す差と記号の頻度の差を得の源として分けない」の 1 文（監査役 1-A・1-B）。
- 凍結の文との関係（逸脱として記録）: 考察の第 1 段落の後半と "What was established" の合成の比の文は、main.tex では gain-source の条件が決めた文（判断 18 の「移さずに残した凍結の文」）。MBR 版だけで言い換えた（main.tex は変えない）。"mainly because ... loses to the own chain, not because of this ratio alone" の文は残した（考察の第 1 段落と内容が重なるが、凍結の文なので消さなかった）。
- 測った値: 本文 7,560 語（同じ定義・前 7,549 から +11。序論 1,126・関連研究 573・方法 1,775・結果 2,233・考察 946・限界 750・結論 157）。mbr.pdf 36 頁＋図 4 頁＝40 頁（本文は 25 頁まで・末尾の宣言が 26 頁に送られ、参考文献は 27 頁から）。補足 27 頁・title page 3 頁。7 語の並びの繰り返し 76 件（前 67。"the same smoothing multiplier" の句が増えた）。組みは scratchpad（to_mbr.py → pdflatex → biber → pdflatex ×2、補足は bibtex）で、未定義の参照・エラーなし。
- 直さなかったもの（研究者の選択どおり）: own chain の次数・推奨 (3)・実務の数値例・序論の第 1 段落の読者・順位の検査の数（R1 m-4）・配備の文（R2 M2）・E M4 (e)（post hoc の印の繰り返し）。
- context-B の次の版（round 4 を回すなら）では、持ち帰り 1 の比の重みを下げ、根拠の順を上のとおりに書く（outline.md の MBR revision 3 の訂正の行）。

## 判断 23: MBR 版の attack-me round 4 の判定と直しの方針（2026-12-17）

- 判定: major revision（4b の規則。E「直してから回す・軽い直しで足りる」）。R1〜R3 はそろって minor（round 3 は R1 major）。Codex major（別枠）。記録は `attack-me/revision-mbr/round-4/verdict.md`。指摘の大半は判断 22 で書いた文（貢献 (1) の "returned little"・4.4 の "by a rule fixed before computation"・多層の HMM の仮説・抄録の first/second・4.6 の post hoc の印と S8 の数え方）から出た。新しい計算は要らない。
- 研究者の選択: 直す一覧（verdict 第 3 節の 1〜18）を全部入れる。主張の文を「この 3 状態 HMM を選ぶ根拠にならない／他の人で選んだ強い共有モデルを超える人ごとの上積みを示さない」に限定する（本人の 1 次の連鎖も人ごとの系列モデルなので、連鎖への負けは人ごとの系列構造のモデル化一般を否定しない・Codex ①）。:286 の凍結の文 "not because of this ratio alone" も MBR 版だけで言い換える（逸脱として記録・main.tex は変えない）。題に本人の連鎖への負けを入れる。直した後に round 5 を回す。
- メインが選んだ置き場（理由）: 4.4 の区間と規則と α=1 の開示は S9 へ移す（本文に規則だけ書くと推論の外見を与え、開示まで書くと伸びる。E m1 と R1 2・R3 6 を同時に閉じ、本文が短くなる）。4.6/4.7 は本文に残す（判断 22 の研究者の決定・縮めると round 3 の R1 m-6 の post hoc の印の議論が戻る）。多層の HMM の仮説は考察に残し、機構を序論の 2 つの源と合成の結果（差を植えないと得はほぼ 0）に合わせる（3 人の査読者が同じ不整合を挙げた。序論へ移すと仮説が主張の側に寄る）。
- 記録の誤り（逸脱）: 判断 22 の「要素 B_{z_t y_t}・A^{(z_t)}_{…}（本文）…を細字に戻した」は本文について誤り（mbr.tex:117 は太字のまま・直ったのは S4）。round 4 の引き継ぎ（carryover-R1 n-1・R2 n1）にそのまま写した。round 3 の引き継ぎ R3 #4 の「分割をしていないことは限界に書いてある」も誤り。今後、引き継ぎの「対応」は判断の記録ではなく原稿を grep して書く。
- 費用: Opus 5 本・Codex 1 回（83,256 tokens・本体の台帳に足して本日 245,915 / 3 回）。

## 判断 24: MBR 版の round 4 の直し（verdict 第 3 節の 1〜18 と第 7 節の選択・to_mbr.py の置き換え）（2026-12-17）

- 入れたもの（to_mbr.py に「decision 24」の注で印を付けた。どれも生成した mbr.tex・mbr-supplement.tex を grep して確かめた）:
  (1) 主張の文（Codex ①）: 考察の第 1 段落を「同じ構造の比べの得は、この 3 状態 HMM を選ぶ理由にならず、他の人で選んだ強い共有モデルを超える人ごとの上積みも示さない」に限定し、本人の 1 次の連鎖（それ自体が人ごとの系列モデル）は「HMM の構造が予測で競えるかの点検」、強い比べは「人ごとの当てはめがその先に何を足すかの点検」と書き分けた。"What was established" の凍結の文 "... mainly because ... not because of this ratio alone" を「連鎖に負けるので HMM を選ぶ理由にならず、強い比べが取り戻さないので上積みとして読まない。比はこれを記述するもので、さらなる理由ではない」に言い換えた（逸脱: main.tex では gain-source の条件が決めた文。判断 22 の先例どおり MBR 版だけ・研究者の選択）。序論の第 4 段落の頭を「人ごとのモデルは本人の連鎖に負け、得の大半は強い比べで取り戻されない」にし、比の段に「違う 2 つの共有モデルに対する差の中央値の比で、結果を記述し説明しない」の句。
  (2) 題（研究者が案 A を選んだ）: "Per-person sequence models of keystroke behavior: the per-person model loses to each person's own Markov chain, and most of its gain over a shared model is not recovered against stronger comparisons"。title page と補足の題も同じ（生成で確かめた）。shorttitle は "Per-person sequence models" のまま。
  (3) 抄録: 残りを "at fixed smoothing" と "the symmetric remainder, post hoc" で呼び、first/second をやめた。単位（nats per symbol）・"medians over an order of magnitude below the median gain"・"the symmetric one was not checked against synthetic writers"。"stayed large" は "Synthetic ratios exceeded five even with stable planted differences"（S16 の W の比は 6.1〜60.8）。to_mbr.py の数え方で 200 語。語数のために "with structure and shrinkage"・"training"・"base" を外した（本文に定義がある）。
  (4) 貢献 (1) の合成の句を外し「比は記述（違う 2 つの共有モデルに対する差の中央値の比）・示さないものは 4.7」に。
  (5) 対称の当て直しの地位: 限界の第 1 項に「書き手の分割もしていない」。貢献 (3) を「固定の平滑の残りには書き手の分割と合成、対称の残りには入れ替え」と書き分け、"symmetric remainder" を 3.4 と用語表で定義した。考察の designer の段に「この役は結果を見た後に与えた（S8 の (c)）・対称の当て直しの検出の限界は分からない」。
  (6) 多層の HMM の仮説（考察に残す）: 機構を「持ち越す差や記号の頻度の差が人ごとの母数を安定した差より違って見せうる」に、差を植えない合成で同じ構造の得がほぼ 0（4.7）なので見かけには差が要る（取りこぼしだけでは出ない）、比べは各人の後のデータの本人の連鎖、と書いた。
  (7) 4.4: 区間・読みの規則・α=1 の開示・τ=100 の内訳を本文から外した（S9 に既にある）。本文は 2 つの比（53.7・33.0）と「一桁以上」と S9 への参照。
  (8) 約 1%: 推奨 (3) の括弧は "for one generator, Section 4.7" の参照だけに。4.7 に「固定の平滑で当てた・3e-2 の安定した差で約 1%・1e-2 で 0.3 と 1.8%」（S16 の ar3 列の W 行）。S16 に「ar3 列の seed の幅は示さない。保存したのは seed の中央値だけ」（gain-source の summary.json に U_ar3 の中央値しか無いことを確かめた。replicate からの再計算はしない）。
  (9) 経験ベイズ: 本文は 3.3 の 1 文（推定は格子の端・基の平滑と交絡・書き手の違いの推定ではない・補強に使わない）だけ。4.3 の段落を外し、限界は「経験ベイズの限界は S17」の参照に（事後の一覧の節番号は 3.3 へ）。S17 の読みの規則に「主の読みが推した τ で繰り返すかを見るためで、補強のためではない」、"so it mostly reflects ..." を「平滑による説明と合うが成分は分けていない」に、S14 を反証に使う句を外した。
  (10) 図 3 のキャプション「k=1 で一桁以上・それより大きい k で二桁以上（違う共有モデルに対する差）」（figdata/fig2_p15.csv: k=1 で 0.012/0.00048 ≒ 25、k≥2 で 132〜402）。表 3 のキャプションの "falls from ... to" を「HMM3 では得・強い構造では残り（違う共有モデルに対する差）」に。
  (11) 繰り返し: "What was established" の「比は不在を示さない」の文を外した（抄録・4.7・結論に残る）。貢献 (3) から 3e-2 を外した。"as sources of the gain" を「序論で挙げた 2 つのありうる源」に。序論の第 5 段落の機構の文を 2 文に。
  (12) 4.5: 「生成のモデルを基の平滑 ×0.03 で当てた（手順の当てはめは固定の平滑）」。
  (13) 3.3: 中央値の選択の理由（典型的な書き手の本人の基準に対する改善を重く見る・パネルの決定の規則で、どの配備にも最適な規則ではない）。
  (14) S8: 数え方の規則の中に例外（歩みの比べは post hoc の印を付けるが、条件をコードとデータの前に固めたので変更に数えない）を書いた。列挙の項 15 の終わりを ";" に。
  (15) 補足の版の履歴の語: S14・S15・S16 の見出しを "(Prespecified) sentences relocated from the main text" に、"earlier versions" と "now" を外した。S16 の "decided after review" を "decided after all other results had been seen" に。to_mbr.py に版の履歴の語の検査を足した。
  (16) 記法: 本文 3.3 の要素 B_{z_t y_t}・A^{(z_t)} を細字（今回は生成物で "mathbf{B}_{z_t" が 0 件と確かめた）。S10 の C_0・C_w・D_w を太字。S16 の遷移を Π、状態の添字を j に（q_j・B_j(s)・B'_j(s)）。S17 の格子の添字を i に。
  (17) S10: 1 つ目の null の C_0 の作り方（状態 j の行は前の記号を繰り返す重み ρ_j = 0.6・0.8・0.9、残りを一様な Dirichlet の引きで配る・experiments/20261110-per-person-sensitivity/conditions.md:28）と D_w の Dirichlet を文で。2 つ目の null の λ（0.086・0.179・0.387・0.795）と較正の中央値（9.85e-4・3.06e-3・1.00e-2・3.00e-2・40 人・experiments/20261113-null-from-shared/results/calibration.json と conditions.md:53）。パネルの合成の書き手での実現の値はこの生成器では計算していない、と書いた。
  (18) S3: 生データの検査は解析と同じく取っておいた書き手を読んでいない（.steering/20261111-gse-paper3-round3-computations/decisions.md 未決 5「取っておいた 3 割の書き手は読まない」）。
  nit: 4.7 の見出しを "What the same-structure gain responds to (post hoc)" に（E n1）。E m5・n2・監査役 1-3 は入れていない。
- 測った値: 本文 7,629 語（前 7,560 から +69）。mbr.pdf 36 頁＋図 4 頁＝40 頁。補足 27 頁・title page 3 頁。抄録 200 語。7 語の並び 68 件（前 76）。組みは scratchpad（mbr-build）でエラー・未定義の参照なし。
- 直さなかったもの（研究者の選択どおり）: 4.6/4.7 を縮めない（E m2）・多層の HMM の仮説を序論や推奨へ移さない（E M2）・own chain の次数・推奨 (3)・実務の数値例・序論の第 1 段落の読者・順位の検査の数・配備の文。

## 判断 25: MBR 版の attack-me round 5 の判定と直しの方針（2026-12-17）

- 判定: major revision（4b の規則。E「直してから回す・この 2〜3 点を直せば回してよい」）。R1〜R3 は 2 回続けてそろって minor。Codex は初めて minor（別枠）。記録は `attack-me/revision-mbr/round-5/verdict.md`。中心の指摘（題の総称 4/4・3.4 の定義の文と用語表 3/4・多層の HMM の仮説の対比項 3/4）は判断 24 の直しで書いた文から出た。題の案 A はメインが推した語で、選ばれた人ごとの AR3（本人の連鎖に全員で勝つ）まで負けると読ませた（私の誤り）。新しい計算は要らない。
- 研究者の選択: 直す一覧（verdict 第 3 節の 1〜13）を全部入れる。題は "Per-person sequence models of keystroke behavior: a per-person three-state HMM loses to each writer's own Markov chain, and a stronger shared model leaves a far smaller per-person advantage"。E の保留の論点のうち序論の第 1 段落だけ直す（抄録の数と 4.7 の大きさは保留のまま）。直した後は round 6 を回さずメインの確かめで閉じ、投稿の準備へ進む。
- Codex の記帳: worktree の台帳に 84,061 が入ったので、C:/GSE-prototype の台帳にも足した（本日 329,976 / 4 回・注記あり）。

## 判断 26: MBR 版の round 5 の直し（verdict 第 3 節の 1〜13 と第 7 節の選択・to_mbr.py の置き換え）と attack-me を閉じる（2026-12-17）

- 入れたもの（to_mbr.py に「decision 26」の注で印を付けた）: 中身と確かめは `attack-me/revision-mbr/round-5/verdict.md` 第 8 節（各項目を生成物で grep して書いた）。要点: 題を案 A（"a per-person three-state HMM loses to each writer's own Markov chain, and a stronger shared model leaves a far smaller per-person advantage"）に、本文から recovery でない "recover" を外した。3.4 の定義の文と用語表・比の定義を 3.4 の 1 か所に・多層の HMM の仮説と「持ち越す差」に安定した差を含める・序論の第 1 段落（MBR の問いで始める）と第 2 段落（第 3 の源を外す）・結論と抄録の範囲・4.7 を 3 文に・経験ベイズを 3.3 の結果の無い 1 文に・4.4 の倍率の句・貢献 (3) の書き分けと検出の限界の言い方・補足 S4（チャンクの目的・実装で確かめた）・S14〜S17 の語と記法。
- 選ばなかったもの: R1 n4（3.3 に HMM3 の推定 τ を添える）は R2 4a（方法の節に結果を置かない）と向きが逆で、E5-3 の繰り返しを減らす R2 の向きを採った。抄録の数の量（E5-2）・4.7 の大きさ（E5-4 の移し）・用語の数（E5-7）・推奨 (1) の括弧（E n2）は保留のまま（研究者の選択）。
- 逸脱: 凍結の文に触れた直しは無い（S14〜S16 の引用の外の前書きだけを直した）。to_mbr.py の補足の非太字の π の数の検査を 12 → 13 に（S4 に足した文の 1 つ）。
- 測った値: 本文 7,656 語（+27）・36＋図 4＝40 頁・抄録 200 語・補足 27 頁・7 語の並び 72 件。
- attack-me を閉じる（研究者の選択・Step 5）。判定の推移は round 1〜5 すべて major（4b の規則）で、R は round 4・5 と 2 回続けて minor、Codex は round 5 で minor。tmp/ は投稿の準備が済むまで残す（接地の本文の写し・git は無視する）。

## 判断 27: MBR 版の投稿の準備（規程の取り直し・綴り・公開 repo の v1.2.0・投稿の材料）（2026-12-17）

- 規程（Instructions for Authors・2026-12-17 の夜に Chrome で取り直し、下の文が原文に在ることを確かめた）: 綴りは "Please use American spelling style consistently throughout your manuscript"（判断 14 で「規定なし」と書いたのは取得の範囲の外だった）。頁は "Should be no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions" と "Are limited to 40 pages including abstract, tables, references, and figure or table captions"。図は列挙に無いが、要素の順の列挙には "figures" がある。今は本文 36 頁＋図 4 頁＝40 頁なので、どちらの読みでも収まる。投稿の仕組みは ScholarOne ではなく "Routledge's Submission Portal"。図は "saved separately from the text"・推奨の形式は PS・JPEG・TIFF（PDF は列挙に無い）。査読は "single anonymous"（それでも本文は blind で出す規程）。プレプリントは "anonymity cannot be guaranteed"。再現は "Replicability and Software Code Sharing"（GitHub・OSF などの場所とリンク・DOI）。
- 研究者の選択（3 問・どれも推奨どおり）: (1) 補足の凍結の文の引用の英国式 5 語（favour・favoured ×2・favouring・modelling）を米国式にそろえ、引用の前書き 3 か所に "(in American spelling)" を足す（語は変えない・表記だけ。逸脱として記録・main.tex は変えない）。(2) E5-2・E5-4・E5-7・E n2 は保留のまま投稿する。(3) MBR 版で足した 2 つの計算（S17 の経験ベイズ `20261217-paper3-empirical-bayes-shrinkage`・4.4 と S9 の同じ平滑どうしの比 `20261217-paper3-ratio-same-smoothing`）は v1.1.0 に無いので、公開 repo の v1.2.0 を作る（本文の "the analysis code, with the commands that reproduce every table and figure, is in a public repository" の約束と規程の再現の要件）。
- 綴りの直し: to_mbr.py の FROZEN を戻すときに american() を通し、前書きの句がちょうど 3 回あることを assert。生成物の差は補足だけ（5 語と 3 句）。本文・title page・図は不変（cmp で確かめた）。組み: 本文 36 頁・図 4 頁・title page 3 頁・補足 27 頁、エラーと未定義の参照なし。PDF のメタデータの Author・Title は空。著者を示す語は title page だけ（"Modelling" は引いた文献の題、"Zenodo" は文献探索のコミュニティ名）。
- 公開 repo v1.2.0 の組み立て（`public-repo/assemble.sh`）: 2 つの実験を WHOLE に足す。重みを見る目の ref を v1.1.0 と同じ f11d86c に固定（origin の枝は先へ進んだが写すディレクトリは同じ）。Windows（git-bash）では 1 回の引数が長すぎて git が起動しなかったので 300 件ずつに分けた。python の書き戻しが CRLF を入れていたので newline="\n" に固定（sed で直そうとして改行が壊れ、Edit で直した）。2 つの条件の 3 行目の "MBR 版の"・"revision-mbr" と、経験ベイズの条件の 9 行目の "MBR の読者" を「［公開の写しでは投稿先の名を外した］」に置き換える（v1.1.0 の重みを見る目の先例と同じ・provenance の conditions_sha256 は元の版のもの）。"next-venue" の作業記録のパスは v1.1.0 にもあるので残す。写しの差は 2 つの実験（47 ファイル）・references.bib（+47 行）・来歴の表だけ（1,272 ファイル）。
- 公開 repo の手直し（scratchpad の写し・ローカルのコミット 7a49deb・push はしていない）: README（英・日）の表に確かめ 16・17（「paper/ の原稿には無い」）・実験の数 24・後の確かめ 17・開発の写しとの差の段に 2 つの条件。CITATION.cff と .zenodo.json の版 1.2.0・日付・"seventeen later checks"。check_release.py に名指しの許可（経験ベイズの summary.json の τ の格子 26 値・3 つの表のファイル。中身はどれも集計か門の表で書き手ごとの値ではないことを確かめた）。docs/conditions-summary.md に 2 つの条件の英語の要約（Opus が原文から直接書いた・内部の名は "an internal review round" に）。DOI の行（README の札・引用・CITATION の doi・title page）は Zenodo の下書きを作るまで 24817852 のまま。
- Zenodo: 新しい版の下書きを作る Python（token をプロセス内で読む）は自動モードの判定で止められた。回避しない。研究者の許可を得てから下書きを作り DOI を予約し、title page（to_mbr.py の置き換え）・README・CITATION に入れる。
- 検査（tools/verify.sh・PYTHONUTF8=1・G-GEAR の Windows）: v1.1.0 そのままでも check_pins（KNOWN_LATER の照合がパスの区切り \ で外れ failures 4）・control_check_pins・CS1 のハッシュ（cp932）・control_check_release が落ちる（環境の差。v1.1.0 は Mac で全部通った）。v1.2.0 の check_pins は 56 ファイル・一致 881（+22）・失敗は同じ 4 件だけ。release check は私用の一覧つきで 1,299 ファイル・未コミットの 1 件だけ（コミット後に再実行）。
- 投稿の材料（scratchpad の mbr-build）: mbr.pdf（blind）・mbr-figures.pdf と図ごとの EPS 4 枚（pdftops・この pdftocairo は TIFF を出せない）・mbr-supplement.pdf・mbr-titlepage.pdf。匿名 ZIP は make_anon_zip.py がローカルのタグ v1.2.0-local から通った（1,292 ファイル・16.2 MB）。公開の後に本当のタグから作り直す。カバーレターの下書き `paper-write/mbr-cover-letter.md`（プレプリント Zenodo 24402361 を開示）。
- 12-18 追記: Zenodo は 12-17 夜に 504（全体が応答せず・github は 200）。回復後に研究者が `!` で下書きを作った: deposition 25333608・予約 DOI 10.5281/zenodo.25333608（未公開・下書きにはまだ v1.1.0 の zip が載っている）。title page は to_mbr.py の置き換え（code_title・main.tex は 24817852 のまま）で 25333608 に。mbr.tex・mbr-supplement.tex・mbr-figures.tex は前回の組みと同一（cmp）。公開 repo の写し: CITATION.cff・README.md・README.ja.md の DOI を 25333608 に（コミット 73c6b74・タグ v1.2.0-local を付け直し）。paper/main.tex は原稿の写しなので 24817852 のまま。release check は私用の一覧つきで 1,299 ファイル・0 件。
- 投稿の portal（Routledge Submission Portal・rp.tandfonline.com/submission/create?journalCode=HMBR）に研究者がログインした。最初の画面の同意（規程を読んだ・この雑誌だけに投稿・T&F の出版条件・社内 AI ツールでの処理）と論文の種類の選択と Start は研究者が押す。
- 12-18 公開（研究者の「公開して OK」）: GitHub は main 73c6b74・タグ v1.2.0（注釈つき）・release v1.2.0 を出した（説明は v1.1.0 の形・「the archive equals this tag, file for file」）。Zenodo の zip は v1.1.0 と同じ作り方（`git -c core.autocrlf=false archive --format=zip --prefix=per-person-keystroke-models-<版>/`）で、v1.1.0 を作り直すと公開の zip と md5 まで一致した。v1.2.0 の zip は 16,415,661 バイト・md5 db24a491…6801（C:/zenodo-v1.2.0/ に写し）。
- Zenodo の上げは通らない（12-18 0:20〜1:10 JST）: 研究者の許可で token を使って試した。Python の一括（SSLEOF×6）・curl の一括（500×5）・RDM の files API（nginx 500）・multipart（5 MB は 500・1 MB は 403）・ブラウザ（pending・0 バイトのまま）。大きさの試し: 1 MB は通る（毎秒 35 KB）・2 MB は 81 KB で nginx が 500（Expect を外しても同じ）。同じ回線で Cloudflare には 5 MB を 3.5 秒（毎秒 1.4 MB）→ Zenodo 側の障害と判断。下書き 25333608 は unsubmitted・ファイル 0（残りは消した）・版の DOI は予約のまま。直ったら zen_rdm_upload.py → zen_publish_v120.py（md5・版・題・DOI を確かめてから publish）。
- 投稿の材料は C:/mbr-submission/ に写した（1_main-blind 36 頁・2_title-page 3 頁 DOI 25333608・3_figures 4 頁・figures-eps・4_supplement 27 頁・5_code-anonymized.zip はタグ v1.2.0 から作り直し 1,292 ファイル・識別の語 0 件・6_cover-letter.txt）。Zenodo の公開を待たずに投稿してよい（DOI は予約済みで番号は変わらない）。
- 12-18 Zenodo 公開済み: 4:30〜11:47 の自動の再試行（RDM の files API・8 回）はどれも中身の送信で nginx 500。研究者が `!` で zen_publish_v120.py を流すと、旧 API の deposition の GET も 500 だった。原因は RDM で init した空の pending の枠で、これを消すと GET は 200 に戻った（旧 API は pending の枠を読めずに 500 を返す。昨夜の「2 MB 以上は 500」の一部もこれが混じっていた可能性がある）。消した後に zen_publish_v120.py を 1 回流し、旧 API の bucket への一括の上げが 1 回目で通った（サーバーの md5 一致）→ assert（unsubmitted・1 ファイル・md5・版 1.2.0・題・予約 DOI）→ publish。token なしで確かめた: record 25333608 は doi 10.5281/zenodo.25333608・version 1.2.0・conceptdoi 10.5281/zenodo.24395568（全版の DOI は変わらず）・ファイル 1 つ 16,415,661 バイト md5:db24a491…6801。落とした zip の md5 も一致。doi.org は版の DOI・全版の DOI とも 302。
- 判断 28（12-18〜19・投稿）: MBR に投稿した（Routledge Submission Portal・投稿 ID 267050179・Research Article・12-19 未明に確認メールの送信まで確認）。ポータルの制約で直したもの: (a) 題は 20 語まで → 研究者の選択で公開 repo と同じ題 "Per-person sequence models of keystroke behavior: what remains of the gain against stronger comparisons"（14 語）に（to_mbr.py の置き換え・main.tex は変えない・補足と title page とカバーレターも同じ題）。(b) T&F の AI ポリシーのチェックはツールの名と版・使い方・理由を求める → 宣言に "Claude Opus 5.5 (Anthropic), used through Claude Code, and, for independent review of code changes, GPT-6-astra (OpenAI), used through Codex CLI" と理由を足した（版はコミットの trailer と run-codex-review.sh の -m から）。組み直しは 36・3・27 頁のまま・エラーなし。(c) 原稿は 2 本必須（著者情報つき・匿名）→ 著者情報つきは title page＋匿名の本文を pypdf でつないだ 39 頁。(d) ファイル名は英数字と _ だけ → C:/mbr-submission/portal/ に付け替えた写し。(e) 図の分類は EPS を受けない → 図の PDF から 600 dpi の PNG（余白を切った）。(f) zip は "Supplementary Material - not for review" しか受けない（査読者に直接渡らないかもしれない）。(g) キーワードは 5 つまで → personalization を外した。入力: 特集号 No・データセット Yes（場所は公開データの 2 つだけ・自分の archive の DOI は blind のため入れない）・人を対象 No・既刊の素材 No・利益相反 No・資金 No・印刷は白黒（無料）・分類 5（Idiographic vs. nomothetic methods・Dynamic Modeling・Time series analysis・Mixture modeling・Information theory）。同意の代行と Submit は研究者の明示の許可（「代わりに押してよい」「Submit押して」）。
- 判断 29（12-20・編集室の差し戻し）: 12-19 付で MBR の編集室（Tracy Nishida）から "requires some further changes before it is ready for reviewing ... please double space your manuscript for easier reviewing" と差し戻し（ポータルで Resume して出し直す）。原因: apa7 の man モードは `\linespread{1.655}`（12pt で約 24pt・1 頁 28 行）で、LaTeX の「ダブル」でも Word のダブル（約 23 行）より詰まって見える。直し: to_mbr.py の本文と title page の前文で `\def\@@spacing{2}`・`\linespread{2}`（表は `\singlespacing` のまま。APA 7 は表の単行間を認める）。本文と title page の生成物の差はこの数行だけ（補足・図は不変）。組み直し: 本文 43 頁（1 頁 23〜24 行・エラーと未定義の参照なし・メタデータの Author と Title は空・著者を示す語なし）・title page 3 頁・著者情報つき 46 頁。C:/mbr-submission/portal/ の 2 本を差し替え、前の 2 本は portal/v1-submitted-2026-12-19/ に退避。未決: 規程の 40 頁の上限（判断 27 に原文）に対し本文だけで 43 頁（図を入れると 47 頁）。扱いは研究者が決める。
- 判断 29 の続き（12-20・研究者の選択）: 40 頁の上限は「このまま出す」（推奨どおり）。43 頁の版を差し替えて出し直し、超過には触れない。超過を指摘されたら、その時に補足へ移して削る（paper-write → attack-me）。
- 判断 29 の続き（12-20・出し直し済み）: 研究者の指示（「メールの文面通り CLAUDE IN CHROME で RESUBMIT して」）で、ダッシュボードの Resume → File Upload で旧い原稿 2 本を消し、新しい 2 本（匿名 43 頁・著者情報つき 46 頁）を種類を付けて上げ、前と同じ順（原稿 2 本 → 図 4 → 補足 → zip → カバーレター）に並べ直した（cdk の並べ替えは JS の合成イベントでは動かず、computer の left_click_drag で動いた。画面の外の行は先に scroll してから）。他の段（題・抄録・宣言・キーワード・分類・著者・利益相反・白黒の印刷）は前の入力が残っていたのでそのまま。PDF の proof を 2 つとも開き（blob のタブは Chrome の拡張から読めない）、Submit → Accept。確認の画面に "Thank you for your submission"・投稿 ID 267050179（同じ ID）。補足・図・zip・カバーレターは差し替えていない。

## 判断 30: MBR は査読に回さず不採録（desk reject・2026-12-23 に研究者が本文を貼った）

- 投稿 ID 267050179（12-19 投稿・12-20 に行間を直して出し直し）。差出人は Editor in Chief の Emilio Ferrer。受信の日付は貼られた本文に無い（研究者が 12-23 にこのセッションへ貼った）。
- 理由の原文（逐語）: "I believe your submission does not fit well within the scope of the journal. As a result, I am unable to publish your manuscript in Multivariate Behavioral Research." ・ "Our decision regarding your manuscript is therefore not necessarily a reflection of the quality of your work, but rather of our constraints and goals in publishing high impact results." ・ "To be clear, your manuscript is sophisticated and of potential importance, but I do not believe it is well suited to the MBR readership. Instead, a better outlet to consider may be a more specialized journal."
- 読み取り: 理由は範囲と読者（"scope"・"MBR readership"）で、質ではないと明言している。40 頁の超過（判断 29）や新しさ（venue-fit-v2 の基準 D の弱さ）には触れていない。勧めは「より専門の誌」で、方法論の一般の読者（MBR・Psychological Methods）ではなく、行動の記録や打鍵の側の誌を指す。venue-fit-v2 の次点 Psychological Methods は MBR より読者が広く、その desk reject の文（"articles of interest to only a single subdiscipline of psychology may typically be more appropriate for a journal devoted to that specialty"）に同じ形で当たる見込みが高い。
- 扱い: 次の投稿先は研究者が決める（引き継ぎの 2）。MBR 用の組み（to_mbr.py・mbr*.tex・C:/mbr-submission/）は消さずに残す。公開物（GitHub v1.2.0・Zenodo 25333608）は誌に依らないので触らない。次の誌が決まったら規程を一次で読み、別の変換を作る（paper-write の Step 0）。

## 判断 31: 論文 3 の次の投稿先を Journal of Writing Research にする（2026-12-23・研究者の選択・推奨案）

- 経緯: 判断 30 の後、研究者の指示（「一回具体的に調べて、かつ本当にそことの整合などが合うかなどを厳密にジャッジして」）で `paper-write/venue-fit-v3.md` を作った。基準と決め方は当てる前に固定した（774471eb）。新しい基準 B1 は「誌の範囲の文が、論文のデータ（T1 打鍵・書く過程の記録）か問い（T3 本人ごとと共有の比べ）を名指すか」で、MBR の外れ（方法論の一般の誌）を繰り返さないために足した。
- 結果: 母集団 35 誌のうち S（費用 0）・A（種類を受ける）・B1 を通ったのは JoWR と Reading and Writing だけ（どちらも T1 を名指す。T3 を名指す誌は 0）。BRM・Psychological Methods は B1 で外れた（方法の一般）。Written Communication は B1 と "Accepts preprints? No" で、JEM は既存の道具の比べを優先の低い種類に挙げるので外れた。最近の近い論文 5 本ずつを本文で読み、JoWR に書き手の中の安定を問う J1（Writing traits・2026）と手法の評価の否定寄りの結果の J2 があり、打鍵の記録の論文の密度も高い（87 本中 9）ので JoWR を推奨、次点は Reading and Writing。研究者は JoWR を選んだ。
- 条件と残る危険: JoWR は範囲の外の desk reject が多いと明言（棄却率 90% 超）→ 序論の問いを書く過程の研究に置き直す（J1・R3・J2 を関連研究に・主張と数値は変えない）。分量は 8,000 語（表・参考文献・抄録を除く）で今の本文 7,656 語が収まる。抄録 200 語・キーワード 5 つ（今 6）・二重盲・データは採録時に公開（公開データ 2 つと Zenodo のコードで満たす）。プレプリントの文が規程に無い（"not been published elsewhere" の定義なし）→ 投稿の前に Zenodo のプレプリント（10.5281/zenodo.24402361）を開示して編集室に問い合わせる（送信は研究者・下書きは `paper-write/jowr-preprint-inquiry.md`）。認められなければ次点の Reading and Writing（プレプリントを明記して認める・参考文献込み 9,000 語に収める縮めが要る）。
- MBR の組み（to_mbr.py ほか）は残す。JoWR の組みは同じく変換（to_jowr.py）で作り、main.tex は変えない。公開物（GitHub v1.2.0・Zenodo）は触らない。

## 判断 32: 不採録の原因を一次で洗い直し、JoWR に出す条件を付けた（2026-12-23）

- 研究者の指示で、研究者の受信箱の判定 22 通（09-13〜12-22）を原文で読んだ（`paper-write/venue-fit-v3.md` 第 10 節。編集者の個人名と長い逐語は記録に残さない）。
- v3 の基準 G の穴: JoWR は同じ研究者の休止の論文 2 本を 11-17 と 12-03 に、Reading and Writing は別の論文を 12-08 に、査読に回さず返していた（memory と記録に無かった）。JoWR の 11-17 の判定は範囲の内と認めたうえで、目的が書く研究者に伝わらないことを理由にした。12-03 の判定は、人工の操作より自然な例を探して書く出来と結びつけること（既存のコーパスの二次分析）を勧めた。
- 22 通のうち査読に回った論文は 0。理由の大半は原稿の側（貢献が見えない・確立した方法で 1 データ・読みにくい・人工の点検で実践への含意が無い）で、誌を替えるだけでは直らない。論文 3 の 2 回（UMUAI・MBR）も同じ型。
- 決めたこと: 誌は JoWR のまま。ただし今の原稿では出さない。(1) 問いと答えを平易に 1 段落で言え、技術の語を方法と補足へ移す、(2) 書く過程の実践とつなぐ、(3) 書く出来との結びつきを足すか限界として書く（先に CoAuthor と CS1 に出来の点数があるかを一次で確かめる）、(4) 分野の人間の読み手に読ませる、(5) 投稿の前に編集室へ平易な抄録で関心を問い合わせる（プレプリントの問い合わせと 1 通に）。次点の Reading and Writing は根拠が弱まった。
- 研究者が決めること: (3) を (A) 計算を足すか (B) 限界として書くか。並行の投稿を減らすか（論文 3 を超える）。

## 判断 33: UB の打鍵データ（別の日の記録）を論文 3 で使うときの縛り（2026-12-23）

- 研究者は UB のデータ（自由記述と書き写し・28 日おきに 3 回）を入手済み。合意書に署名済みで、ファイルは落としてある（研究者の言）。合意書の本文（2 頁）を一次で読んだ。
- 合意書の縛り（要旨）:
  - 再配布: 提供元の承認なしに、データの全部も一部も、配布・公開・複製しない。
  - 公開: データの生体の特徴量は、提供元の書面の承認を得るまで論文などに載せない。承認されても、元の参加者を困らせる使い方をしない。公開したら論文の写しを提供元へ送る。
  - 引用: Sun, Ceker & Upadhyaya (2016), "Shared Keystroke Dataset for Continuous Authentication", WIFS 2016 を必ず引く。
  - 使う目的を縛る条項は無い（序文は人の認識の研究のためと書くだけ）。IRB は所属機関の規則に従う、とある。
- 研究者の 12-22 の問いに、提供元は 12-23 にメールで両方とも可と答えた: 所属機関の IRB が無くてよい、群の平均や再検査の相関などの集計した統計は公開してよい。
- 論文 3 への含意:
  - UB の部分では集計した統計だけを出す。書き手ごとの値（書き手ごとの得の一覧・書き手ごとの点の図）は特徴量にあたりうるので、出すなら先に提供元の書面の承認を取る。
  - UB から作った書き手ごとのファイルは、補足資料・Zenodo・リポジトリに置かない。置けるのはコードと集計だけ。
  - JoWR は採択の時点でデータの公開を求める。第三者のデータの例外の扱いを、投稿前の問い合わせ（判断 32 の (5)）に 1 行足して確かめる。
  - 自由記述の本文を引用しない（参加者を困らせない・打鍵の本文を外部の LLM に送らない規約とも同じ）。
  - 休止の論文と同じデータを使うので、両方の原稿で重なりを開示する。
- 次: ファイルの中身（キー名・セッション・キーボードの交替の印）を確かめ、別の日の試験の計算の条件を先に凍結してから回す。

## 判断 34: UB のファイルの中身と、出来の点数の有無を一次で確かめた（2026-12-23）

- UB の置き場所（研究者の言）: マイドライブの `affective-tactility-keystroke/UB-keystroke-dynamics-dataset/`。zip 2 つ: `UB_keystroke_dataset.zip`（SHA-256 `afce922a…94ef0`・127,011,038 B）と `UB_mouse_and_events_dataset.zip`（`d9e2b777…01f4e`）。展開はリポジトリの外（scratchpad）だけ。repo・外部の LLM に打鍵の並びを出していない（下は集計だけ）。
- Readme（2 頁・pypdf で全文）: 148 人・3 セッション（平均 28 日おき）・1 セッション約 50 分。task 0 = Steve Jobs の講演の書き写し（3 分割）、task 1 = 自由記述（調査の問い 2 つ・場面の描写 1 つ）と日常作業（メール・ウェブ）。ID 001–075 は 3 回とも同じキーボード（baseline）、076–148 は 3 回とも別のキーボード（rotation）。ファイル名は 利用者 3 桁・セッション・キーボード・課題。行は `キー名 KeyDown|KeyUp 時刻(ms)`。
- 集計（`ub_inspect.py`・scratchpad）: 888 ファイル＝148 人 × 3 セッション × 2 課題で欠け 0。形の崩れた行 0・時刻の逆行 0。KeyDown 2,468,072・KeyUp 2,468,409。キー名は .NET の Keys 名で 104 種（`Back`・`Delete`・`Space`・`Return`・`Tab`・`D0`–`D9`・`Oem*`・`NumPad*`・修飾キー・矢印・`LButton,` など）。baseline は全員キーボード 0、rotation は 73 人全員が 3 種。task 0 のイベント数の中央値 7,334（最少 3,899）・時間の中央値 21.7 分、task 1 は中央値 3,690（最少 300）・18.2 分（最短 0.8 分）。
- 記号化への含意: 公開キットに UB の adapter を 1 つ足せば同じ記号列が作れる（KeyDown を押下に・キー名を `constants.json` の種類へ写す）。task 1 は自由記述と日常作業が 1 ファイルに混ざり、区切りの印はファイルの中に無い（未確認の点: マウスとイベントの zip で区切れるか）。
- 判断 32 の (3) の一次:
  - CoAuthor: 公開のアンケート（"CoAuthor - Metadata & Survey" の Google シート・CSV で取得）に、セッションごとの本人の自己評価がある（"I am satisfied with the story/essay I wrote."・"I feel like the story/essay is mine."・自分で書いた割合）。創作 833 件・論証 625 件。第三者が出来を採点した点数は無い（論文は "Datasets should refrain from imposing a single label or metric." の方針・サブエージェントの報告で、シートの列は自分で確かめた）。
  - CS1 2021: データに同梱の readme が `students.csv` を "Grades, ACT score, GPA, and major for each student" と書き、Edwards ら 2023（[V243]・ERIC の PDF を pypdf で）は課題ごとの点数を出している（"the median score on the first assignment was 82 (IQR: 47-94) and the median score on the eighth assignment was 39 (IQR: 0-68)"・"along with grades they received"）。手元には `keystrokes.csv` しか無い。Dataverse は curl を 403 で止めた（取るなら Chrome）。
  - UB: 出来の点数は無い（書き写しの元の文との違いは打ち誤りで、書く出来ではない）。

## 判断 35: 判断 32 の (3) は (B) 限界として書く・計算は足さない（2026-12-23・研究者は「客観的に研究として強いほう」を委ねた）

- 研究者の答え（逐語）: 「客観的に研究として強いほう.計算したほうがコストに見合い強いならそうしよう」。
- 選んだ: (B)。理由:
  1. 論文自身の検出の限界: 合成の書き手で仕込んだ人ごとの差は 3×10⁻² nats/記号まで確実には検出されず（第 1 の帰無）、実データの残りは約 5×10⁻⁴。書き手ごとの残りは検出の限界の 60 分の 1 ほどで、ほぼ雑音。これと出来の点数との結びつきは、どちらの向きに出ても読めない。（2026-12-24 訂正・判断 40 と 41: 3×10⁻² まで検出されなかったのは第 2 の帰無で、第 1 の帰無は 10⁻² を検出した。原稿は revision 1 から検出の限界を出来の推論に使っていない。理由 1 は選んだ理由の記録として残すが、原稿の根拠には使わない。）
  2. 同じ構造の得（書き手ごとに大きい）は、論文の主張が「人ごとの違いを示さない」と言う量で、出来と結びつけると主張と逆の読み（得が書き手の特性を表す）を誘う。
  3. 手に入る点数が書く出来ではない: CS1 はプログラミングの課題の採点（23 人・共通のモデルそのものが選ばれる境界の例）、CoAuthor は本人の満足度と所有感（第三者の採点は無い・判断 34）。JoWR の 12-03 の判定が求めた「書く出来」の代わりにならない。
  4. 事後の解析が 1 つ増え、凍結の外の数字が増える（論文の問いがぼやける）。
- 限界の節に書くこと: 出来の点数との結びつきは測っていない。CoAuthor は自己評価だけ、CS1 は課題の点数がある（未使用）。理由 1（検出の限界より小さい残りは書き手の特性として読めない）。出来との関係を問うには、検出の限界を下げる長い記録（UB のような別の日の記録を増やす）が先に要る。
- 費用は別の日の試験（UB）に回す（判断 33・34）。こちらは「集めた場を越える」問い（JoWR の desk reject の文）に直接効く。

## 判断 36: UB の別の日の試験の条件を凍結した（2026-12-23・記号とコードの前）

- 条件は `experiments/20261223-paper3-ub-cross-day/conditions.md`（このコミットで凍結）。手順は論文 3 の主の手順（tau-extend の行・split の sym）を変えず、データ・単位・パネル・読みだけを足した。
- 分かれ目と選んだ理由（研究として強い方・研究者に並べて聞かない決まり）:
  - 課題: 書き写し（copy）と自由記述（free）を別のパネルにし、どちらも主にした。free は作文に近いが日常作業が混ざり、copy は書く過程の研究で使われる書き写しの課題の種類で混ざりが無い。片方だけでは「作文に限る」か「混ざりのせい」かの反論に答えられない。
  - 群: baseline（同じキーボード）と rotation（毎回替わる）を別のパネルにした。28 日の間とキーボードの交替は、CoAuthor・CS1 に無い条件で、JoWR が desk reject の理由に挙げる「集めた場を越える」に直接当たる。ただし群の差をキーボードの効果とは読まない（書き手が違う）。
  - 分け方: 評価はセッション 2、学習は k = 1（セッション 1）と k = 2（セッション 0・1）。論文 3 の「直前の k 単位」と同じ形。
  - 共通は同じ課題の他の全員（両群）。課題をまたぐと共通が別の課題の記号で弱くなり、得が水増しされる（論文 3 の主張そのものの罠）。
  - 30% を記号化の前に取り置く（論文 3 と同じ・確かめの試験のため）。取り置きの前に形の確かめで全員のファイルを読んだことは条件に開示した。
  - 読みの規則は記述の言葉の付け方として先に固定した（Q1 は r1 に負ける割合 0.8、Q2 は得が残りの 10 倍）。検定ではない。
  - 合成の検出の限界（第 1 の帰無）は今回は計算しない。主の問いは「得 ≫ 残り」と「安い点検」の再現で、検出の限界は残りの解釈に要るが、論文 3 の値（3×10⁻² を確実には検出しない）を UB に当てはめない、と notes に書く。足すなら別の条件で。
- adapter の規則（Shift・Ctrl の扱い）は、判断 34 の後に修飾キーの数を集計で確かめてから決めた（自動反復 113 回・Shift の数字と `,` `.` 1,134 回・Ctrl＋文字 2,830 回）。

## 判断 37: UB の提供元の確かめをメールの一次で照らした・論文 3 の目的は伝えていない（2026-12-23）

- 研究者の受信箱（Gmail コネクタ）のスレッド "Request for access to the UB keystroke dynamics dataset for research use" を全文で読んだ（4 通・12-18 〜 12-23）。
- 確かめが取れていること（判断 33 の記述は正しい）: 研究者は 12-22 に署名した合意書を送り、2 点を問うた（逐語）"1. I am an independent researcher and have no institutional IRB. I would handle the data as described in my first email. Is this acceptable to you?"・"2. ... May I publish aggregate statistics (for example, group means and test-retest correlations), or would you like to approve these as well?"。提供元（Upadhyaya 教授・Yan Sun が cc）は 12-23 02:01 UTC に "Yes and Yes." と答え、リンクを送った（10 日で切れる）。
- 穴: 研究者が伝えた目的は休止の論文だけ（逐語 "My study asks whether where a writer pauses ... stays the same for the same person across tasks and across days"）。論文 3（書き手ごとの系列モデルの比べ）には触れていない。合意書に目的を縛る条項は無い（判断 33）ので違反ではないが、IRB の可の答えは "as described in my first email" に掛かっている。
- 扱い: 論文 3 で UB を使う前に、提供元へ「同じデータを 2 本目の論文（書き手ごとの予測モデルの比べ・集計だけ公開）にも使う」と短く知らせて確かめる方が安全。送るかは研究者が決める。返事が来るまで UB の本計算（`next-session-paper3-ub-run.md` の 5）に進まない。実装と合成の対照（1〜4）は進めてよい（実データの記号を作らない）。
- 追記（同日）: 研究者の許可（「そのスレッドに追加で送信してもええで」）で、同じスレッドに全員へ返信して論文 3 での使用を知らせ、可否を問うた（Gmail のメッセージ id 1a2a340fbc7b098a・宛先は Upadhyaya 教授・cc は Yan Sun）。文面は、2 本目の論文が書き手ごとのモデルと共通のモデルを別の日・別のキーボードで比べること、公開は集計（書き手の中央値など）だけで、記録・特徴量・参加者の識別子を出さないこと、WIFS 2016 を引くこと。返事の待ち。
- 追記（2026-12-25）: 提供元の返事を Gmail の一次で読んだ。Upadhyaya 教授が 2026-12-24 19:06 UTC に逐語 "Absolutely. Thanks for letting us know." と答えた（メッセージ id 1a2a972e8ae5c9f5・cc は Yan Sun）。論文 3 での使用（集計だけ公開）は可と読む。本計算（`next-session-paper3-ub-run.md` の 5）に進んでよい。データは G: ドライブの写し（条件 U1 の SHA-256）を使うので、Dropbox のリンクの期限（12-23 から 10 日）には依らない。

## 判断 38: JoWR の組み替えの作り方（2026-12-23 夜・研究として強い方を選んだ・研究者に並べて聞かない決まり）

- 規程は一次で取り直した（`paper-write/jowr-format.md`）。12-23 昼の要点に足すもの: 別の "paper format guidelines" の PDF（単一の行間・見出しは 3 段まで・脚注でなく文末注・参考文献の前に著者注（データの所在）・図の題は図の下・付録は Appendix A, B）・添え状にデータへの非公開のリンク（例 OSF の view-only）・長さは "flexible"（8,000 語を大きく超えるなら添え状に理由）・aims の "Research methods articles" の 3 部。
- 引き継ぎの R3 の著者は誤り: DOI 10.1007/s11145-022-10284-4 は Hall, Baaijen & Galbraith（Reading and Writing 37:329–357・2024 号・2022 年に online）で、Torrance ではない（本文の表紙で確かめた）。venue-fit-v3 の表を直した。
- UB の返事: 12-23 夜の時点で来ていない（スレッドの最後は研究者が 14:14 UTC に送った知らせ）。判断 37 は変えない。
- 作り方（分かれ目と選んだ方）:
  1. 入力: to_jowr.py は to_mbr.py の出力（mbr.tex・mbr-figures.tex・mbr-supplement.tex）を読む。5 巡の攻撃と直しを経た版で、main.tex から作るより見せ方の差分が小さい。main.tex と to_mbr.py は変えない（MBR の組みは残す・判断 30）。
  2. 補足資料 S1〜S17: 別ファイルにせず、本文の後ろの付録（1 つの Appendix・節は S1〜S17 のまま）に入れる。理由: JoWR の最近の論文は付録を使い補足資料の別ファイルを使わない（J1・J4）、規程は長い付録を受けると書く、投稿の材料に補足資料の枠が無いので別ファイルは査読者に届かない恐れがある。本文は 8,000 語に収め、付録の長さは添え状で理由を書く。
  3. 論文の種類: aims の "Research methods article" に当てる（(1) 書く研究のどの問いに効くか (2) 方法の記述 (3) 例示の結果）。新しい推定法ではなく比べの作法なので、"approaches to ... analysis" に当たる。
  4. 判断 32 の (2)「合成の書き手の節は本文の後ろへ」: 方法の節の合成の感度の小節を、結果の後の独立の節（合成の書き手で何が検出できるか）へ移し、結果の 4.5・4.7 と合わせる。主の結果（実際の記録）が先に来る。
  5. UB の枠: 序論の貢献と結果の節に、LaTeX の注釈（`% @@UB-SLOT`）で位置だけを置く。PDF には出さない（数字の無い文が誤って投稿されないため）。to_jowr.py は枠の数を報告する。
  6. 見出しの 3 段: 本文の `\paragraph` を見出しにせず、段落の頭の斜体の語にする。
- 書き直しの範囲（主張と数値は変えない・判断 32 の (1)(2)(3)）: 題（大文字の副題）・抄録（平易・引用なし・200 語）・キーワード 5・序論（書く研究の問い→平易な答えの 1 段落→方法の 3 段→貢献）・関連研究（書き手ごとのモデルを使う書く研究の段を先頭に: J1・R3・Uto 2020・Conijn ら 2022 の基準線）・考察の冒頭と含意（書く研究者・書く支援）・限界に書く出来の項（判断 35 の (B)）・著者注。

## 判断 39: JoWR の本文を 8,000 語に収めるために移したもの（2026-12-23 夜）
- 最初の組み替えは 8,333 語（count_jowr.py・図の題を含む）。JoWR の規程は本文 8,000 語（形式の PDF では "flexible"）だが、超えない方を選んだ（編集室の最初の読みで長さを理由にされない・研究として強い方）。
- 移した先は付録（記録は消さない・paper-write Step 2）: 関連研究の pooled/multilevel と adaptation の 2 段落 → S1 "Further related work"（本文に 2 文の要約）／方法の多層の HMM の留保 → S4 "Relation to multilevel HMMs"（本文に 1 文）／限界の事後の分析の列挙 → S8 の帳簿への参照。
- 選んだ理由: この 3 つは心理の方法の読み手（MBR）に向けて書いたもので、書く過程の研究の読み手には要約で足りる。凍結した結果・主張・数字は動かしていない（本文と MBR の数字の集合を比べ、JoWR にだけある数は図 1 の作り例・注釈の日付・SHA-256・90 だけ）。
- 版面: 本文は規程の 11 pt・単一の行間・字下げ 1 cm。付録だけ元の補足資料の版面（余白 0.9 in・10 pt）にした。表の固定幅がそこに合わせてあり、規程は付録の版面を定めていないため。
- 結果 7,977 語。詳細は length-log.md。

## 判断 40: JoWR 版の attack-me round 1（major）の直しの採否（2026-12-24・研究者の回答）
- 記録: `attack-me/revision-jowr/round-1/verdict.md`。R1 major・R2 major・R3 minor・E「直してから回す」・Codex major。
- 研究者の回答（AskUserQuestion・4 問とも推奨を選んだ）:
  1. 直す一覧（verdict 第 3 節の 1〜15 と Codex の ③④⑥⑦⑧）を承認。凍結した結果と主張は変えない。④（パネル外の書き手の単位の規則）は実験のコードで確かめてから書く。
  2. 4.5（歩みの比べ）は付録へ移し、本文に要約と図 4 の参照を残す。5.3（大きさの確かめ）は本文に短く残す。前の投稿先での「本文に残す」（MBR の判断）は JoWR 版では 4.5 について改める（理由: 事後で結論に使わず、語数を UB の枠と書く研究の段落に回す）。
  3. CS1 は本文に境界の例として短く残し、"students" と呼ぶ。
  4. 題は "Per-person" を "Per-writer" にするだけ（副題は判断 28 のまま）。本文の語も per-writer にそろえる。
- 判断 39 の記録漏れ: 方法の多層の HMM の段落（mbr.tex:127）を S4 へ移したとき、同じ段落の経験ベイズの留保 "it is not an estimate of how much writers differ and is not used as support" も移していた。直しで本文 3.3 に戻す（監査 2-3）。
- 直した後は round 2 を回す（attack-me Step 5・major）。
- 実施（2026-12-24）: to_jowr.py に「attack-me revision-jowr round 1 (decision 40)」の節を足して直した。本文 7,427 語・抄録 200 語・49 頁・ビルドのエラー 0。数の集合は前の版と同じ。共有モデルの単位の規則（Codex ④）は実験のコード（`experiments/20261104-timeseries-tau-extend/scripts/ml.py` の `non_eval`。`20261104-coauthor-ml-improve`・`20261106-tau-mode-candidate` も同じ）で確かめた: 保留の数より多くの単位を持つ書き手は最後の保留の単位を除いた全部、持たない書き手は全部を共有モデルに入れる。CoAuthor の事象の扱いは kit の `adapters/coauthor.py` の docstring と実装で確かめた。直さなかったもの: 用語表の本文で使わない行の移動（E Major-4 の一部）・nats の言い換え（語の定義は序論にある）。E の求めた 1,200〜1,500 語の空きには届かない（約 570 語）。UB の結果を入れるときにもう一度測り、必要なら研究者に問う。

## 判断 41: JoWR 版の attack-me round 2（minor）の直しの採否（2026-12-24・研究者の回答）
- 記録: `attack-me/revision-jowr/round-2/verdict.md`。R1 minor・R2 minor・R3 minor・E「査読に回す」・Codex major（別枠）。Codex には研究者の OK の後に 1 回だけ送った（既知の未決の一覧を添えた）。
- 研究者の回答（AskUserQuestion・3 問とも推奨を選んだ）:
  1. 直す一覧（verdict 第 3 節の 1〜21）を承認。凍結した結果と主張は変えない（見せ方だけ）。副題・付録の名前・4.4 を本文に残すことは変えない。
  2. CS1 の時間の重なり（Codex ④）は計算を足さず、言い方を限る: 単位の順は最初の打鍵、保留の課題は「最後に始めた課題」、重なりは除いていない、と書く。
  3. 直した後は round 3 を回さずに閉じる（attack-me Step 5: revision の minor → 直して投稿へ。直しの確かめはメインが verdict の末尾に書く）。
- 実施（2026-12-24）: to_jowr.py に「attack-me revision-jowr round 2 (decision 41)」の節を足して直した。本文 7,427 → 7,221 語（目安の約 6,900 には届かない。手順の小節で約 230 語増えた分を、推奨の短縮・5.3 と HMM の当て直しの付録への移動・重なった文の削除で埋めた）。抄録 198 語・50 頁・エラー 0・未定義の参照 0。数の集合は前の版（e4767740）と比べて、加わった数が 31 だけ（Conijn 2025 の公表値: 31% exact agreement・49% within 60 seconds を本文で確かめた。49 と 60 は既に本文にある数）、消えた数は 0。
- 書誌の確かめ: Conijn 2025 の言い換えは抄録の逐語（"31% exact agreement to 49% agreement within 60 seconds"）に合わせた（「セッションの 31%」とは書かない）。Dux Speltz 2026 の §1.1 が質問紙・発話思考・課題をまたぐ観察の先行を要約していることを本文で確かめ、新しい書誌は足していない。
- 記録の直し（項目 21）: outline の JoWR 版の段落の "remainders far below the detection limit" と判断 35 の理由 1 に訂正の印を付けた。
- /cross-review（2026-12-24・研究者の指示「cross-review も回して」）: 範囲 26227e9f..03bfb5e1（JoWR の revision 1・2 と投稿の材料）。判断 27・28（MBR の投稿の準備）の差分は MBR が desk reject で出さなくなったので対象にせず、出す原稿の差分を見た。Codex にはラッパー（run-codex-review.sh・範囲とパスを限る）で jowr.tex と make_jowr_figures.py だけを送った（to_jowr.py は差分の文脈行に研究者の氏名とメールが入るので送らず、添え状・問い合わせ・題の頁も送らない）。Claude 側は code-reviewer（Opus）が 6 ファイルを見た。入れ子を避けて cross-reviewer は使わず、2 つを並べて走らせた。
  - Codex 5 件（すべて真・直した）: 図のスクリプトの出力先の削除と古い zip の残り（一時フォルダで組み、成功のときだけ置き換える）・単独の図の版面と文字の大きさ（11 pt・幅 6.5 / 6.7 in。原稿の頁の図と幅が合うことを測った）・手順 (5) が検出の限界と残りを直接比べる（負対照の残りと比べる形に）・S15/S16 の「語を変えずに引用」と per-writer の置き換えの食い違い（前書きに置き換えを明記）。
  - Claude 14 件（すべて位置を確かめた）: 直したもの 12（S15 の自己参照と前書き・4.2 の歩みの文の "this" と但し書き・S16 の "contribution (1)"・S1 の人一般の文献を person-specific に戻す・S1 の検索の文の参照先・手順の "claims then rest on"・手紙の "increasingly"/"usually"・抄録の "they" の先行詞（"such models"・199 語）・S15 の見出しの "Recommendation (1)"・S4 の参照・take_para/rest_of_line の終わりの検査と一本化・図のスクリプトの道具の確かめと docstring）。直さなかったもの: 添え状の "excluding tables"（count_jowr.py は表を丸ごと除くので正しい）、抄録に 3 語を足す案（201 語になるので 1 語で直した）。手紙の語数と付録の頁は測り直した（本文 7,267 語・付録 24〜50 頁の 27 頁）。
  - 直した後: 本文 7,267 語・抄録 199 語・50 頁・エラー 0・未定義の参照 0。数の集合は e4767740 と比べて加わった数が 31 だけ、消えた数は 0。

## 判断 42: UB の条件 U1 の SHA-256 の書き損じを訂正として足した（2026-12-25・実データの記号の前）
- 条件 U1 の SHA-256 は `afce922ad45488b3…`、実物は `afce922af45488b32c183c829286f712e40801ee342b47400c13233a1d794ef0`。違うのは 9 文字目の 1 文字（d と f）だけ。
- 2026-12-25 に G-GEAR で実物（`G:/マイドライブ/…/UB_keystroke_dataset.zip`）の sha256sum を測り直し、上の値を確かめた。サイズ 127,011,038 B は判断 34 の記録と一致し、更新時刻（2026-12-23 11:10 JST）は凍結（12-23 22:31）より前。判断 34 の短い値（`afce922a…94ef0`）も実物と矛盾しない。条件に写したときの書き損じと読む。
- 扱い: 条件の末尾に「条件の後の変更（実データを見る前）」として訂正を足した。データ・単位・パネル・格子・読みの規則は変えない。run.sh の入力の照合は実物の値で行う。

## 判断 43: UB の条件で文だけでは決まらない所を、コードの前に読み替えた（2026-12-25・実データの記号の前・研究として強い方を選んだ）
- (1) 対称の当て直しの τ の選び: split の主の行（対称 2 段 = ar3 の中で τ を w を除く v の「本人'(τ) − r1」の中央値で選ぶ・同点は大きい τ）にする。Rs = 本人'(τ*) − 共通(α*)。対称 τ 他人（本人' − 共通(α) で選ぶ）は副として並べる。理由: 論文 3 の本文が sym の残りとして出した量は対称 2 段の値で、比べを本文と同じにするため。
- (2) α* が書き手で分かれるとき: w の τ の選びに使う v の値も、w の α* で当て直したものにする（同じ α どうしの比べ・split で全員が 0.03 だった場合と同じ形）。そのため、パネルの中で選ばれた α のすべてで、そのパネルの全員を当て直す。α = 1 は本計算の ar3 の当てはめと同じ開始点・同じ事前分布になる（P-REPLAY が合成でビットまで照らす）ので、写して使う。
- (3) α* の選びの量: split D4 と同じ（v の評価の単位＝セッション 2 での 共通_v(α) − 共通_v(1)・k に依らない・同点は 1 倍、次に大きい倍率）。v は w と同じパネル（条件 U2）。
- (4) 門 P-UB の「1 秒ごとの行」: 行の時刻が t0 からの 1 秒の格子の上にあり、厳密に増えること、と読む。公開キットの記号化は、窓に間隔の無い秒（最初の押下の直後など）では行を出さないことがある（キットの仕様・変えない）。1 秒より空く所を持つ単位の数は数えて出すが、門にはしない。
- (5) 相手から F-b を外す（条件 U3 の相手に無い）。τ 本人 CV・K 本人 CV・2 段（構造は他人・τ は本人 CV）と折り目の乱数は計算しない（条件 U2）。tau-extend の対照・変異のうち、これらにだけ当たるもの（P-INF の折り目の部分・m7）と、前の試験との照らし（P-SUBSET・m14）は外し、notes に書いた。
- 扱い: 条件の末尾に「条件の後の変更（実データを見る前）」として足した。データ・単位・パネル・格子・読みの規則は変えない。

## 判断 44: P-TAU の 3 つ目の条件を「床 + 0.02」に直した（2026-12-25・合成だけ・実データの記号の前）
- 起き方: UB の SEED（2026122301）の合成で P-TAU だけが赤。本人の母数と事前分布の最頻値の差は τ に沿って単調に減り 10^6 で 0.0017（通る）だが、w を除く共通の母数との差が 10^6 で 0.0249（条件は 0.02 未満）。
- 原因の切り分け: tau-extend の `ml.py --selftest` を同じ SEED で回すと、値がビットまで同じ（0.024855…）で同じく赤。元の SEED（2026110401）では 0.0060 で緑。コードの誤りではなく、合成のデータで「共通と最頻値の差（床）」が 0.0265 になるため（元の SEED では 0.0064）。共通は基の擬似度数を含むので、τ → ∞ で本人が最頻値へ近づいても、共通との差は床より下がらない（tau-extend の判断 6 と同じ事情）。
- 直し: 3 つ目の条件を「共通の母数との差（書き手の中央値）が τ = 10^6 で、床（共通と最頻値の差の書き手の中央値）+ 0.02 未満」にした。単調さと最頻値との差 0.02 未満の条件は変えない。合成の SEED を取り替えて通す方法は採らない（通る値を選ぶことになる）。m15 は最頻値との差の条件で赤になる。
- 対照の定義だけの変更で、計算・行・集計は変えない。条件の末尾にも足した。

## 判断 45: code-reviewer（Opus）の指摘で直したもの（2026-12-25・実データの記号の前）
- レビュー: 範囲 131e477a..95bd6b68・read-only・15 分の締切。HIGH 0・MEDIUM 4・LOW 4。手本からの写しと判断 43 の読み替えはコードと一致（`run()` の鍵は目で追ってずれ無し）。弱かったのは対照の側。
- 直したもの（すべて採った）:
  - M1 主の量の取り出し（`main_quantities`）と読み（`readings`）を縛る対照が無かった → P-MAINQ（手で作ったセル 3 組で G・R・Rs・C の取り出しと Q1・Q2・パネルの言葉を照らす・変異 y7: G に hmm3 − r1 を取る）。
  - M2 `run()` を最後まで通す経路が無かった → P-RUN（合成の obs.pkl・2 課題 × 群ごとに 6 人 × 3 セッションで `run()` を通し、4 パネル × k・読み・書き手ごとの値のファイル（一時フォルダ）が出ることを見る。値は見ない）。
  - M3 判断 43 (2)（w の τ の選びに v の w の α* での値を使う）を縛る対照が無かった → P-SELA（α* が書き手で分かれる手の例・変異 y8: v 自身の α* を使う）。
  - M4 修飾キーの KeyUp が無いと押下中が残る（規則は条件 U1 どおりで変えない）→ build_check.json に集計だけを足した（Ctrl・Alt・Win の押下中に other になった押下の数・終わりに Ctrl/Alt/Win・Shift が押下中だった単位の数）。門にはしない。
  - L5 パネルの言葉: 「再現しなかった」と「再現しなかった（比べの前提が無い）」は同じ言葉と読み、パネルは「再現しなかった」（括弧の書き分けはセルに残す）。条件 U4 の「同じ言葉なら」の読みで、言葉の付け方の中身は変えない。
  - L6 build_check.json の errors に例外の文をそのまま入れていた → 決めた区分だけを書く。
  - L7 押下の印（副の量の窓）は、修飾キーと自動反復の押下も押下に数える（adapter の押下のすべて）と notes に書いた。
  - L8（ファイルを明示的に閉じない）は害が無いので直さない。
- 新しい対照 3 つと変異 2 つは単独で通し、変異は名指しの対照を赤にした。全体の selftest と変異の門は run.sh で回し直す。条件の末尾にも足した。

## 判断 46: UB の試験の /cross-review の採否（2026-12-25・本計算の後）
- 範囲: Codex（ラッパー・パス限定）に 131e477a..43d7a54f の ml.py＋tables.md と、入力側（ub_adapter・build_obs・holdout・extract・run.sh・mutate.sh・check_mutations）の 2 回。書き手ごとの値・記号の列・氏名とメールを含むファイルは送っていない。Claude 側は code-reviewer（Opus）が 95bd6b68..43d7a54f（直しと notes の読み）。入れ子を避け cross-reviewer は使わず並べた。
- 記号を作った後はコードを変えない決まり（conditions「外れるときの扱い」）なので、コードの指摘は直さず、この計算で効いたかを一次で確かめた:
  - Codex 入力側: 空の入力・書き手の欠けで P-UB が通る → この計算は 104 人・624 単位・全員 3×2（53/51 は群ごとの期待どおり）。未知キーの KeyUp が検査をすり抜ける → 展開の前の集計で KeyUp を含む全行のキー名が U1 の表にあった（notes の入力の節）。同じ単位の重複の上書き → 624 = 104 × 6 で完全性の門を通った。run.sh の古い成果物・相対の OUT → 出力の run id は provenance と一致・OUT は既定の絶対パス。どれもこの計算に効いていない。
  - Codex ml.py: 書き手ごとの値の出力先の判定（シンボリックリンク）→ repo の外の実パスに書かれ SHA を記録。伏せた少数の標本で読みが落ちる → どのパネルも 51 人以上。pickle → 自分で作った obs.pkl だけ。区間が選びの不確かさを含まない → 論文 3 の主の解析と同じ記述の区間（条件 U4「tau-extend と同じ作り」）。
  - code-reviewer の P-MAINQ の穴（Rs だけで落ちる例・しきい値ちょうどの例が無い）→ 実データでは、言葉が「部分」に留まったセルはすべて G < 10 × R によるもので Rs が決めたセルは無く、しきい値ちょうどのセルも無い（最も近いのは G / 10R = 0.984 と 0.978）。P-RUN に名指しの変異が無い → 形の対照として残す。
- notes の読みの誤り（規則の外の文）は、その節の文言を残したまま「訂正と追記」として足した: 時間の累積を段ごとと書いた・評価語 3 つ（勝つ・小さく・近い）・Q3 の 1 組の逆転・hmm3 の τ = 0 と開始点の差（G を上回る）の書き落とし・α の格子の下端。規則で付けた言葉は計算し直して全部一致した。
- 論文の UB の節には、Q2 が「再現した」2 セルで本人の hmm3 が τ = 0 で、開始点の差が G を上回ることを書く。

## 判断 47: attack-me revision-jowr round 3 の採否（2026-12-25・研究者の承認）

- 判定は major（編集者 E が「直してから回す」・R1〜R3 は minor）。研究者は 12-25 に、直す一覧の全部（verdict.md の 1〜14・本文の目安 7,700 語）、Codex を加えること、直した後に round 4 を回すことを承認した（いずれも推奨どおり）。
- 原稿の誤りを 1 つ直した: 4.5 の "the median difference between its best two random starts" は、τ = 0 の本人の当てはめの 2 つの開始点（共通と乱数の開始点 1 つ）の訓練の目的の差で、"random starts" も「評価の点」とも読める書き方も誤り（コード `fit_self_all`・`hmm2.fit` の gap12 で確かめた）。同じ量の CoAuthor の値は主の解析の集計に既にある（0.064・0.079 at k = 5・15 は得の下・0.126 at k = 1 は得 0.012 の上）。新しい計算はしていない。
- UB の読み: 本人の連鎖への負けの再現は同じ記号化での比べの点検の再現で、書く過程の所見ではない。同じ構造の得は 1〜2 回の訓練で小さく、CoAuthor も k = 1 では小さい（括弧の比べを k = 5 の 0.19 から k = 1・2 の 0.012・0.066 に替えた）。隔たり・k・課題・キーボードを分けられず、3.5 の規則で UB の残りはどちらの向きの証拠にもしない。8 セルは独立した再現ではない（Codex ③）。
- UB の記録を付録 S18 に置き、S8 の後の検査に 18 番目として足した（企画が CoAuthor の結果の後・実記号の前の変更 4 件〔判断 42〜45〕・行と格子と閾値は変えていない・前処理・訓練の記号の数・判定の語の規則〔max(R, 0)〕・開始点）。
- 語数: 方法の式と EM の文を S4 へ（"equations ... are in S4" の 1 文に）・155 行の多層の HMM と経験ベイズの文を 1 句の参照に・233 行の刻みの文を消した（S15 に在る）・序論の所見の 2 回目の文を消した・考察の Hall 2024 の文（関連研究に在る）を消し Monaco 2018 の文を縮めた・5.3 の post hoc の二重の印を 1 つに。本文 7,989 → 7,792 語（目安 7,700 に 92 語届かない。これ以上は主張の段落に触れるので止めた）。
- 採らなかった案: Codex ② の多始点の再計算（UB は記号の後にコードを変えない規則）・監査 D3・3-2・R1 の「訓練の記号の数を S2 の表へ」（S18 に書いた）。監査 D1（390 行の 1% の水準）は一覧に入れず残した。
- 他: 著者注の非公開の理由を CoAuthor と CS1 に限り、UB は合意書が再配布を認めないので集計だけと書いた（判断 33 の合意書の要旨のとおり）。採択の時点の公開の要件の例外は、投稿前の問い合わせ（判断 32 の (5)）と添え状で扱う。

## 判断 48: attack-me revision-jowr round 4 の採否と閉じること（2026-12-25・研究者の承認）

- 判定 minor（R1〜R3 minor・E「査読に回す」・Codex minor）。研究者は直す一覧 14 件（推奨）・Codex を加える（推奨）・直して閉じ、投稿の準備へ進む（推奨）を選んだ。記録は `attack-me/revision-jowr/round-4/verdict.md`。
- UB の地位: post hoc と印を付け、S8 の変更に (j) として数える（10 件）。比べの刻み (14) は条件がコードとデータの前なので数えない例外のままにし、UB は「データそのものを結果を見た後に選んだ」ので数える、と S8 の規則に書いた（数える側に倒すのは開示を減らさないため）。序論は "all analyses are exploratory"。抄録・結論から "under conditions fixed in advance" を外した。
- 開始点の差: 訓練の記号での目的の差で、取り置いた単位での得のばらつきを抑えない・条件が求めた量ではない（not prespecified）と 4.5 と S18 に書き、序論と結論での得との大小の比べを消した。S18 の「短い記録の性質」の読みは同じ段落の数で支えられないので取り消し、「UB に固有ではない」まで下げた（notes 追記 3）。
- 抄録の UB の文を「書き写しと自由な打鍵・1〜2 回の訓練では得が小さい」に。序論は「大きな得は CoAuthor に依る」。考察の "as in CoAuthor at $k=1$" を消した。
- Codex の新しい 2 点も直した: UB の単位の境界（1 ファイル＝独立の系列・時刻の起点・t0）を S18 に、十倍の規則が 2 つの平滑化の条件を合わせていることを S18 に（規則そのものは変えない）。
- そのほか: 再現の 2 セルの得の区間が 0 をまたぐことを 4.5 に、joint choice − 本人の連鎖の値を S18 に（tables.md から）、表 5 の本人の連鎖の割合の向きを表 3 に揃えた（per-writer を良とする割合）、EM の局所解の但し書きを限界に、Conijn 2025 を関連研究から限界（人のアノテーションとの照合）へ、経験ベイズの「書き手の違いの大きさの推定ではない」を 3.3 に戻した（判断 40）、Dux Speltz の要約を "not reliably related"、4.5 の書き出しの主語、3.5 の規則の当てはめの言い方、生成した jowr.tex の頭のコメントから内部のパスを消した。
- 任意の 4 件（CS1 の役割の 1 文・ヒントの例の置き換え・付録へ移す候補・UB の τ = 0 の収束しなかった件数）は入れない（研究者の選択）。
- 本文 7,792 → 7,717 語、抄録 200 語、53 頁、エラー 0・未定義 0・"??" 0。数の照合: 加わったのは 0.062・0.072・98（joint choice の値と割合・既存の集計）、消えたのは 49（Conijn 2025 の 60 秒以内の一致）。主の結果と主張は変えていない。
- attack-me revision-jowr はここで閉じる。tmp/ は消す。次は `next-session-paper3-jowr-submit.md`（図の zip と原稿の PDF）。

## 判断 49: JoWR の投稿の仕上げ 2 の 4 つの答えと、公開リポジトリ v1.3.0 の組み立て（2026-12-25 夜・研究者の選択）

- JoWR（Gmail スレッド `1a2a3fc3e9ef1ccf`・12-24 送信）: 12-25 夜の時点で返事なし（スレッドは送った 1 通だけ・ntu.ac.uk と JoWR の語で 5 日分を検索しても同じ）。添え状のプレプリントの段落は今のまま。
- 研究者の答え（AskUserQuestion・4 問）: (1) 公開リポジトリの新しい版（UB のコードと集計）を出す（推奨どおり）。(2) 所属は独立研究者（URL の指定なし）。(3) 住所は載せない。(4) 匿名の写しを同封する（推奨どおり）。
- 題の頁: 住所の行を "Corresponding author. Mikoto Miura (email above)" に（to_jowr.py の TITLEPAGE・@@ が残れば止まる検査を足した）。生成し直して jowr.tex は 1 バイトも変わらず、題の頁だけ 1 行。`C:\jowr-submission\2_title-page.pdf`（1 頁）。
- 添え状: 所属は "Independent researcher, Hiroshima, Japan"（題の頁と同じ）。名前の載ったページは研究者の ORCID（公開リポジトリの CITATION.cff に既にある公開の値）。住所の代わりにメール。匿名の写しは "is enclosed as a supplementary file"。公開リポジトリの文に "including those computed from the UB dataset" と "release 1.3.0" を足し、版の DOI は予約まで `@@V130-DOI`。
- 原稿の著者注は版も DOI も書かない（"a public repository with an archived release"）ので、v1.3.0 が出れば今の文で正しい。本文は直さない。
- 公開リポジトリ v1.3.0（scratchpad の写し・GitHub から clone した v1.2.0 の上にローカルのコミット・push はしていない・ローカルのタグ v1.3.0-local）:
  - assemble.sh に UB の実験を WHOLE で足し、results/ の追跡済みのファイルが集計と合成の対照の名前の一覧に入ることを確かめる検査を足した。summary.json（797 KB）は中央値・四分位・割合・区間・人数だけで、書き手の番号・書き手ごとの値・最小と最大が無いことを鍵の全部で確かめた。書き手ごとの値は repo の外で追跡していない（判断 33）。
  - 引き継ぎは「条件文だけ」と書いたが、notes.md も入れた。理由: conditions.md が「notes に書く」と何度も参照し、notes に判断 42〜47 の訂正と読みの取り消し（追記 1〜3）がある。中身は集計だけ（書き手の番号・値・範囲の端なし）。入れない方が記録として不正直になる。公開の前に研究者に見せる。
  - 書き換え（先例どおり・README に明記）: run.sh の UB の zip の既定の場所（作業機の Drive のパス・作業の名を含む）を `$DATA_DIR/UB_keystroke_dataset.zip` に。notes.md の 2 つの見出しの "revision-jowr" を「［公開の写しでは投稿先の名を外した］」に。provenance の files_sha256 は置き換える前の版（check_pins の KNOWN_LATER に足した）。
  - 組み直した全体を v1.2.0 と照らした: 加わったのは UB の 65 ファイル、変わったのは来歴の表 2 つと references.bib（原稿が新しく引いた 5 本・Sun 2016 を含む）だけ。main.tex・supplement.tex と他の実験はバイト単位で同じ。
  - 手で直したもの: README（英・日）の確かめ 18 の行・"eighteen later checks"・データの表に UB（作成者から・再配布不可）・「入れていないもの」に UB の集計だけの理由と holdout.py・開発の写しとの差・データの条件・バッジを "data: not redistributed" に。CITATION.cff と .zenodo.json は版 1.3.0・2026-12-25・抄録に UB の 1 文。docs/conditions-summary.md に UB の条件の英語の要約（原文の全文から Opus が書いた・「事後」は要約の側の注記と明記）。DOI の行は予約まで 25333608 のまま。
  - 実験のディレクトリの数: v1.2.0 の README は「24」と書いたが実物は 23 だった（v1.2.0 からの誤り）。UB を足した今は 24 で、README の「24」がちょうど正しくなる。
  - tools の直し（Windows で検査が通るように・意味は変えない）: check_pins.py と check_release.py が os.path.relpath の `\` 区切りのまま `/` 区切りの許可の一覧と照らしていた（判断 27 の「Windows では check_pins と陽性対照が落ちる」の原因）。区切りを `/` にそろえた。
  - 検査（tools/verify.sh・PYTHONUTF8=1・この機械の Windows）: kit の自己検査と適合・SHA-256 の記録（57 ファイル・一致 896・CRLF 16・既知の後の変更 5・失敗 0）・その陽性対照・README の図・リリースの検査（1,364 ファイル・指摘 0）は通る。赤はリリースの検査の陽性対照の「シンボリックリンク」1 件だけ（git-bash は開発者モードなしでリンクを作れず写しになる・環境の制約。v1.2.0 のタグでも Windows では陽性対照が 34 件落ちる）。
  - 匿名の写し: make_anon_zip.py がローカルのタグから通った（1,357 ファイル・16.4 MB・著者を示す語 0）。公開の後に本当のタグから作り直す。
- Zenodo: 新しい版の下書きを作るスクリプト（scratchpad の `pub13/zen_newversion_v130.py`・token はプロセス内で読むだけ）は自動モードの判定（ユーザーの拒否のルール）で止められた（12-17 と同じ）。回避しない。研究者に `!` で流してもらう。
- /cross-review: 今回は公開リポジトリの手直しと添え状・題の頁で、論文の主張とコードの計算に触れないので回していない（tools の直しは区切りの 3 行）。
- 12-25 追記（DOI の予約）: 研究者が `!` で zen_newversion_v130.py を 1 回流した。新しい版の下書き 25628972（unsubmitted・1.2.0 から引き継いだ zip を外してファイル 0・版 1.3.0・題は同じ）・予約 DOI 10.5281/zenodo.25628972・全版の記録 24395568（変わらず）。公開リポジトリの写しに DOI を入れた別のコミット（"Version 1.3.0: archive DOI 10.5281/zenodo.25628972"・CITATION.cff と README 英・日の 5 か所ずつ）。最初の置き換えで README の数を見誤り CITATION だけのコミットになったので、README も入れて同じコミットに含め直した（push 前）。verify.sh の結果は前と同じ（赤はシンボリックリンクの陽性対照 1 件だけ）。添え状の DOI を入れ、本文を `C:\jowr-submission\4_cover-letter.txt` に書いた。
- 残り: GitHub への push（main・注釈つきタグ v1.3.0・release）と Zenodo の公開（`git archive` の zip を上げて md5・版・題・予約 DOI を確かめてから publish）は研究者の許可の後。公開の後に本当のタグから匿名の写しを作り直して `C:\jowr-submission\` に置く。

## 判断 50: 公開リポジトリ v1.3.0 の公開と匿名の写し（2026-12-25 夜・研究者の承認）

- 研究者の言（12-25）「okいいよ」で GitHub の push・release と Zenodo の公開を承認した。
- GitHub: main を 73c6b74..86e926b に push、注釈つきタグ v1.3.0（タグ b412b5d4・コミット 86e926b5）を push、release https://github.com/mikotomiura/per-person-keystroke-models/releases/tag/v1.3.0 を作った（説明は v1.2.0 の形）。
- Zenodo: タグから `git archive` の zip（1,364 ファイル＝git ls-files の数・16,626,492 バイト・md5 41650afb66b6925f5b802c52e900f419）。研究者が `!` で zen_publish_v130.py を 1 回流した（未提出・ファイル 1 つ・md5・版・題・予約 DOI を確かめてから publish）。結果: 記録 25628972 published・DOI 10.5281/zenodo.25628972・全版 10.5281/zenodo.24395568・版 1.3.0・公開日 2026-12-25。token なしの API で記録と md5 を照らし、doi.org の 2 つの DOI が 302 で解決することを確かめた。
- 匿名の写し: タグ v1.3.0 から make_anon_zip.py（DOI の文を 25628972 に・BAD に 25628972 を足した）で `C:\jowr-submission\5_code-anonymized.zip`（1,357 ファイル・SHA-256 e1e678ff…eb628）。著者を示す語の検索で当たったのは `code/paper/references.bib` だけで、原稿が引く Journal of Writing Research の論文の誌名と DOI（著者を示さない）なので残した。
- JoWR の問い合わせ（12-24）は返事なし。研究者への推奨: 返事を待たずに投稿する（年末年始で返事は 1 月中旬になりうる・プレプリントと UB の例外は添え状で開示済み・認められなければ desk reject で次点の Reading and Writing へ）。投稿の後に同じスレッドへ投稿した旨を 1 行返す。分野の人間の読み手の一読（判断 32 の (4)）を待つかは研究者が決める。

## 判断 51: JoWR に論文 3 を投稿した（2026-12-25 夜・Submission ID 2534）

- 投稿の前に確かめたこと: 問い合わせのスレッド `1a2a3fc3e9ef1ccf` は送信の 1 通だけで返事なし（ntu.ac.uk と jowr からの新しいメールも直近 3 日なし）。材料 5 つの SHA-256 は `jowr-submission-files.md` と一致。研究者の答え（12-25 夜・AskUserQuestion）: 分野の人間の読み手の一読（判断 32 の (4)）を待たずに出す。JoWR のアカウントはあり、ログインは研究者が行った。
- 画面（OJS 3.4・jowr.org）の段は、開始（題・Section・チェックリスト 1 つ・プライバシーの同意）→ Details（題・キーワード・抄録・References が必須）→ Upload Files → Contributors → For the Editors → Review の 6 つだった。Section は Articles・Book review・Methods から研究者の言「Methods で進めて」で Methods。開始の頁の 2 つの同意は研究者の OK の後に入れた。
- References の欄（1 行 1 件・必須）は、匿名の原稿 PDF の参考文献を PyMuPDF で 1 行ずつに起こし、行末のハイフン・頁の柱・DOI の空白を直した 49 件（bbl の 49 件と同数・DOI は全部 references.bib と一致・scratchpad の refs_final.txt、SHA-256 38450fd8…7d95b）。新しい文は作っていない。
- ファイルの種類: 1 = Article text、2 = Title page、3 = Figures、4 = Cover letter、コード = Other。種類の一覧は Article text・Title page・Cover letter・Response to reviewers・Appendix・Figures・Transcripts・Data set・Multimedia・Other。Data set は UB を再配布していないのに同封したと読まれうるので避けた。
- JoWR は 1 ファイル 5 MiB まで（"File is too big (15.66MiB). Max filesize: 5MiB."）。研究者の選択（AskUserQuestion・推奨の「4 つに分けて上げる」）で、匿名のコードを中身を変えずに 4 つの独立した zip に分け（和が元の 1,357 項目と名前・CRC・大きさで一致）、添え状の同封の文を "is enclosed as supplementary files (four zip parts, because of the journal's 5 MB file limit)." に直した（`jowr-cover-letter.md` と txt）。古い添え状は下書きから外して差し替えた。上げた 8 つをサーバーから読み戻した SHA-256 は手元と一致（`jowr-submission-files.md` の追記）。
- Contributors はアカウントの登録内容（Mikoto Miura・Independent Researcher・Japan・ORCID・Primary Contact）のまま。For the Editors の 2 欄（Supporting Agencies・Comments for the Editor）は空。AI・利益相反・資金の欄は画面に無かった（添え状と原稿の著者注で申告済み）。料金の表示は無かった。
- 最後の同意の逐語: "Authors retain copyright of their papers. This permits unrestricted use, distribution and reproduction in any medium, provided that the published work is properly cited." の "Yes, I agree to the copyright statement."。入力の全部を研究者に見せ、研究者の言「いいよ」で Claude が Submit を押した（判断 28 の先例）。
- 結果: 画面 "Submission complete"。確認のメール（info@jowr.org・2026-12-25 14:53 UTC）の件名 "Journal of Writing Research: Submission Acknowledgement (Submission ID: 2534)"。
- 問い合わせのスレッド `1a2a3fc3e9ef1ccf` に、12-24 の送信への返信として 1 行を送った（研究者の言「送っていいよ」・宛先 mark.torrance@ntu.ac.uk・2026-12-25 14:56 UTC・本文 "For your information, I have now submitted the manuscript to the Journal of Writing Research (Submission ID 2534), and the preprint is disclosed in the covering letter."）。同じ文の下書きは消した。
- 提出した 8 つの写しを研究者の Google Drive の非公開フォルダ "paper-3"（id 1E36urZWCPorWbzNZf2RqEi42YMfS2qS9）に上げた（研究者の指示・大きさは手元と一致）。
- 次: 編集者の判断を待つ。結果が来た時の手順は `.steering/_handoff/next-session-paper3-jowr-decision.md`。desk reject なら次点は Reading and Writing。
