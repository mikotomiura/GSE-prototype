# design

## 1. 草を消す
- `handmarkStageDraw.ts`: `drawNature` の「草の群れ」のループと、それだけが使う `baseSway`・`gustAt`・`wind` を消す。`World` の `blades` と作る処理（`buildWorld`）を消す。草の数などの定数も。`dualStroke` は波紋が使うので残す。
- `HandmarkStage.tsx`・`handmarkStageTrace.ts`・`handmarkStoppedDraw.ts` のコメントの「草」を直す（跡の場の `bend` は粒が使わないなら残す理由を確かめる）。
- 鏡・止まりの層（`handmarkStoppedDraw.ts`）が `world.blades` を使っていないか確かめる。

## 2. 一時停止の止め
- Rust: `handmark_stage::FREEZE_EVENT = "handmark-freeze"`（payload は bool）。`handmark_driver::Effect::Freeze(bool)`（行き先 Window）。
  - `on_paused`: 窓が開いていて状態が変わったら `Freeze(paused)`。
  - `open_window`: 一時停止中なら `Freeze(true)` を `OpenWindow` の後に出す。
  - 閉じたときは送らない（窓は `STATE_EVENT` の null で止めを解く）。
- `lib.rs` の `run_handmark_effects`: 背景と帯の `emit_freeze` へ。
- TS: `handmarkHold.ts` に `FREEZE_EVENT` を置く。背景と帯は `frozen` の旗を持ち、
  - 描画のループ・`kick` を止める。届いた状態はしおりと同じく最後の 1 つだけ覚え、跡・波紋は捨てる（帯は近さを受けても描かない）。
  - 止めに入ったら予約した描画を取り消す（いま描いてある 1 枚が残る）。大きさが変わった・見えるようになった・アイコンの写しが替わったときは止めた 1 枚を描き直す。
  - 解いたら、しおりで止めていなければ覚えた状態を受けて描画を戻す。
  - 窓が閉じた（state null）ら旗を下ろす。
- 検査: TS の `FREEZE_EVENT` が Rust の定数と一致する（`handmark_guard.rs` の既存の一致の検査に足す）。

## 3. テスト戦略
- 駆動役: 一時停止の入り・出で `Freeze` が出る／窓を閉じている間は出ない／一時停止中に開くと出る。
- TS は tsc と既存の vitest（あれば）。描画は実機（G-GEAR の確かめ直し）。
