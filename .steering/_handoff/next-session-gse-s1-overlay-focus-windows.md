# 次のセッション（G-GEAR）: 段 1 の問いのカード（overlay）が焦点を取らないかを Windows で測って直す

書いた日: 2026-12-02（Mac）。枝 `feature/s1-v050`（版 0.1.50 のコミット 837c7452 まで）。

## 入口の文

```
.steering/_handoff/next-session-gse-s1-overlay-focus-windows.md を読んで、§2 の順で進めて。
```

## 1. なぜ

macOS では、問いのカード（overlay の NSPanel）を押すたびにアプリが前面に出ていた。開発版で前面の pid がテキストエディットから GSE に変わった。`_setPreventsActivation:` で直した（`.steering/20261202-stage1-v050-overlay-focus/decisions.md` 判断 1・2）。焦点を奪うと、本人の書いているアプリから打鍵が外れ、問いの代価（問うと手がどれだけ止まるか）の記録を汚す。

Windows の overlay は、作りを読む限り同じ穴か、より大きな穴がある（未測定）:
- `lib.rs` の overlay の窓の作り（`WebviewWindowBuilder::new(app, "overlay", …)`）に `focused(false)` が無い。
- `WS_EX_NOACTIVATE` も `WM_MOUSEACTIVATE` の `MA_NOACTIVATE` も無い。
- `Overlay.tsx` がカードを出すときに `win.show()` を呼ぶ。Windows では出した時点で焦点を取りうる（押す前に）。

右の縁のタブの Windows の窓（`s1_tab_window_windows.rs`）は、`WS_EX_NOACTIVATE`・`MA_NOACTIVATE` のサブクラス・`SW_SHOWNOACTIVATE`・`SWP_NOACTIVATE` で焦点を取らないことを実機で確かめてある（`.steering/20261202-stage1-tab-windows/decisions.md` 判断 4）。同じ作法を写す。

## 2. やること（/start-task から）

1. 測る（直す前）。開発版は identifier を変え、`USERPROFILE`・`HOME`・`GSE_DATASET` を一時フォルダにする（タブの判断 4 と同じ）。`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1`。
   - カードを出すには、コミットしない一時の仕掛けで `debug_force_s1_probe(h.clone(), h.state(), "random")` を 20 秒ごとに呼ぶ（Mac の判断 1）。
   - 前面の窓（`GetForegroundWindow`）を、カードが出る前・出た後・押した後の 3 点で読む。
2. 直す。カードが出ても押しても前面が変わらないようにする。候補は次のとおり。
   - 窓の作りに `focused(false)`。
   - 拡張スタイル `WS_EX_NOACTIVATE`（読み返す）。
   - `WM_MOUSEACTIVATE` に `MA_NOACTIVATE`。
   - 出すのを `SW_SHOWNOACTIVATE` に（JS の `win.show()` を Rust の口に替えるか、show の後に焦点を戻さない作り）。
   - クリックがボタンに届くこと（`accept_first_mouse` に相当）も確かめる。
3. 直した後に同じ 3 点で測る。答えの行（`progress_label`・`debug:true`）が書かれることも見る（記録は数秒遅れて書かれる）。
4. 検査（文字列の検査は、仕込みで赤になることを確かめる）・`/cross-review`（Codex）・security-checker。
5. 研究者の確認の後に push。PR は作らない。

## 3. 守ること

- 本人の GSE が動いているときは触らない。
- キーは打たない。押下は座標の合成クリックで。
- 版の番号は Mac が上げる（v0.1.50 は Mac の枝で積んだ）。Windows の直しが入ったら、版をどう扱うか（0.1.51 にするか）を研究者に聞く。
