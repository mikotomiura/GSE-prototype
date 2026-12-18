# 判断（段 1 の論文・paper-write の Step 0〜1）

## 判断 1: 費用ゼロの OA を投稿先の候補に入れる

- **判断日時**: 2026-12-15（研究者が AskUserQuestion で「入れてよい」を選んだ。Claude の推奨も同じ）
- **背景**: memory の投稿先の決まりは「登壇なし・費用ゼロ・購読型・OA は選ばない」。一方で論文 3 は TMLR、照合の論文は JEDM と、費用ゼロの OA に出している。
- **採用**: APC も参加費も 0 なら OA も候補にする。登壇なし・費用ゼロは変えない。
- **理由**: 決まりの目的は費用ゼロで、費用ゼロの OA を外す理由が無い。合成だけの方法論の論文を受ける雑誌を見つけやすくなる。

## 判断 2: 論文 3 と重みを見る目との関係と、引き方

- **判断日時**: 2026-12-15（Claude が選んだ。研究者の既定の指示「設計の分岐は研究として強い方を自分で選び、理由を書く」による）
- **一次で確かめたこと**（枝 `docs/gse-paper3-per-person-learning` の `.steering/20261125-paper3-next-venue/decisions.md` 判断 3〜12・`handoff-tmlr-submit.md`）:
  - 重みを見る目は単独の論文にしない（論文 3 の判断 3）。v2 の E1 の実データの結果は、論文 3 の付録 S14「Identification in one-state transition tables (exploratory)」と本文の 1 文に入っている（判断 5・6）。
  - 論文 3 は TMLR の様式で匿名化を済ませたが、TMLR が年末年始に新規の投稿を止めるため、投稿は年明け（判断 12）。投稿と同じ時期に、プレプリント（Zenodo 24402361・今の版は 2026-11-21 で S14 より前）を新しい版にする（判断 11 の研究者の選択 (2)）。
  - 公開 repo v1.1.0（Zenodo 24817852・2026-12-04 公開）に、S14〜S16 のコードと集計の値（重みを見る目 v2 を含む。書き手ごとの値は除く）が入っている。
  - 論文 3 の付録 S16 は、記号のレベルで差を植えた合成（N・W・P・I）で予測の側の得を測っている。論文 3 の本文も、合成の書き手に植えた 3×10⁻² までの差を確実には検出できなかったと書く。
- **決めたこと**:
  1. **2 つの物差しの出どころは論文 3 として引く。** 予測の物差しは論文 3 の本文、見分けの物差し（E1）は論文 3 の付録 S14。引くのはプレプリントの新しい版（年明けに出る・S14 を含む）とコードの記録（Zenodo 24817852）。新しい論文の投稿は、プレプリントの新しい版が出た後にする（それまでは S14 を含む公開の版が無い）。
  2. **重なりの切り分け**: 論文 3 は実データで物差しを当てた結果を報告し、新しい論文は 2 つの物差しそのものの検出力と偽陽性率を、打鍵のキー押下のレベルで差を入れた合成で測る。論文 3 の合成（S16 と本文の植えた差）は記号のレベルで生成し、予測の側だけを見ている。新しい論文はそれを先行として明示し、違い（キー押下のレベル・2 つの物差しを同じ複製で・長さ × 大きさ × 種類の格子・名札を混ぜた実際のセッションの土台）を序論で 1 段落にする。論文 3 の実データの値（約 5×10⁻⁴）を地図の段と並べない（条件の「読まないこと」）。
  3. **論文 3 と同じ雑誌に並べて出すことは避ける。** TMLR に論文 3 が査読中の間に同じ物差しの論文を TMLR に出すと、同じ雑誌の中で切り分けと読まれやすい。投稿先の判定の基準（下の venue-fit の基準 G）に入れる。
  4. 二重盲の雑誌では、論文 3 を第三者として引く（"Prior work [X] reported ..."）。
- **却下案**: 論文 3 の改訂に入れる（研究者の決定 2026-11-30 で選ばない）／論文 3 が採録されるまで待つ（査読の期間が長く、プレプリントで引ける）。
- **見直しタイミング**: 論文 3 の TMLR の投稿が年明けにできなかったとき。プレプリントの新しい版を出さないと研究者が決めたとき。

## 判断 3: 投稿先は Behavior Research Methods（次点 Multivariate Behavioral Research）

- **判断日時**: 2026-12-15（研究者が AskUserQuestion で BRM を選んだ。Claude の推奨も BRM）
- **材料**: `paper-write/venue-fit.md`（母集団 41 誌・1 次の篩いの逐語・基準 A〜H を当てる前に書いた・基準 C の件数・4 誌の Aims & Scope の全文・最近の論文 23 本を本文で読んだ結果）。
- **推奨の理由**: 目的の読者（行動の記録から人ごとのモデルを考える研究者と計画の方法論の研究者）の両方に届く。最も近い先行 Revol ら 2024（[V636]）が同じ誌にある。購読の枠で APC 0 を原文で確かめた（"Authors can also choose to publish under the subscription publishing model (no APC charges apply)"）。
- **弱い所**: 純粋な評価のシミュレーションは最近の 6 本中 1 本（一部 3 本）。本文の上限・査読の形・Open Practices の要求の文面は未照合（投稿の前に取る）。
- **却下案**: MBR（評価を明記するが読者が方法論の研究者に偏る）・Psychological Methods（"innovations" を掲げる）・BJMSP（5,000 語・新しいモデルを好む）・TMLR（論文 3 と同じ誌・並行投稿の結果の重なりの規程）・JoWR と JEDM（同じ種類の論文が 2024〜2026 年に 0 本。JEDM は照合の論文の投稿先）。
- **見直しタイミング**: BRM で不採択になったとき（次点 MBR。未照合の 15 誌を取り直す）。

