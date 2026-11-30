# 得 0.19 の出どころを確かめる計算の条件（コードと計算の前にコミットする・2026-11-30・第 2 版）

作業記録は `.steering/20261130-gse-paper3-gain-source/`（判断 1・2）。論文 3 の判断 8 の 2。第 1 版（2deccb67）は attack-me prereg round 1（R1〜R3 と Codex がすべて major・`attack-me/prereg-gain-source/round-1/verdict.md`）を受けて、研究者の選択（判断 2）でこの第 2 版に書き直した。どの計算も結果を見た後に足すもの（post hoc）で、本文にそう書く。

得 = CoAuthor の 15-session パネル（17 人）で、本人の 3 状態 HMM（τ を他人で選ぶ）− w を除く共有の 3 状態 HMM の評価の対数尤度（1 記号あたり）の書き手の中央値。k = 5 で 0.18814…・k = 15 で 0.16493…（tau-extend の summary）。

## 問い

論文 3 の本文は、得の大半を「同じ構造の共有モデルが弱いこと」の産物と読んでいる。本人 hmm3 が共有 hmm3 に何で勝つかは確かめていない。この試験は 2 つを問う。

- (F) 頻度: 共有 hmm3 の放出を、書き手の記号の頻度へ傾けただけのモデルは、同じ共有 hmm3 に対して、本人 hmm3 の得のどれだけの大きさを出すか。基準の共有モデルが同じなので、2 つの得は同じ物差しで並ぶ。
- (S) 合成: 1 つの共有の生成（第 2 の null の m0）から作った合成の書き手で、どの種類の違いがあると、同じ手順の得が実データの大きさに届くか。違いは 4 つの作り:
  - N: 違いが無い（第 2 の null の陰性対照・保存済み）
  - W: 書き手ごとの安定な違い（第 2 の null の dose の筋・保存済み）
  - I: セッションごとの違いで、持ち越さない（新しく作る）
  - P: セッションごとの違いで、約 10 セッション持ち越す（新しく作る。訓練と評価の単位の近さ）

## 予想（計算の前に書く・読みには使わない）

- N: 得はほぼ 0。τ の候補に ∞（共有そのもの）があるので、選びが共有を返せば 0 ちょうどになる。作りからそう予想される（第 1 版の査読の X1）。
- W・P: 植えた大きさが大きいほど得が大きい。P は W に近い。I は W・P より小さい。
- F: 予想を置かない（作った人が、どちらに転ぶかを決められなかった）。
- 予想を書いた人は第 2 の null の notes（所見 1〜4: 平滑の行き過ぎ・τ が上の端に集まること）を読んでいた。複製の hmm3 の行は、集計も目視もしていない（鍵の名・種・g・植えた人数だけを見た）。第 2 の null の summary.json と tables.md に「hmm3」の文字列は 0 件。

## 読まないこと

- 合成の結果を、実データの書き手やセッションの違いの大きさの推定として読まない。植えた大きさ（1e-2・3e-2 nats）は感度の格子で、実データの値ではない。
- 合成はどれも 1 つの生成（実データの全員の共通 ar3 を基の倍率 0.03 で当てた m0・平滑の効き方が実データの約 2.4 倍・打鍵の窓を作らず記号を直接生成する・話題と端末が無い）から作る。結果は「この生成とこの手順で」に限る。
- 傾けた共有モデルの得（F）は、本人 hmm3 の得の分解ではない。言えるのは、同じ共有モデルに対する 2 つの得の大きさの比べだけ。頻度の違いは、人・端末・課題・話題・時間の近さのどれからも来うる。
- 区間は、値を固定した書き手のブートストラップで、共有の当てはめと τ の選びの揺れを含まない条件付きの記述。読みの語には使わない（補足に並べるだけ）。
- 共有 hmm3 の EM の局所解（開始点 10 個）の影響は分けない。限界に書く。
- 書き手が安定に違うかの答え（論文 3 の未決の問い）の根拠にしない。EM の状態に名前を付けない。検定と意味のある差の閾値を置かない（区切りは言い方の区切り）。

## D0 データの扱い（data-privacy）

