# 設計（v2・/reimagine で初回案を見ない設計者が作った案）: 段 1 の鏡

## 1. 縦切り

| 切り | 中身 | 単独で積めるか |
|---|---|---|
| 1a 純粋な核と証明 | `analysis/handmark/mirror/`（symbol.rs・render.rs・replay.rs）・`proof.md`・単体テスト | 配線しない。今の手跡はそのまま |
| 1b 駆動と描画への配線 | 駆動役に `StageMode { Continuous, Mirror(params) }`。State は窓につき 1 回。しおりは最後に出した窓の 1 枚。ポインタの経路を作らない。TS は前に受け取った目標から、窓の長さで寄せる | 1a の後。画面で確かめる |
| 2 本人の課題 | 純粋な部分 `mirror_task.rs`（試行のくじ・左右・再生の元の日）、行種 `mirror_trial`、課題の窓 | 1a の後 |
| 3 机上の道具 | 理想の観測者・攻撃者・量だけの予測器 | 1a の後 |

## 2. 縦切り 1 の作り

### 2.1 記号

- 窓は半開区間 `[g_k, g_k + W)`。W は 500 か 2000 ms。`g_0` は起点 t0 を W の倍数（絶対時刻）へ切り上げた点。起点から最初の境までの端の区間は記号 0（打鍵を使わない）。
- 記号は窓の中の打鍵の数 c だけから整数の計算で決める。L = 2^b。c = 0 なら 0。それ以外は `1 + min(L−2, ⌊r·(L−1)/R_MAX⌋)`、`r = c·10^6/W`（1 秒あたりのミリ打鍵）、`R_MAX = 14_000`。b=0 は常に 0、b=1 は打ったか否か。
  - **2026-12-02 に替えた（判断 10・縦切り 3）**: 境は公開データから決めた表（`mirror/levels.rs`・記号の分布のエントロピーが最大になる連続の組）。記号は `1 + #{τ : c > τ}`。描画の速さは段の順位に比例（`0.6 × v / (2^b − 1)`）。根拠は `experiments/20261202-mirror-desk/notes.md` の逸脱 1・2。
- 段の切り方は凍結すべき研究の選択なので、定数の表に 1 か所で置く。上限は切り方に依らない（証明は値域しか使わない）。
- 不規則さは記号に入れない（鏡の版は `irreg = 0`）。

### 2.2 型とモジュール

- `Bits`（0..=4 だけを通す）・`WindowSpec { Half = 500, Two = 2000 }`。
- `Symbol { v, bits }` は private。作れるのは `symbol.rs` の `Quantizer` だけで、`v < 2^b` を検める。
- `MirrorRender::new(seed, bits, spec)`・`next(Symbol) -> StageState`。時刻（u64）を受ける口が無い。窓の番号は render が自分で数える。
- render.rs は Quantizer を use しない。`handmark_guard.rs` の本文の検査で縛る（陽性対照つき）。

### 2.3 記憶を持たない描画の状態

窓 k の状態は `(s_k, k, seed)` だけで決める。

| 欄 | 作り方 |
|---|---|
| speed | `LEVEL_SPEED[b][s_k]` |
| irreg | 0 |
| phase | `k·W/1000·PHASE_RATE`（公開の時計。速さで積分しない） |
| drift | `k·W/1000 + drift_offset(seed)` |
| layout_seed | 種から（今と同じ） |

phase を積分すると、観測した w 窓の出力が起点からのすべての記号に依り、常時の手跡では上限が空になる。

### 2.4 窓の境と 500 ms の遅れ

- 窓 k の記号は `g_k + W + 500` で確定し、駆動役はその後の最初の刻みで State を 1 回だけ出す。停滞の後に複数の窓が確定したら順に出す。出る時刻は打鍵に依らない。
- 境 + 500 ms より後に届いた閉じた窓の打鍵は捨てる（持ち越さない）。
- `replay_mirror(presses, seed, bits, spec, t0, upto)`・`replay_mirror_live(.., now) = replay_mirror(.., now − 500)`。`p < t0` を入れない・advance の呼び方に依らない、は今の作法と同じ。

### 2.5 カーソルとクリックの経路（判断 1）

- 鏡の版では `PointerGate` をいつも閉じ、`spawn_handmark_pointer` を呼ばない。トレイの「カーソル」「クリック」は隠す。

### 2.6 しおり

- 止めの 1 枚は最後に出した窓の StageState。`flush_hold` の `advance_stage(t)` をやめる（今は `handmark_driver.rs:497` で窓の途中まで進めている）。

