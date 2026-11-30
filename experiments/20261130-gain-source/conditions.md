# 得 0.19 の出どころを確かめる計算の条件（コードと計算の前にコミットする・2026-11-30・第 3 版）

作業記録は `.steering/20261130-gse-paper3-gain-source/`（判断 1〜3）。論文 3 の判断 8 の 2。第 1 版（2deccb67）・第 2 版（1dbe1f4e）は attack-me prereg round 1・2（どちらも R1〜R3 と Codex が major）を受け、研究者の選択（判断 2・3）でこの第 3 版に書き直した。どの計算も結果を見た後に足すもの（post hoc）で、本文にそう書く。

得 = CoAuthor の 15-session パネル（17 人）で、本人の 3 状態 HMM（τ を他人で選ぶ）− w を除く共有の 3 状態 HMM の評価の対数尤度（1 記号あたり）の書き手の中央値。k = 5 で 0.18814…・k = 15 で 0.16493…（tau-extend の summary）。

## 問い

論文 3 の本文は、得の大半を「同じ構造の共有モデルが弱いこと」の産物と読んでいる。本人 hmm3 が共有 hmm3 に何で勝つかは確かめていない。この試験は 2 つを問う。

- (F) 頻度: 共有 hmm3 の放出を、書き手の記号の頻度に周辺が一致するように傾けただけのモデルは、同じ共有 hmm3 に対して、本人 hmm3 の得と比べてどれだけの大きさの得を出すか。基準の共有モデルが同じなので、2 つの得は同じ物差しで並ぶ。
- (S) 合成: 1 つの共有の生成（第 2 の null の m0）から作った合成の書き手で、違いを植えると、同じ手順の得は違いの無いときからどれだけ増えるか（植えた大きさの何倍か）。違いの種類で増え方が違うか。作りは 4 つ:
  - N: 違いが無い（第 2 の null の陰性対照・保存済み）
  - W: 書き手ごとの安定な違い（第 2 の null の dose の筋・保存済み）
  - P: セッションごとの違いで、約 10 セッション持ち越す（新しく作る。訓練と評価の単位の近さ）
  - I: セッションごとの違いで、持ち越さない（新しく作る）
- この生成で植えられる違いの大きさには上限がある（λ = 1 で 1 記号あたり約 0.057 nats・第 2 の null の calibration.json の g_hi）。読む段の 3e-2 は実データの得の約 0.16〜0.18 倍で、植えた違いだけで実データの得の大きさに届くことは作りの上で起きにくい。だから S は「実データの大きさに届くか」ではなく「植えた違いを手順が何倍に映すか」と「違いの種類で映り方が違うか」を問う。

## 予想（計算の前に書く・読みには使わない）

- N: 得はほぼ 0 か小さな正。正に寄せうる経路は、hmm3 が ar の生成に対して仕様が外れていること（本人の当てはめが外れの一部を埋めうる）と、共有 hmm3 の EM の局所解（開始点 10 個）。τ に ∞（共有そのもの）があるので、選びが共有を返せば 0 ちょうどになる。
- 増え方: W と P は植えた大きさの 1 倍を超え（構造の誤りが違いを大きく映す）、P は W に近い。I は W・P より小さい。
- F: 予想を置かない（作った人が、どちらに転ぶかを決められなかった）。
- 予想を書いた人は第 2 の null の notes（所見 1〜4: 平滑の行き過ぎ・τ が上の端に集まること・植えた差が主の量を下げうること）を読んでいた。複製の hmm3 の行は、集計も目視もしていない（鍵の名・種・g・植えた人数だけを見た）。第 2 の null の summary.json と tables.md に「hmm3」の文字列は 0 件。
- 予想が外れたときは、補足 S16 の「予想と逸脱」に、予想・結果・外れた向きを 1 行ずつ書く（理由は書かない）。

## 読まないこと

