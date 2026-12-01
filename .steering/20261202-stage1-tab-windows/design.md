# 設計: 段 1 の右の縁のしおりのタブ（Windows の窓）

## 方針

Mac の `s1_tab_window.rs` の作り（形は `lib.rs` の `s1_tab_sync` が決めて `apply` に渡す・世代で古い動きと知らせを捨てる・
伸び縮みは窓の大きさを 40ms ごとの段で動かす・見張りは 250ms）をそのまま写し、窓の作りだけを Win32 にする。
OS に依らない部分（`s1_tab.rs` の形と提示の記録・押す経路・しおりの全日の口・記録の行・React）は変えない。

## 変更するファイル

| ファイル | 変更 |
|---|---|
| `src-tauri/src/s1_tab_window_windows.rs`（新規） | Windows の窓の層（`setup`・`apply`）。`s1_tab_window.rs` から `#[path]` で `#[cfg(windows)]` のときだけ読む |
| `src-tauri/src/s1_tab_window.rs` | Windows の実装の口を足す（macOS の中身は変えない） |
| `src-tauri/src/s1_tab.rs` | `geometry::frame_px`（作業領域の物理ピクセルと倍率から、左上が原点の窓の矩形）を足す（純粋・両 OS でテスト） |
| `src-tauri/src/lib.rs` | `pub mod s1_tab_window` を Windows でも・`s1_tab_sync` の `apply` を Windows でも・`setup()` で Windows でも作る・`s1_tab_presence_sample` の dead_code の cfg |
| `src-tauri/src/capabilities.rs` | `HAS_S1_TAB_WINDOW = cfg!(any(target_os = "macos", windows))`・テストも |
| `src-tauri/src/s1_tab_guard.rs` | M11 の検査に Windows の窓のファイルを入れる・Windows で禁じる名前を足す |
| `src-tauri/Cargo.toml` | windows crate に `Win32_System_StationsAndDesktops`（ロックの読み） |
| `src-tauri/capabilities/s1-tab.json` | description の「macOS for now」を直す |

## Windows の窓の層

- `setup()`（メインスレッド・段 1 のときだけ）: `WebviewWindowBuilder`（透明・枠なし・影なし・`skip_taskbar`・`focused(false)`・
  `visible(false)`・`always_on_top(true)`・`background_throttling(Disabled)`）。作ったら:
  1. 拡張スタイルに `WS_EX_NOACTIVATE | WS_EX_TOOLWINDOW` を足し、`SWP_FRAMECHANGED` で反映し、読み返して付いていなければ失敗。
  2. `SetWindowSubclass` で `WM_MOUSEACTIVATE` に `MA_NOACTIVATE` を返す（押しても前に出さない・Mac の判断 8 の教訓）。
  3. `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` → `GetWindowDisplayAffinity` で読み返す。違えば出さない（fail-closed・Mac と同じ）。
  どれかが失敗したら `BUILD_FAILED`（以後出さない・理由を 1 行警告）。
- クリックは受ける（`set_ignore_cursor_events` を使わない）。窓 = タブの大きさだけ。
- 置き場: `SPI_GETWORKAREA`（主画面の作業領域・物理ピクセル）の右端・縦の中ほど。倍率は主画面の `scale_factor`。
  `geometry::frame_px` が `(x, y, w, h)` を返す（上端をそろえる・垂れるのは下へ）。
- 出す: 出すたびに display affinity を読み返す → `SetWindowPos(HWND_TOPMOST, …, SWP_NOACTIVATE)` → `ShowWindow(SW_SHOWNOACTIVATE)`。
- 動かす: `SetWindowPos(…, SWP_NOACTIVATE | SWP_NOZORDER)` を 40ms ごと（メインスレッド・世代で止める）。Mac の `motion` と同じ。
- 隠す: `ShowWindow(SW_HIDE)`（壊さない）。
- 知らせ（emit）: Mac と同じく `apply` の中で世代を確かめてからメインスレッドで送る（判断 11）。
- 見張り（250ms）: `seen = IsWindowVisible(自窓) && !DWMWA_CLOAKED(自窓) && ロックされていない`。ロックは入力のデスクトップの名前が
  `Default` か（main の手跡の帯の Windows 版と同じ読み方）。読めなければ見えていない側に倒す。
  他のアプリの窓（前面の窓の矩形など）は読まない: 最前面の窓は全画面のウィンドウのアプリより上に出るので要らず、M11 の 2 の趣旨にも沿う。
  ⚠️ 排他的全画面（ゲームなど）と他の最前面の窓に覆われた場合は「見えていた」と数えうる（記録に残す限界）。
  ついでに作業領域が変わっていれば（タスクバーの移動・倍率の変更）今の大きさで置き直す。

## 確かめ用（アプリのコードに入れない）

前面の窓（`GetForegroundWindow`）・タブの窓の矩形・display affinity は、PowerShell の確かめのスクリプト（scratchpad）で読む。

## テスト

- `geometry::frame_px`（倍率 1・1.5・2、上端がそろう、右端に接する）。
- capabilities: Windows でも `s1_tab` を宣言する。
- M11: Windows の窓のファイルにも共有状態・他の窓を読む API が無い（仕込みで赤）・`WS_EX_NOACTIVATE`・`MA_NOACTIVATE`・
  `WDA_EXCLUDEFROMCAPTURE` の読み返しが 2 か所以上・`SetForegroundWindow`／`SetFocus`／`set_ignore_cursor_events` が無い・
  `apply` で世代の確かめが知らせより前。
- G-GEAR で `cargo test --workspace`・clippy・tsc・`emit_schema`・golden。実機の確かめ（tasklist）。