## 判断 4: 新しさの比べに、人ごとのモデルの標本の大きさの計画の系統を足す

- **判断日時**: 2026-12-15（Claude が選んだ）
- **背景**: 11-30 の記録した検索（`docs/literature/20261130-identifiability-vs-personalization-recorded-search.md`）は「見分けと予測のずれ」を探したもので、新しさの本体である「人ごとのモデルの検出力・必要な記録の長さ」の先行は探していなかった。
- **今回の短い検索**（OpenAlex・2026-12-15・title_and_abstract.search・関連順）:

| # | 検索式（逐語） | 件数 | 題を読んだ / 抄録を読んだ / 本文 |
|---|---|---|---|
| Q15 | `("statistical power" OR "sample size" OR "number of observations" OR "time points") AND (idiographic OR "person-specific" OR "individual-level" OR "N=1") AND (model OR network OR "vector autoregressive")` | 3,121 | 12 / 10 / 1（Revol ら 2024） |
| Q16 | `("statistical power" OR "power analysis" OR "simulation study") AND (personalized OR personalization OR "per-user" OR "user-specific") AND ("pooled model" OR "population model" OR "global model" OR "generic model")` | 7 | 7 / 0 / 0 |
| Q17 | `("statistical power" OR "power analysis" OR "detection rate") AND (keystroke OR "typing" OR "keystroke dynamics") AND ("individual differences" OR "inter-individual" OR "between-person")` | 131 | 8 / 8 / 0 |
| Q18 | `("predictive accuracy" OR "out-of-sample prediction" OR "forecast accuracy") AND ("person-specific" OR idiographic OR "individual-level") AND ("sample size" OR "time points" OR "number of observations" OR "time series length")` | 25 件を表示 | 25 / 2 / 0 |
| Q19 | `("sample size planning" OR "power analysis") AND ("intensive longitudinal" OR "experience sampling" OR "ecological momentary") AND ("person-specific" OR idiographic OR "individual differences")` | 2 | 2 / 1 / 0 |

- **見つけたもの**: Revol ら 2024（[V636]・本文の PDF を読んだ）・Zhang ら 2025（[V637]・抄録）・Liu 2017（[V638]・抄録）・Mansueto ら 2023（[V105]・既登録）。どれも 1 人の中の母数の検出や予測の精度で、人と人の間の見分けや共有のモデルに対する得ではない。Q17 では打鍵の個人差の検出力の論文は見つからなかった（題と抄録の範囲）。
- **決めたこと**: outline の C1 の比べの相手にこの系統を入れた。ただしこれは記録した検索の 1 ラウンドではない（3 票の判定・カード・Google Scholar 等をしていない）。序論を書く前（Step 2 の最初）に `/literature-review` を 1 ラウンド回し、カードにする。
- **番号**: V636〜V638。V585〜V635 は他の枝が使用中のため欠番（照合の論文の枝が V630〜V635 を使い、V331〜V629 を他の枝の使用中として欠番にしている先例に従った）。`check_citations.py` はこの枝で元からある欠番（V388〜V495・V539〜V553）と合わせて欠番の違反 1 件を出す。間の枝を先にマージすれば解ける。

## 判断 5: 記録した検索のやり残し 1〜4 の扱い

- **判断日時**: 2026-12-15（Claude が選んだ）
- **決めたこと**:
  - やり残し 2（[V583] の再現の zip）: 投稿の前に確かめる。[V583] が自分で検出力の計算ではないと書いており（本文の逐語）、合成の作りが用量の地図に当たるかを zip で確かめるのは新しさの言い方を守る作業。Step 2 の文献のラウンドと一緒に行う。
  - やり残し 1（Casale ら 2011）と 3（Vizer ら 2017）: 新しさの主張には効かない（個人化の得の大きさの話で、2 つの検定の検出力の地図ではない）。序論の背景で引くかを Step 2 で決める。
  - やり残し 4（検索していない DB）: 判断 4 の文献のラウンドで、Google Scholar を足す（有料の DB は使わない・memory）。投稿の前に、2026-11-30 以降の新しい先行を Q1〜Q19 で引き直す。

## 判断 3 の追記: IME の論文が BRM で査読中であることを基準 G で見落としていた（2026-12-15・研究者の指摘）

- **事実**: IME の論文は 2026-10-10 に BRM に投稿済み（原稿 ID BR-Org-26-1306・枝 `docs/ime-release-1.0.2-published` の `.steering/20260927-ime-observation-paper-eval-design/decisions.md` 判断 236）。2026-12-15 の時点で返事は無い（研究者の言）。venue-fit の基準 G は論文 3 と照合の論文だけを見ていた。
- **規程**: BRM の Submission guidelines・Ethics and disclosures の頁（2026-12-15 に curl で取得）に、同じ著者が別の研究を並べて投稿することを制限する文は無い。Springer の共通の文が禁じるのは、同じ原稿の複数の誌への同時投稿と、1 つの研究の分割（Statistics and Computing の頁の逐語 "The manuscript should not be submitted to more than one journal for simultaneous consideration."）。IME の論文（合成の入力で IME の変換の観測の妥当性を測る）と段 1 の論文（2 つの検定の検出力の地図）は、問い・データ・結果を共有しない別の研究なので、どちらにも当たらない。
- **残る懸念**: 同じ誌に同じ著者の打鍵の記録の論文が 2 本並ぶ。編集者に切り分けと読まれないよう、カバーレターで BR-Org-26-1306 が査読中であることと、問いとデータが別であることを書く。
- **時期**: 段 1 の論文の投稿は、論文 3 のプレプリントの新しい版（年明け）の後で、本文・補足・attack-me を経るので早くても 2027 年 2 月ごろ。BRM の最近の論文の受付から採録までは 91〜368 日（3 本）で、その頃には IME の論文の最初の判定が出ている見込みがある（見込みで、確かめていない）。
- **扱い**: 研究者の答えは下の追記に書く。
- **研究者の答え（2026-12-15・AskUserQuestion）**: BRM のまま（Claude の推奨）。投稿の前に IME の論文の状態を見て最終に決める。IME の論文が範囲の理由で不採択になったら MBR に切り替える。カバーレターに BR-Org-26-1306 が査読中であることと、問いとデータが別であることを書く。
- **教訓**: 基準 G は、研究者の進行中の全部の論文の投稿先を一次で洗ってから当てる（今回は論文 3 と照合の論文だけを見て、IME の論文を落とした）。