- 合成の結果を、実データの書き手やセッションの違いの大きさの推定として読まない。植えた大きさ（1e-2・3e-2 nats）は感度の格子で、実データの値ではない。
- 合成はどれも 1 つの生成（実データの全員の共通 ar3 を基の倍率 0.03 で当てた m0・平滑の効き方が実データの約 2.4 倍・打鍵の窓を作らず記号を直接生成する・話題と端末が無い）から作る。結果は「この生成とこの手順で」に限る。
- 傾けた共有モデルの得（F）は、本人 hmm3 の得の分解ではない。言えるのは、同じ共有モデルに対する 2 つの得の大きさの比べだけ。頻度の違いは、人・端末・課題・話題・時間の近さのどれからも来うる。補足 S14 の頻度だけの基準（順位の比べ・記述）とは問いが違う（S14 は順位、F は予測の得）。
- 区間は、値を固定した書き手のブートストラップで、共有の当てはめと τ の選びの揺れを含まない条件付きの記述。読みの語には使わない（補足に並べるだけ）。
- 共有 hmm3 の EM の局所解（開始点 10 個）の影響は分けない。論文の限界の既存の文で述べる。
- 書き手が安定に違うかの答え（論文 3 の未決の問い）の根拠にしない。EM の状態に名前を付けない。検定と意味のある差の閾値を置かない（区切りは言い方の区切り）。

## D0 データの扱い（data-privacy）

- F は実データ（CoAuthor の観測）を HP Z2 で読む。書き手ごとの値・共有モデルの母数は repo の外（`$DATA_DIR/landscape/gain_source_writer_values.json`）にだけ置き、repo には集計（中央値・四分位・良い側の割合・区間・選ばれた τ の人数）だけ。6 人未満の集計は伏せる。
- S の合成の m0 は第 2 の null と同じ npz（HP Z2 の `$DATA_DIR/landscape/null_from_shared_m0.npz`・SHA-256 a4fbe2d6ca127547c451e2887ea271d3f48277b3cf51990a1cd6d3eb14761fb4・α = 0.03 の鍵）。値は開かない・repo に書かない。合成の書き手ごとの値は repo に置いてよい（実データではない）。
- 外部の LLM（Codex を含む）に送るのは、この条件・コードの diff・集計値・原稿の tex だけ。

## D1 F: 周辺を合わせて傾けた共有 hmm3（HP Z2・実データ）

- 共有 hmm3（w を除く共通）: tau-extend と同じ手順で当て直す。全員の共通 = `ml.fit_pool_full(dict(ds="coauthor", si=0, seed=2026110401))`、w を除く共通 = `ml.fit_pool_excl(dict(ds="coauthor", w=w, start=全員の共通))`。読み込みは `ml.load("coauthor", 経路, 2026110401)`。
- 再現の門（P-REPRO）: 当て直した共有 hmm3 の評価の値が、tau-extend の本計算の書き手ごとの値（HP Z2 の `$DATA_DIR/landscape/timeseries_tau_extend_writer_values.coauthor.json` の `em.pool.hmm3[0]`）と、17 人とも相対 1e-9 以内で一致する。外れれば F を止める。
- 共有 hmm3 の記号の周辺 m̄: 共有 hmm3 の状態の事前の分布を、書き手の訓練の系列の長さの中央値 L_w にわたって平均した q = (1/L_w) Σ_{t<L_w} π A^t（π・A は共有 hmm3 のもの）と、m̄(s) = Σ_k q_k B_k(s)。
- 本人の目標の頻度: p_w^τ(s) = (n_w(s) + 0.5 + τ · m̄(s)) / (N_w + 13 + τ)。n_w は訓練の k 単位の記号 s の数、N_w はその合計（基の擬似度数 0.5 は主の解析の放出と同じ）。τ → ∞ で p_w^τ → m̄。
- 傾け: π・A は共有 hmm3 のまま、各状態の放出を B'_k(s) = B_k(s) v(s) / Σ_s' B_k(s') v(s') にする。共通の記号の重み v は、傾けたモデルの周辺 Σ_k q_k B'_k(s) が p_w^τ(s) に一致するように反復で解く（v ← v · p_w^τ / 周辺・初めは v = 1・止めるのは全記号で |周辺 − p_w^τ| < 1e-10 か 10,000 回。10,000 回で届かなければ、その書き手・τ を「解けない」とし、門で数える）。τ = ∞ は共有 hmm3 そのもの（v = 1・得 0）。当てはめ（EM）はしない。
- τ の格子: 主の解析と同じ 0・100・1,000・10,000・30,000・100,000・300,000・1,000,000 と ∞。τ は他人で選ぶ（`ml.select_other`・候補の並べは ∞ から 0 へ大きい順・同点は先の大きい τ）。
- 評価: 主の解析と同じ評価の単位（最後の 5 セッション）・同じ量（`ml.Eval.ll` の全記号）。
- 量: GF_w = 傾けた共有 hmm3(τ を他人で選んだもの) − 共有 hmm3、G3_w = 本人 hmm3(τ を他人で選んだもの) − 共有 hmm3（tau-extend の書き手ごとの値から `ml.select_other` で数え直し、中央値が summary の 0.18814…・0.16493… と 1e-12 以内で一致することを確かめる・P-G3）。
- 主の量（k ごと）: φ = 中央値_w GF_w / 中央値_w G3_w。本文に添える量: 書き手ごとの差 G3_w − GF_w の中央値と、G3_w > GF_w の人数。
- 並べる量（読みに使わない・補足だけ）: GF の四分位・良い側の割合・GF_w ≥ G3_w / 2 の人数・選ばれた τ の人数・τ = 0 に固定した GF の中央値・解けなかった書き手と τ の数・条件付きの区間。次数の軸の表（同じパネル・同じ k で、0 次の本人 − 共有 0 次〔状態 1 つの HMM・基 0.5・τ を他人で選ぶ〕の中央値・本人 hmm3 の得・2 段の残り〔ar3〕の 3 つ。語は付けない）。

