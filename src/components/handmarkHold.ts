// しおり（段 1 の後期・ADR-059）の手跡の窓の側の約束。背景の層（HandmarkStage.tsx）と帯（HandmarkEdgeStrip.tsx）が使う。
// - 挟んだ: Rust が挟んだ時点の 1 枚（StageState）を送る。窓はそれを描いて止め、淡くする。後から来る状態・跡・波紋は描かない。
// - 戻した: Rust が null を送る。窓は止めた 1 枚を普通の濃さで RETURN_SHOW_MS だけ見せ、その後 RETURN_BLEND_MS かけて今の状態へ寄せる。
// - 止めた 1 枚は離れていた長さに依らない（窓は経過を測って描き変えない）。窓は何も保存しない。

/** Rust の `handmark_stage::HOLD_EVENT`。 */
export const HOLD_EVENT = "handmark-hold";
/**
 * Rust の `handmark_stage::FREEZE_EVENT`（ADR-061 D2・記録の一時停止の止め）。`true` で今の 1 枚のまま描き変えない
 * （濃さは変えない・届いた状態は最後の 1 つだけ覚え、跡・波紋は捨てる）。`false` で解き、しおりで止めていなければ
 * 覚えた状態へ寄せる。窓が閉じたら（状態の null）止めも解く。
 */
export const FREEZE_EVENT = "handmark-freeze";
/** 挟んでいる間の濃さ（canvas 全体の不透明度）。 */
export const HOLD_OPACITY = 0.35;
/** 濃さを変える長さ（CSS の transition）。 */
export const HOLD_FADE_MS = 600;
/** 戻したとき、止めた 1 枚を普通の濃さで見せる長さ。 */
export const RETURN_SHOW_MS = 1500;
/** その後、今の状態へ寄せる長さ（ふだんの 250 ms より長くして、移りを見せる）。 */
export const RETURN_BLEND_MS = 1000;

/** 窓のしおりの段階。 */
export type HoldPhase = "none" | "held" | "returning";

/** 届いた状態・跡・波紋を描きに入れるか（止めている間と、戻して 1 枚を見せている間は入れない）。 */
export function acceptsLive(phase: HoldPhase): boolean {
  return phase === "none";
}

/** 段階ごとの濃さ。 */
export function opacityOf(phase: HoldPhase): number {
  return phase === "held" ? HOLD_OPACITY : 1;
}

/** 濃さを canvas に当てる（CSS の transition で寄せる）。 */
export function applyOpacity(canvas: HTMLCanvasElement, phase: HoldPhase): void {
  canvas.style.transition = `opacity ${HOLD_FADE_MS}ms ease`;
  canvas.style.opacity = String(opacityOf(phase));
}