## 判断 6: 文献のラウンドの結果で、outline の C1 の比べの文を直す（Step 2 のセッション）

- **判断日時**: 2026-12-15（Claude が選んだ。研究者の既定の指示「設計の分岐は研究として強い方を自分で選び、理由を書く」による）
- **材料**: `docs/literature/20261215-per-person-power-vs-prediction-length.md`（カード 6 枚・[V639]〜[V643] を登録・Google Scholar 5 本・[V583] の zip）。
- **結果**: C1 の新しさを崩す研究は、調べた範囲（OpenAlex・arXiv・Semantic Scholar の一部・Google Scholar 5 本）で 0 件。[V583] の zip は検定・p 値・置換を持たず、異質性の掃引は T = 8 に固定（T を振るのは帰無だけ）で、「検出力の計算ではない」をコードの範囲でも確かめた。
- **決めたこと**: C1 の「Compared with」に 2 文を足した。(1) 人ごとと多水準のモデルの予測の比べは記録の長さと異質性に依るが、測るのは予測の誤差で、得の検定の検出力でも見分けでもない（Liu 2017 [V638]・Lafit ら 2022 [V577]）。(2) 打鍵の見分けは数百の打鍵で成り立つ（Ayotte ら 2020 [V642]・Acien ら 2022 [V250]）が、人ごとのモデルが共有に勝つのに要る量は測られていない。持ち帰り 1 文・強さ・C2・C3 は変えない。
- **却下案**: Li & Brunskill 2026 [V639] と Ooi ら 2025 [V640] を C1 の比べに入れる（抄録の範囲で比べる量が違う。関連研究の段落で触れるかは本文で決める）。
- **言い過ぎの防止**: 「0 件」は上の検索の範囲での意味で、本文では "we found no study that ..." と範囲を添えて書き、「初めて」と書かない（paper-write「やらないこと」）。

## 判断 7: BRM の規程の残り（Step 2 のセッション）

- **判断日時**: 2026-12-15（一次の照合の記録）
- `paper-write/venue-fit.md` 第 7 節。今の頁は 10 月の記録と同じ。本文の上限・査読の形・補足資料の扱いは規定なし（原文を取れたうえで該当の文が無い）。投稿時の確認 (d)（ばらつき・効果量・検出力）を新しく記録した。
- **決めたこと**: 本文 7,000〜9,000 語を予算にする（最近の論文の中央値約 9,200 語）。補足資料は別のファイルにし、本文だけで主張の評価が閉じるようにする。著者名はタイトル頁に置き、論文 3 は自分の先行として引く（二重盲の雑誌の場合の判断 2 の 4 は当たらない。査読の形は投稿の段で ScholarOne の画面で確かめる）。

## 判断 8: attack-me round 2 の得の軸の指摘（R1-N1）には、各 k で得られる得を新しく測って答える（研究として強い方）

- **判断日時**: 2026-12-15（研究者が「客観的に見て強い方。計算？」と答え、Claude が計算を選んだ。研究者の既定の指示「設計の分岐は研究として強い方を自分で選び、理由を書く」による）
- **背景**: 大きさの軸は 100 時間の自分の記録で推した 1 次の連鎖の神託の得で、k セッションで推して縮めた人ごとのモデルが実際に得られる得は測っていない。短い記録の非検出が検出力の不足か、得られる得がほぼ無い（帰無に近い）ことかを、今の地図は分けていない。
- **採用**: 各 k で得られる得を較正の書き手で測る（事前登録の外の事後の計算）。計画（量の定義・縮みの選び方・書き手・k・出す数・読み方）を先に書いてコミットし、その後に実行する。土台 P はこの機械（G-GEAR）で回せる。土台 R は袋が HP Z2 か Mac にしかないので、そちらで回す。
- **理由**: 文で範囲を狭めるだけでは「得が在るのに検出しない」と「得られる得が無い」の区別が読者に残る。測れば、どちらの場合でも主張の文を正しく書ける。
- **当面の扱い**: 計算が出るまで、本文の主張の文は得の軸の範囲（100 時間の記録での神託の得）を明記した形に狭め、限界に「各 k の得は測っていない」を置く（計算が出たら差し替える）。round 3 は計算を入れた版で回す。
- **却下案**: 文だけで狭める（区別が残る）。

## 判断 9: 予測の規則の実効の水準（R3-M2）には、構造を書き、見分けを p ≤ .005 で読む事後の表を足す