## D2 S: 合成の書き手

共通: 生成は第 2 の null と同じ m0（α = 0.03・K = 3）・形 CoAuthor（パネル 17 人 × 20 単位・共有だけの書き手 26 人 × 5 単位・単位の長さ 600〜700 記号）・当てはめは sens の `run_synth` の手順（全員の共通 4 構造・w を除く共通・書き手の当てはめ・τ 9 値・折り目なし）。SEED 2026111001（第 2 の null と同じ）。量は D3。

- N: 第 2 の null の陰性対照 15 本（`rep.g` = 0・種 0〜14・ファイル 00〜04・33〜42）。保存済み。
- W: 第 2 の null の dose の筋の g = 1e-2 と 3e-2 の各 10 本（種 0〜9・全員に植えた）。保存済み。
- P と I: 新しく作る。全 43 人（パネル 17 人と共有だけの 26 人）について、書き手 i = 0..42 を外側、単位 u を内側に回す。単位 u = 0 の D は、W の build がその書き手に引く D_w（同じ流れ `[SEED + 1, K, 形, 種]`・同じ順〔D_w → 長さ〕）。単位 u ≥ 1 では、まず rng7 `[SEED + 1, K, 形, 種, 7]` から `draw_D(m0, rng7)` で D を 1 つ引き（使わなくても引く）、次に rng8 `[SEED + 1, K, 形, 種, 8]` から一様乱数 v を 1 つ引き、v < ρ なら前の単位の D を持ち越し、そうでなければ引いた D を使う。単位の母数は `writer_model(m0, D_{i,u}, λ)`、系列の一様乱数は `[SEED + 4, K, 形, 種]`（W と同じ流れ・同じ順）。P は ρ = 0.9（同じ D が続く長さの期待値 10 単位）、I は ρ = 0。ρ = 1 なら、同じ種の W と母数・長さ・系列がすべて一致する（P-STREAM）。
- λ: 第 2 の null の `calibration.json` の K = 3 の値（g* = 1e-2 で 0.38665、3e-2 で 0.79546）。1 つの単位の母数の m0 からの離れ方は、W の 1 人の書き手と同じ分布になる（D の引き方と λ が同じ）。新しく較正しない。
- 当てはめの乱数: 同じ種・同じ段の W の複製の番号を当てはめに渡す（sens の `run_synth` は全員の共通の開始点に `[SEED + 11, 番号, 構造]`、書き手の当てはめに `[SEED + 10, 番号, w]` を使う）。これで同じ種・同じ段の W・P・I は、長さ・系列の一様乱数・当てはめの乱数を共有し、違いは単位ごとの D の入れ替わりだけになる。複製の保存の名は 400〜439（P・1e-2 が 400〜409、P・3e-2 が 410〜419、I・1e-2 が 420〜429、I・3e-2 が 430〜439）で、当てはめに渡す番号とは別。
- `writer_job` の `model`（g の計算だけに使う・D3 の量には使わない）: P と I では、評価の最初の単位の母数を渡す。
- 再現の門（P-REPRO-W・HP Z2）: 新しい駆動で ρ = 1・g* = 3e-2・種 0 を 1 本回し、保存済みの W の同じ複製の書き手ごとの値（`pool`・`k` の全部）と 1e-12 以内で一致する。外れれば S の新しい複製を回さない。
- 場所: HP Z2（JOBS 16）。1 本の時間は第 2 の null の実測（約 530 秒）から、40 本と門の 1 本で約 6 時間。最初の 1 本 × 40 が 24 時間を超えるなら、種 0〜4 の 5 個にし（P・I・両段で同じ）、W と N も同じ種 0〜4（N は種 0〜4）で M を数え直して読む。それでも超えるなら止めて研究者に聞く。

