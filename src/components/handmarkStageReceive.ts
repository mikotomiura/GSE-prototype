// 手跡の背景の層が状態を受け取ったときの寄せ方(HandmarkStage.tsx の onState から切り出した純関数)。
// 帯の receiveStrip(handmarkStripFrame.ts)と同じ規則:
// - 開いたとき・種が替わったときは、寄せずにそのまま置く。
// - 鏡(ADR-060 D6・span_ms あり)は、表示中の値ではなく前に受け取った目標から span_ms で寄せる
//   (画面が前の窓より前の記号に依らない・proof.md の仮定 A2)。
// - 連続の手跡(span_ms が無い・不正)は、表示中の値から 250 ms で寄せる。
import type { Shown } from "./handmarkStageDraw";

/** 状態が届く間隔(analysis/handmark/state.rs の TICK_MS)。連続の手跡はこの時間をかけて寄せる。 */
export const STATE_TICK_MS = 250;

/** 寄せの状態。`shown` は表示中の値(描くたびに部品が更新する)。 */
export interface StageBlend {
  active: boolean;
  from: Shown;
  to: Shown;
  shown: Shown;
  lerpMs: number;
}

/** 鏡の寄せの時間。正の有限の数でなければ null(連続の手跡として扱う)。 */
export function spanOf(spanMs: number | null | undefined): number | null {
  return typeof spanMs === "number" && Number.isFinite(spanMs) && spanMs > 0 ? spanMs : null;
}

/** 状態 `next` を受け取った後の寄せの状態。 */
export function receiveStage(
  st: StageBlend,
  next: Shown,
  seedChanged: boolean,
  spanMs: number | null | undefined
): StageBlend {
  const span = spanOf(spanMs);
  const lerpMs = span ?? STATE_TICK_MS;
  if (!st.active || seedChanged) {
    return { active: true, from: next, to: next, shown: next, lerpMs };
  }
  return { ...st, from: span === null ? st.shown : st.to, to: next, lerpMs };
}
