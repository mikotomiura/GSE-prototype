// 段 1 のしおりのメモの欄（ADR-060 D5・同意文書 s1-n3-2 の注 G・配る前の条件 16）。窓 `s1-memo` の中身。
// - しおりを挟むと Rust が "write" を送る。一行の欄を出し、Enter で置く・Esc で捨てる・外を押す・30 秒触れないで閉じる。
// - しおりを戻すと Rust が "show" を送る。メモが残っていれば s1_memo_reveal を呼んで一度だけ見せ、閉じたら消す。
// - ★ メモの文字はこの部品の状態（webview のメモリ）だけに置く。invoke・イベント・console・webview の保存領域に
//   載せない（判断 7）。Rust へ送るのは閉じ方の語だけ。src-tauri/src/s1_memo.rs のテストがこのファイルを読んで縛る。
import { useCallback, useEffect, useRef, useState } from "react";
import type { CSSProperties } from "react";
import { invoke } from "@tauri-apps/api/core";
import { getCurrentWebviewWindow } from "@tauri-apps/api/webviewWindow";

/** 様子を知らせるイベント名（src-tauri/src/s1_memo.rs の MODE_EVENT）。 */
const MODE_EVENT = "s1-memo-mode";

/** 書く欄を触れずに置いておく長さ（ms）。過ぎたら閉じる（書いた分は保つ）。 */
const WRITE_IDLE_MS = 30_000;
/** 見せる長さの上限（ms）。過ぎたら閉じて消す。 */
const READ_MS = 60_000;

/** Rust の S1MemoMode（src-tauri/src/lib.rs）。 */
type MemoMode = "write" | "close" | "show";

/** Rust の s1_memo::WindowClose。 */
type CloseBy = "enter" | "esc" | "blur" | "timeout";

function isModePayload(v: unknown): v is { mode: MemoMode } {
  if (typeof v !== "object" || v === null) {
    return false;
  }
  const m = (v as Record<string, unknown>).mode;
  return m === "write" || m === "close" || m === "show";
}

type View = "hidden" | "write" | "read";

