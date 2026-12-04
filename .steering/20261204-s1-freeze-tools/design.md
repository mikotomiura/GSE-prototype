# 設計

## 道具 1: 腕だけを引き直す再生の口（S1-K5）

### 今の形（2026-12-04 に読んだ）

- 候補の時刻: `RandomFrame::new` が `StdRng::seed_from_u64(frame_seed)` から作る。
- 腕: `draw_arm(config, frame_seed, stratum, ts)` が `frame_seed ^ ARM_SALT ^ …` の SplitMix64 から引く。`Arbiter::draw` が `self.frame_seed` を渡す。
- 2 つは別の乱数の流れだが、鍵の種は同じ `frame_seed` である。
- 再生（`run_phase`）は、開いているカードを記録の区間（`probe_assignment` から `realtime_label`、一時停止、ファイルの終わり）から作って渡す。

### 変える所

1. `probe_arbiter.rs`
   - `Arbiter` に欄 `arm_seed: u64` を足す。`Arbiter::new` では `frame_seed` と同じ値にする。
   - `Arbiter::with_arm_seed(self, seed) -> Self` を足す（再生だけが呼ぶ）。
   - `draw` は `draw_arm(&self.config, self.arm_seed, …)` を呼ぶ。
   - 本番は `with_arm_seed` を呼ばないので、腕は今と同じになる。記録も `probe_frame` の行も変わらないので、`ARBITER_VERSION` は据え置く。
2. `s1_replay.rs`
   - `ReplayOptions` に `arm_redraw: Option<ArmRedraw>` を足す（既定は `None`）。`ArmRedraw { key: ArmKey, new_card_ms: u64 }`、`ArmKey::{Recorded, Seed(u64)}`。
   - 枠ごとの腕の鍵の種は `redraw_key(frame_seed, seed)`（SplitMix64 で混ぜる）。枠ごとに別の鍵にする。
   - 引き直しのとき、記録の本物のプローブのカードの区間（確かめ用でないもの）は使わない。再生の (a) の発火から区間を作る。
     - 記録でも (a) だった機会（同じ層・同じ予定の時刻のカードがある）は、記録の閉じた時刻を使う。ただし記録で差し替え（`superseded`）で閉じたカードは、本人の閉じた時刻が記録に無いので、新しい (a) と同じ規則で閉じる。
     - 新しく (a) になった機会は、発火の壁時計から `new_card_ms` で閉じる。次の一時停止・次の走行の始まり・入力の終わりの早いほうで切る。
     - 再生が差し替えを出したら、開いている層化のカードをその壁時計で閉じる。
   - 日の問いのカード・確かめ用のカードは、記録の区間のまま使う。
   - 抑止の列は、開いているカードの経路（`card_open`）でだけ変わりうる。これは草案 S1-K5 が「腕で後の機会が変わりうる経路」として保つと書いたものなので、変わってよい。
   - 新しい関数 `redraw_arms(files, opts_base, redraw, seeds) -> ArmsRedrawReport`。まず今の `replay_probes` と同じ 4 つの位相で照合し、一致の最も多い位相を選ぶ。その位相で、種ごとに引き直す。出力は種ごとの機会の列 `[層, 予定の時刻, 腕, since_press_ms, since_focus_ms]` と、抑止の列。
3. `bin/replay.rs`
   - `--arm-seed <u64>`・`--arm-redraws <n>`（種 `seed..seed+n`・既定は 1 回）・`--arm-new-card-ms <ms>`（引き直しでは必須・既定値なし）・`--arm-recorded-key`（元の鍵で引き直しの経路を通す。自己検査用）。どれも `--probes` が要る。
   - 指定が無いときの `--probes` の出力は今のまま。

### テスト（先に書く）

- `arbiter`: `with_arm_seed` で鍵を変えると、候補の時刻と抑止の列が同じで、腕の列だけが変わる。同じ値を渡せば今と同じ。
- `s1_replay`:
  - 元の鍵（`ArmKey::Recorded`）で引き直しの経路を通すと、記録の `probe_arm` の列（層・時刻・腕・経過の量）がすべて再現される。
  - 種を変えると、機会の時刻の集合が同じで、腕の列が変わる（`new_card_ms` が空けより短い合成の 1 日で）。
  - 新しい (a) のカードが長く開いていれば（`new_card_ms` を空けより長く）、次の候補が `card_open` で抑止されうる。開いているカードの経路が効いていることを示す。
  - `arm_redraw: None` の `replay_probes` の出力は、既存の往復テストがすべて緑のまま。

## 道具 2: 解析の script（S1-K2〜K6・S1-R2・R3）

区切りで一度止めてから書く（引き継ぎ §2）。置き場所は `experiments/20261204-stage1-arms-analysis/`。

## 守ること

- 本人の gse-next（v0.1.49）を止めない。12-08 の入れ替えはしない。
- 空欄の値に既定値を置かない。
- NDJSON・打鍵の時刻列を Codex に渡さない（diff だけ）。
