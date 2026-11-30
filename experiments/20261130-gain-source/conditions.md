# 得 0.19 の出どころを確かめる 2 つの計算の条件（コードと計算の前にコミットする・2026-11-30・第 1 版）

作業記録は `.steering/20261130-gse-paper3-gain-source/`。論文 3 の判断 8 の 2（`.steering/20261125-paper3-next-venue/decisions.md`・枝 `docs/gse-paper3-per-person-learning`）。論文 3 の attack-me revision-integrated round 2 で、査読者の 2 人が「得（本人 hmm3 − 共有 hmm3、CoAuthor の 15-session パネルで k = 5 に 0.188・k = 15 に 0.165）が何を測っているかは特定されていない」と見て、それぞれ次の計算を案として出した。研究者は両方を足すと決めた。どちらも結果を見た後に足す計算（post hoc）であり、本文にそう書く。

- (R1) 0 次の差: 書き手ごとの記号の頻度（周辺分布）だけのモデルで、本人と共有の差を取り、hmm3 の得の横に並べる。
- (R3) 差を植えない合成での hmm3 の得: 第 2 の null（`experiments/20261113-null-from-shared/`）の陰性対照（書き手の差を植えていない 15 複製）で、本人 hmm3 − 共有 hmm3 を測る。

SEED は `SEED`（2026110401・tau-extend と同じ。データの読み込みに渡す。この試験で乱数を引くのは区間のブートストラップだけ）。

## 問い

論文 3 の本文は、得の大半を「同じ構造の共有モデルが弱いこと」の産物と読む（main.tex の貢献 (1) "the gain mostly measures how weak the same-structure shared model is"・考察の第 1 文 "most of the per-person gain that a same-structure comparison shows is a product of that comparison"）。根拠は、本人 hmm3 が本人の 1 次の連鎖に全員で負けること（節 4.2）と、より強い共有の構造を他人で選ぶと差が 30 倍以上小さくなること（節 4.3）。ただし、本人 hmm3 が共有 hmm3 に何で勝つかは確かめていない。

- (R1) 本人の当てはめが、書き手ごとの記号の頻度を合わせるだけで、hmm3 の得と同じ程度の得を出すか。
- (R3) 書き手の差が無い（全員が同じ生成から作られた）合成の書き手でも、同じ比べが 0.19 規模の得を出すか。出るなら、得は比べ（構造の誤り）だけから生じうる。出ないなら、実データの得には、合成に無いもの（書き手の差・訓練と評価の単位の近さ〔人・時間・話題〕）が要り、それを構造の誤りが増幅していると読める（どれかは分けない）。

## 読まないこと

- R1 の得は hmm3 の得の一部ではない。2 つは別の共有モデルとの差であり、足し引きで分解しない。比べるのは 2 つの中央値の大きさだけ（「割合」「寄与」「説明する」と書かない）。
- R1 の頻度の差を、人に固有の打鍵の差とは読まない。記号の頻度は、端末・課題・話題・時間の近さでも書き手ごとに違う。
- R3 の合成の結果を、実データの書き手の差の大きさの推定として読まない。第 2 の null は 1 つの作り（実データの全員の共通 ar3 を基の倍率 0.03 で当てた母数から、記号を直接生成する。打鍵の窓を作らず、話題・端末・セッション間の移ろいが無い）で、平滑の効き方が実データの約 2.4 倍（論文 3 の節 4.5・補足 S10）。
- どちらの結果も、書き手が安定に違うかの答え（論文 3 の未決の問い）の根拠にしない。EM の状態に名前を付けない。検定と意味のある差の閾値を置かない（下の区切りは言い方の区切り）。

## D0 データの扱い（data-privacy）