- F は実データ（CoAuthor の観測）を HP Z2 で読む。書き手ごとの値・共有モデルの母数は repo の外（`$DATA_DIR/landscape/gain_source_writer_values.json`）にだけ置き、repo には集計（中央値・四分位・良い側の割合・区間・選ばれた τ の人数）だけ。6 人未満の集計は伏せる。
- S の合成の m0 は第 2 の null と同じ npz（HP Z2 の `$DATA_DIR/landscape/null_from_shared_m0.npz`・SHA-256 a4fbe2d6ca127547c451e2887ea271d3f48277b3cf51990a1cd6d3eb14761fb4・α = 0.03 の鍵）。値は開かない・repo に書かない。合成の書き手ごとの値は repo に置いてよい（実データではない）。
- 外部の LLM（Codex を含む）に送るのは、この条件・コードの diff・集計値・原稿の tex だけ。

## D1 F: 頻度へ傾けた共有 hmm3（HP Z2・実データ）

- 共有 hmm3（w を除く共通）: tau-extend と同じ手順で当て直す。全員の共通 = `ml.fit_pool_full(dict(ds="coauthor", si=0, seed=2026110401))`、w を除く共通 = `ml.fit_pool_excl(dict(ds="coauthor", w=w, start=全員の共通))`。読み込みは `ml.load("coauthor", 経路, 2026110401)`。
- 再現の門（P-REPRO）: 当て直した共有 hmm3 の評価の値が、tau-extend の本計算の書き手ごとの値（HP Z2 の `$DATA_DIR/landscape/timeseries_tau_extend_writer_values.coauthor.json` の `em.pool.hmm3[0]`）と、17 人とも相対 1e-9 以内で一致する。外れれば F を止める（同じ機械・同じコードなので、外れはコードか入力の取り違えを示す）。
- 本人の頻度: 0 次のモデル（状態 1 つの HMM・`hmm2` の kind "hmm"・K = 1）を、主の解析と同じ平滑（基の擬似度数 0.5）・同じ事前分布（`hmm2.make_prior("hmm", 1, τ, S̄0)`・S̄0 は w を除く共通の 0 次の 1 記号あたりの期待度数）で、訓練の k 単位に当てる。p_w^τ（26 記号）。共有の 0 次 p̄（w 以外の評価に使わない単位・基 0.5）。K = 1 の EM は閉じた形に 1 回の更新で着く。
- 傾けた共有 hmm3: π と A は共有 hmm3 のまま。放出の各状態 k の行を B'_k(s) = B_k(s) · r(s) / Σ_s' B_k(s') r(s')、r(s) = p_w^τ(s) / p̄(s) にする。τ = ∞ は p_w = p̄ なので共有 hmm3 そのもの（得 0）。当てはめ（EM）はしない。
- τ の格子: 主の解析と同じ 0・100・1,000・10,000・30,000・100,000・300,000・1,000,000 と ∞。τ は他人で選ぶ（`ml.select_other`・候補の並べは ∞ から 0 へ大きい順・同点は先の大きい τ）。
- 評価: 主の解析と同じ評価の単位（最後の 5 セッション）・同じ量（`ml.Eval.ll` の全記号）。
- 量: GF_w = 傾けた共有 hmm3(τ を他人で選んだもの) − 共有 hmm3、G3_w = 本人 hmm3(τ を他人で選んだもの) − 共有 hmm3（tau-extend の書き手ごとの値から `ml.select_other` で数え直し、中央値が summary の 0.18814…・0.16493… と一致することを確かめる・P-G3）。
- 主の量（k ごと）: φ = 中央値_w GF_w / 中央値_w G3_w。
- 並べる量（読みに使わない・補足だけ）: GF の四分位・良い側の割合・書き手ごとの差 G3_w − GF_w の中央値・GF_w ≥ G3_w / 2 の人数・選ばれた τ の人数・τ = 0 に固定した GF の中央値・条件付きの区間。次数の軸の表（同じパネル・同じ k で、0 次の本人 − 共有 0 次の中央値〔τ を他人で選ぶ〕・本人 hmm3 の得・2 段の残り〔ar3〕の 3 つを並べる。語は付けない）。

## D2 S: 合成の書き手

共通: 生成は第 2 の null と同じ m0（α = 0.03・K = 3）・形 CoAuthor（パネル 17 人 × 20 単位・共有だけの書き手 26 人 × 5 単位・単位の長さ 600〜700 記号）・当てはめは sens の `run_synth` の手順（全員の共通 4 構造・w を除く共通・書き手の当てはめ・τ 9 値・折り目なし）。SEED 2026111001（第 2 の null と同じ）。量は D3。

