// 段 1 の右の縁のしおりのタブ（ADR-060 D4）。窓はタブの大きさだけで、この部品は窓いっぱいに形を 1 つ描く。
// - 形は Rust が決めて送る 3 つの真偽値だけ（出すか・挟んでいるか・伸びているか・src-tauri/src/s1_tab.rs の TabView）。
//   伸び縮みは窓の大きさを Rust が動かす（src-tauri/src/s1_tab_window.rs）。ここは今の窓の大きさに形を合わせるだけ。
// - 押すと s1_tab_press（しおりを挟む・戻す）。押した時に描いていた形を渡す（古い形の押下は Rust が捨てる）。
// - 文字・数・title・aria-label を置かない（ADR-026 PC-8・PC-10・ADR-025 D1）。M11 の検査が縛る
//   （src-tauri/src/s1_tab_guard.rs）。
import { useEffect, useState } from "react";
import { invoke } from "@tauri-apps/api/core";
import { getCurrentWebviewWindow } from "@tauri-apps/api/webviewWindow";

/** 形を知らせるイベント名（src-tauri/src/s1_tab.rs の STATE_EVENT）。 */
const STATE_EVENT = "s1-tab-state";

/** Rust の TabView（src-tauri/src/s1_tab.rs）。 */
interface TabView {
  visible: boolean;
  bookmarked: boolean;
  extended: boolean;
}

/** 普段と伸びた形の色（淡い灰青）と、挟んでいる間の色（臙脂）。仮の値・design.md の表。 */
const REST_FILL = "#8c97a8";
const BOOKMARKED_FILL = "#a6403a";

/** 普段・伸びた形: 右の縁から出た帯。左の端に V の切れ込み（しおりの紐の端）。 */
const REST_PATH = "M100,0 L0,0 L30,50 L0,100 L100,100 Z";
/** 挟んでいる形: 下へ垂れた帯。下の端に V の切れ込み。 */
const BOOKMARKED_PATH = "M0,0 L100,0 L100,100 L50,88 L0,100 Z";

const HIDDEN: TabView = { visible: false, bookmarked: false, extended: false };

function isTabView(v: unknown): v is TabView {
  if (typeof v !== "object" || v === null) {
    return false;
  }
  const o = v as Record<string, unknown>;
  return (
    typeof o.visible === "boolean" &&
    typeof o.bookmarked === "boolean" &&
    typeof o.extended === "boolean"
  );
}

export default function S1Tab() {
  const [view, setView] = useState<TabView>(HIDDEN);
  const [hover, setHover] = useState(false);

  useEffect(() => {
    let disposed = false;
    // イベントが 1 つでも届いたら、起動時の読み取りの結果で上書きしない（古い形で新しい形を消さない）
    let gotEvent = false;
    let unlisten: (() => void) | null = null;
    const readNow = (): Promise<void> =>
      invoke<unknown>("get_s1_tab_state").then((v) => {
        if (!disposed && !gotEvent && isTabView(v)) {
          setView(v);
        }
      });
    // ★ 聞き始めてから今の形を読む（読んだ後・聞き始める前に出た変化を取りこぼさない・/cross-review の Codex）
    getCurrentWebviewWindow()
      .listen<unknown>(STATE_EVENT, (e) => {
        if (isTabView(e.payload)) {
          gotEvent = true;
          setView(e.payload);
        }
      })
      .then((u) => {
        if (disposed) {
          u();
          return;
        }
        unlisten = u;
        return readNow();
      })
      // 聞き始めに失敗しても、今の形だけは読む（形の変化は届かないが、空の窓にはしない）
      .catch(() => readNow())
      .catch(() => undefined);
    return () => {
      disposed = true;
      if (unlisten !== null) {
        unlisten();
      }
    };
  }, []);

  if (!view.visible) {
    return null;
  }

  const press = (): void => {
    invoke("s1_tab_press", { bookmarked: view.bookmarked }).catch(() => undefined);
  };

  return (
    <svg
      width="100%"
      height="100%"
      viewBox="0 0 100 100"
      preserveAspectRatio="none"
      style={{ display: "block", position: "fixed", inset: 0, cursor: "pointer" }}
      onClick={press}
      onMouseEnter={() => setHover(true)}
      onMouseLeave={() => setHover(false)}
    >
      <path
        d={view.bookmarked ? BOOKMARKED_PATH : REST_PATH}
        fill={view.bookmarked ? BOOKMARKED_FILL : REST_FILL}
        fillOpacity={hover ? 1 : 0.85}
      />
    </svg>
  );
}
