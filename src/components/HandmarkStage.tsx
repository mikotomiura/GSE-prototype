// 手跡の背景の層(段 1 の後期・ADR-051)。デスクトップの高さの透明な窓の全面に、自然世界(霧・草・粒)を描く。
// 写し方は試作(見本 Version 5)と同じ。ホイールの処理だけが無い(PR 5)。
// - 風・位相・漂い・配置の種は、Rust が打鍵の時刻だけから 250 ms ごとに計算して送る(StageState)。
//   この窓は performance.now() や描画の間隔(dt)から位相・漂い・位置を積まない。粒の位置も草の揺れも、
//   届いた drift・phase・layout_seed の関数で、届いた状態へ 250 ms かけて線形に寄せるだけ
//   (描画の回数は見た目に影響しない・机上の描き直しと一致する)。
// - ポインタ(PR 3): Rust が 16 × 10 の格子の「跡の場」を持ち、32 ms ごとに送る(`handmark-trace`)。窓はそれを
//   次の写しまで線形に寄せ、草 1 本・粒 1 つの位置で双一次補間して読むだけで、跡の値を積まない。
//   場が 1 秒来なければ 0 にする。クリックの波紋は `handmark-ripple` で届き、6 枠に入れて 1.6 秒で消す。
// - 霧: どの入力にも依らない基層(漂いは Rust の drift)。
// - しおり(ADR-059・handmarkHold.ts): 挟んだ時点の 1 枚で止めて淡くし、戻すとその 1 枚を見せてから今へ寄せる。
// 窓は何も保存せず、何も返さない。推定は受け取らない。数値・文字は描かない。
// 描く部分は handmarkStageDraw.ts の純関数(机上の道具と同じ関数・手跡の PR 4)。この部品は受け取りと寄せと時計だけ。
import { useEffect, useRef } from "react";
import { getCurrentWebviewWindow } from "@tauri-apps/api/webviewWindow";
import {
  TRACE_TICK_MS,
  addRipple,
  clearField,
  clearRipples,
  decodeCells,
  fieldIsZero,
  lerpField,
  makeField,
  makeReceiver,
  makeRipples,
  receive,
  receiveRipple,
  rippleAge,
  rippleStart,
  sweepRipples,
  traceExpired,
} from "./handmarkStageTrace";
import type { RippleMessage, TraceMessage } from "./handmarkStageTrace";
import { buildWorld, drawFrame, viewOf } from "./handmarkStageDraw";
import { fitCanvas } from "./handmarkCanvasFit";
import type { RippleView, Shown, View, World } from "./handmarkStageDraw";
import { HOLD_EVENT, RETURN_BLEND_MS, RETURN_SHOW_MS, acceptsLive, applyOpacity } from "./handmarkHold";
import type { HoldPhase } from "./handmarkHold";

/** 状態を知らせるイベント名(src-tauri/src/handmark_stage.rs の STATE_EVENT)。閉じたときは null。 */
const STATE_EVENT = "handmark-state";
/** 跡の場・波紋の種のイベント名(src-tauri/src/handmark_stage.rs の TRACE_EVENT・RIPPLE_EVENT)。 */
const TRACE_EVENT = "handmark-trace";
const RIPPLE_EVENT = "handmark-ripple";
/** 寿命を過ぎた波紋・古い場を、描画が止まっていても消すための時計の知らせの間隔。 */
const CLOCK_TICK_MS = 250;

/** 状態が届く間隔(analysis/handmark/state.rs の TICK_MS)。受け取った状態へこの時間をかけて寄せる。 */
const STATE_TICK_MS = 250;
/** 入力が無い間の描く間隔。 */
const IDLE_FRAME_MS = 100;

/** Rust の StageState(src-tauri/src/analysis/handmark/state.rs)。 */
interface StageStateMessage {
  speed: number;
  irreg: number;
  phase: number;
  drift: number;
  layout_seed: number;
  /** 鏡(ADR-060 D6): 前に受け取った目標からこの時間(ms)で寄せる。無い・null は連続の手跡(250 ms・表示中の値から)。 */
  span_ms?: number | null;
}

/** 鏡の寄せの時間。正の有限の数でなければ null(連続の手跡として扱う)。 */
function spanOf(msg: StageStateMessage): number | null {
  const v = msg.span_ms;
  return typeof v === "number" && Number.isFinite(v) && v > 0 ? v : null;
}

function finite(v: number, fallback: number): number {
  return Number.isFinite(v) ? v : fallback;
}

function shownOf(msg: StageStateMessage): Shown {
  return {
    speed: Math.max(0, finite(msg.speed, 0)),
    irreg: Math.max(0, Math.min(1, finite(msg.irreg, 0))),
    phase: finite(msg.phase, 0),
    drift: finite(msg.drift, 0),
  };
}