- **判断日時**: 2026-12-15（研究者が AskUserQuestion で推奨を選んだ）。水準 .005 はこの記録を書いた後に計算する（結果を見て選ばない）。
- **採用**: 方法 2.7 と限界に「予測の規則の帰無は 0 に原子を持ち、実効の水準はほぼ 0」を書き、中央値だけの読みの FA 0/20 を安心材料に使う文を外す。凍結した複製の集計（`eye[k].p`）から、見分けを p ≤ .005 で読む主の地図の検出と陰性対照の偽陽性を出し、補足 S10 に事後の表として足す。.005 は慣用の厳しい水準として 1 つだけ選んだ（いくつも試して選ばない）。
- **却下案**: 構造を書くだけ（水準の非対称に数で答えられない）。

## 判断 10: 研究者の答え（12-15）は D8 の「書いてよい文の範囲」に報告と計画の作法を足した

- **判断日時**: 2026-12-15（attack-me round 2 の監査役 C4 の指摘を受けて記録した）
- **内容**: D8 の書いてよい文は地図・L80・分かれる領域だけだった。研究者は round 1 の後に、事後の読み 2 つ（τ=∞ の割合・中央値だけの読み）と、報告と計画の作法 3 つ（別の結果として報告・自分のデータと規則で地図を作り直す・陰性対照をそろえる）を論文に書くことを許した（round-1/verdict.md の「研究者の答え」）。長さの数は書かない、は変わらない。凍結した条件の本文は書き換えない。

## 判断 11: 各 k で得られる得の結果を、主張の文の言い換えとして入れる（得の軸の指摘への答え）

- **判断日時**: 2026-12-15（G-GEAR。計画 323a3681・P 276ee2f1・R 7febd8f7 の後）
- **結果（機械で数えた・`attainable-gain/classify-out.txt`）**: 予測が検出しなかった主の地図の 27 セル（R 14・P 13）のうち、得られる得がある（検出力の不足）9・ほぼ無い 18。両方の土台で同じ形で、違いは R の 10⁻²・k=50（得はあり、予測は 9/20）だけ。予測が検出した 5 セルはすべて規則を満たす。段 0 はどの k でも満たさない。k ≤ 15 で得があるのは 3×10⁻² だけ。数えている識別だけの 15 セルのうち 9 は得がほぼ無い。
- **採用**: 要旨と序論の「although each carried a positive oracle gain on 100-hour records」を外し、「縮めた 1 次の連鎖に得られる得があるのは検出しなかった 27 セルのうち 9・1〜3 時間では最大の段だけ」を足した。結果に 3.4 を新設、限界の旧項「The gain axis is defined on long records」を「The attainable gain was measured for one structure」（1 状態だけ・較正の書き手・池の違い・評価の長さ・検出の確率ではない・規則の端の 2 セル）に置き換えた。考察の冒頭の結びを「識別に足りた量では、人ごとの連鎖に得られる得はたいてい小さく、得があるところでも予測の検定はいつも検出したわけではない」に替えた。
- **書かないこと**: 得の有無を検出の数の差の原因として書かない（「合う」「並ぶ」の範囲）。長さの数を推奨にしない。(ii) の選び方（本人の評価の記録で選ぶ）は読みに使わず、補足で並べるだけ。
- **理由**: 計画で固定した規則のとおりに読んだ。主張は「得はあったのに検出しなかった」から「多くは得が小さく、一部は検出力の不足」に替わり、識別の陽性が人ごとのモデルの得を意味しない、という本論の読みを強める向きに働く。

## 判断 12: 得られる得は「検出の理由」でなく「検出と並べる記述」として書く（plan.md §1 の問いの形より判断 11 を優先する）

- **判断日時**: 2026-12-15（attack-me round 3 の監査役 N3・N7 を受けて記録した）
- **内容**: plan.md §1 は動機として「検出力の不足か、得がほぼ無いか」の二択の問いで書いた。論文では、得られる得の有無を非検出の原因として書かない（判断 11・D8 の「検出の数の差を機構で言い換えない」）。3.4 は「得られる得を計算して検出と並べた」と書き、得のある 9 セルは予測の検定の割合の条件（0.8）を得の側で満たす 5 と満たさない 4 に分けて記述する（研究者の答え・round 3）。計画の読みの規則（過半）は変えない。

## 判断 13: 公開の置き場・事前登録の示し方・得られる得のコードの公開（投稿の準備のセッション）

- **判断日時**: 2026-12-15（G-GEAR。研究者が AskUserQuestion で 3 つとも Claude の推奨を選んだ）
- **置き場**: 新しい GitHub の repo と Zenodo のアーカイブの組（論文 3 の `per-person-keystroke-models`・IME の論文と同じ形）。別の研究なので DOI も別にする。中身は手元で組む。Zenodo の下書きと DOI の予約は自動で可、公開は都度確かめる。新しい repo への push は自動モードで止められる（memory）ので研究者が `!` で打つ。
- **事前登録**: 凍結は GSE-prototype（公開の repo）のコミット 0ed30750（2026-11-30 13:41:19 +0900・`experiments/20261130-per-person-power-stage1/conditions.md`）。公開物には凍結した条件の英訳と、原本の SHA-256・コミットのハッシュと時刻を置き、本文は「著者の開発の repo に 2026-11-30 にコミットした」と書く。論文と公開物の説明で GSE に触れない。git のコミットの時刻は書き手が設定できる値なので、時刻の証明としては弱いことを研究者に示したうえでの選択。
- **得られる得のコード**: `attainable-gain/attain.py`・`classify.py` と集計だけの `out_P.json`・`out_R.json` を公開物に写す（out_R.json に書き手ごとの値が無いことを 12-15 にキーの一覧で確かめた: cells は median・q25・q75・share_pos・n・a の数え）。
- **確かめた公開物の範囲**: 複製の集計（`results/r/replicates/*.json`・`summary_r.json`・`r/calibration.json`）は複製・セル単位の要約（p・W・auc の平均・pred の median/share/四分位・非収束の数・重なり）で、書き手の ID も実際の書き手ごとの値も無い。取り置きは `holdout_count.json` の人数と SHA-256 だけ。
- **追記（同日・研究者の答え）**: 日本語の原本の conditions.md も一字も変えずに公開 repo に入れる（英訳を主にして添える）。理由: 凍結した run.sh の来歴の段が原本を読んで SHA-256 を記録する（凍結版 9ec43d1a…＝0ed30750・追記 1 の後 3b5ad610…＝3d8030a4〔2026-12-09 15:31 +0900〕で、来歴の JSON の値と一致することを確かめた）。凍結したコードにも GSE の文字列（`GSE_GIT_HEAD`・`gse-public-data`）が SHA-256 で固定されて残り、論文 3 の公開 repo も原本を入れていた。論文の本文には GSE を出さない、は変わらない。