## D3 S の量

- 複製 r・k ∈ {5, 15}・書き手 w（パネル 17 人）ごとに、G3null_w = 本人 hmm3(τ を他人で選ぶ・`ml.select_other`) − w を除く共有 hmm3。複製の中央値 m_r（`inverted_cdf`）。
- 作り c・段 g*・k ごとに M_c = 複製の m_r の中央値。N は段なし（M_N）。
- 主の量（k ごと・g* = 3e-2）: 増え方 A_c = (M_c − M_N) / g*（c = W・P・I）と、作りの間の比 R_P = A_P / A_W・R_I = A_I / A_W（A_W > 0 のときだけ）。
- 並べる量（補足だけ）: g* = 1e-2 の段の A_c と比、m_r の最小・最大、選ばれた τ の人数（τ = 0・∞ の人数を含む）、書き手の値の良い側の割合、実データとの比 ν_c = M_c / 実データの得（N を含む）、作りごとの「hmm3 の得 / 2 段の残り」の比の中央値（実データは 2 段〔他人〕の残り 5.531×10^-4・4.136×10^-4 に対して 0.188 / 5.531×10^-4 ≈ 340 と 0.165 / 4.136×10^-4 ≈ 400）、M_c(k = 15) / M_c(k = 5)（実データは 0.877）、合成の訓練の記号の数の中央値（実データは k = 5 で 3,234・15 で 9,673）。

## D4 読み（結果を見る前に決める・区切りは言い方の区切り）

### 増え方の語（A_c・k ごと）

| 条件（上から最初に当たったもの） | 語（英訳） |
|---|---|
| A ≥ 3 | at least three times the planted size |
| 1 ≤ A < 3 | one to three times the planted size |
| 0 < A < 1 | less than the planted size |
| A ≤ 0 | no rise over writers without differences |

### 作りの間の比の語（R_P・R_I・k ごと）

| 条件 | 語（英訳） |
|---|---|
| A_W ≤ 0 | not comparable |
| R ≥ 1/2 | at least half the rise with stable differences between writers |
| R < 1/2 | less than half the rise with stable differences between writers |

### F の語（φ・k ごと）

| 条件（上から最初に当たったもの） | 語（英訳） |
|---|---|
| 中央値_w G3_w ≤ 0 | not comparable |
| φ ≥ 1/2 | a gain at least half as large as the per-person gain |
| 1/10 ≤ φ < 1/2 | a gain between a tenth and half as large as the per-person gain |
| 0 < φ < 1/10 | a gain less than a tenth as large as the per-person gain |
| φ = 0 | a zero median gain |
| φ < 0 | a median loss against the shared model |

### 2 つの k の合わせ方（どの語でも同じ）

- 2 つの k で語が同じならその語、違えば "<k = 5 の語> at k = 5 and <k = 15 の語> at k = 15"（片方の k だけ当たった語を、当たらなかった側に入れない）。

## D5 本文への持ち込み（英文で固定・<> は数を入れる所・k = 5 と 15 は「k = 5 / k = 15」の順）

数の書式: 得と M は 3 桁の小数（負は $-$0.012）、絶対値 0.001 未満は $a\times10^{-b}$（2 桁）、比と倍率は 2 桁の小数（負は $-$）、人数は "<n> of 17 writers"。

### 結果に依らず変える所（判断 2 の 3・判断 3 の 4）

