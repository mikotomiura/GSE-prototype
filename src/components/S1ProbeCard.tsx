import React, { useEffect, useRef, useState } from "react";
import { invoke } from "@tauri-apps/api/core";
import { listen } from "@tauri-apps/api/event";
import type { ProgressFeel, SkipReason } from "../probeTypes";
import { PROGRESS_AWAY, PROGRESS_CHOICES } from "../probeTypes";

/** 答えのキーの状態（backend の `S1AnswerKeysView`）。 */
interface AnswerKeys {
  active: boolean;
  modifier: string;
}

interface S1ProbeCardProps {
  probeId: string;
  /** カードの実寸（logical px）を親へ。非表示時は null。 */
  onResize: (size: { w: number; h: number } | null) => void;
  /** 記録できたら親に状態を取り直させる。 */
  onDone: () => void;
}

/**
 * 段 1 のプローブのカード（2026-11-28 の判断 23・24: 「作業は進みましたか」を 1 回押すだけ）。
 * 何をしていたか（活動の類）は聞かない。1 回押せば送って閉じる。送るボタンは無い。
 * ★ 判断は backend（どのカードを出すか・`stratum`・窓）。ここは答えを送るだけ。
 * ⚠️ 自由記述を置かない・理由を問わない（ADR-031 D3・data-privacy ルール 7）。
 * ★ 答えのキー（macOS ⌥・Windows Ctrl＋Alt と 1〜4、0 で閉じる）は backend が登録して答える。ここは
 *   登録できているあいだだけキーの印を出す（`s1_answer_keys`。登録に失敗・2 分の期限の後はボタンだけ）。
 */
const S1ProbeCard: React.FC<S1ProbeCardProps> = ({ probeId, onResize, onDone }) => {
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const shownAt = useRef(Date.now());
  const cardRef = useRef<HTMLDivElement | null>(null);
  const [keys, setKeys] = useState<AnswerKeys>({ active: false, modifier: "" });

  useEffect(() => {
    let alive = true;
    let unlisten: (() => void) | null = null;
    // ★ 受け口を先に開いてから今の状態を読む。読んだ結果は通知がまだ来ていないときだけ使う
    //   （後から来た通知を古い読みで巻き戻さない・/cross-review の Codex）。
    let heard = false;
    listen<AnswerKeys>("s1_answer_keys", (ev) => {
      heard = true;
      if (alive) setKeys(ev.payload);
    })
      .then((u) => {
        if (!alive) {
          u();
          return;
        }
        unlisten = u;
        return invoke<AnswerKeys>("get_s1_answer_keys").then((k) => {
          if (alive && !heard) setKeys(k);
        });
      })
      .catch((e) => console.error("s1 answer keys state failed:", e));
    return () => {
      alive = false;
      unlisten?.();
    };
  }, []);
  const keyHint = (digit: number) =>
    keys.active ? (
      <span style={{ display: "block", fontSize: "0.68rem", opacity: 0.55, marginTop: "0.15rem" }}>
        {keys.modifier}
        {digit}
      </span>
    ) : null;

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

  const submitProgress = async (progress: ProgressFeel) => {
    if (submitting) return;
    setSubmitting(true);
    setError(null);
    try {
      await invoke("record_probe_progress", {
        probeId,
        progress,
        latencyMs: Date.now() - shownAt.current,
      });
      onDone();
    } catch (e) {
      console.error("record_probe_progress failed (keeping card for retry):", e);
      setError(typeof e === "string" ? e : "記録に失敗しました。もう一度お試しください。");
    } finally {
      setSubmitting(false);
    }
  };

  const submitSkip = async (reason: SkipReason) => {
    if (submitting) return;
    setSubmitting(true);
    setError(null);
    try {
      await invoke("record_probe_skip", {
        probeId,
        skipReason: reason,
        latencyMs: Date.now() - shownAt.current,
      });
      onDone();
    } catch (e) {
      console.error("record_probe_skip failed (keeping card for retry):", e);
      setError(typeof e === "string" ? e : "記録に失敗しました。もう一度お試しください。");
    } finally {
      setSubmitting(false);
    }
  };

  const choiceStyle: React.CSSProperties = {
    flex: 1,
    padding: "0.7rem 0.3rem",
    fontSize: "0.92rem",
    cursor: "pointer",
    borderRadius: "8px",
    border: "1px solid rgba(255,255,255,0.25)",
    background: "rgba(255,255,255,0.06)",
    color: "#f2f2f4",
  };
  const linkStyle: React.CSSProperties = {
    background: "none",
    border: "none",
    color: "#f2f2f4",
    opacity: 0.6,
    fontSize: "0.74rem",
    cursor: "pointer",
    padding: "0.2rem 0.3rem",
  };

  return (
    <div
      ref={cardRef}
      className="probe-card probe-card-pop"
      style={{
        position: "absolute",
        right: 0,
        top: 0,
        width: "360px",
        padding: "1rem 1.1rem 0.7rem",
        background: "rgba(28, 30, 38, 0.97)",
        color: "#f2f2f4",
        borderRadius: "12px",
        boxShadow: "0 8px 28px rgba(0,0,0,0.4)",
        fontSize: "0.9rem",
        zIndex: 9999,
      }}
    >
      <div style={{ fontWeight: 600, fontSize: "1rem" }}>作業は進みましたか</div>
      <div style={{ fontSize: "0.76rem", opacity: 0.7, marginBottom: "0.7rem" }}>カードが出る前の30秒について</div>

      <div role="group" aria-label="作業の進み" style={{ display: "flex", gap: "0.4rem" }}>
        {PROGRESS_CHOICES.map((c, i) => (
          <button key={c.value} onClick={() => submitProgress(c.value)} disabled={submitting} style={choiceStyle}>
            {c.label}
            {keyHint(i + 1)}
          </button>
        ))}
      </div>
      <div style={{ marginTop: "0.5rem" }}>
        <button
          onClick={() => submitProgress(PROGRESS_AWAY.value)}
          disabled={submitting}
          style={{ ...choiceStyle, width: "100%", flex: "none", fontSize: "0.85rem" }}
        >
          {PROGRESS_AWAY.label}
          {keys.active && (
            <span style={{ fontSize: "0.68rem", opacity: 0.55, marginLeft: "0.5rem" }}>
              {keys.modifier}
              {PROGRESS_CHOICES.length + 1}
            </span>
          )}
        </button>
      </div>

      <div style={{ display: "flex", justifyContent: "flex-end", gap: "0.4rem", marginTop: "0.5rem" }}>
        <button onClick={() => submitSkip("dont_remember")} disabled={submitting} style={linkStyle}>
          思い出せない
        </button>
        <button onClick={() => submitSkip("dismissed")} disabled={submitting} style={linkStyle}>
          閉じる{keys.active ? `（${keys.modifier}0）` : ""}
        </button>
      </div>

      {error && (
        <div role="alert" style={{ marginTop: "0.5rem", fontSize: "0.78rem", color: "#ffb4b4", lineHeight: 1.4 }}>
          {error}
        </div>
      )}
    </div>
  );
};

export default S1ProbeCard;