- N: 第 2 の null の陰性対照 15 本（`rep.g` = 0・種 0〜14・ファイル 00〜04・33〜42）。保存済み。
- W: 第 2 の null の dose の筋の g = 1e-2 と 3e-2 の各 10 本（種 0〜9・全員に植えた）。保存済み。
- I と P: 新しく作る。書き手 i の単位 u = 0 の D は、W の build がその書き手に引く D_w（同じ流れ・同じ順）。u ≥ 1 は、単位ごとに新しい D を `draw_D(m0, rng7)` で 1 つ引き（流れを固定するため、使わなくても引く）、一様乱数 v_{i,u} < ρ なら D_{i,u−1} を持ち越し、そうでなければ新しく引いたものを使う。単位の母数は `writer_model(m0, D_{i,u}, λ)`。I は ρ = 0、P は ρ = 0.9（同じ D が続く長さの期待値 10 単位）。ρ = 1 なら、同じ種の W と母数・長さ・系列がすべて一致する（P-STREAM で確かめる）。同じ種の W・I・P は長さと系列の一様乱数を共有し、違いは単位ごとの D の入れ替わりだけ。
- λ: 第 2 の null の `calibration.json`（SHA-256 下表）の K = 3 の値（g* = 1e-2 で 0.38665、3e-2 で 0.79546）。1 つの単位の母数の m0 からの離れ方は、W の 1 人の書き手と同じ分布になる（D の引き方と λ が同じ）。新しく較正しない。
- 乱数: D_w と長さは W と同じ `[SEED + 1, K, 形, 種]` の流れから W と同じ順で、u ≥ 1 の新しい D は `[SEED + 1, K, 形, 種, 7]`（rng7）、持ち越しの一様乱数は `[SEED + 1, K, 形, 種, 8]`、系列の一様乱数は `[SEED + 4, K, 形, 種]`（W と同じ流れ）。
- 複製の一覧: I・P × g* ∈ {1e-2, 3e-2} × 種 0〜9 = 40 本。番号は 400〜439（I・1e-2 が 400〜409、I・3e-2 が 410〜419、P・1e-2 が 420〜429、P・3e-2 が 430〜439）。第 2 の null の番号（0〜74・200〜211）と重ならない。
- 場所: HP Z2（JOBS 16）。1 本の時間は第 2 の null の実測（約 530 秒）から約 6 時間。最初の 1 本 × 40 が 24 時間を超えるなら、種を 9 から 5 へ削る（I・P・両段で同じ数だけ）。それでも超えるなら止めて研究者に聞く。

## D3 S の量

- 複製 r・k ∈ {5, 15}・書き手 w（パネル 17 人）ごとに、G3null_w = 本人 hmm3(τ を他人で選ぶ・`ml.select_other`) − w を除く共有 hmm3。複製の中央値 m_r（`inverted_cdf`）。
- 作り c・段 g*・k ごとに M = 複製の m_r の中央値、ν = M / 実データの得（k = 5 で 0.18814…、15 で 0.16493…）。N は段なし。
- 並べる量（補足だけ）: m_r の最小・最大、選ばれた τ の人数（τ = 0・∞ の人数を含む）、書き手の値の良い側の割合、増え方 (M − M_N) / g*（M_N は同じ k の N の M）、合成の訓練の記号の数の中央値（実データは k = 5 で 3,234・15 で 9,673）。

## D4 読み（結果を見る前に決める・区切りは言い方の区切り）

### 語（F は φ、S は ν。k ごと）

| 条件（上から最初に当たったもの） | F の語（英訳） | S の語（英訳） |
|---|---|---|
| 分母 ≤ 0 | not comparable | （起きない） |
| 比 ≥ 1/2 | at least half the per-person gain | at least half the real gain |
| 1/10 ≤ 比 < 1/2 | between a tenth and half of the per-person gain | between a tenth and half of the real gain |
| 0 < 比 < 1/10 | less than a tenth of the per-person gain | less than a tenth of the real gain |
| 比 = 0 | no gain (the choice returned the shared model) | no gain (the choice returned the shared model) |
| 比 < 0 | a loss against the shared model | a loss against the shared model |