- R1 は実データ（CoAuthor の観測 `$DATA_DIR/landscape/coauthor_work_obs`）を読む。書き手ごとの値は repo の外（`$DATA_DIR/landscape/gain_source_r1_writer_values.json`）にだけ置き、repo には集計（中央値・四分位・良い側の割合・区間・選ばれた τ の人数）だけを置く。人数が 6 未満の集計は伏せる（tau-extend の N_MIN と同じ）。
- R3 は合成の書き手の値だけを読む（第 2 の null の複製の出力・repo の中）。実データの値は読まない。
- 外部の LLM（Codex を含む）に送るのは、この条件・コードの diff・集計値・原稿の tex だけ。書き手ごとの実データの値・打鍵の中身・記号の系列は送らない。

## D1 R1: 0 次のモデル

- 0 次のモデル = 状態が 1 つの HMM（tau-extend の `hmm2` の kind = "hmm"・K = 1）。π と A は 1 に決まり、放出 B（26 記号）だけが母数になる。各記号の 1 歩先の予測は B そのもの（前の記号を見ない）。系列の頭の記号も B で採点し、数える（主の解析と同じ）。
- 平滑: 主の解析と同じ基の擬似度数（`hmm2.BASE`・B の各セルに 0.5）。本人の当てはめの事前分布も主の解析と同じ `hmm2.make_prior("hmm", 1, τ, S̄)`（c = 基 + τ · S̄）。
- 共有の 0 次 = w を除く共通: 全書き手のうち w 以外の、評価に使わない単位（`ml.pool_units(writers, H, exclude=w)`）をまとめて当てたもの。S̄ は `hmm2.sbar_of(hmm2.counts(共有, 束), 記号の数)`（主の解析の `ml.fit_pool_excl` と同じ式）。
- 当てはめ: `hmm2.fit`（開始点は基の擬似度数を正規化したもの 1 つ）。K = 1 の EM は閉じた形（度数 + 擬似度数を正規化したもの）に 1 回の更新で着くので、開始点と乱数に依らない（下の P-CLOSED で確かめる）。
- τ の格子: 主の解析と同じ 0・100・1,000・10,000・30,000・100,000・300,000・1,000,000 と ∞（∞ は当てはめず、共有の 0 次をそのまま使う）。
- 評価: 主の解析と同じ評価の単位（各書き手の最後の 5 セッション・`data.split(n, 1, H)` の test）・同じ量（`ml.Eval.ll` の全記号・1 記号あたりの対数尤度の平均）。訓練の単位は評価の直前の k 単位（`data.split(n, k, H)` の train）。
- 得 G0_w(τ) = 本人の 0 次(τ) − 共有の 0 次（w の評価の単位で）。τ は他人で選ぶ: `ml.select_other`（w を除くパネルの書き手の G0_v(τ) の中央値が最大の τ・同点は大きい τ）。
- パネルと k: CoAuthor の 15-session パネル（単位が 20 以上の書き手・`ml.panel_members` の P15・17 人）・k = 5 と 15。読み込みは `ml.load("coauthor", 経路, SEED)`。
- hmm3 の得 G3 は計算し直さない。tau-extend の `results/summary.json`（SHA-256 46c60bc4…）の `datasets.coauthor.em.P15.<k>.structs.hmm3.tau_other["all/self_minus_pool_same"]` の `median`（k = 5 で 0.18814…・k = 15 で 0.16493…）を読む。書き手ごとの G3 は Mac に無い（HP Z2 の repo の外）ので、対にした比べはしない。
- 主の量（k ごと）: med_G0 = 中央値_w G0_w(τ を他人で選んだもの)、ρ = med_G0 / med_G3。
- 並べる量（読みに使わない）: G0 の四分位・良い側の割合（G0 > 0 の割合）・med_G0 の区間（tau-extend の `ml.delta_stats` と同じ百分位のブートストラップ 2,000 回・乱数 `default_rng(SEED + 4)`・値を固定し当てはめ直さない）・ρ の区間（med_G0 の区間の両端を med_G3 で割る。med_G3 は固定）・τ = 0 に固定した G0 の中央値（書き手のデータだけ・hmm3 の得は k = 5・15 で全員 τ = 0）・選ばれた τ の人数。

## D2 R3: 差を植えない合成での hmm3 の得

