# 設計（v1）: 段 1 の鏡

## 縦切り

| 切り | 中身 | 単独で積めるか |
|---|---|---|
| 1a | 純粋な部分: 記号化（`Encoder`）・記号だけを受ける描画の状態（`BoundedStage`）・再生・上限の関数・証明・単体テスト | 積める（配線しない） |
| 1b | 駆動への配線: 鏡の版で常時の手跡を `BoundedStage` に替え、カーソルとクリックの経路を閉じる。常時の b と窓の値は研究者に聞く | 1a の後 |
| 2 | 課題の窓（2 枚の面・打ち込み欄・6 回）・試行のくじ・行種・本人の別の日の再生 | 1a の後 |
| 3 | 机上の道具（理想の観測者・攻撃者・量だけの予測器）を `gse-replay` 系の bin に | 1a の後 |

## 1a の作り

新しいモジュール `src-tauri/src/analysis/handmark/bounded.rs`（OS 非依存）。

- `MirrorParams { b: u8, window_ms: u64 }`。b は 0〜4（8 以下を型の検査で縛る）。窓は `TICK_MS`（250）の倍数。
- 窓は絶対時刻の `window_ms` の倍数に揃える（境は公開の時計で決まる）。
- `Symbol` は値を外から作れない型（中身は非公開の `u8`）。`Encoder` だけが作る。値は 2^b 未満。
- 記号 = 窓の中の打鍵の数を、毎秒の打鍵の数に直して、公開の固定の表で 2^b 段に分けた段。段 0 は打鍵なし。b=0 は常に 0。
- `BoundedStage` は記号だけを受ける（`apply(Symbol)`）。打鍵の時刻を受ける口は型に無い。
  - `speed` は記号の段の代表値（段の幅の中ほどの毎秒の打鍵の数 × `SPEED_PER_KEY`）。窓の間は一定。
  - `phase` は `speed` の積分（250 ms の格子で積む・決定的）。
  - `irreg` は 0 に固定する（不規則さに回すビットは無い。b を 1 つの量の分解能として読めるようにする）。
  - `drift` と `layout_seed` は今の `Stage` と同じ（種と格子の時刻だけの関数）。
- 窓 k の記号は、窓の境 (k+1)L の格子から効く。ライブは今と同じく 500 ms 遅らせて進める。
- `replay_bounded(presses, seed, t0, t, params)` と `replay_bounded_live`: ライブと同じ順で流す。
- 上限の関数: `matching_bound(b, w, n) = min(1, 2^(b·w) / n)`、`matching_bound_min_entropy(b, w, h_inf) = min(1, 2^(b·w − h_inf))`。

## テスト（受け入れ条件と対応）

1. 記号の値域: 窓の中の打鍵の数 0〜上限のすべてで記号 < 2^b。
2. 分解の性質: 窓ごとの打鍵の数を保ったまま、窓の中で時刻を無作為に動かした 2 つの列で、すべての格子の点の状態がビット単位で一致する。
3. 数え上げ: w 窓の無作為の打鍵の列を多数作り、出力の列（格子の点ごとの状態のビット）の異なる数 ≤ 2^(b·w)。
4. 最適な攻撃者: N 個の候補の列（一様）について、出力ごとに最も多い候補を当てる攻撃者の厳密な成功率 = 異なる出力の数 / N ≤ 上限。
5. b=0: 出力が打鍵に依らない。
6. ライブと再生の一致（今の `replay_live` の検査と同じ形）。

## 証明

`proof.md` に書く。出力 Y は (Z_1..Z_w, S, E, H) の関数。Z は記号、S は種（打鍵と独立）、E は画面の環境（帯の置き場。画面に元から映っている）、H は本人の操作の出来事（しおり・一時停止・削除・窓の開け閉め）。H を固定した条件のもとで、C → Z → Y はマルコフ鎖なので、min-entropy の漏れの扱い（[P646]）により V(C|Y) ≤ V(C|Z) ≤ 2^(b·w)·V(C)。H の場合の数は別に数えて掛ける。

## 変更対象

- 新: `src-tauri/src/analysis/handmark/bounded.rs`・`mod.rs` に 1 行
- 新: `.steering/20261202-stage1-mirror/proof.md`
- 1b 以降: `handmark_driver.rs`・`lib.rs`（鏡の版の切り替え）

## テスト戦略

`cargo test --manifest-path src-tauri/Cargo.toml analysis::handmark::bounded`（`CARGO_TARGET_DIR=$HOME/.cache/gse-target`）。乱数は `SplitMix64` を固定の種で使う。
