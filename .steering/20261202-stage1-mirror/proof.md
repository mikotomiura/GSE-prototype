# 鏡の照合の上限の証明（ADR-060 D6・縦切り 1）

実装: `src-tauri/src/analysis/handmark/mirror/`（symbol.rs・render.rs・replay.rs・bound.rs）。テストの名前は §6 の表に挙げる。

## 1. 設定

- **X**: 攻撃者が当てたい対象。候補の集合 𝒳（N 個）の上に事前分布 P がある（例: どの記録か・誰か・どの本文か）。
- **打鍵の時刻**: X と、届くまでの遅れなどの雑音から決まる時刻の列。
- **窓**: 長さ W（0.5 秒か 2 秒）で、絶対時刻の W の倍数の境に揃えた半開区間 `[jW, (j+1)W)`。境は公開の時計で決まる。
- **記号**: 窓 k の記号 `Z_k = enc(c_k)`。c_k は窓の中の打鍵の数（`Quantizer::encode`）。値域は `{0, …, 2^b − 1}` で、型で縛る（`Symbol` は `Quantizer` の外で作れない）。起点の前の打鍵・端の窓の打鍵・確定した窓に後から届いた打鍵は使わない。
- **E**: 打鍵の外の入力。描画の種、起点 t0（日の変わり目・時計の飛び・削除・一時停止の再開・窓を開いた時刻での取り直し）、窓の開け閉め、しおりを挟んだ・戻した時刻、帯の置き場、駆動の刻みの揺れ。
- **O**: 観測の区間 I の間に、手跡が画面に出すもののすべて。各時刻の画素と、画面が変わる時刻の両方を含む。

## 2. 補題 1（出力の分解）

ある有限の窓の集合 D と、ある関数 F があって、`O = F(Z_D, E)` と書ける。ここで `Z_D = (Z_k)_{k∈D}` である。

D は次の 3 つの和集合とする。
1. 状態を出している期間が I と交わる窓。
2. その最初の窓の 1 つ前の窓（寄せの始まりに見える）。
3. I の中で、しおりの止めの 1 枚になった窓。

**根拠（実装の事実と、それを縛るテスト）**

| 事実 | 縛り |
|---|---|
| 窓 k の描画の状態は `(Z_k, k, 種)` だけの関数（記憶を持たない。phase と drift は窓の番号から） | `render_is_memoryless_given_symbol_and_index`・`phase_and_drift_follow_the_public_clock_only`・`an_observed_segment_depends_only_on_its_own_windows` |
| 描画の状態は記号だけを受け、打鍵の時刻も量子化も触らない | `mirror_render_takes_no_press_times`（陽性対照 `the_mirror_render_check_is_red_on_a_planted_word`） |
| 窓の中で打鍵の時刻を動かしても、記号が同じなら出力の列がビット単位で同じ | `moving_presses_within_windows_keeping_symbols_gives_bit_identical_output` |
| 状態が出る時刻（何回出るか）は窓の境と時計だけで決まり、打鍵に依らない | `the_number_of_states_does_not_depend_on_presses`・`presses_after_a_window_is_confirmed_are_dropped_not_carried` |
| 窓の画面は、届いた目標とその前の目標と時計の関数（窓の中で位相や位置を積まない） | 帯: `receiveStrip（鏡）: 寄せの始まりは見た目の値ではなく前に受け取った目標`（`scripts/handmark-edge-strip.test.mjs`）。背景（`HandmarkStage.tsx`）は同じ規則をコンポーネントの中に書いており、純関数のテストは無い（読んで確かめた） |
| しおりの止めの 1 枚は、最後に出した窓の状態 | `mirror_hold_uses_last_emitted_window_state` |
| カーソルとクリックの経路は、鏡の版では描画に届かない（判断 1） | `mirror_pointer_gate_is_never_open`（門・トレイの項目・`set_input`）。ポインタのスレッドは `LIVE_MODE.pointer_allowed()` が偽なら起こさない（`lib.rs`） |
| ライブの駆動役の状態の列 = 記録からの再生、出る刻みは打鍵に依らない | `mirror_live_ticks_match_replay_mirror_live_with_late_presses_in_200_cases`・`mirror_state_emission_ticks_do_not_depend_on_presses` |

縦切り 1b（2026-12-02）で駆動を鏡（`handmark_driver::LIVE_MODE`）にしたので、補題 1 は本番の駆動に当てはまる。連続の `Stage` は `StageMode::Continuous` として残り、前の版の記録の描き直しとテストにだけ使う。

## 3. 定理（照合の上限）

攻撃者は O を見て、推測 `A(O) ∈ 𝒳` を出す。A は任意で、乱数を使ってもよい。このとき、どの A についても次が成り立つ。