- 2 つの k で語が同じならその語、違えば "the two cells disagreed"。
- S の読みは g* = 3e-2 の段で行う（1e-2 の段は補足に並べる）。N は段なし。
- 「半分以上」には上の区切りを置かない。本文では比の値（倍率）をそのまま書く（"comparable"・"real size" と書かない）。

### 本文の読みの文（機械で組み立てる）

- S: 「半分以上」の語を 2 つの k でとった作りの集合 A と、それ以外の集合 B（N・W・I・P のうち）から、"In these synthetic writers, a gain of at least half the real one arose with <A の名を並べる> but not with <B の名を並べる>." A が空なら "In these synthetic writers, no construction gave at least half the real gain."、B が空なら "In these synthetic writers, every construction, including the one without differences, gave at least half the real gain."。作りの英名: N "no differences"、W "stable differences between writers"、I "differences between sessions that do not persist"、P "differences between sessions that persist over about ten sessions"。
- F: 結果の文の語をそのまま使い、読みの文は足さない。

## D5 本文への持ち込み（英文で固定・<> は数を入れる所・k = 5 と 15 は「k = 5 / k = 15」の順）

数の書式: 得は 3 桁の小数（負は $-$0.012）、絶対値 0.001 未満は $a\times10^{-b}$（2 桁）、比は 2 桁の小数、人数は "<n> of 17 writers"。

### 結果に依らず変える所（研究者の選択・判断 2 の 3）

計算で確かめていない言い方を、結果を見る前に弱める。

- 貢献 (1) の "since the per-person \hmmthree{} itself loses to the own chain for every writer, the gain mostly measures how weak the same-structure shared model is" を "since the per-person \hmmthree{} itself loses to the own chain for every writer, the gain does not show per-person modelling (what it reflects is examined in Section~\ref{sec:res-source})" に替える。
- 考察の第 1 文の "is a product of that comparison" を "is not evidence for per-person modelling" に替える。
- 要旨の post hoc の一覧 "the second smoothing variant, these synthetic writers, wider candidate grids and a comparison of steps in unsmoothed symbols were added after seeing results" の "and a comparison of steps in unsmoothed symbols" を ", a comparison of steps in unsmoothed symbols and two checks of what the gain reflects" に替える。
- 限界の "the symmetric refit, its controls, the second null and the ratios to the smoothing effect came after seeing results" の "and the ratios to the smoothing effect" を ", the ratios to the smoothing effect and the checks of Section~\ref{sec:res-source}" に替える。限界の "Multilevel HMMs and second-order chains were not fitted, and local optima of EM were not separated from the effects reported" はそのまま（局所解はここで既に述べている）。

### 新しい小節（置き場は 1 か所）

- 節 4.6 の後に置く。見出し "Two post hoc checks of what the same-structure gain reflects"・label `sec:res-source`。
- 第 1 段落: 節 4.6 の最初の段落 "Two earlier checks bear on why the same-structure comparison is weak. …（\Sref{13}).)" を文を変えずに移す（窓の歩みの比べの第 8 版が固定した置き場〔要旨・貢献・考察・136・337 行〕の外）。
- 第 2 段落（定義と地位と留保・どの結果でも同じ文）:
  "We added two checks after seeing the results (post hoc); their conditions, reading rules and the sentences below were committed before their computation, and per-cell details are in \Sref{16}. First, we tilted the emissions of the shared \hmmthree{} toward the writer's own symbol frequencies (from training units, with $\tau$ chosen on other writers in the same way) without refitting it, and compared its gain over the same shared model with the per-person gain; both are differences against one shared model, but the tilted gain is not a part of the per-person gain, and frequencies differ between writers also through device, task, topic and closeness in time. Second, we built synthetic writers from one shared model (the generator of the second null, Section~\ref{sec:res-sens}) with no differences, with stable differences between writers, or with differences between sessions that persist over about ten sessions or do not persist, planted at $3\times10^{-2}$ nats per symbol, and measured the same per-person \hmmthree{} gain. These synthetic writers have no topics or devices, their generator smooths about 2.4 times as strongly as the real panel, and the planted sizes are a grid, not estimates of real differences."