export default function S1Memo() {
  const [view, setView] = useState<View>("hidden");
  // 打っている途中の文字と、置いたメモ。★ どちらもこの部品の状態だけ。
  const [draft, setDraft] = useState("");
  const [saved, setSaved] = useState("");
  const viewRef = useRef<View>("hidden");
  const draftRef = useRef("");
  const savedRef = useRef("");
  const inputRef = useRef<HTMLInputElement | null>(null);
  const timerRef = useRef<number | null>(null);

  const setViewBoth = (v: View) => {
    viewRef.current = v;
    setView(v);
  };
  const setDraftBoth = (v: string) => {
    draftRef.current = v;
    setDraft(v);
  };
  const setSavedBoth = (v: string) => {
    savedRef.current = v;
    setSaved(v);
  };

  const clearTimer = () => {
    if (timerRef.current !== null) {
      window.clearTimeout(timerRef.current);
      timerRef.current = null;
    }
  };

  /** 書く欄を閉じる。`keep` なら打った分をメモとして置く。Rust へは閉じ方だけ送る。 */
  const closeWrite = useCallback((by: CloseBy, keep: boolean) => {
    if (viewRef.current !== "write") {
      return;
    }
    clearTimer();
    setSavedBoth(keep ? draftRef.current.trim() : "");
    setDraftBoth("");
    setViewBoth("hidden");
    invoke("s1_memo_closed", { by }).catch((e) => console.error("s1_memo_closed failed:", e));
  }, []);

  const armIdle = useCallback(() => {
    clearTimer();
    timerRef.current = window.setTimeout(() => closeWrite("timeout", true), WRITE_IDLE_MS);
  }, [closeWrite]);

  /** 新しく挟んだ: 前のメモは消して、空の欄から。 */
  const startWrite = useCallback(() => {
    clearTimer();
    setSavedBoth("");
    setDraftBoth("");
    setViewBoth("write");
    armIdle();
  }, [armIdle]);

  /** 見せたメモを閉じて消す。 */
  const closeRead = useCallback(() => {
    if (viewRef.current !== "read") {
      return;
    }
    clearTimer();
    setSavedBoth("");
    setViewBoth("hidden");
    invoke("s1_memo_hide").catch((e) => console.error("s1_memo_hide failed:", e));
  }, []);

  useEffect(() => {
    let disposed = false;
    let unlisten: (() => void) | null = null;
    const win = getCurrentWebviewWindow();
    win
      .listen<unknown>(MODE_EVENT, (ev) => {
        if (disposed || !isModePayload(ev.payload)) {
          return;
        }
        switch (ev.payload.mode) {
          case "write":
            startWrite();
            break;
          case "close":
            // アプリの側で閉じた（戻した・一時停止・終了など）: 打った分は保つ（行は Rust が書いた）
            if (viewRef.current === "write") {
              clearTimer();
              setSavedBoth(draftRef.current.trim());
              setDraftBoth("");
              setViewBoth("hidden");
            } else if (viewRef.current === "read") {
              // 見せている表示（一時停止・同意の取り消し）: 消す
              clearTimer();
              setSavedBoth("");
              setViewBoth("hidden");
            }
            break;
          case "show":
            // 戻した: メモが残っていれば一度だけ見せる（無ければ窓を出さない）
            if (viewRef.current === "hidden" && savedRef.current !== "") {
              setViewBoth("read");
              clearTimer();
              timerRef.current = window.setTimeout(() => closeRead(), READ_MS);
              invoke("s1_memo_reveal").catch((e) => console.error("s1_memo_reveal failed:", e));
            }
            break;
        }
      })
      .then((u) => {
        if (disposed) {
          u();
          return;
        }
        unlisten = u;
        // ★ 聞き始める前に届いた "write" を拾う（起動直後・窓の作り直しの後。空の窓が焦点を持ったまま残らない）
        invoke<boolean>("get_s1_memo_open")
          .then((open) => {
            if (!disposed && open === true && viewRef.current === "hidden") {
              startWrite();
            }
          })
          .catch((e) => console.error("get_s1_memo_open failed:", e));
      })
      .catch((e) => console.error("s1 memo listen failed:", e));
    // 外を押した・焦点が外れた: 書く欄なら閉じる（打った分は保つ）
    const onBlur = () => closeWrite("blur", true);
    window.addEventListener("blur", onBlur);
    return () => {
      disposed = true;
      unlisten?.();
      window.removeEventListener("blur", onBlur);
      clearTimer();
    };
  }, [closeRead, closeWrite, startWrite]);

  // 書く欄が出たら焦点を入れる（窓が key になってから）
  useEffect(() => {
    if (view === "write") {
      const id = window.setTimeout(() => inputRef.current?.focus(), 30);
      return () => window.clearTimeout(id);
    }
    return undefined;
  }, [view]);

  if (view === "hidden") {
    return null;
  }

  const card: CSSProperties = {
    boxSizing: "border-box",
    width: "100%",
    height: "100vh",
    padding: "0.6rem 0.8rem",
    background: "rgba(28, 30, 38, 0.97)",
    color: "#f2f2f4",
    borderRadius: "10px",
    fontSize: "0.85rem",
    display: "flex",
    flexDirection: "column",
    justifyContent: "center",
    gap: "0.35rem",
  };

  if (view === "write") {
    return (
      <div style={card}>
        <div style={{ fontSize: "0.75rem", opacity: 0.75 }}>
          次にやることを一行（書かなくてもかまいません・保存しません）
        </div>
        <input
          ref={inputRef}
          type="text"
          value={draft}
          autoComplete="off"
          spellCheck={false}
          maxLength={200}
          onChange={(e) => {
            setDraftBoth(e.target.value);
            armIdle();
          }}
          onKeyDown={(e) => {
            // ★ 日本語の変換を確定する Enter では閉じない
            if (e.nativeEvent.isComposing || e.keyCode === 229) {
              return;
            }
            if (e.key === "Enter") {
              e.preventDefault();
              closeWrite("enter", true);
            } else if (e.key === "Escape") {
              e.preventDefault();
              closeWrite("esc", false);
            }
          }}
          style={{
            width: "100%",
            boxSizing: "border-box",
            padding: "0.35rem 0.5rem",
            borderRadius: "6px",
            border: "1px solid rgba(255,255,255,0.3)",
            background: "rgba(255,255,255,0.06)",
            color: "#f2f2f4",
            fontSize: "0.9rem",
          }}
        />
      </div>
    );
  }

  return (
    <div style={card}>
      <div style={{ display: "flex", alignItems: "center", gap: "0.6rem" }}>
        <div style={{ flex: 1, overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap", fontSize: "0.9rem" }}>
          {saved}
        </div>
        <button type="button" onClick={closeRead} style={{ padding: "0.3rem 0.7rem", cursor: "pointer" }}>
          閉じる
        </button>
      </div>
      <div style={{ fontSize: "0.72rem", opacity: 0.7 }}>しおりに書いたメモです。閉じると消えます。</div>
    </div>
  );
}