## 判断 14: 公開 repo の組み方・書き換える 2 ファイル・DOI の予約（投稿の準備のセッション）

- **判断日時**: 2026-12-15（Claude が選んだ。研究者の既定の指示「研究として強い方を自分で選び、理由を書く」と、論文 3 の公開 repo の判断 1・2 の先例による）
- **組み方**: `public-repo/assemble.sh` が開発の repo のコミット済みの中身を写す。依存先（tau-extend・sens・D・重みを見る目 v2 のスクリプトと sens の calibration.json・記号化のキット）は GSE のパスのまま入れる（pinned7.py がパスと SHA-256 で照らすため。論文 3 の公開 repo v1.1.0 の同じファイルとバイト単位で同じことを確かめた）。凍結の原本（0ed30750 の conditions.md）を `preregistration/conditions-frozen-2026-11-30.md` に写す。依存先の条件・notes・results（sens の calibration.json のほか）は入れない。
- **書き換える 2 ファイル**（`public-repo/redact.py`・README に明記）: (1) `out_R.json` の n_long_sessions・n_eval_sessions（土台 R の実際の較正の書き手 20 人ごとのセッションの数）を人数・中央値・合計に置き換える。判断 13 で「out_R.json に書き手ごとの値は無い」と書いたのはキーの一覧だけを見た誤りで、check_release.py の配列の検出で見つかった。(2) notes.md の HP Z2 のローカルのパス（利用者名を含む）1 か所を `<local folder>` に。どちらも pinned や来歴の SHA-256 の対象ではない（check_pins.py が通ることで確かめる）。
- **検査**: 論文 3 の tools を写して直した。check_pins.py に事前登録の照合（凍結の原本の SHA-256・公開の conditions.md の頭が凍結の原本と一致・来歴の conditions の SHA-256 がどれも公開の conditions.md のどこかの行末までの版）と、得られる得の出力（out_*.json）の code_sha256 の照合を足した。verify.sh に補足資料の表 3 つと classify-out.txt を公開の集計から作り直してバイト単位で比べる段を足した。
- **DOI**: Zenodo の下書き 25239061 で 10.5281/zenodo.25239061 を予約した（unsubmitted・ファイルなし・公開していない）。repo の名は mikotomiura/keystroke-two-tests-power（判断 13 の研究者の答えの例のとおり）。

## 判断 15: 公開 repo のレビューの対応（code-reviewer・security-checker・Codex 2 巡）

- **判断日時**: 2026-12-15（Claude が裏取りして選んだ）
- **security-checker**: HIGH・MEDIUM 0。LOW のキットのハッシュ表（取り置きが補集合で分かる）は、論文 3 の公開 repo の同じファイルとバイト単位で同じ（a4285ba1…・cea4e407…）なので新しく明かすものは無い。redact.py に利用者名を書かない形に直した（形で探す）。⚠️ 同じパスは元の notes.md（開発の repo・origin に push 済み）と、redact.py の前の版（コミット 5ac8907b）に残る。開発の repo は公開なので、気になるなら研究者が判断する（機械の利用者名だけで、個人の名前ではない）。
- **code-reviewer**: M1（Windows で大文字と小文字の違いで「出力は checkout の外」をすり抜ける）→ そろえて比べる。M2（本計算が凍結より前の条件で走っても通る）→ selftest 以外は凍結以後の版を必須に。M3（短絡で FAIL の行が出ない）→ 両方を評価。L1 source.tsv に枝と凍結のコミット、L2 日本語のパスを引用しない、L3 根のファイルの上書きを止める、L4 読まれない環境変数の対照を外す、L5 JSON を UTF-8 で読む、L6 効かない許可を外す、L7 原稿の Open Practices の来歴の置き場の書き方を直した。L8（build.sh の中間ディレクトリの後始末）・L9（提出版の 1 頁目の頁番号）は直さない（L8 は IME の論文の build.sh と同じ形で害が無い・L9 は PDF で右上に 1 が出ることを目で確かめた）。
- **Codex 1 巡目**: P1 履歴の改名前のパス・P2 `--private` をファイル名と ref に・P2 同名の別ファイルで来歴が通る（段 1 の来歴と得の出力を正確なパスで照らす検査を足した。これで凍結の run.sh〔d3163812・0dc0dfce…〕で回った段が分かり、凍結の run.sh を `preregistration/run-frozen-2026-11-30.sh` に写した）・P2 git の無いアーカイブで検査が落ちる → すべて直した。
- **Codex 2 巡目**: 高 履歴の改名前の名でも全部の検査をかける・中 記録の名をファイル名に限る・中 改行を両向きに比べる → 直した。中 記号のリンクの上書き → 当たらない（assemble.sh は写す前に mode 100644/100755 以外を拒み、files/ も git の木から写す）。加えて `.gitattributes`（`* -text`）を置き、Windows の checkout でもバイトが変わらないようにした。
- **確かめ**: 6bd089a3 から組み直した写し（512 ファイル）で、git の checkout の形とアーカイブの形の両方で `tools/verify.sh` が exit 0。

