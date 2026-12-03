# 設計（調べの進め方と結果）

## 進め方
GSE のアプリは起動しない（本人の gse-next が記録中）。代わりに、GSE の窓の作り替えを同じ順で行う小さな AppKit の道具（`axexp/srv.swift`・`axexp/srv2.swift`）を scratchpad で作り、別のプロセスから AX（`axexp/cli.swift`・読むだけ・押さない・キーを打たない）で読んだ。道具は `.accessory`（前面に出さない・activate を呼ばない）。

作り替えの再現（`srv2` の旗）:
- `cls`: borderless の NSWindow を作ってから `object_setClass` で NSPanel の子（`canBecomeKeyWindow`=YES・RawNSPanel と同じ）へ
- `mask`: `setStyleMask:(1<<7)`・level 4・CanJoinAllSpaces|FullScreenAuxiliary・becomesKeyOnlyIfNeeded
- `prevent`: `_setPreventsActivation: YES`
- `share`: `sharingType = .none`（段 1 の `set_content_protected(true)`）
- `key`: `makeKeyAndOrderFront` の後 `resignKey`（Tauri の show と `set_panel_interactive`）
- `late`: 作り替えの後に出す・`ignore`: ignoresMouseEvents=YES・`cycle`: Stationary|IgnoresCycle（タブと帯）・`excl`: isExcludedFromWindowsMenu・`hidden`: 画面外 1×1
- `web`: 中身を WKWebView（透明・ボタン 1 つ）に

## 結果（2026-12-03・この Mac・Darwin 27.0.0）
| 組み合わせ | AXWindows | 木 | 座標の取得 |
|---|---|---|---|
| 素の NSWindow | 1 | AXWindow > AXButton | AXButton |
| cls | 1 | 同上 | AXButton |
| cls mask | 1 | AXWindow(AXSystemDialog) > AXButton | AXButton |
| cls mask prevent share | 1 | 同上 | AXButton |
| web cls mask prevent share key late | 1 | AXWindow(AXSystemDialog) > AXGroup（中は AXWebArea） | AXWebArea |
| 同上 + ignore | 1 | 同上 | 外れ（-25208） |
| 同上 + cycle excl | 1 | 同上 | AXWebArea |
| cls mask prevent hidden | 1 | 同上 | 外れ |
| HOME を一時フォルダにして web cls mask prevent share key late | 1 | 同上 | AXWebArea |

- NSPanel の ivar は 0 個（`class_copyIvarList`・インスタンスの大きさは NSWindow と同じ 528）。tao の `TaoWindow` の ivar（`focusable`）と重ならない。
- 参考: NSPanel を `initWithContentRect` で borderless（非アクティブの印なし）で作ると AXWindows=0 だった。NSPanel の既定 `hidesOnDeactivate=YES` で、非アクティブのアプリでは窓が隠れるためと見られる。GSE は NSWindow を作り替えるので、この既定は入らない（NSWindow の既定 NO のまま）。

## 判断
- **NSPanel への作り替え（object_setClass・非アクティブの印・_setPreventsActivation:・画面共有からの除外・クリック透過・Space の振る舞い）は、AppKit の上では AX の木を壊さない。** 窓は AXWindow（subrole が AXSystemDialog に変わるだけ）で、子も WKWebView の AXWebArea まで辿れる。
- よって、コードの変更はしない（根拠のない直しを入れない）。
- 2026-12-02 の観測（窓の要素がどれも AXApplication・座標でもアプリ）は、窓ごとの問題ではなく、**開発版のプロセス全体が AX の問いに答えていない**形に近い。座標の取得でアプリが返るのは、AX の側が窓の持ち主の pid までは分かったが、そのアプリから要素が返らないときの形と見られる（推測）。

## 次の確かめ（呼び出し側・実機）
1. 開発版で、パネルにしていない普通の窓（ダッシュボードなど）を 1 つ出し、AX で読めるか。読めなければ原因は NSPanel ではなくプロセス全体。
2. `AXUIElementCopyAttributeValue(AXUIElementCreateApplication(pid), "AXWindows")` の戻りの**エラーの番号**を記録する（-25204 cannotComplete なら主スレッドが答えていない・成功で 0 件なら AppKit が窓を数えていない）。
3. 同じ版で `convert_overlay_to_panel` を外した一時のビルドと比べる（窓の作り替えの影響を直接切り分ける）。
4. 同じ名前のプロセスの取り違え（`jxa-same-name-process-ax-crosstalk`）を避けるため、pid 指定の AX（`AXUIElementCreateApplication`）で読む。System Events の `windows()` は名前で解決されうる。
