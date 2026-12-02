import React, { useCallback, useEffect, useRef, useState } from "react";
import { invoke } from "@tauri-apps/api/core";
import { listen } from "@tauri-apps/api/event";
import { buildWorld, drawFrame, viewOf } from "./handmarkStageDraw";
import type { Shown, World } from "./handmarkStageDraw";
import { makeField } from "./handmarkStageTrace";
import { fitCanvas } from "./handmarkCanvasFit";

// 段 1 の鏡の本人の課題(ADR-060 D6・.steering/20261202-stage1-mirror/ 判断 6〜9)。
// - 2 枚の面のどちらが今の自分の打鍵で動いているかを、10 秒見てから選ぶ。全 6 回。
// - 面の状態は Rust が窓の境でだけ送る(mirror-task-state)。この部品は前に受け取った目標から span_ms で寄せて
//   描くだけで、位相や位置を積まない(proof.md の仮定 A2・背景の手跡と同じ規則)。2 枚は同じ規則で描く。
// - 正誤・条件・今の面の側は受け取らない(本人に返さない)。
// - 打ち込み欄の文字は、この部品の中だけにあり、どこにも送らない・保存しない(data-privacy ルール 1)。

/** 課題の様子を受け取るイベント名(src-tauri/src/lib.rs の MIRROR_EVENT)。閉じたときは null。 */
const MIRROR_EVENT = "mirror-task-state";
/** 1 枚の面の大きさ(CSS の px)。 */
const PANEL_W = 200;
const PANEL_H = 130;

/** Rust の StageState。 */
interface StageStateMessage {
  speed: number;
  irreg: number;
  phase: number;
  drift: number;
  layout_seed: number;
}

/** Rust の TaskView(analysis/handmark/mirror/task.rs)。 */
interface TaskView {
  trial: number;
  trials: number;
  phase: "ready" | "running" | "choose" | "done";
  left: StageStateMessage;
  right: StageStateMessage;
  span_ms: number;
}