- 貢献 (1) の "since the per-person \hmmthree{} itself loses to the own chain for every writer, the gain mostly measures how weak the same-structure shared model is" を "since the per-person \hmmthree{} itself loses to the own chain for every writer, the gain shows that the shared \hmmthree{} is weak, not that per-person modelling of sequence structure is needed (two post hoc checks of its size are in Section~\ref{sec:res-source})" に替える。
- 考察の第 1 文の "most of the per-person gain that a same-structure comparison shows is a product of that comparison" を "the per-person gain that a same-structure comparison shows is not evidence for per-person modelling of sequence structure" に替える。
- 節 3.5 の "four additions we mark \emph{post hoc} where they are reported: the symmetric refit (Section~\ref{sec:checks-method}), including its reading as the comparison bearing on a designer's decision, its controls, the second null (Section~\ref{sec:sens-method}) and the score without first symbols" の "Six changes" と "four additions" を "Seven changes"・"five additions" にし、"and the score without first symbols" を ", the score without first symbols and the checks of Section~\ref{sec:res-source}" に替える。
- 限界の "the symmetric refit, its controls, the second null and the ratios to the smoothing effect came after seeing results" の "and the ratios to the smoothing effect" を ", the ratios to the smoothing effect and the checks of Section~\ref{sec:res-source}" に替える。
- 要旨: 窓の歩みの比べ（第 7 版）が固定した post hoc の一覧の文は変えない。その文の直後に "Two checks of the size of the same-structure gain were also added after seeing results." を足す。

### 新しい小節（置き場は 1 か所）

- 節 4.6 の後に置く。見出し "Two post hoc checks of the size of the same-structure gain"・label `sec:res-source`。
- 第 1 段落: 節 4.6 の最初の段落（"Two earlier checks bear on why the same-structure comparison is weak." で始まり "(\Sref{13})." で終わる段落）を、最初の文だけ "Two earlier checks bear on the same-structure gain." に替えて移す（第 7・8 版が固定した置き場〔要旨・貢献・考察・136・337 行〕の外）。
- 第 2 段落（定義と地位と留保・どの結果でも同じ文）:
  "We added two checks after seeing the results (post hoc); their conditions, reading rules and the sentences below were committed before their computation, and per-cell details are in \Sref{16}. First, we tilted the emissions of the shared \hmmthree{}, without refitting it, so that its symbol frequencies match the writer's own (from training units, shrunk toward the shared model's frequencies with $\tau$ chosen on other writers in the same way), and compared its gain over the same shared model with the per-person gain; the tilted gain is not a part of the per-person gain, and frequencies differ between writers also through device, task, topic and closeness in time. Second, we built synthetic writers from one shared model (the generator of the second null, Section~\ref{sec:res-sens}), either without differences or with differences of $3\times10^{-2}$ nats per symbol in each session's generator that are stable for a writer, persist over about ten sessions, or do not persist, and asked how much the same per-person \hmmthree{} gain rises with the planted difference. This generator cannot plant differences above about 0.06 nats per symbol, so the planted difference alone could not reach the real gain; these synthetic writers have no topics or devices, the generator smooths about 2.4 times as strongly as the real panel, and the planted sizes are a grid, not estimates of real differences."
- 第 3 段落（結果）:
  - F の文: "The tilted shared model gained <GF_5> / <GF_15> nats per symbol over the shared \hmmthree{}, <φ_5> / <φ_15> times the per-person gain of 0.188 / 0.165 (ratio of medians over the same 17 writers; the per-person gain exceeded the tilted one by a median of <D_5> / <D_15>, for <n_5> and <n_15> of 17 writers): <F の語>."（"not comparable" のときは "The tilted shared model gained <GF_5> / <GF_15> nats per symbol over the shared \hmmthree{}; the ratio is not reported because the per-person gain was not positive."）
  - S の文: "Without differences the per-person \hmmthree{} gained <M_N5> / <M_N15> nats per symbol over its shared model. Planting the difference raised this gain by <A_W5> / <A_W15> times the planted size with stable differences between writers (<W の語>), <A_P5> / <A_P15> with persisting (<P の語>) and <A_I5> / <A_I15> with non-persisting differences between sessions (<I の語>); relative to stable differences, the rise was <P の比の語> with persisting and <I の比の語> with non-persisting session differences."（A_W ≤ 0 のときは最後の "; relative to …" の句を "; the rise with stable differences was not positive, so the constructions are not compared." に替える）