```
P(A(O) = X) ≤ 2^(b·|D|) · E_E[ max_x P(X = x | E) ]  =  2^(b·|D|) · 2^(−H̃∞(X|E))
```

**系**
- E が X と独立なら `≤ 2^(b·|D|) · max_x P(x) = 2^(b·|D| − H∞(X))`（[P646] の min-entropy の形）。
- さらに事前分布が一様なら `≤ 2^(b·|D|) / N`。
- どの場合も、右辺が 1 を超えれば上限は 1（何も言わない）。

**証明**

E = e と、描画の乱数（刻みの揺れなど・E に入れる）を固定する。A の乱数は、決定的な A の混合として扱えばよい。最大は混合の中の最良の決定的な A で取られるので、A は決定的としてよい。

補題 1 より O = F(Z_D, e)。Z_D の値 z ごとに、出力 o_z = F(z, e) は 1 つに決まる。よって次が成り立つ。

```
P(A(O) = X | e) = Σ_z P(Z_D = z, X = A(o_z) | e)
               ≤ Σ_z P(X = A(o_z) | e)
               ≤ |値域(Z_D)| · max_x P(X = x | e)
               ≤ 2^(b·|D|) · max_x P(X = x | e)
```

e について平均を取ると定理が出る。□

この形は、出力の場合の数で成功率を抑える数え上げそのものである。乗法の min-capacity が log |出力| 以下になることの、条件つきの場合に当たる（[P646]）。

## 4. |D| の数え方

| 観測の区間 | \|D\| |
|---|---|
| 課題の試行の始まり（新しい段・最初の状態は公開の定数）から w 窓 | w |
| 常時の手跡を区間の途中から w 窓 | w + 1 |
| 上の区間の中で、しおりの止めが 1 回 | +1 |

上限が 1 に届くまでの観測の秒数は、`W · log2 N / b`（途中からなら窓 1 つぶん長くなる）。`bound::seconds_until_vacuous` が出し、テスト `seconds_until_vacuous_matches_the_numbers_given_to_the_researcher` で縛る。

| (b, W) | 候補 3 人 | 候補 1 万件 |
|---|---|---|
| 1, 2 秒 | 約 3.2 秒 | 約 26.6 秒 |
| 2, 2 秒（常時の手跡・判断 5） | 約 1.6 秒 | 約 13.3 秒 |
| 4, 0.5 秒 | 約 0.2 秒 | 約 1.7 秒 |

**読み方**
- 照合の候補が少ない攻撃（誰か・どの日か）に対しては、上限は数秒の観測で空になる。上限が強く効くのは、候補が多い攻撃である。たとえば本文の照合では、打鍵の本文の情報は毎分数百ビットにのぼる（粗い見積もり: 毎分約 200 字 × 1 字あたり約 1〜2 ビット。測ってはいない）が、常時の手跡（b=2・2 秒）の出力は毎分 60 ビットまでである。
- このため、少ない候補への漏れは、縦切り 3 の攻撃者の実測で示す（ADR-060 D6 の「攻撃の実測は反証の手段」）。

### 本人の課題（縦切り 2）での |D|

- 起点は 2 秒の倍数（端の窓が無い）、2 枚の面は試行ごとの新しい段で、最初の状態は種だけから決まる公開の定数。面は起点から 10 秒の窓だけを確定して止まる。よって 1 回の試行で |D| = 10 秒 / W（0.5 秒なら 20、2 秒なら 5）。
- 2 枚の面は同じ時刻に変わり、その時刻は打鍵に依らない（`update_instants_do_not_depend_on_presses`）。各面は記録からの再生と一致する（`each_panel_equals_replay_mirror_of_its_presses`）。b = 0 では 2 枚がビット単位で同じ（`b_zero_panels_are_bit_identical_whatever_the_presses`）ので、本人の正答率は偶然の 50% が上限になる。

### 段の境の表（縦切り 3）

- 記号は `levels.rs` の境の表で決める（`1 + #{τ : c > τ}`・最大 2^b − 1）。値域は 2^b 未満のまま（`thresholds_have_two_pow_b_minus_two_increasing_entries`・`symbol_value_is_below_two_pow_b_for_all_counts`）なので、定理は変わらない。
- 公開データでの実測（`experiments/20261202-mirror-desk/notes.md` M5）は、どの条件でも上限以下だった。常時の手跡を 60 秒（31 窓）見ると、候補 1 万の照合で 0.86 当たる（上限は空）。

## 5. 上限を当てないもの・打鍵の外の経路

