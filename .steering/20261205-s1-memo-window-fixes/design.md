# 設計

## アプローチ

### 不具合 1: 欄が 1 回の起動で 1 回しか出ない（Windows）
- `show_now` で毎回 `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` をかけ直し、読み返してから出す（`apply_exclusion`・`setup()` と共用）。読み返して外れていれば出さない約束はそのまま。
- 出した後にも読み返し、外れていれば Err（呼び出し側が隠して `on_fail`・書く欄なら `unavailable` の行）。外れる段を切り分けていないので、出す段・焦点を取る段で外れても見逃さない（/cross-review・判断 5）。
- どの段で外れるか（`SW_HIDE` か tao の `show()`/`hide()` か）は切り分けていない。tao 0.34.5 の Windows の実装は `set_content_protection` でだけ affinity を書く（ソースを読んだ）。Microsoft Learn の `SetWindowDisplayAffinity` の注記に、外れる条件の記述は無い。
- macOS も同じ約束にそろえ、出すたびに `set_content_protected(true)` をかけ直してから `sharingType` を読み返す（macOS で外れるかは確かめていない）。

### 不具合 2・3: 焦点が元のアプリへ戻らない／Tab で隠れた窓が前面に残る（Windows）
- 出す前に `GetForegroundWindow` で前面の窓を覚える（`focus_to_remember`: 前面なし・メモ・タブなら覚えない）。
- 隠す**前に**、前面がまだ自分の側（メモ・タブ・前面なし）で、覚えた窓が `IsWindow` で生きていれば `SetForegroundWindow` で戻す（`should_restore_focus`）。ユーザーが自分で別の窓へ移ったら奪い返さない。
- 隠す前に呼ぶのは、自分が前面のうちなら `SetForegroundWindow` の制限（Microsoft Learn: 「The calling process is the foreground process」など）にかからないため。
- 見せる窓（Read）でも覚える: 焦点は取らないが、「閉じる」を押すとメモの窓が前面になるため。
- HWND は取っ手として比べるだけ。記録・applog に出さず、他の窓の中身・名前・持ち主のプロセスは読まない（テストで縛る）。
- タブの HWND は `s1_tab_window::hwnd_raw()`（Windows だけ）で読む。
- Tab は欄で食べる（判断 1）。変換中の判定より前に置き、IME が使った Tab（keyCode 229）は食べない（判断 5・6）。
- `PREV_FG` は 0 で上書きしない（判断 5）。

### blur が戻しより先に着く（両 OS）
- 画面の `blur` で、すぐに閉じず `BLUR_GRACE_MS`（600 ms）待つ。待つ間に Rust から "close"（戻し・行は return）が来たら、待っている blur を捨てる。待つ間に焦点が戻っても捨てる。Enter・Esc などで閉じたときも捨てる。待つ間は 30 秒の時間切れを止め、焦点が戻ったら数え直す（判断 5）。
- 代償: 本当に外を押したとき、行の閉じた時刻が約 600 ms 遅れる。タブは押して離したとき（`onClick`）に戻すので、blur（押したとき）との間に押している長さが入る。600 ms は押している長さに余裕を持たせた値。

## 変更対象
- `src-tauri/src/s1_memo_window.rs`
- `src-tauri/src/s1_tab_window.rs`・`s1_tab_window_windows.rs`（`hwnd_raw` を出すだけ）
- `src/components/S1Memo.tsx`
- `src-tauri/src/s1_memo.rs`（画面のソースを読む検査）

## テスト戦略
- 純粋な関数（`focus_to_remember`・`should_restore_focus`）を両 OS の `cargo test` で縛る。
- Windows の窓の層は macOS でコンパイルされないので、本文を読む検査で順を縛る（affinity をかけ直す → 読み返す → 出す／焦点を戻す → 隠す／macOS のかけ直し）。外すと赤になる変異を同じテストで確かめる。
- 他の窓を読む口を使わないことを本文で縛る（前面を読むのは 1 か所だけ）。
- 画面のソースの順（Tab を食べる・blur を待つ・"close" で blur を捨てる・閉じたら捨てる）を本文で縛り、変異 4 本で赤を確かめる。
- Windows のコンパイルとテストは CI の windows のジョブ。実機の確かめは G-GEAR。