interface MirrorTaskCardProps {
  session: number;
  onResize: (size: { w: number; h: number } | null) => void;
  onDone: () => void;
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

function lerp(a: Shown, b: Shown, k: number): Shown {
  return {
    speed: a.speed + (b.speed - a.speed) * k,
    irreg: a.irreg + (b.irreg - a.irreg) * k,
    phase: a.phase + (b.phase - a.phase) * k,
    drift: a.drift + (b.drift - a.drift) * k,
  };
}

/** 1 枚の面の寄せの状態(前に受け取った目標 from から、届いた目標 to へ)。 */
interface PanelState {
  seed: number;
  world: World | null;
  from: Shown;
  to: Shown;
}

function emptyPanel(): PanelState {
  const z: Shown = { speed: 0, irreg: 0, phase: 0, drift: 0 };
  return { seed: -1, world: null, from: z, to: z };
}

/** 届いた目標を受ける。種が替わった(新しい試行)ときは寄せずに置く。 */
function receivePanel(p: PanelState, msg: StageStateMessage): PanelState {
  const next = shownOf(msg);
  if (p.world === null || msg.layout_seed !== p.seed) {
    return { seed: msg.layout_seed, world: buildWorld(msg.layout_seed, PANEL_W, PANEL_H), from: next, to: next };
  }
  return { ...p, from: p.to, to: next };
}

const MirrorTaskCard: React.FC<MirrorTaskCardProps> = ({ session, onResize, onDone }) => {
  const [view, setView] = useState<TaskView | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const cardRef = useRef<HTMLDivElement | null>(null);
  const leftRef = useRef<HTMLCanvasElement | null>(null);
  const rightRef = useRef<HTMLCanvasElement | null>(null);
  const inputRef = useRef<HTMLInputElement | null>(null);
  const panels = useRef<{ left: PanelState; right: PanelState; recvAt: number; spanMs: number; changedAt: number }>({
    left: emptyPanel(),
    right: emptyPanel(),
    recvAt: 0,
    spanMs: 250,
    changedAt: 0,
  });
  // 止まった後でも、画面が最後の目標へ寄せ終わるまでは左右を押せない(届くのが遅れたときの備え)
  const [settled, setSettled] = useState(false);
  const settleTimer = useRef<number | null>(null);
  const frame = useRef<number | null>(null);
  const field = useRef(makeField());

  // ---- 描く(2 枚を同じ時計・同じ寄せで) ----
  const draw = useCallback((now: number) => {
    frame.current = null;
    const st = panels.current;
    const k = Math.min(1, Math.max(0, (now - st.recvAt) / st.spanMs));
    const pairs: Array<[HTMLCanvasElement | null, PanelState]> = [
      [leftRef.current, st.left],
      [rightRef.current, st.right],
    ];
    for (const [canvas, p] of pairs) {
      const ctx = canvas?.getContext("2d") ?? null;
      if (canvas === null || ctx === null || p.world === null) continue;
      fitCanvas(canvas, ctx, PANEL_W, PANEL_H, window.devicePixelRatio);
      drawFrame(ctx, p.world, viewOf(PANEL_W, PANEL_H), lerp(p.from, p.to, k), field.current, [], 1);
    }
    if (k < 1) {
      frame.current = requestAnimationFrame(draw);
    }
  }, []);

  const kick = useCallback(() => {
    if (frame.current === null) frame.current = requestAnimationFrame(draw);
  }, [draw]);

  const receive = useCallback(
    (v: TaskView | null) => {
      setView(v);
      if (v === null) return;
      const st = panels.current;
      const prevL = st.left.to;
      const prevR = st.right.to;
      st.left = receivePanel(st.left, v.left);
      st.right = receivePanel(st.right, v.right);
      const now = performance.now();
      st.recvAt = now;
      st.spanMs = Number.isFinite(v.span_ms) && v.span_ms > 0 ? v.span_ms : 250;
      const same = (a: Shown, b: Shown) =>
        a.speed === b.speed && a.irreg === b.irreg && a.phase === b.phase && a.drift === b.drift;
      if (!same(prevL, st.left.to) || !same(prevR, st.right.to)) st.changedAt = now;
      if (settleTimer.current !== null) {
        window.clearTimeout(settleTimer.current);
        settleTimer.current = null;
      }
      if (v.phase === "choose") {
        const wait = Math.max(0, st.changedAt + st.spanMs - now);
        if (wait === 0) setSettled(true);
        else {
          setSettled(false);
          settleTimer.current = window.setTimeout(() => setSettled(true), wait);
        }
      } else {
        setSettled(false);
      }
      kick();
    },
    [kick],
  );

  useEffect(() => {
    invoke<TaskView | null>("get_mirror_task")
      .then(receive)
      // ⚠️ 読めないときは何も出さない(安全側・typescript-standards ルール 5)
      .catch((e) => console.warn("get_mirror_task failed:", e));
    const unlisten = listen<TaskView | null>(MIRROR_EVENT, (event) => receive(event.payload));
    return () => {
      unlisten.then((f) => f());
      if (frame.current !== null) cancelAnimationFrame(frame.current);
      if (settleTimer.current !== null) window.clearTimeout(settleTimer.current);
    };
  }, [receive]);

  useEffect(() => {
    const el = cardRef.current;
    if (!el) return;
    const report = () => {
      const w = el.offsetWidth;
      const h = el.offsetHeight;
      if (w > 0 && h > 0) onResize({ w, h });
    };
    report();
    const ro = new ResizeObserver(report);
    ro.observe(el);
    return () => {
      ro.disconnect();
      onResize(null);
    };
  }, [onResize]);

  // 動き始めたら打ち込み欄を空にして焦点を置く(前の試行の文字を残さない)
  const phase = view?.phase ?? "ready";
  useEffect(() => {
    if (phase === "running" && inputRef.current) {
      inputRef.current.value = "";
      inputRef.current.focus();
    }
    if (phase === "done") onDone();
  }, [phase, view?.trial, onDone]);

  const call = async (cmd: string, args: Record<string, unknown>) => {
    if (busy) return;
    setBusy(true);
    setError(null);
    try {
      await invoke(cmd, { session, ...args });
    } catch (e) {
      console.error(`${cmd} failed:`, e);
      setError(typeof e === "string" ? e : "記録に失敗しました。もう一度お試しください。");
    } finally {
      setBusy(false);
    }
  };

  const trials = view?.trials ?? 6;
  const n = Math.min(trials, (view?.trial ?? 0) + 1);
  const lead =
    phase === "running"
      ? "下の欄に何か打ってください。10 秒たつと絵が止まります。"
      : phase === "choose"
        ? "今の打鍵で動いていたのはどちらでしたか。"
        : "2 枚の絵のうち、片方はいまのあなたの打鍵で、もう片方は別の日の打鍵で動きます。";

  return (
    <div
      ref={cardRef}
      className="probe-card probe-card-pop"
      style={{
        position: "absolute",
        right: 0,
        top: 0,
        width: `${PANEL_W * 2 + 8}px`,
        padding: "1rem 1.2rem",
        background: "rgba(28, 30, 38, 0.97)",
        color: "#f2f2f4",
        borderRadius: "12px",
        boxShadow: "0 8px 28px rgba(0,0,0,0.4)",
        fontSize: "0.9rem",
        zIndex: 9999,
      }}
    >
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: "0.5rem" }}>
        <span style={{ fontWeight: 600 }}>どちらが自分か</span>
        <span style={{ opacity: 0.7, fontSize: "0.8rem" }}>
          {n} / {trials}
        </span>
      </div>
      <div style={{ fontSize: "0.82rem", lineHeight: 1.5, marginBottom: "0.6rem", minHeight: "2.5em" }}>{lead}</div>
      <div style={{ display: "flex", gap: "8px" }}>
        {[leftRef, rightRef].map((ref, i) => (
          <canvas
            key={i}
            ref={ref}
            aria-hidden="true"
            style={{
              width: `${PANEL_W}px`,
              height: `${PANEL_H}px`,
              borderRadius: "8px",
              background: "linear-gradient(#5b6b72, #3d4a43)",
            }}
          />
        ))}
      </div>
      <input
        ref={inputRef}
        type="text"
        aria-label="打ち込み欄(保存しません)"
        placeholder={phase === "running" ? "ここに打つ(保存しません)" : ""}
        autoComplete="off"
        autoCorrect="off"
        spellCheck={false}
        disabled={phase !== "running"}
        style={{
          width: "100%",
          boxSizing: "border-box",
          marginTop: "0.6rem",
          padding: "0.4rem",
          borderRadius: "6px",
          border: "1px solid rgba(255,255,255,0.3)",
          background: "rgba(255,255,255,0.06)",
          color: "#f2f2f4",
        }}
      />
      <div style={{ display: "flex", gap: "0.5rem", marginTop: "0.7rem" }}>
        {phase === "choose" ? (
          <>
            <button
              type="button"
              onClick={() => call("mirror_task_choose", { side: "left" })}
              disabled={busy || !settled}
              style={{ flex: 1, padding: "0.5rem", cursor: "pointer" }}
            >
              左
            </button>
            <button
              type="button"
              onClick={() => call("mirror_task_choose", { side: "right" })}
              disabled={busy || !settled}
              style={{ flex: 1, padding: "0.5rem", cursor: "pointer" }}
            >
              右
            </button>
          </>
        ) : (
          <button
            type="button"
            onClick={() => call("mirror_task_begin", {})}
            disabled={busy || phase !== "ready"}
            style={{ flex: 1, padding: "0.5rem", cursor: "pointer" }}
          >
            {phase === "running" ? "見ています…" : "始める"}
          </button>
        )}
        <button
          type="button"
          onClick={() => call("mirror_task_quit", {})}
          disabled={busy}
          style={{ padding: "0.5rem", cursor: "pointer" }}
        >
          今日はやめる
        </button>
      </div>
      {error && (
        <div role="alert" style={{ marginTop: "0.6rem", fontSize: "0.78rem", color: "#ffb4b4", lineHeight: 1.4 }}>
          {error}
        </div>
      )}
    </div>
  );
};

export default MirrorTaskCard;