**目標が X でない場合**
- 定理は任意の確率変数 Y（X の関数でもよい）について、同じ形 `2^(b|D|) · max_y P(Y = y | E)` で成り立つ。
- ただし「系の判断」や「止まってからの経過」は値の数が少なく、記号に直接現れる（例: 止まっている窓は記号 0）。このため上限はすぐ空になり、役に立たない。これらは実測だけで示すか、目標ごとに別の上限を書く（ADR-060 D6。事前登録で決める）。

**E の各経路の扱い**

| 経路 | 扱い |
|---|---|
| 描画の種 | 打鍵と独立。E に入る |
| 起点の取り直し（日の変わり目・時計の飛び・削除・一時停止の再開・窓を開く） | 時刻は E。本人の操作（削除・一時停止）は X と相関しうるので、H̃∞(X\|E) で受ける。起点は `handmark_day` の行にあり、再生できる |
| 窓の開け閉め（日の割付・「やめる」・失敗） | E。日の割付は打鍵と独立。「やめる」は本人の操作 |
| しおりの時刻 | E（本人の操作）。止めの 1 枚の窓は D に入る |
| 帯の置き場（Dock・全画面） | E。画面の残りに映っているものから決まるので、手跡が新しく足す情報ではない。課題の面には帯を出さない |
| 駆動の刻みの揺れ・IPC の遅れ | E。**仮定 A1**: 打鍵に依らない（下） |
| カーソル・クリック | 鏡の版では描画に届かない（判断 1・1b で縛る） |
| 課題の寄せの時間 `span_ms`（窓の長さ − 250 ms） | 窓の長さは面の変わる間隔から見えるので、新しい情報ではない。課題の面は寄せ終わってから止まる（`freeze_at`） |
| 描く間隔（風があるときと無いときで違う） | 状態の関数なので F の中。数え上げを増やさない |

**仮定**
- **A1**: 状態を出す時刻の揺れは打鍵に依らない。実装では、溜めた打鍵の数に比例する仕事（駆動の刻みの中の処理）が、出る時刻を μs の単位で動かしうる。画面を撮る攻撃者には測れない大きさだが、仮定として明記する。
- **A2**: 窓の画面は、届いた目標とその前の目標と時計の関数で、窓は位相や位置を積まない（`HandmarkStage.tsx` の冒頭の契約）。寄せの始まりは 1b で「前の目標」に替えた（寄せの時間は窓の長さ − 250 ms。次の状態が届く前に寄せ終わる）。
- **A3**: 500 ms を超えて遅れた打鍵は捨てる。これはライブと再生の一致にだけ響き、上限には響かない（記号の値域は変わらない）。

## 6. テストとの対応

| 主張 | テスト（`analysis::handmark::mirror::*`・`handmark_store::guard::*`） |
|---|---|
| 記号の値域 < 2^b | `symbol_value_is_below_two_pow_b_for_all_counts`・`bits_accepts_only_zero_to_four`・`a_symbol_of_another_b_is_refused` |
| 出力は記号だけで決まる | `moving_presses_within_windows_keeping_symbols_gives_bit_identical_output`・`output_sequence_count_le_two_pow_bw_by_enumeration`（異なる出力の数 = 異なる記号の列の数 ≤ 2^(bw)） |
| 記憶が無い（\|D\| が観測の区間で決まる） | `render_is_memoryless_given_symbol_and_index`・`an_observed_segment_depends_only_on_its_own_windows` |
| 最適な攻撃者の厳密な成功率 ≤ 上限 | `optimal_attacker_exact_success_le_bound_uniform`・`optimal_attacker_exact_success_le_min_entropy_bound` |
| b=0 は打鍵に依らない | `b_zero_output_does_not_depend_on_presses`・`b_zero_always_gives_symbol_zero` |
| 更新の時刻は打鍵に依らない | `the_number_of_states_does_not_depend_on_presses` |
| ライブと再生の一致（500 ms 以内の遅れ） | `live_ticks_match_replay_mirror_live_with_late_presses_in_200_cases`・`replay_mirror_is_independent_of_advance_call_pattern` |
| 描画が打鍵に触れない | `mirror_render_takes_no_press_times`（陽性対照つき） |

変異で確かめた（2026-12-02）:
- render に記憶を持たせる（phase を速さの和にする）と、3 本が赤になった。
- 確定した窓の遅い打鍵を次の窓へ持ち越すと、1 本が赤になった。
- どちらも元に戻して緑。

1b の変異（2026-12-02）:
- 鏡でもしおりを挟んだ時刻まで進めると、`mirror_hold_uses_last_emitted_window_state` が赤になった。
- ポインタの門を開けると、`mirror_pointer_gate_is_never_open` が赤になった。
- 帯の寄せの始まりを見た目の値に戻すと、帯の鏡のテストが赤になった。
- どれも元に戻して緑。
