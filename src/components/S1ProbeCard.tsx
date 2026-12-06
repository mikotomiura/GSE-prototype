import React, { useEffect, useRef, useState } from "react";
import { invoke } from "@tauri-apps/api/core";
import { listen } from "@tauri-apps/api/event";
import type { ProgressFeel, S1AnswerKeys, SkipReason } from "../probeTypes";
import { PROGRESS_AWAY, PROGRESS_CHOICES } from "../probeTypes";

interface S1ProbeCardProps {
  probeId: string;
  /** カードの実寸（logical px）を親へ。非表示時は null。 */
  onResize: (size: { w: number; h: number } | null) => void;
  /** 記録できたら親に状態を取り直させる。 */
  onDone: () => void;
}

/**
 * 段 1 のプローブのカード（ADR-058: 「作業は進みましたか」を 1 回押すだけ）。
 * 何をしていたか（活動の類）は聞かない。1 回押せば送って閉じる。送るボタンは無い。
 * ★ 判断と記録は backend（どのカードを出すか・窓・回答の遅れ）。ここはボタンを描いて押下を送るだけ。
 * ★ 答えのキー（macOS ⌥・Windows Ctrl＋Alt と 1〜4、0 で閉じる）は backend が登録して答える。ここは
 *   登録できているあいだだけキーの印を出す（`s1_answer_keys`。登録に失敗・2 分の期限の後はボタンだけ。
 *   2 分以上触れずにいて戻ってきたら backend が付け直す・ADR-058 D4）。
 * ⚠️ 自由記述を置かない・理由を問わない（ADR-031 D3・data-privacy ルール 7）。
 */
const S1ProbeCard: React.FC<S1ProbeCardProps> = ({
  probeId,
  onResize,
  onDone,
}) => {
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [keys, setKeys] = useState<S1AnswerKeys | null>(null);
  const cardRef = useRef<HTMLDivElement | null>(null);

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

  useEffect(() => {
    let alive = true;
    // ★ 先に listen を張り終えてから今の状態を読む（間に来た emit を取りこぼさない）。読んだ結果は通知が
    //   まだ来ていないときだけ使う（後から来た通知を古い読みで巻き戻さない・本人の版の /cross-review）
    let heard = false;
    const unlisten = listen<S1AnswerKeys>("s1_answer_keys", (event) => {
      heard = true;
      if (alive) setKeys(event.payload);
    });
    unlisten
      .then(() => invoke<S1AnswerKeys>("get_s1_answer_keys"))
      .then((k) => {
        if (alive && !heard) setKeys(k);
      })
      // ⚠️ 読めないときはキーの表示を出さない（ボタンで答えられる）
      .catch((e) => console.warn("s1 answer keys not read:", e));
    return () => {
      alive = false;
      unlisten.then((f) => f()).catch(() => undefined);
    };
  }, []);

  const send = async (command: string, args: Record<string, unknown>) => {
    if (submitting) return;
    setSubmitting(true);
    setError(null);
    try {
      await invoke(command, args);
    } catch (e) {
      console.error(`${command} failed (keeping card for retry):`, e);
      setError(
        typeof e === "string"
          ? e
          : "記録に失敗しました。もう一度お試しください。",
      );
    } finally {
      setSubmitting(false);
      // ★ 成否に関わらず backend の状態を取り直す（キーで先に答えていてカードが閉じていることがある）
      onDone();
    }
  };

  const answer = (progress: ProgressFeel) =>
    send("answer_s1_probe", { probeId, progress });
  const skip = (reason: SkipReason) =>
    send("record_probe_skip", { probeId, skipReason: reason });

  // ★ 1 文字の記号（⌥）は数字に付け、名前（Ctrl＋Alt）は「＋」でつなぐ
  const keyLabel = (digit: number): string | null =>
    keys?.active
      ? keys.modifier.length === 1
        ? `${keys.modifier}${digit}`
        : `${keys.modifier}＋${digit}`
      : null;

  const keyBadge = (digit: number, block: boolean) => {
    const label = keyLabel(digit);
    return label ? (
      <span
        style={{
          display: block ? "block" : "inline",
          marginLeft: block ? 0 : "0.5rem",
          marginTop: block ? "0.15rem" : 0,
          fontSize: "0.68rem",
          opacity: 0.55,
          fontVariantNumeric: "tabular-nums",
        }}
      >
        {label}
      </span>
    ) : null;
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

  const closeKey = keyLabel(0);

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
      <div style={{ fontSize: "0.76rem", opacity: 0.7, marginBottom: "0.7rem" }}>
        カードが出る前の30秒について
      </div>

      <div role="group" aria-label="作業の進み" style={{ display: "flex", gap: "0.4rem" }}>
        {PROGRESS_CHOICES.map((c, i) => (
          <button
            key={c.value}
            type="button"
            onClick={() => answer(c.value)}
            disabled={submitting}
            style={choiceStyle}
          >
            {c.label}
            {keyBadge(i + 1, true)}
          </button>
        ))}
      </div>
      <div style={{ marginTop: "0.5rem" }}>
        <button
          type="button"
          onClick={() => answer(PROGRESS_AWAY.value)}
          disabled={submitting}
          style={{ ...choiceStyle, width: "100%", flex: "none", fontSize: "0.85rem" }}
        >
          {PROGRESS_AWAY.label}
          {keyBadge(PROGRESS_CHOICES.length + 1, false)}
        </button>
      </div>

      <div style={{ display: "flex", justifyContent: "flex-end", gap: "0.4rem", marginTop: "0.5rem" }}>
        <button type="button" onClick={() => skip("dont_remember")} disabled={submitting} style={linkStyle}>
          思い出せない
        </button>
        <button type="button" onClick={() => skip("dismissed")} disabled={submitting} style={linkStyle}>
          閉じる{closeKey ? `（${closeKey}）` : ""}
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