- 入力: 第 2 の null の複製の出力 `experiments/20261113-null-from-shared/results/replicates/` のうち、`rep.strand` が "dose"・`rep.g` が 0（陰性対照）の 15 本（種 0〜14・ファイル 00〜04・33〜42）。各ファイルの SHA-256（先頭 16 桁）を下の表で照らし、違えば止める。
- 照合: 同じ 15 本から、第 2 の null の主の量（2 段〔他人〕の本人 − 同じ構造の共通・`ml.joint_cands`・`ml.select_joint`）の中央値を数え直し、第 2 の null の `results/summary.json`（SHA-256 e62f9565…）の同じ複製・同じ k のセルの `main.median` と 1e-12 以内で一致することを確かめる（ファイルの読み方の確かめ・P-NULL）。
- 量: 複製 r・k ∈ {5, 15}・合成の書き手 w（17 人）ごとに、G3null_w = 本人 hmm3(τ を他人で選んだもの) − 共有 hmm3（w を除く共通）。τ の選びは `ml.select_other`（同じ複製の w を除く書き手）。複製ごとの中央値 m_r = 中央値_w G3null_w。
- 主の量（k ごと）: M = 15 本の m_r の中央値、ν = M / 実データの med_G3（k = 5 で 0.18814…・15 で 0.16493…）。
- 並べる量（読みに使わない）: 15 本の m_r の最小・最大、実データの med_G3 以上の m_r の本数、書き手の値を 15 本で合わせた良い側の割合、選ばれた τ の人数（15 本の合計）、合成の訓練の記号の数の中央値（実データは k = 5 で 3,234・k = 15 で 9,673）。

| ファイル | 種 | SHA-256（先頭 16 桁） |
|---|---|---|
| 00.json | 0 | cf2c1d0326ce4393 |
| 01.json | 1 | 70a249ce9dc9302f |
| 02.json | 2 | 0e12b31202d9e83a |
| 03.json | 3 | cd634f3d36cfca62 |
| 04.json | 4 | 7bc70b2579a0f918 |
| 33.json | 5 | 54170ed1370d230d |
| 34.json | 6 | 779ddd6a8cdcdecc |
| 35.json | 7 | da37a09fc3509413 |
| 36.json | 8 | b5301414124cf05c |
| 37.json | 9 | e3691671dcca6bd1 |
| 38.json | 10 | e66fb28968556a9a |
| 39.json | 11 | 29948464a41dc31a |
| 40.json | 12 | af861df446391bed |
| 41.json | 13 | eca69acca06609c8 |
| 42.json | 14 | 91a942f641ea4f53 |

- 出力の地位: この 15 本は 2026-11-18 に HP Z2 で計算済みで、hmm3 の行も入っている。第 2 の null の集計（summary.json・tables.md）は hmm3 の行を含まない（「hmm3」の文字列が 0 件であることを確かめた）。この条件のコミットまで、hmm3 の値は集計も目視もしていない（鍵の名・複製の種と g だけを見た）。したがって R3 は「保存された値の読み直し」であり、論文 3 の節 3.5 の規則（保存された値の読み直しは、計算の前に条件をコミットする）に当たる。

## D3 読みの形（結果を見る前に決める・区切りは言い方の区切りで検定ではない）

### R1 の語（k ごと）

| 条件（最初に当たったもの） | 語 | 英訳 |
|---|---|---|
| med_G3 ≤ 0（起きないはず） | 比べられない | not comparable |
| ρ ≥ 1/2 | 頻度だけで半分以上 | frequencies alone gave at least half as much |
| 1/10 ≤ ρ < 1/2 | 頻度だけでは一部 | frequencies alone gave part of it |
| 0 < ρ < 1/10 | 頻度だけでは小さい | frequencies alone gave little of it |
| ρ ≤ 0 | 頻度だけでは得が無い | frequencies alone gave no gain |

R1 の型: 2 つの k で同じ語ならその語、違えば「割れる」（the two cells disagreed）。

### R3 の語（k ごと）

