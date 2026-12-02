// 手跡の背景の層の寄せの規則のテスト（HandmarkStage.tsx の onState・ADR-060 D6）。
// 実行: node --test scripts/handmark-stage-receive.test.mjs（Node 22.18 以上は .ts の型を除いて読む）
import { test } from "node:test";
import assert from "node:assert/strict";
import { STATE_TICK_MS, receiveStage, spanOf } from "../src/components/handmarkStageReceive.ts";

const s = (speed) => ({ speed, irreg: 0.5, phase: speed * 2, drift: speed * 3 });
const closed = { active: false, from: s(0), to: s(0), shown: s(0), lerpMs: STATE_TICK_MS };

test("開いたときは寄せずにそのまま置く（鏡でも連続でも）", () => {
  for (const span of [null, 1750]) {
    const b = receiveStage(closed, s(4), false, span);
    assert.equal(b.active, true);
    assert.deepEqual([b.from, b.to, b.shown], [s(4), s(4), s(4)]);
  }
});

test("種が替わったときは寄せずにそのまま置く", () => {
  const open = { active: true, from: s(1), to: s(2), shown: s(1.5), lerpMs: 1750 };
  const b = receiveStage(open, s(7), true, 1750);
  assert.deepEqual([b.from, b.to, b.shown], [s(7), s(7), s(7)]);
});

test("鏡: 表示中の値ではなく前に受け取った目標から span_ms で寄せる", () => {
  // 寄せの途中（表示は 1.5）で次が届いても、起点は前の目標 2（画面が前の窓より前の記号に依らない）
  const open = { active: true, from: s(1), to: s(2), shown: s(1.5), lerpMs: 1750 };
  const b = receiveStage(open, s(3), false, 1750);
  assert.deepEqual([b.from, b.to], [s(2), s(3)]);
  assert.equal(b.lerpMs, 1750);
  assert.deepEqual(b.shown, s(1.5), "表示中の値は描くときに部品が進める");
});

test("連続の手跡: span が無い・不正なら表示中の値から 250 ms", () => {
  const open = { active: true, from: s(1), to: s(2), shown: s(1.5), lerpMs: STATE_TICK_MS };
  for (const bad of [null, undefined, 0, -5, Number.NaN, Number.POSITIVE_INFINITY]) {
    const b = receiveStage(open, s(3), false, bad);
    assert.deepEqual([b.from, b.to], [s(1.5), s(3)], String(bad));
    assert.equal(b.lerpMs, STATE_TICK_MS, String(bad));
  }
});

test("spanOf は正の有限の数だけを通す", () => {
  assert.equal(spanOf(1750), 1750);
  for (const bad of [null, undefined, 0, -1, Number.NaN, Number.POSITIVE_INFINITY]) {
    assert.equal(spanOf(bad), null, String(bad));
  }
});
