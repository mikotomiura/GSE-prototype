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