| 条件（最初に当たったもの） | 語 | 英訳 |
|---|---|---|
| ν ≥ 1/2 | 差が無くても半分以上 | at least half of the real gain |
| 1/10 ≤ ν < 1/2 | 差が無いと一部 | part of the real gain |
| 0 < ν < 1/10 | 差が無いと小さい | little of the real gain |
| ν ≤ 0 | 差が無いと共有が勝つ | no gain: the shared model won |

R3 の型: 2 つの k で同じ語ならその語、違えば「割れる」。

### 留保の句（どの型でも、結果の文の直後に付ける）

- R1: どちらかの k で ρ の区間が 1/2・1/10・0 のどれかをまたげば "(With the \hmmthree{} median held fixed, the interval of the ratio crosses a cut point in at least one cell.)"。
- R3: どちらかの k で、15 本の m_r の最小か最大が、その k の語を決めた ν の区間（例: 語が「差が無いと一部」なら [1/10, 1/2)）に med_G3 を掛けた範囲の外に出れば "(The fifteen synthetic medians fall on both sides of a cut point in at least one cell.)"。

## D4 本文への持ち込み（英文で固定・<> は数を入れる所・k = 5 と 15 の値は「k = 5 / k = 15」の順）

数の書式: 得と M は 3 桁の小数（例 0.188・負は $-$0.012）、0.001 未満なら $a\times10^{-b}$ の 2 桁、比は 2 桁の小数、割合は 17 人中の人数（"<n> of 17 writers"）、15 本の範囲は「最小 to 最大」。

### 置き場（1 か所）

論文 3 の本文に、節 4.6（窓の歩みの比べ）の後に新しい小節を 1 つ置き、R1 と R3 をそこにまとめる。分析の地位（post hoc）と留保は、その小節の定義の段の後に 1 度だけ書く。

- 見出し（どの結果でも）: "Two post hoc checks of what the same-structure gain reflects"・label `sec:res-source`。
- 節 4.6 の最初の段落 "Two earlier checks bear on why the same-structure comparison is weak. …（\Sref{13}).)" を、文を変えずにこの小節の最初の段落へ移す（節 4.6 を短くする。窓の歩みの比べの第 8 版の凍結の文ではない）。
- 第 2 段落（定義と地位・どの結果でも同じ文）:
  "We added two checks after seeing the results (post hoc); their conditions, reading rules and the sentences below were committed before their computation (\Sref{16}). First, in the 15-session panel at $k=5$ and 15, a per-person model of symbol frequencies alone (a one-state HMM, with the same base smoothing and with $\tau$ chosen on other writers in the same way) was compared with its shared model fitted without the writer. Its gain is a difference against another shared model, not a part of the \hmmthree{} gain, so we compare only the sizes of the two medians; symbol frequencies also differ between writers through device, task, topic and closeness in time. Second, in the fifteen negative controls of the second null (Section~\ref{sec:res-sens}), whose synthetic writers all come from one generating model without topics, devices or drift between sessions, we measured the same \hmmthree{} gain as in the real panel; these values had been stored with that check but not read."
- 第 3 段落（結果）: R1 の文 → R1 の留保の句（当たれば）→ R3 の文 → R3 の留保の句（当たれば）→ R3 の型の読みの文。
  - R1 の文: "Symbol frequencies alone gave a median gain of <med_G0_5> / <med_G0_15> nats per symbol (<n_5> and <n_15> of 17 writers favouring the per-person fit), <ρ_5> / <ρ_15> times the \hmmthree{} gain of 0.188 / 0.165 (ratio of medians): <R1 の型の英訳>."
    （語が「比べられない」のときは "Symbol frequencies alone gave a median gain of <med_G0_5> / <med_G0_15> nats per symbol; the ratio is not reported because the \hmmthree{} median was not positive."）
  - R3 の文: "In these synthetic writers without per-person differences, the per-person \hmmthree{} gained a median of <M_5> / <M_15> nats per symbol over its shared model (medians of the fifteen controls ranging from <min_5> to <max_5> / <min_15> to <max_15>), <ν_5> / <ν_15> times the real gain: <R3 の型の英訳>."
  - R3 の型の読みの文:
    - 差が無くても半分以上: "So a gain of the real size can arise from the comparison alone, without per-person differences, in this construction."
    - 差が無いと一部: "So in this construction the comparison alone gave part of the real gain; what gives the rest is not identified here."
    - 差が無いと小さい・差が無いと共有が勝つ: "So in this construction the comparison alone did not give the real gain; the real gain needs something these synthetic writers lack, such as differences between writers or closeness between training and held-out units (person, time, topic), which a structure that misses the dependence may amplify, and these were not separated here."
    - 割れる: "The two cells disagreed, so neither reading is taken."