- 門で止まったとき: F が止まれば、第 2 段落の "First, …" の文と第 3 段落の F の文を消し、第 3 段落の頭に "The frequency check stopped at its reproduction gate (\Sref{16})." を置く。S の新しい複製が止まれば、第 2 段落の "Second, …" 以下と第 3 段落の S の文を消し、"The synthetic check stopped at its reproduction gate (\Sref{16})." を置く。両方止まれば、第 2・第 3 段落を "Two checks of the size of the same-structure gain were planned after seeing the results but stopped at their reproduction gates (\Sref{16})." の 1 文にする。貢献 (1) の括弧は、両方止まったときだけ "(two post hoc checks did not run; Section~\ref{sec:res-source})" に替える。要旨に足す文は、両方止まれば足さない。
- 結果に依る留保の句は本文に置かない（補足 S16 に置く: 区間・g* = 1e-2 の段・τ の人数・ν・得 / 残りの比・M(15)/M(5)・予想と逸脱）。
- 補足 S16（新しい節）: 題 "Sizes of the same-structure gain: tilted frequencies and synthetic writers (post hoc)"。D1・D3 の量の全部の表・次数の軸の表・P-REPRO・P-REPRO-W・P-G3 の照合・P と I の作り・予想と逸脱。

### 長さ

- 本文に足すのは新しい小節の第 2・第 3 段落と要旨の 1 文だけ（第 1 段落は移すだけ）。第 2・第 3 段落の合計は 360 語以下（機械で数える・`texcount`）。超えたら、第 3 段落の括弧を S16 へ移す順（F の文の括弧 → S の文の各語の括弧）で 360 語以下にする。それでも超えたら止めて研究者に聞き、逸脱として書く。本文の他の節は削らない。増えた語数は論文の枝の length-log に書く。
- 結果を見た後に条件を凍結し直した場合は、旧版の条件で出た語と文を S16 に並べる。

## D6 門

本計算の前に Mac で偽の m0・作った実データの代わりで回す門（合成のデータだけ）と、HP Z2 で実データ・本物の m0 で回す門（P-REPRO・P-REPRO-W・P-G3 の HP Z2 の部分）に分かれる。

| 門 | 通る条件 |
|---|---|
| P-PIN | 読み込む tau-extend の `ml.py` 93a3935cef367f1702d2aa4d51715b428945be3dd29a1962aa7aaecaaf64701c・`hmm2.py` d71f4c206789b2dd33e2acc1569ac69a75006be2d33de227f7f094456a3966bc・`data.py` dd93d58b5f942e72a89c77023237eb22f9e6cfa5849aa4e318b74990f6d182e5・`hmm_b.py` f86cca1fd864a29998c94c8ca451f6b5d060113ce4538f10f6d3d6d02fffff8a・`manifest.py` 7ac76ebf0887703c65afb44066f395f8df5206395e1224870b5ef26570f1a86b、sens の `synth.py` 41c60dd5ec954f6d1bd526560c318f96847641533e31f3826f099fb443d64ee3・`run_synth.py` 103ad29bcae6eee2b7c95fa117906a7098399effe494203b00775b7f2d951f5f・`pinned.py` 02317ec7174be93aa60c18a022ba411d5652cc1f97aab7fd1c0408e254ab8006、第 2 の null の `null.py` 4eebee382e8dd53c429bb226222818a5a265ce495e8b5cb49c5ca3e0662b4803・`calibration.json` 011b5b350d9a5ea02c6b06d6130a494d17063bb8de79d6fef268cb85a44f1fb6・`m0_fit.json` c86493f05f913cde70ed7285c30db478f612fdf0eec6a504a3865a945b34390a・`summary.json` e62f95651e1abedbfc88f001b3e2dffa5e888843135af8cdd969436f4c7e4850、tau-extend の `summary.json` 46c60bc43ba405a59500e96d5a28b9d7234aadc19898e4d0bf9dd0d81ca0868a。保存済みの複製 35 本（N 15・W 20）は `scripts/pins.json`（SHA-256 0de612108f9f9905c923d03ab20fcca6c8549c78af0e6004dca738e7e38048ee）に全桁 |
| P-SAME | 新しい複製の駆動が、sens の `run_synth` の `fit_full`・`fit_excl`・`writer_job` を、W の番号を渡して呼ぶ（コードで確かめる） |
| P-NULL | N・W の複製が条件どおり（g・種・植えた人数）で、主の量（2 段〔他人〕の本人 − 同じ構造の共通）の数え直しが第 2 の null の summary の `main.median` と 1e-12 以内で一致する |
| P-PERSIST | 偽の m0 で、ρ = 0 では書き手の中の隣の単位の D がすべて違い、ρ = 1 ではすべて同じ、ρ = 0.9 では 2,000 単位の持ち越しの割合が 0.9 ± 0.03。λ = 0 では単位の母数が m0 と完全に一致する。ρ = 0 で書き手 0 の単位 1 の D が rng7 の最初の D と一致し、書き手 1 の単位 1 の D が rng7 の (書き手 0 の単位の数) 番目の D と一致する（引く順） |
| P-STREAM | 偽の m0・小さな形で、ρ = 1 で作った全書き手の単位の母数・長さ・系列が、同じ種の sens の `build`（W の作り）とすべて一致する |
| P-REPRO-W | （HP Z2）D2 のとおり |
| P-TILT | 作った共有 hmm3（状態ごとに違う放出・非一様な m̄）で、(i) 有限の τ の傾けたモデルの周辺が p_w^τ に 1e-10 以内で一致、(ii) 傾けた放出と評価の値が、別に書いた素朴な計算（重みの反復をループで書いたもの・評価を前向きのループで書いたもの）と 1e-10 以内で一致、(iii) τ = ∞ は元と完全に一致、(iv) τ = 10^9 の傾けた放出と元の差が 1e-6 以内（大きな有限の τ と ∞ がつながる）、(v) 行の和が 1（1e-12） |
| P-CLOSED | 0 次の当てはめ（次数の軸の表）が閉じた形と 1e-10 以内で一致し、共有に w の単位が入っていない |
| P-SEL | τ の選びが w を入れず、同点で大きい τ（∞ を含む）を返す（作った例 3 つ） |
| P-G3 | 実データの summary から読む得が k = 5 で 0.1881・15 で 0.1649（4 桁）・n = 17（Mac）。HP Z2 では書き手ごとの値から数え直した中央値が summary と 1e-12 以内で一致する |
| P-READ | 語の作った例: 各表の区切りちょうど（A = 3・1・0、R = 1/2、φ = 1/2・1/10・0）、負、分母 ≤ 0、2 つの k で語が違う（両方の語が残る） |
| P-TEXT | 作った値で英文を組み立て、<> が残らず、数の書式どおり。門で止まった 3 つの場合の文。第 2・第 3 段落の語数を数える関数が 360 語の規則を当てる |
| P-SMOKE | 偽の m0・小さな形（パネル 6 人 × 8 単位 × 200 記号）で、P と I の複製 1 本ずつと F の偽の実データの流れが最後まで走り、出力の鍵がそろう |