### 2.7 TS

- `HandmarkStage.tsx:202` の `from = shown`（表示中の値から寄せる）を、鏡の版では「前に受け取った目標から、窓の長さで寄せる」に替える。表示中の値から寄せると、依る窓が過去へ広がる。

## 3. 証明の骨子（`proof.md`）

- 出力の列 O（画素と更新の時刻）は `F(S_D, Z)`。S_D は観測の区間が依る窓の記号、Z は打鍵の外の入力（種・起点・窓の開け閉め・しおりの時刻・一時停止・帯の置き場・刻みの揺れ）。
- 記憶の無い render なら、区間の途中から観測すると |D| = w+1（寄せの始まりに前の窓が見える）。試行の始まりからなら |D| = w。しおりの止めの 1 枚で 1 つ増える。
- `P_succ = Σ_o max_x P(x)P(o|x) ≤ |O|·max_x P(x)` → 一様なら `2^(b|D|)/N`、偏りがあれば `2^(b|D|)·2^(−H∞(X))` [P646]、Z を攻撃者に渡すなら `2^(b|D|)·2^(−H̃∞(X|Z))`。
- 系の判断・止まってからの経過にはこの上限を当てない（ADR-060 D6）。
- 経路ごとの扱いの表（カーソル・しおり・一時停止・起点の取り直し・帯の置き場・窓の開け閉め・刻みの揺れ）を proof.md に置く。課題の面には帯を出さない。

## 4. テスト（名前の案）

- symbol: `bits_accepts_only_zero_to_four`・`symbol_value_is_below_two_pow_b_for_all_counts`・`b_zero_always_gives_symbol_zero`・`quantizer_is_monotone_in_count`・`empty_window_is_symbol_zero`
- render/replay: `moving_presses_within_windows_keeping_symbols_gives_bit_identical_output`・`output_sequence_count_le_two_pow_bw_by_enumeration`・`output_sequence_count_le_two_pow_bw_plus_one_mid_stream`・`optimal_attacker_exact_success_le_bound_uniform`・`optimal_attacker_exact_success_le_min_entropy_bound`・`b_zero_output_does_not_depend_on_presses`・`render_is_memoryless_given_symbol_and_index`・`live_lag_presses_after_window_close_are_dropped_not_carried`・`replay_mirror_is_independent_of_advance_call_pattern`・`grid_is_aligned_to_absolute_multiples_of_window`
- driver（1b）: `mirror_live_ticks_match_replay_mirror_live_with_late_presses_in_200_cases`・`mirror_emits_state_only_at_window_boundaries_once_each`・`mirror_state_emission_times_do_not_depend_on_presses`・`mirror_hold_uses_last_emitted_window_state`・`mirror_pointer_gate_is_never_open`・`mirror_input_items_are_hidden`
- guard（1b）: `mirror_render_takes_no_press_times`・`lib_does_not_spawn_the_pointer_thread_in_mirror_mode`

## 5. 変更対象

- 新: `src-tauri/src/analysis/handmark/mirror/{mod,symbol,render,replay}.rs`・`proof.md`
- 1b: `analysis/handmark/mod.rs`・`handmark_driver.rs`・`lib.rs`・`handmark_stage.rs`・`handmark_edge_strip.rs`（payload に窓の長さ）・`HandmarkStage.tsx`・`HandmarkEdgeStrip.tsx`・`handmarkHold.ts`・`handmark_guard.rs`（FILES の末尾に足す）
- 今の連続の `Stage` は消さない（前の版の記録の描き直しが依る）。

## 6. リスク

1. 刻みの揺れ（pending の並べ替えが打鍵の数に比例）は証明の仮定（Z は打鍵に依らない）から外れる。proof.md に仮定と書く。
2. 帯の置き場・全画面は照合の対象と相関しうる。H̃∞(X|Z) の形で受ける。
3. 常時の手跡の b と窓の値は要件に無い（研究者に聞く）。
4. 500 ms の遅れは本人の曲線を下げうる。理想の観測者も同じ遅れを持つ模型にする。
5. 500 ms を超えて遅れた打鍵では、ライブと再生が食い違う（上限は壊れない）。
6. 一時停止の間に打鍵が駆動役へ届くかを、1b の前に確かめる。
7. 型の縛りは同じクレートの中では破れる。guard の本文の検査が実体。

## 7. 縦切り 2 の作り（2026-12-02・判断 6〜9 の後）