- 補足 S16（新しい節）: D1・D2 の量の全部（k ごとの表）・選ばれた τ・区間・15 本の m_r の並び（複製ごとの値は合成なので出してよい）・P-NULL の照合・逸脱。題 "Sources of the same-structure gain: symbol frequencies and synthetic writers without differences (post hoc)"。

### 本文の他の所（型で決まる置き換え・ここに書いた所だけを変える）

- 貢献 (1) の文 "The gain and the remainder are differences against different shared models; since the per-person \hmmthree{} itself loses to the own chain for every writer, the gain mostly measures how weak the same-structure shared model is."
  - R3 が「差が無くても半分以上」: 文はそのまま、後ろに "; synthetic writers without per-person differences showed a gain of comparable size (Section~\ref{sec:res-source})" を足す（文の終わりの句点の前）。
  - R3 が「差が無いと一部」: "the gain mostly measures how weak the same-structure shared model is" を "the gain does not show per-person modelling, and synthetic writers without per-person differences showed part of it (Section~\ref{sec:res-source})" に替える。
  - R3 が「差が無いと小さい」「差が無いと共有が勝つ」: "the gain mostly measures how weak the same-structure shared model is" を "the gain does not show per-person modelling; synthetic writers without per-person differences showed little or none of it, so it is not the weak comparison alone but may reflect closeness of training and held-out units that the too-simple structure amplifies (Section~\ref{sec:res-source})" に替える。
  - R3 が「割れる」: 文はそのまま。
- 考察の第 1 文の "is a product of that comparison"
  - R3 が「差が無くても半分以上」: そのまま。
  - R3 が「差が無いと一部」「差が無いと小さい」「差が無いと共有が勝つ」: "is not evidence for per-person modelling" に替え、同じ段落の最後に "Synthetic writers without per-person differences did not reproduce the full gain, so the gain is not read as an artefact of the comparison alone either (Section~\ref{sec:res-source})." を足す。
  - R3 が「割れる」: そのまま。
- R1 の型が「頻度だけで半分以上」のときだけ、考察の "What was established and what was not." の段の最初の文（"Measured here: …"）の後に "A per-person model of symbol frequencies alone gained at least half as much over its shared model (post hoc; Section~\ref{sec:res-source})." を足す。それ以外の R1 の型では、新しい小節の外を変えない。
- 要旨・結論・限界は変えない（足した分は、節 4.6 から移した段落と、下の length-log の埋め合わせで吸収する。埋め合わせの削りは本文の英文の読みを変えない所から選び、論文の枝の判断に書く）。

## D5 門（本計算の前・合成のデータだけ）

