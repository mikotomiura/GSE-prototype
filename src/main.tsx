import React from "react";
import ReactDOM from "react-dom/client";
import { getCurrentWindow } from "@tauri-apps/api/window";
import App from "./App";
import InvitationSettings from "./components/InvitationSettings";
import HandmarkStage from "./components/HandmarkStage";
import HandmarkEdgeStrip from "./components/HandmarkEdgeStrip";
import S1Tab from "./components/S1Tab";
import S1Memo from "./components/S1Memo";

// Layer 2: React マウント前にウィンドウ別の背景制御。
// overlay ウィンドウでは index.html のインライン背景 (#0f172a) を透過に切り替える。
// main ウィンドウでは #0f172a のままにし、CSS/React 依存なしで黒画面を防止する。
// getCurrentWindow() は __TAURI_INTERNALS__ を参照する同期 API なので安全。
const windowLabel = getCurrentWindow().label;
// 手跡の背景の窓(段 1 の後期・ADR-051)も透明にする。
const isHandmarkStage = windowLabel === "handmark-stage";
// 下の縁の帯の窓(ADR-051)も透明にする。
const isHandmarkEdgeStrip = windowLabel === "handmark-edge-strip";
// 段 1 の右の縁のしおりのタブの窓(ADR-060 D4)も透明にする。
const isS1Tab = windowLabel === "s1-tab";
// 段 1 のしおりのメモの欄の窓(条件 16)も透明にする(角の丸いカードだけを描く)。
const isS1Memo = windowLabel === "s1-memo";
if (windowLabel === "overlay" || isHandmarkStage || isHandmarkEdgeStrip || isS1Tab || isS1Memo) {
  document.body.style.backgroundColor = "transparent";
}
// EH3 の招待の説明と設定の窓は App（メイン窓の処理）を通さずに描く。
const isInvitationSettings = windowLabel === "invitation-settings";
if (isInvitationSettings) {
  document.body.style.backgroundColor = "#ffffff";
}

// Layer 2: ErrorBoundary — React レンダーエラーを可視化。
// エラーが黒画面として無音で隠れることを防ぐ。
class ErrorBoundary extends React.Component<
  { children: React.ReactNode },
  { error: Error | null }
> {
  state = { error: null as Error | null };

  static getDerivedStateFromError(error: Error) {
    return { error };
  }

  render() {
    if (this.state.error) {
      return React.createElement(
        "div",
        {
          style: {
            padding: "2rem",
            color: "#f8fafc",
            backgroundColor: "#0f172a",
            minHeight: "100vh",
            fontFamily: "system-ui, sans-serif",
          },
        },
        React.createElement("h1", { key: "h" }, "GSE: Render Error"),
        React.createElement(
          "pre",
          { key: "e", style: { whiteSpace: "pre-wrap", opacity: 0.7 } },
          this.state.error.message + "\n" + this.state.error.stack
        )
      );
    }
    return this.props.children;
  }
}

ReactDOM.createRoot(document.getElementById("root") as HTMLElement).render(
  <React.StrictMode>
    <ErrorBoundary>
      {isHandmarkStage ? (
        <HandmarkStage />
      ) : isHandmarkEdgeStrip ? (
        <HandmarkEdgeStrip />
      ) : isS1Tab ? (
        <S1Tab />
      ) : isS1Memo ? (
        <S1Memo />
      ) : isInvitationSettings ? (
        <InvitationSettings />
      ) : (
        <App />
      )}
    </ErrorBoundary>
  </React.StrictMode>
);