- 第 3 段落（結果と読み）:
  - F の文: "The tilted shared model gained <GF_5> / <GF_15> nats per symbol over the shared \hmmthree{}, <φ_5> / <φ_15> times the per-person gain of 0.188 / 0.165 (ratio of medians over the same 17 writers): <F の型の英訳>."（F の型が "not comparable" のときは "The tilted shared model gained <GF_5> / <GF_15> nats per symbol over the shared \hmmthree{}; the ratio is not reported because the per-person gain was not positive."）
  - S の文: "The per-person \hmmthree{} gained <M_N5> / <M_N15> nats per symbol without differences, and at the planted size <M_W5> / <M_W15> with stable differences between writers, <M_P5> / <M_P15> with persisting and <M_I5> / <M_I15> with non-persisting differences between sessions (<ν_N5> / <ν_N15>, <ν_W5> / <ν_W15>, <ν_P5> / <ν_P15> and <ν_I5> / <ν_I15> times the real gain)."
  - S の読みの文（D4）。
- 結果に依る留保の句は本文に置かない（補足 S16 に置く: 区間・区切りをまたぐか・1e-2 の段の語・τ の人数）。
- 補足 S16（新しい節）: 題 "Sources of the same-structure gain: tilted frequencies and synthetic writers (post hoc)"。D1・D3 の量の全部の表・次数の軸の表・P-REPRO と P-G3 の照合・I と P の作り・予想と逸脱。

### 長さ

- 本文に足すのは新しい小節の第 2・第 3 段落だけ（第 1 段落は移すだけ）。2 つの段落の合計は 330 語以下（機械で数える・`texcount`）。超えたら、第 3 段落の数の括弧を S16 へ移す順（ν の括弧 → GF の値）で 330 語以下にする。本文の他の節は削らない。増えた語数は論文の枝の length-log に書く。

## D6 門（本計算の前・合成のデータだけ・Mac は偽の m0）

| 門 | 通る条件 |
|---|---|
| P-PIN | 読み込む tau-extend の `ml.py` 93a3935cef367f1702d2aa4d51715b428945be3dd29a1962aa7aaecaaf64701c・`hmm2.py` d71f4c206789b2dd33e2acc1569ac69a75006be2d33de227f7f094456a3966bc・`data.py` dd93d58b5f942e72a89c77023237eb22f9e6cfa5849aa4e318b74990f6d182e5・`hmm_b.py` f86cca1fd864a29998c94c8ca451f6b5d060113ce4538f10f6d3d6d02fffff8a・`manifest.py` 7ac76ebf0887703c65afb44066f395f8df5206395e1224870b5ef26570f1a86b、sens の `synth.py` 41c60dd5ec954f6d1bd526560c318f96847641533e31f3826f099fb443d64ee3・`run_synth.py` 103ad29bcae6eee2b7c95fa117906a7098399effe494203b00775b7f2d951f5f・`pinned.py` 02317ec7174be93aa60c18a022ba411d5652cc1f97aab7fd1c0408e254ab8006、第 2 の null の `null.py` 4eebee382e8dd53c429bb226222818a5a265ce495e8b5cb49c5ca3e0662b4803・`calibration.json` 011b5b350d9a5ea02c6b06d6130a494d17063bb8de79d6fef268cb85a44f1fb6・`m0_fit.json` c86493f05f913cde70ed7285c30db478f612fdf0eec6a504a3865a945b34390a・`summary.json` e62f95651e1abedbfc88f001b3e2dffa5e888843135af8cdd969436f4c7e4850、tau-extend の `summary.json` 46c60bc43ba405a59500e96d5a28b9d7234aadc19898e4d0bf9dd0d81ca0868a。保存済みの複製 35 本（N 15・W 20）の SHA-256 は `scripts/pins.json`（この版と同じコミット・SHA-256 0de612108f9f9905c923d03ab20fcca6c8549c78af0e6004dca738e7e38048ee）に全桁で置く |
| P-SAME | 保存済みの複製と新しい複製は、sens の `run_synth.run_rep` と同じ当てはめの関数（`ml.em_writer`・`ml.pool_starts`・`ml.fit_pool_excl`・`hmm2.base_prior`）を通る（P-PIN の SHA-256 と、新しい複製の駆動が `run_synth` の `fit_full`・`fit_excl`・`writer_job` を呼ぶことをコードで確かめる） |
| P-NULL | N・W の複製が条件どおり（g・種・植えた人数）で、主の量（2 段〔他人〕の本人 − 同じ構造の共通）の数え直しが第 2 の null の summary の `main.median` と 1e-12 以内で一致する |
| P-PERSIST | 偽の m0 で、ρ = 0 では書き手の中の隣の単位の D がすべて違い、ρ = 1 ではすべて同じ、ρ = 0.9 では 2,000 単位の持ち越しの割合が 0.9 ± 0.03。λ = 0 では単位の母数が m0 と完全に一致する |
| P-STREAM | 偽の m0 で、ρ = 1 で作った書き手の単位の母数・長さ・系列が、同じ種の sens の `build`（W の作り）とすべて一致する |
| P-TILT | 作った共有 hmm3 で、τ = ∞ の傾けた放出が元と完全に一致し、傾けた行の和が 1（1e-12）、r が 1 なら変わらない |
| P-CLOSED | K = 1 の当てはめが閉じた形（τ = 0 は 度数 + 0.5、τ > 0 は 度数 + 0.5 + τ · S̄0、共有は w 以外の評価に使わない単位）と 1e-10 以内で一致し、共有に w の単位が入っていない |
| P-SEL | τ の選びが w を入れず、同点で大きい τ（∞ を含む）を返す（作った例 3 つ） |
| P-G3 | 実データの summary から読む得が k = 5 で 0.1881・15 で 0.1649（4 桁）・n = 17（Mac）。HP Z2 では書き手ごとの値から数え直した中央値が summary と 1e-12 以内で一致する |
| P-READ | 語と型の作った例: 比 = 1/2・1/10 ちょうど、0 ちょうど、負、分母 ≤ 0、k で語が違う。読みの文の 3 つの場合（A 空・B 空・両方あり） |
| P-TEXT | 作った値で英文を組み立て、<> が残らず、数の書式どおり。第 2・第 3 段落の語数を数える関数が 330 語の規則を当てる |
| P-SMOKE | 偽の m0・小さな形（パネル 6 人 × 8 単位 × 200 記号）で、I と P の複製 1 本ずつと F の偽の実データの流れが最後まで走り、出力の鍵がそろう |