| 門 | 通る条件 |
|---|---|
| P-PIN | 読み込んだ tau-extend の `ml.py`（93a3935c…）・`hmm2.py`（d71f4c20…）・`data.py`（dd93d58b…）・`hmm_b.py`（f86cca1f…）の SHA-256 が条件の値。tau-extend の `summary.json`（46c60bc4…）・第 2 の null の `summary.json`（e62f9565…）と複製 15 本も条件の値 |
| P-CLOSED | 作った系列で、K = 1 の当てはめが閉じた形と 1e-10 以内で一致する: τ = 0 は (度数 + 0.5) の正規化、τ > 0 は (度数 + 0.5 + τ · S̄_B) の正規化、共有は w 以外の評価に使わない単位の (度数 + 0.5) の正規化。評価の値が Σ log B[o] / 記号の数と一致する |
| P-EXCL | 共有の 0 次の当てはめに入った記号の数が、w 以外の書き手の評価に使わない単位の記号の数の和と一致し、w の単位が入っていない |
| P-SPLIT | 訓練の単位と評価の単位が重ならず、評価の単位は最後の 5 単位、訓練は直前の k 単位 |
| P-SEL | 作った例で τ の選びが `ml.select_other` と同じ（w を入れない・同点は大きい τ） |
| P-REAL | tau-extend の summary から読んだ med_G3 が k = 5 で 0.1881・k = 15 で 0.1649（4 桁）・n = 17 |
| P-NULL | 複製 15 本がちょうど g = 0・strand "dose"・種 0〜14 で、主の量の数え直しが第 2 の null の summary の `main.median` と 1e-12 以内で一致する |
| P-READ | 語と型の作った例: ρ = 1/2 ちょうど（上の語）・1/10 ちょうど（中の語）・0 ちょうど（得が無い）・med_G3 ≤ 0・k で語が違う（割れる）・ν について同じ 5 例・留保の句が当たる例と当たらない例 |
| P-SMOKE | 合成の書き手（K = 1 の生成・書き手ごとに頻度を変えたもの 6 人と、全員同じもの 6 人・各 25 単位）で、R1 の量が最後まで出て、頻度を変えた側の med_G0 が正、同じ側の med_G0 が頻度を変えた側より小さい |
| P-TEXT | D4 の英文の組み立てが、作った値で数の書式どおりの文を返し、<> が残らない |

| 変異 | 赤になるべき門 |
|---|---|
| n1: τ の選びに w 自身を入れる | P-SEL |
| n2: 共有の 0 次に w の単位を入れる | P-EXCL |
| n3: 評価の単位を訓練に入れる | P-SPLIT |
| n4: 基の擬似度数を 0 にする | P-CLOSED |
| n5: G3 を「押下のある記号」の行から読む | P-REAL |
| n6: 陰性対照に g > 0 の複製を 1 本混ぜる | P-NULL |
| n7: 区切りの比べを ≥ から > にする | P-READ |

- 変異は名指しの門が赤になり、ほかに赤になる門が確かめた一覧と一致することを確かめる（全部を赤にする変異を素通りさせない）。

## D6 時間と場所・実行

- 場所: Mac（K = 1 は閉じた形で BLAS の差が効く経路が小さい。R3 は保存された値の読み直し）。Python は repo の外の仮想環境（Python 3.11・numpy 2.4.4）。
- 入力の照合: tau-extend の `manifest.py check`（2026-11 の HP Z2 の計算と同じ manifest・SHA-256 e0163f1b48e94273a9d2e30fe6e6c76de642eae82311a6ca7c125896a3d74406）。外れれば止める。
- 見積もり: R1 は共有 17 本と本人の当てはめ 17 人 × 2 k × 8 τ（K = 1）で数分以内。R3 は読み直しで 1 分以内。合成の門を回した後に測り、30 分を超えるなら止めて研究者に聞く。
- `run.sh` は 1 コマンドで P-PIN → selftest → 変異 → 入力の照合 → R1 → R3 → 読み（英文の組み立て）→ provenance を回す。
- 出力（`results/`）: `selftest.json`・`mutations/`・`input_manifest_check.json`・`summary.json`（集計だけ）・`readings.json`（語・型・組み立てた英文）・`tables.md`（summary から作る・手で書き換えない）・`provenance.json`（git の HEAD・未コミットの変更・スクリプトと読み込んだコードと入力の SHA-256・Python と numpy の版・機械・run_id）。

## 計算の前に決めたことから外れるときの扱い

- 止めて研究者に聞き、notes に逸脱として書く。結果を見た後の変更は、何を見た後かを書き、新しい版として凍結し直す。
- 結果を見た後に気づいたことは、notes に「条件で決めていなかった所見」として分けて書く。