## 判断 16: 検索の全記録の作り方と、投稿の前の引き直し（2026-12-16）

- **判断日時**: 2026-12-16（Claude が選んだ）
- **材料の出どころ**: 12-15 のサブエージェント A・B・C の検索式の全表は repo に無かったが、そのセッション（c32b5ba7）のサブエージェントの記録（`subagents/agent-*.jsonl` の SubagentHandback の本文）に残っていた。そこから A 0〜16・B 1〜6・C 1〜22 を逐語で写した（日本語の注は英訳）。カードの「A: 16 本・B: 6 本・C: 20 本余り」と一致する。
- **決めたこと**:
  1. 公開物に `docs/search-record.md`（英語）を入れる。Round 1（Q1〜Q14）・Round 2（Q15〜Q19・A・B・C・G1〜G5）・Round 3（引き直し）を、式・情報源・日付・件数・読んだ題と抄録の数で載せる。補足 S1 の `\tbd{repository}` をこのファイルのパスと repo・DOI で埋めた。`check_release.py` の TABLES に足した（9 行以上の表を持つため）。README の目次（英・日）に 1 行。
  2. 誰が検索したかは「言語モデルの助けで」と書き、「by the author」とは書かない。Round 1 と Q15〜Q19 も研究者本人ではなく Claude のメインのセッションが API で叩いたため。原稿の Use of AI tools（main.tex:327）と食い違わない。A・B・C はエージェントの記録のまま載せ、証拠には使っていない（引いた抄録は API で取り直した）と書く。
  3. 引き直しは 11-30 以降に限る（OpenAlex は `from_publication_date:2026-11-30`、arXiv は `submittedDate`、Google Scholar は日付順で 11-30 以降に足された件）。式は既存の表から機械で読み出した（打ち直さない・`search-rerun/rerun.py`）。サブエージェントに回さずメインが回した: 件数を逐語で残す記録で、前のサブエージェントは件数と逐語を取り損ねていた（カードの検証状態）。
- **結果（12-16）**: arXiv Q9〜Q14 で新しく 44 件（重なりを除いて 33 件）。題を全部読み、5 本の抄録を読んだ。最も近い arXiv 2612.00115（本人の較正の量で恐怖の評定の予測が良くなる）も見分けの検定と検出力を持たない。Google Scholar G1〜G5 で 11-30 以降に足されたのは 2 件で、題で範囲の外。C1 を崩すものは 0 件。
- **残り**: OpenAlex は Q1・Q2（新しい件 0）まで。Q3〜Q8・Q15〜Q19 は、この IP の無料の 1 日の枠を使い切って 429（UTC 0 時＝日本時間 9 時に戻る）。`python -I search-rerun/rerun.py <out> Q3,Q4,Q5,Q6,Q7,Q8,Q15,Q16,Q17,Q18,Q19` で回し、`docs/search-record.md` の PENDING の行を埋める。無料の API キーは研究者のメールを OpenAlex に送ることになるので、使うかは研究者が決める。
- **IME の論文（項目 5）**: コネクタの Gmail は別のアカウントで、そこには無かった。研究者の指摘で Chrome から mmiura.network の受信箱を見た（12-16）。BR-Org-26-1306 のメールは 3 通だけ: 10-10 の受付（"presently being given full consideration for publication"）・同日のアカウント作成・10-13 の編集室の補足資料の受領（"Received - thank you."）。その後の判定や査読の知らせは無い（投稿から約 2 か月）。最終の投稿先の判断は研究者。
- **残りの結果（12-19）**: OpenAlex の Q3〜Q8・Q15〜Q19 を鍵なしの無料の枠で回した（途中の 429 は再試行で通った）。新しい件は Q3・Q4 で同じ 1 件・Q5 4 件・Q6 3 件・Q15 78 件（2 ページ目まで取った）・Q17 1 件、ほかは 0 件。題を全部読み、抄録を 6 本読んだ（Q15 の 1 件は OpenAlex に抄録が無く、題で範囲の外）。最も近いのは Q15 のコネクトームの識別（6 年の間の個人の識別）で、個人ごとのモデルの得も検定の検出力も持たない。C1 を崩すものは 0 件。`docs/search-record.md` の PENDING の行を問いごとの行に替え、Round 3 の日付を「12-16 と 12-19」にし、件数の列の名を「走らせた日の件数」にした。組み直して verify.sh は exit 0。

## 判断 17: 論文 3 のプレプリントを v2 にして引く・IME の論文の状態（2026-12-19）

