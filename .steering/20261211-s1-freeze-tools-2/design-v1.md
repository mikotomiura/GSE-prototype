# 設計（v1・2026-12-11）

## 1. 再生の口（`src-tauri/src/s1_replay.rs`・`src-tauri/src/bin/replay.rs`）

- 引数 `--arm-new-card-dist <path>` を足す。中身は 0 以上の整数（ミリ秒）の JSON 配列で、空なら止める。`--arm-new-card-ms` と排他で、どちらか 1 つが要る（既定値なし）。
- `ArmRedraw` の `new_card_ms: u64` を `card: NewCard<'a>` にする。`NewCard::Fixed(u64)` と `NewCard::Empirical(&'a [u64])`（借用なので `Copy` のまま）。
- 経験分布からの長さ: `dist[mix(key_seed ^ fired_wall) % dist.len()]`。`key_seed` は引き直しの鍵（`redraw_key(frame_seed, seed)`）、元の鍵（`--arm-recorded-key`）なら `frame_seed`。`fired_wall` はカードを出した時刻。同じ鍵と同じ機会なら同じ長さ、鍵が違えば独立に近い長さになる。差し替えで閉じた記録のカードにも同じ規則を当てる（12-04 の判断 2 のまま）。
- 出力: `new_card_ms` は `Option<u64>`（固定なら値・経験分布なら null）。経験分布なら `new_card_dist_len` を足す（固定なら出さない）。固定の長さの出力は変更前と byte-equal に保つ。`notes` の 2 行目を規則ごとに変える。
- `ARBITER_VERSION`・`REPLAY_VERSION`（`s1-replay-1`）は据え置き。12-04 に `--arm-*` を足したときも上げていない。固定の長さの出力は変わらず、経験分布のときだけ欄が増える（足すだけ）。
- 検査: 引数の解析（排他・空の配列・負の数・型）、`NewCard` の決定性（同じ鍵と時刻で同じ・鍵で変わる・列の値だけ）、固定の長さの経路が変わらない（既存の検査が緑のまま）、経験分布で長いカードが `card_open` の抑止を生む。

## 2. 解析の script（`experiments/20261204-stage1-arms-analysis/`）

### 設定（`config.template.json`・既定値なし）
- 消す: `hole_gap_ms`（S1-K2 が観測区間を使わなくなった）。
- 変える: `incomplete_window` ＝ `{"kind": "explicit", "feat_hole_ms": 60000}`。`new_card_rule` ＝ `{"kind": "empirical_random"}`（主）か `{"kind": "fixed_ms", "ms": …}`（自己検査）。`median_open` は消す。
- 足す: `since_press_mid_ms`（S1-K6・30000）。
- 12-11 の値を書いた `config.s1-20261211.json` を足す（記録を待つ値は null）。
- script に固定する（設定にしない）: τ の格子（止まり: −L〜＋L を 1 000 ms おき・しおり: −1〜＋1 を 0.01 おき）、日の再標本 500 回・収束 100 未満なら区間なし（S1-E5）。

### S1-K2 窓の欠け（明示の 4 区間）
- 区間: (1) `recording_pause` の `paused: true` から次の `false`（無ければファイルの終わり）、(2) 時刻順の `feat` 行の隣り合う差が `feat_hole_ms` 以上の開いた区間 (前, 次)、(3) 最初の `feat` 行より前・最後の `feat` 行より後、(4) `hook_health` の `alive: false` から次の `alive: true`（無ければファイルの終わり）。
- 窓 [T, T ＋ L) がどれかと重なれば欠け。腕ごとに、どの区間で欠けたか（1〜4）の数も出す。

### S1-K3 行の無いカードの終わり
- `close_of` に「その機会の窓の終わり（`scheduled_ts` ＋ L）」を足し、窓の終わり・次の一時停止・ファイルの終わり・次の記録の始まりの早いほう。腕の行の無いプローブ（確かめ用）も同じ。

### S1-K5 新しいカードの規則
- `empirical_random`: 記録の `probe_arm` のうち `stratum == random`・`arm == ask`・`realtime_label` のあるもの（`superseded`・`ended` を除き、`expired` は入れる）の `label.ts − arm.t`（0 以上）。空なら止める。一時ファイル（0600）に書いて `--arm-new-card-dist` で渡す。

### S1-K5 反転の区間
- 比べ（腕 X 対 (c)）ごとに、記録の腕で X なら r ＝ 1、それ以外（(c)・もう片方の腕・記録で機会でなかった時刻）は 0。調整した結果 y0 ＝ y − τ r（もう片方の腕は効果 0・判断 2）。
- 観測の統計量 T(τ) ＝ Δ(y0, 記録の腕) ＝ Δ_obs − τ。引き直し k の統計量 T_k(τ) ＝ Δ(y0, 引き直しの腕) ＝ D_y,k − τ D_r,k（D は層の重みつき差。重みは腕の数だけで決まるので τ の 1 次式）。p(τ) ＝ (1 ＋ #{|T_k(τ)| ≥ |T(τ)|}) / (1 ＋ K)。τ ＝ 0 で今の p と一致する（自己検査で縛る）。
- 区間: p(τ) ≥ α の格子の点の最小と最大。受け入れた点が飛び飛びなら `noncontiguous: true`、端に届いたら `at_grid_edge: true`。
- 判定（S1-K5）: p < α かつ Δ > 0 → あり、p < α かつ Δ < 0 → 逆向き、区間が [−δ, δ] の内 → δ より小さい、それ以外 → 判定不能。区間が端に届いた・飛び飛びなら「δ より小さい」と言わない。
- 感度: 日（現地の 4 時区切り）を単位に 500 回引き直す再標本の正規近似の 95% 区間（Δ が定まらない再標本は捨て、数を出す・100 未満なら出さない）。

### S1-K6
- 無作為の層の機会を、`since_press`（T 以前の最後の押下からの経過・押下は全キー・区間の内外を問わない）≤ `since_press_mid_ms` で最中、それ以外（押下なし含む）で区切りに分け、それぞれの Δ・p・反転の区間と、最中 − 区切りの差と、その差の引き直しの p を出す。記録の `probe_arm.since_press_ms` との一致の数を出す（食い違いを見る）。
- 日の種類（pre・on・off）ごとの Δ・p・区間。

### S1-R2・R3
- R2: 日の再標本（S1-E5 の形・500 回・正規近似）の区間を感度に足す。
- R3: 窓ごとに b の 5 点の正答率と Wilson 区間、試行の数で重みづけた PAVA（非減少）の値。

## 3. 自己検査（`selftest.py`）
- A（部品）: 4 区間それぞれの欠け・行の無いカードの終わり（窓の終わりで切る）・経験分布の取り出し（無作為の層だけ・superseded と ended を除く）・反転の 1 次式と総当たりの一致・τ ＝ 0 で p と一致・PAVA・日の再標本。
- B（検定）: 合成の機会で一定の効果 τ を入れ、反転の区間の被覆（95% の名目に対し 0.90 以上）。
- C（本物の `gse-replay`）: `--arm-new-card-dist` で端から端まで。元の鍵で記録の腕が再現される。

## 4. 変えないこと
- アプリ・`ARBITER_VERSION`・記録の行。結果の量の数え方（止まり・しおり・最初の打鍵）。