export default function HandmarkStage() {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    const ctx = canvas?.getContext("2d") ?? null;
    if (canvas === null || ctx === null) {
      return;
    }
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    let view: View = viewOf(0, 0);

    // ---- 自然世界の要素(数は固定・配置は layout_seed から) ----
    let layoutSeed = -1;
    let world: World = buildWorld(11, 0, 0);
    const rebuild = (seedIn: number): void => {
      layoutSeed = seedIn;
      world = buildWorld(seedIn, view.W, view.H);
    };

    // 画素の大きさと拡大を今の窓に合わせる。描くたびに呼ぶ（拡大が単位行列に戻っても次の 1 枚で戻る・
    // handmarkCanvasFit.ts）。配置は大きさから決まるので、大きさが変わったときだけ作り直す（同じ大きさなら同じ配置）。
    const fit = (): void => {
      const W = window.innerWidth;
      const H = window.innerHeight;
      const sizeChanged = W !== view.W || H !== view.H;
      if (sizeChanged) {
        view = viewOf(W, H);
      }
      fitCanvas(canvas, ctx, view.W, view.H, window.devicePixelRatio);
      if (sizeChanged) {
        rebuild(layoutSeed < 0 ? 11 : layoutSeed);
      }
    };
    fit();

    // ---- 状態(Rust から届く)。from から to へ STATE_TICK_MS かけて線形に寄せる ----
    let active = false;
    let from: Shown = { speed: 0, irreg: 0, phase: 0, drift: 0 };
    let to: Shown = { speed: 0, irreg: 0, phase: 0, drift: 0 };
    let shown: Shown = { speed: 0, irreg: 0, phase: 0, drift: 0 };
    let recvAt = performance.now();
    /** いまの寄せの時間(鏡では窓の長さから決まる値・連続の手跡は STATE_TICK_MS)。 */
    let lerpMs = STATE_TICK_MS;
    // ---- しおり。止めている間・戻して 1 枚を見せている間は、届いた状態を描かずに最後の 1 つだけ覚える ----
    let phase: HoldPhase = "none";
    let latestWhileHeld: StageStateMessage | null = null;
    let returnTimer: number | null = null;
    /** 戻した後、この時刻まで止めた 1 枚から今の状態へ RETURN_BLEND_MS かけて寄せる。 */
    let blendUntil = -Infinity;
    const clearReturnTimer = (): void => {
      if (returnTimer !== null) {
        window.clearTimeout(returnTimer);
        returnTimer = null;
      }
    };

    // ---- ポインタ(Rust から届く跡の場と波紋)。窓は積まず、届いた値を寄せて読むだけ ----
    const fieldFrom = makeField();
    const fieldTo = makeField();
    const fieldShown = makeField();
    const rippleSlots = makeRipples();
    const receiver = makeReceiver();
    let traceRecvAt = performance.now();
    /** 最後に場を受け取った時刻。まだなら -Infinity(期限切れ扱い)。 */
    let lastTraceAt = -Infinity;
    /** 場に 0 でない値がある(描画を絞らない)。 */
    let fieldLive = false;

    const resetPointer = (): void => {
      clearField(fieldFrom);
      clearField(fieldTo);
      clearField(fieldShown);
      clearRipples(rippleSlots);
      lastTraceAt = -Infinity;
      fieldLive = false;
    };

    // 波紋の枠(6 つ)を、描く関数へ渡す形(0〜1 の経過)にする。毎回作り直し、溜めない。
    const rippleViews = (now: number) => {
      const ripples: RippleView[] = [];
      for (const rp of rippleSlots.ripples) {
        const t = rippleAge(rp, now);
        if (t !== null) ripples.push({ x: rp.x, y: rp.y, t });
      }
      return ripples;
    };

    // 届いた状態を受け取り、いま見せている値からその状態へ寄せ始める。null は窓が閉じたこと。
    const onState = (msg: StageStateMessage | null): void => {
      if (msg === null) {
        // しおりの止めも解く(窓が閉じたら止めた 1 枚は要らない)。
        phase = "none";
        latestWhileHeld = null;
        blendUntil = -Infinity;
        clearReturnTimer();
        applyOpacity(canvas, phase);
        // 窓が閉じた: 状態も、場も波紋も消す(世代は次に開いたとき進んだ値が届く)。
        active = false;
        resetPointer();
        fit();
        ctx.clearRect(0, 0, view.W, view.H);
        return;
      }
      if (!acceptsLive(phase)) {
        latestWhileHeld = msg;
        return;
      }
      const next = shownOf(msg);
      const span = spanOf(msg);
      // 戻した直後は、止めた 1 枚から寄せ続ける(起点を動かさず、行き先だけを今の状態にする)。
      if (performance.now() < blendUntil && msg.layout_seed === layoutSeed) {
        to = next;
        kick();
        return;
      }
      // 種が替わったとき(日が変わった・取り直した)は、寄せずにそのまま置く。
      const seedChanged = Number.isFinite(msg.layout_seed) && msg.layout_seed !== layoutSeed;
      if (seedChanged) {
        rebuild(msg.layout_seed);
      }
      if (!active || seedChanged) {
        // 開いたとき・種が替わったときは、現在値をそのまま置く。
        from = next;
        shown = next;
        active = true;
        kick();
      } else {
        // 鏡では、表示中の値ではなく前に受け取った目標から寄せる(画面が前の窓より前の記号に依らない・
        // proof.md の仮定 A2)。連続の手跡は今までどおり表示中の値から。
        from = span === null ? shown : to;
      }
      to = next;
      lerpMs = span ?? STATE_TICK_MS;
      recvAt = performance.now();
    };

    // 止めた 1 枚を描く(挟んだとき・止めている間に大きさが変わったとき)。跡と波紋は消してある。
    const drawHeld = (): void => {
      fit();
      drawFrame(ctx, world, view, shown, fieldShown, rippleViews(performance.now()), reduceMotion ? 0.3 : 1);
    };

    // 挟んだ: その 1 枚を置いて描き、止めて淡くする。戻した: 1 枚を普通の濃さで見せてから今へ寄せる。
    const onHold = (msg: StageStateMessage | null): void => {
      if (msg !== null) {
        clearReturnTimer();
        blendUntil = -Infinity;
        latestWhileHeld = null;
        if (Number.isFinite(msg.layout_seed) && msg.layout_seed !== layoutSeed) {
          rebuild(msg.layout_seed);
        }
        const held = shownOf(msg);
        from = held;
        to = held;
        shown = held;
        active = true;
        resetPointer();
        phase = "held";
        stopLoop();
        drawHeld();
        applyOpacity(canvas, phase);
        return;
      }
      if (phase !== "held") {
        return;
      }
      phase = "returning";
      applyOpacity(canvas, phase);
      returnTimer = window.setTimeout(() => {
        returnTimer = null;
        phase = "none";
        recvAt = performance.now();
        blendUntil = recvAt + RETURN_BLEND_MS;
        from = shown;
        const latest = latestWhileHeld;
        latestWhileHeld = null;
        if (latest !== null) {
          onState(latest);
        }
        kick();
      }, RETURN_SHOW_MS);
    };

    let frame: number | null = null;
    let idleTimer: number | null = null;
    const stopLoop = (): void => {
      if (frame !== null) {
        cancelAnimationFrame(frame);
        frame = null;
      }
      if (idleTimer !== null) {
        window.clearTimeout(idleTimer);
        idleTimer = null;
      }
    };
    const loop = (now: number): void => {
      frame = null;
      if (!active || phase !== "none") {
        return;
      }
      const k =
        now < blendUntil
          ? Math.min(1, (now - (blendUntil - RETURN_BLEND_MS)) / RETURN_BLEND_MS)
          : Math.min(1, (now - recvAt) / lerpMs);
      shown = {
        speed: from.speed + (to.speed - from.speed) * k,
        irreg: from.irreg + (to.irreg - from.irreg) * k,
        phase: from.phase + (to.phase - from.phase) * k,
        drift: from.drift + (to.drift - from.drift) * k,
      };
      // 跡の場: 届いた場へ次の写しまで線形に寄せる。1 秒来なければ 0(描画の回数では積まない)。
      sweepPointer(now);
      lerpField(fieldFrom, fieldTo, (now - traceRecvAt) / TRACE_TICK_MS, fieldShown);
      fit();
      drawFrame(ctx, world, view, shown, fieldShown, rippleViews(now), reduceMotion ? 0.3 : 1);
      if (
        now < blendUntil ||
        shown.speed > 0 ||
        to.speed > 0 ||
        fieldLive ||
        now - traceRecvAt < TRACE_TICK_MS * 2 ||
        rippleSlots.ripples.some((rp) => rippleAge(rp, now) !== null)
      ) {
        frame = requestAnimationFrame(loop);
      } else {
        // 風が無い間は霧と粒の漂いだけを 1 秒に約 10 回描く(負荷を抑える)。
        idleTimer = window.setTimeout(() => {
          idleTimer = null;
          frame = requestAnimationFrame(loop);
        }, IDLE_FRAME_MS);
      }
    };
    // 寿命を過ぎた波紋を消し、場が 1 秒来なければ場を 0 にする(描画が止まっていても時計の知らせで呼ぶ)。
    const sweepPointer = (now: number): void => {
      sweepRipples(rippleSlots, now);
      if (fieldLive && traceExpired(lastTraceAt, now)) {
        clearField(fieldFrom);
        clearField(fieldTo);
        clearField(fieldShown);
        fieldLive = false;
      }
    };

    // 届いた場を受ける。世代が進んだら場と波紋を消し、古い・遅れすぎた値は捨てる。
    const onTrace = (msg: TraceMessage): void => {
      if (!acceptsLive(phase)) {
        return;
      }
      const now = performance.now();
      const v = receive(receiver, msg, now);
      if (v.reset) {
        resetPointer();
      }
      if (!v.use) {
        return;
      }
      // 寄せ始める値は、いま見せている値
      lerpField(fieldFrom, fieldTo, (now - traceRecvAt) / TRACE_TICK_MS, fieldShown);
      fieldFrom.bend.set(fieldShown.bend);
      fieldFrom.pullX.set(fieldShown.pullX);
      fieldFrom.pullY.set(fieldShown.pullY);
      if (!decodeCells(msg.cells, fieldTo)) {
        return;
      }
      traceRecvAt = now;
      lastTraceAt = now;
      fieldLive = !fieldIsZero(fieldTo);
      if (active) kick();
    };

    // 届いた波紋の種を 6 枠のどれかへ入れる(窓の時計で年齢を決める)。
    const onRipple = (msg: RippleMessage): void => {
      if (!acceptsLive(phase)) {
        return;
      }
      const now = performance.now();
      if (!receiveRipple(receiver, msg, now)) {
        return;
      }
      if (Number.isFinite(msg.x) && Number.isFinite(msg.y)) {
        // 始まりは押された時刻(届くまでの遅れの違いで出始めがばらつかないように)
        addRipple(rippleSlots, msg.x, msg.y, rippleStart(receiver, msg.tMs, now));
        if (active) kick();
      }
    };

    // 風が起きたら、絞っていた描画をすぐ戻す。
    function kick(): void {
      if (phase !== "none") {
        return;
      }
      if (idleTimer !== null) {
        window.clearTimeout(idleTimer);
        idleTimer = null;
      }
      if (frame === null) {
        frame = requestAnimationFrame(loop);
      }
    }

    const onResize = (): void => {
      fit();
      // 止めている間はループが回らないので、大きさが変わったら止めた 1 枚を描き直す(消えたままにしない)
      if (active && phase !== "none") {
        drawHeld();
      }
    };
    window.addEventListener("resize", onResize);
    const clockTimer = window.setInterval(() => {
      sweepPointer(performance.now());
    }, CLOCK_TICK_MS);

    let disposed = false;
    let unlisten: (() => void) | null = null;
    let unlistenTrace: (() => void) | null = null;
    let unlistenRipple: (() => void) | null = null;
    let unlistenHold: (() => void) | null = null;
    const win = getCurrentWebviewWindow();
    win
      .listen<StageStateMessage | null>(HOLD_EVENT, (event) => {
        onHold(event.payload);
      })
      .then((fn) => {
        if (disposed) fn();
        else unlistenHold = fn;
      })
      .catch(() => {});
    // listen に失敗したら背景は動かないだけ。
    win
      .listen<StageStateMessage | null>(STATE_EVENT, (event) => {
        onState(event.payload);
      })
      .then((fn) => {
        if (disposed) fn();
        else unlisten = fn;
      })
      .catch(() => {});
    win
      .listen<TraceMessage>(TRACE_EVENT, (event) => {
        onTrace(event.payload);
      })
      .then((fn) => {
        if (disposed) fn();
        else unlistenTrace = fn;
      })
      .catch(() => {});
    win
      .listen<RippleMessage>(RIPPLE_EVENT, (event) => {
        onRipple(event.payload);
      })
      .then((fn) => {
        if (disposed) fn();
        else unlistenRipple = fn;
      })
      .catch(() => {});

    return () => {
      disposed = true;
      active = false;
      window.removeEventListener("resize", onResize);
      if (frame !== null) cancelAnimationFrame(frame);
      if (idleTimer !== null) window.clearTimeout(idleTimer);
      window.clearInterval(clockTimer);
      clearReturnTimer();
      if (unlistenHold !== null) unlistenHold();
      if (unlisten !== null) unlisten();
      if (unlistenTrace !== null) unlistenTrace();
      if (unlistenRipple !== null) unlistenRipple();
    };
  }, []);

  return (
    <canvas
      ref={canvasRef}
      style={{
        position: "fixed",
        inset: 0,
        width: "100vw",
        height: "100vh",
        display: "block",
        background: "transparent",
        pointerEvents: "none",
      }}
    />
  );
}