| 変異 | 赤になるべき門 |
|---|---|
| n1: τ の選びに w 自身を入れる | P-SEL |
| n2: 共有の 0 次に w の単位を入れる | P-CLOSED |
| n3: 傾きの分母を p̄ でなく一様にする | P-TILT |
| n4: ρ = 0.9 の持ち越しを ρ = 0.5 にする | P-PERSIST |
| n5: 新しい複製の系列の一様乱数の流れを変える | P-STREAM |
| n6: N に g > 0 の複製を 1 本混ぜる | P-NULL |
| n7: 区切りの比べを ≥ から > にする | P-READ |
| n8: 得を押下のある記号の行から読む | P-G3 |

- 変異は、名指しの門が赤になり、ほかに赤になる門が確かめた一覧と一致することを確かめる。

## D7 実行と出力

- Mac: 門（偽の m0）・変異・N と W の読み直しの試し。HP Z2: P-PIN → 入力の照合（tau-extend の manifest・SHA-256 e0163f1b48e94273a9d2e30fe6e6c76de642eae82311a6ca7c125896a3d74406）→ F（P-REPRO・P-G3 を含む）→ I と P の 40 本 → 集計 → 読み → provenance。
- `run.sh` 1 本で回し、途中から再開できる（複製は 1 本ずつ書き、再開のときは種・コードの SHA-256 を照らす）。
- 出力（`results/`）: `selftest.json`・`mutations/`・`input_manifest_check.json`・`replicates/`（I と P・合成の値）・`summary.json`（集計だけ）・`readings.json`（語・型・組み立てた英文・語数）・`tables.md`（summary から作る）・`provenance.json`（git の HEAD・未コミットの変更・スクリプトと読み込んだコードと入力の SHA-256・Python と numpy の版・機械・run_id）。

## 計算の前に決めたことから外れるときの扱い

- 止めて研究者に聞き、notes に逸脱として書く。結果を見た後の変更は、何を見た後かを書き、新しい版として凍結し直す。
- 結果を見た後に気づいたことは、notes に「条件で決めていなかった所見」として分けて書く。