### 7.1 純粋な部分 `analysis/handmark/mirror/task.rs`

- 試行のくじ: 10 通りから 6 通りを重複なしに引き、今の面の側は左 3・右 3 を並べ替える（課題の種だけから決まる）。
- 起点 `t0`: 「始める」から 1 秒以上先の 2 秒の倍数（0.5 秒と 2 秒の公倍数）。端の窓が無く、観測する窓は `10 秒 / W` 個ちょうど（proof.md §4 の |D| = w）。
- 2 枚の面: 同じ種・同じ b・同じ窓・同じ起点の新しい `MirrorStage`。今の面には本人の打鍵、再生の面には元の区間の打鍵を起点へずらして入れ、同じ時刻（今 − 500 ms）まで進める。面が変わる時刻は 2 枚で同じで、打鍵に依らない。b = 0 では 2 枚はビット単位で同じ。
- 面は `t0 + 10 秒` までの窓だけを確定し、最後の窓が確定した刻みで止まる。止まってから選べる。秒数は止まってから押すまで。
- 再生の区間: 10 秒の中の 2 秒の小区間 5 つが、どれも 1 打以上を含む。重ならない 6 つを、同じ過去の日から引く。
- 伏せられた（無作為の問い・一時停止）ら、動いている・選んでいる試行はやり直す（行は書かず `restarts` を数える）。
- 画面へ送る `TaskView` は 2 枚の状態・段階・試行の番号・寄せの時間だけ（条件・正誤・今の面の側を持たない）。

### 7.2 IO `mirror_task_source.rs`

- 記録のディレクトリの `gse_*.ndjson`（いま書いているファイルを除く）を種で並べ替え、8 本まで読む。`key` 行の `type`・`press`・`t` だけを読む（`category` は読まない）。今日より前の日だけ。新しい保存はしない。

### 7.3 配線

- 段 1 の駆動役: カードの種類 `mirror` を足す。見せる順はプローブ > 日の問い > 課題。調停器には知らせない（無作為の問いは課題を伏せうる → やり直し）。
- `record_day_question`: 本人が答えた・閉じた（終了の補助・確かめ用でない）ら、1 日 1 回、別のスレッドで再生の区間を読み、引けたらカードを開く。
- 駆動のスレッド（50 ms ごと）: 見えていれば打鍵を課題へ入れて時計を進め、伏せられていればやり直す。終わる・閉じられる・30 分で閉じる。
- コマンド: `get_mirror_task`・`mirror_task_begin`・`mirror_task_choose`・`mirror_task_quit`。行を書けたときだけ次の試行へ進む。
- 打鍵の口: 分析のスレッドの押下を、課題が打鍵を受けている間だけ送る。
- macOS だけ（`capabilities::HAS_MIRROR_TASK`）。Windows の手跡は G-GEAR の別のタスク。

### 7.4 行種 `mirror_trial`

- 欄: `t`・`task_seed`・`trial`・`bits`・`window_ms`・`live_side`・`chose`・`correct`・`rt_ms`・`skipped`・`restarts`・`trial_t0`・`source_t0`。打ち込み欄の文字・打鍵の時刻列は持たない。
- `task_seed`・`trial_t0`・`source_t0` があれば、机上で同じ刺激を作り直せる（今の面は記録の `key` 行、再生の面は元の日の `key` 行から）。縦切り 3 の理想の観測者と攻撃者は、これで同じ刺激に当てる。
- 区間指定削除: `trial_t0`〜`t` と、`source_t0` から 10 秒のどちらかが区間に入れば行ごと消す（`redaction::line_second_interval`）。1 つの区間にまとめると何日も広がり、無関係な削除で落ちるため。
- 研究者の確かめ用（`GSE_DEBUG=1` かつ `GSE_DEBUG_MIRROR_TASK=1`）は、同意の後に 1 回出してすぐ始め、行を書かない。

### 7.5 打ち込み欄

- 文字は画面の部品の中だけにあり、backend へ送らない・保存しない。試行が動き始めるたびに空にする。打鍵そのものは他の打鍵と同じく `key` 行に残る（種類だけ）。

## 設計判断の履歴

- 実行回数: 1 回目
- 採用: v2
- 根拠: 研究者が選んだ（2026-12-02・AskUserQuestion）。v1 は phase の積分・しおりの止め・TS の寄せの 3 か所で、常時の手跡の上限が空になる。
- 常時の手跡の値: b=2・窓 2 秒（研究者・同日。課題の 10 通りの 1 つ。判断 5）