| 変異 | 赤になるべき門 |
|---|---|
| n1: τ の選びに w 自身を入れる | P-SEL |
| n2: 共有の 0 次に w の単位を入れる | P-CLOSED |
| n3: 傾けの反復を 1 回で止める（周辺が合わない） | P-TILT |
| n4: ρ = 0.9 の持ち越しを ρ = 0.5 にする | P-PERSIST |
| n5: 新しい複製の系列の一様乱数の流れを変える | P-STREAM |
| n6: N に g > 0 の複製を 1 本混ぜる | P-NULL |
| n7: 区切りの比べを ≥ から > にする | P-READ |
| n8: 得を押下のある記号の行から読む | P-G3 |
| n9: 新しい複製の当てはめに保存の名（400〜）を渡す | P-SAME |
| n10: rng7 の引く順を単位を外側にする | P-PERSIST |

- 変異は、名指しの門が赤になり、ほかに赤になる門が確かめた一覧と一致することを確かめる。

## D7 実行と出力

- Mac: 門（偽の m0）・変異・N と W の読み直しの試し。HP Z2: P-PIN → 入力の照合（tau-extend の manifest・SHA-256 e0163f1b48e94273a9d2e30fe6e6c76de642eae82311a6ca7c125896a3d74406）→ F（P-REPRO・P-G3 を含む）→ P-REPRO-W → P と I の 40 本 → 集計 → 読み → provenance。
- `run.sh` 1 本で回し、途中から再開できる（複製は 1 本ずつ書き、再開のときは種・コードの SHA-256 を照らす）。
- 出力（`results/`）: `selftest.json`・`mutations/`・`input_manifest_check.json`・`replicates/`（P と I・合成の値）・`summary.json`（集計だけ）・`readings.json`（語・組み立てた英文・語数）・`tables.md`（summary から作る）・`provenance.json`（git の HEAD・未コミットの変更・スクリプトと読み込んだコードと入力の SHA-256・Python と numpy の版・機械・run_id）。

## 計算の前に決めたことから外れるときの扱い

- 止めて研究者に聞き、notes に逸脱として書く。結果を見た後の変更は、何を見た後かを書き、新しい版として凍結し直す。
- 結果を見た後に気づいたことは、notes に「条件で決めていなかった所見」として分けて書く。