- **研究者の選択（12-19・推奨どおり）**: 項目 2 は (a)。論文 3 の MBR 版をプレプリント（Zenodo 24402361）の新しい版にし、その DOI を `Miura2026seq` に入れて `\tbd` を消す。今の v1 には識別の検定（S14）が無く、main.tex:74 の「2 つの検定を実際の書き手に当てた」と食い違うため。
- **v2 の中身**: `C:/mbr-submission/` の title page（著者・Author Note・コードの DOI 25333608）・匿名の本文（1 頁目は題だけで "Anonymous" の語なし）・図・補足（S1〜S17）を pypdf でこの順につないだ 70 頁（リンク 248 個は残る）。本文の抽出で誌名・投稿の状態の語を探し、当たったのは引用文献の誌名だけ（Multivariate Behavioral Research の論文 3 本など）。メタデータは v1 の形（Preprint・CC BY 4.0・"Preprint; not peer reviewed."）で、版は "v2 (revised manuscript before peer review)"、題は MBR 版（behavior）、キーワードは mbr.tex の 6 つ、補うものはコード v1.2.0（10.5281/zenodo.25333608）と GitHub。説明は MBR 版の要旨と、v1 からの違い（S14〜S17 の追加・本文と題の改訂・米国式の綴り）。投稿先と状態は書かない。
- **下書きの作成は研究者が `!` で**: token を読む Python は自動モードの判定で止められた（論文 3 の判断 27 と同じ）。回避しない。スクリプトは scratchpad の `pre/zen_v2_draft.py`（newversion → 写された古いファイルを消す → PDF を上げる → メタデータ → unsubmitted・題・版・ファイル 1 つ・md5 を assert。publish はしない・応答は draft-log.json）。
- **IME の論文（項目 5）**: 12-19 に Chrome で研究者の受信箱を見た。BR-Org-26-1306 のメールは 10-10 の受付と 10-13 の補足資料の受領だけで、判定も査読の知らせも無い（12-10 以降の psychonomic・BRM・ScholarOne の検索でも BRM の便りは無し）。最終の投稿先は研究者が決める。
- **12-19 追記（下書きと引用）**: 研究者が `!` で zen_v2_draft.py を流した: 下書き 25390474・予約 DOI 10.5281/zenodo.25390474・unsubmitted・ファイル 1 つ（1,211,101 バイト・md5 f72bec10…2cfd が手元と一致）。references.bib の `Miura2026seq` をこの DOI と v2 の題（behavior）に替え、`\tbd` を消した。組んでみると sn-apacite は @misc の doi を出さず、Zenodo の 3 件（Adam2026・Miura2026seq・Miura2026seqcode）の DOI が参考文献の表に無かった（初稿からの欠け）ので、3 件に url（https://doi.org/…）を足した（"Retrieved from …" で出る）。ビルドは 3 本ともエラー・未定義・overfull 0。公開物を組み直して verify.sh は exit 0。v2 の publish は研究者の確認の後に `pre/zen_v2_publish.py`（unsubmitted・題・版・予約 DOI・md5 を assert してから publish）。予約 DOI は publish まで解決しない。
- **12-19 公開**: 研究者の確認の後、研究者が `!` で zen_v2_publish.py を流した。token なしで確かめた: record 25390474 は doi 10.5281/zenodo.25390474・全版の DOI 10.5281/zenodo.24402360（v1 と同じ）・版 "v2 (revised manuscript before peer review)"・ファイル 1 つ 1,211,101 バイト md5 f72bec10…2cfd。落とした PDF の SHA-256 は手元と一致（fc320284…3f80）。doi.org は版の DOI・全版の DOI とも 302。論文 3 の枝の記録（`docs/gse-paper3-per-person-learning`）にはまだ書いていない。

## 判断 18: 最終の投稿先は BRM・投稿の材料の準備（2026-12-19）

- **決めたこと**: 投稿先は Behavior Research Methods で確定する。判断 3 の追記の研究者の答え（「BRM のまま。IME の論文が範囲の理由で不採択になったら MBR に切り替える」）を当てた。IME の論文 BR-Org-26-1306 は 12-19 の時点で判定なし（判断 17）なので、切り替えの条件に当たらない。
- **基準 G の洗い直し**（判断 3 の教訓どおり、研究者の進行中の投稿を受信箱で一次で見た・12-19・Chrome）: BRM にあるのは IME の論文だけ。ほかは MBR（論文 3・267050179・12-19）・HF（HF-26-10686・AI の提案の判断の論文・12-15 に判定）・IWC（IWC-26-1144・同じ論文の前の版・12-13 に判定）・CHB（CHB-D-26-11058）・JOTE・Accountability in Research・Research Methods in Applied Linguistics・JSS（P321）。BRM と重なるものは増えていない。
- **次点の変化**: 次点の MBR には 12-19 に論文 3 を投稿した。この論文の 2 つの検定は論文 3 から来ているので、BRM で不採択になったときに MBR へ回すと、同じ誌に出どころの論文と並ぶ。不採択の時点で次点を選び直す（venue-fit の未照合の 15 誌を取り直す）。今は決めない。
- **準備したもの**: `paper-write/scholarone-step1.txt`（題 158 字・running head 57 字・要旨 245 語・ASCII・main.tex から機械で取り出した）・`paper-write/scholarone-step5.txt`（IME の論文の 10-10 の画面を雛形に、この論文の値。研究者の選択が要る 3 問に [author] と推奨）・`paper-write/cover-letter.md`（英語と確かめ用の日本語訳。論文 3 のプレプリント v2 の DOI・BR-Org-26-1306 が査読中で問いとデータが別であること・AI の使用・図は TeX で描いたこと〔includegraphics 0 件を確かめた〕）。repo の外の `C:/ppm-submission/` に、テンプレート（sn-jnl.cls・sn-apacite.bst。12-15 のビルドに使ったもの）と、コミット 92da0a23 から組んだ main.pdf・main-submission.pdf・supplement.pdf（20 頁・19 頁）を置いた。
- **投稿の操作は次のセッション**（研究者の指示・12-19）: Claude in Chrome で ScholarOne の画面を段ごとに読み、研究者が操作する。引き継ぎは `.steering/_handoff/next-session-per-person-power-paper-brm-submit.md`。

## 判断 19: BRM に投稿した（BR-Org-26-1787・2026-12-19 JST）

- **投稿先の最後の確かめ**: 受信箱（mmiura.network）で BR-Org-26-1306 を引いた。受付と補足の 2 通だけで判定は来ていない（ScholarOne の表示は Awaiting AE Assignment）。判断 18 のとおり BRM。
- **公開物**: assemble.sh で組み直し（`C:/ppm-public/keystroke-two-tests-power`）→ コミット 65d8a58 "Version 1.0.0"（作者 Mikoto Miura）・注釈つきタグ v1.0.0（c5d106b）→ verify.sh exit 0。研究者が `!` で GitHub の公開 repo `mikotomiura/keystroke-two-tests-power` を作り、main とタグを push、release v1.0.0（説明は「the archive equals this tag, file for file」の形）。リモートの main とタグの指す先が手元と一致することを確かめた。
- **Zenodo**: 下書き 25239061 に `.zenodo.json` のメタデータを入れ（license は mit-license、関連は 10.5281/zenodo.24817852 を references）、`git archive` の zip（keystroke-two-tests-power-1.0.0.zip・4,113,566 B・md5 adcb8004…）を上げた。研究者に中身を見せて確かめた後、研究者が `!` で publish（下書きと publish のスクリプトを分け、応答は scratchpad に保存）。token なしで record（版 1.0.0・ファイル 1 つ・md5 一致）と doi.org の 302 を確かめた。publication_date は Zenodo が入れた 2026-12-18（UTC）のまま。
- **タイトル頁**: 住所と電話は IME の論文のタイトル頁（`C:/ime-submission/title-page.tex`）から .py で写した（値は表示せず・電話は +81 の形を assert）。研究者が中身を確かめた。
- **本文と補足**: `build.sh … --submission` で組み直し、3 本ともエラー・未定義・overfull 0。12-19 版とはバイト単位で違うが、違いは PDF の末尾の情報だけ（ソースは同じコミット）。
- **カバーレター**: 草案の英語のまま、日付を 19 December 2026 にして `C:/ppm-submission/cover-letter.tex` から 1 頁の PDF に組んだ（overfull 1 つは `\emergencystretch` で消した・文は変えていない）。研究者が文を確かめた。
- **ScholarOne**（研究者の指示で入力・アップロード・Submit・送信まで Claude が Chrome で行った。ログインは研究者）:
  - Step 1: Original Manuscript・題 158 字・running head 57 字・要旨 245 語・Abstract Included。入った値の SHA-256 は ea445ea1・9c36fd26・dfef0c0e で手元と一致。
  - Step 2: title-page.pdf（Manuscript）→ main-submission.pdf（Manuscript）→ cover-letter.pdf（Cover Letter）。大きさは手元と一致。画面の注記（匿名の査読をしない・補足は原稿 ID を添えて journals@psychonomic.org へ）は IME のときと同じ。
  - Step 3: Miura, Mikoto（Corresponding・ORCID・Independent Researcher, Hiroshima, JP）。Consortium は n/a。
  - Step 4: 推薦する査読者 3 人（研究者が選んだ）—— Björn Siepe（Philipps-Universität Marburg・シミュレーション研究の事前登録と報告）・Jordan Revol（KU Leuven・人ごとのモデルの標本の大きさと予測の精度。博士課程を 2025-10 に終えており、メールが今も届くかは未確認）・Luuk Van Waes（Universiteit Antwerpen・書く過程の打鍵記録）。所属とメールはサブエージェント（sonnet）が論文の連絡先・ORCID・Inputlog の頁で一次で確かめた。Bringmann は BRM の副編集者で Zhang 2025 の共著者なので候補から外した。Morris は 2025-06 に UCL から企業へ移り、メールが古いので外した。action editor は第 1 Sacha Epskamp・第 2 Dylan Molenaar、Preferred Editor は Dora Matzke（どれも研究者が推奨から選んだ）。
  - Step 5: 画面の事前登録の問いが雛形と違い「independent, institutional registry に事前登録したか」だった。repo へのコミットでの凍結は登録機関ではないので、研究者の判断で **No**。コメント欄に雛形の文（コミット 0ed30750 で凍結・OSF などには出していない）を入れた。「登録機関の時刻つきの事前登録のリンク」の問いは空欄、「事前登録した解析をすべて報告」「確認的と探索的を区別」は Yes。資金 No・表 3・図 1（PDF で数えた）・付録 0・Listings 0・Archive 0・(a)–(f)・data repository・Open Practices Statement Yes・データとコードは Reviewers / Other researchers とも Yes でコメント付き・Replication No・Reliability No・Open Access Yes・Topic は Model Selection and Hypothesis Testing（研究者の選択）。入力の途中でページが一度読み直され、後半の答えとコメントが消えた → 入れ直し、コメント 3 つの SHA-256 が手元と一致することを確かめてから保存した。画面のある問いの No の選択肢が隣の問いと同じ name を持つ（ページ側の不具合）ことに注意。
  - Step 6: PDF の校正刷りを開いた（別ウィンドウで Claude からは見えない・研究者が確かめた）→ 研究者の承認で Submit → **原稿 ID BR-Org-26-1787**（画面の投稿日は 18-Dec-2026、アメリカの時刻）。
- **補足の送付**: ダッシュボードの Contact Journal から。宛先は固定の psychonomicjournals@paeditorial.co.uk、CC に journals@psychonomic.org、件名 "BR-Org-26-1787: supplementary material"、本文は補足（19 頁）を添付することと Zenodo の DOI（結びは研究者の選択で Kind regards）、添付 supplement.pdf（531,330 B）。画面の "Success! Your message has been sent." を確かめた。
- **投稿したファイルの SHA-256**（先頭 16 桁）: title-page.pdf `fd92179f7e810176`・main-submission.pdf `e01dc85b4a825f57`・cover-letter.pdf `2eb446cd4d0864e2`・supplement.pdf `2f3c413d3661d181`。4 本とも研究者の Drive（フォルダ WEIGHT-EYE・非公開）に置いた（研究者の指示）。
