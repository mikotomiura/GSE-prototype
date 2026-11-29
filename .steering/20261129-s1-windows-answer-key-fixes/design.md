# 設計

## 実装アプローチ

### 2: 生存監視の「システムには入力があった」を鍵盤だけにする（判断 2 の A）

`liveness::step()` の意味は「人が鍵盤を触ったのにフックが呼ばれていない」の検出である。いまの源（Windows の `GetLastInputInfo`・macOS の `kCGAnyInputEventType`）はマウスを含むので、マウスだけで読んでいる時間を飢えと数えていた。源を鍵盤だけに替える。`step()`・`health()`・閾値・NDJSON の形（`hook_health`）は変えない。

- **Windows**: 新しい `input/liveness_windows.rs` に専用スレッドを置き、メッセージ専用の窓に鍵盤（usage page 0x01 / usage 0x06）の Raw Input を `RIDEV_INPUTSINK` で登録する。`WM_INPUT` を受けたら `GetRawInputData(.., RID_HEADER, ..)` で見出し（`RAWINPUTHEADER`）だけを読み、`dwType == RIM_TYPEKEYBOARD` なら数を 1 足す（`KEY_INPUT_COUNT: AtomicU32`）。`RID_INPUT` で中身（`RAWKEYBOARD`：仮想キー・スキャンコード）を読むことは無いので、打鍵の中身はプロセスに一度も写らない（構造で保証）。`hDevice`・`ulExtraInformation` も使わない。
  - `liveness::last_system_input_tick()`（Windows）は、登録に成功していればこの数を返す。等値比較で変化を見る既存の規則（`tick_indicates_input`）がそのまま使える。登録に失敗したら今の `GetLastInputInfo` に戻し、applog に 1 回 warn を書く（検出を失うより誤検知を残すほうを選ぶ）。
  - スレッドを分ける理由: `WH_KEYBOARD_LL` のスレッドに載せると、詰まったとき OS がフックを外す（`observe_windows.rs` の冒頭と同じ理由）。O1 の観測スレッドにも載せない（O1 でないときも生存監視は動くので）。`GetMessageW` で待つ（ポーリングしない）。
  - 取り合い: Raw Input の登録はプロセスごと・usage ごとに 1 つで、後の登録が勝つ。tao 0.34.5 は event loop の生成時に鍵盤とマウスを `RIDEV_DEVNOTIFY`（前面のときだけ）で登録し、アプリが `set_device_event_filter` を呼ばない限り登録し直さない（本 repo は呼んでいない・grep 0 件）。既存のマウスの登録（`observe_windows.rs`）も同じく上書きしており、G-GEAR で `pointer_bin` が出ている。tao の鍵盤の device event は使っていない。
  - `observe_windows.rs:242` の「キーボードは登録しない（取らなくてよいものは取らない）」は、ポインタのための登録についての判断である。今回は別の窓・別のスレッドで、数だけを取る。コメントを直してこの関係を書く。
- **macOS**: `CGEventSourceSecondsSinceLastEventType` を `kCGEventKeyDown`(10) と `kCGEventKeyUp`(11) で呼び、小さいほう（最近のほう）を使う。tap の mask と同じ 2 種類である（`hook_macos.rs` は `KeyDown`/`KeyUp` だけ。修飾キーの `FlagsChanged` は tap に来ないので源にも入れない）。揺れの許容（250 ms）はそのまま。
- 記録に残るもの（`key` 行・`hook_health` の `starved_ms`）は変わらないので、同意文書の注 A の文面に触れない。

### 1: キーの案内（実機の結果を待つ・判断 3 で決める）

出るなら候補 a（ハンドラの中で Alt がまだ押されているうちに、割り当ての無い仮想キーを押して離す）を一次資料で確かめて入れる。合成の打鍵は自分の目印（`dwExtraInfo`）で `key` 行から除く。

### 3: 合成の打鍵が `key` 行になった

`hook_windows.rs` のコールバックに注入を除く処理は無い（`LLKHF_INJECTED` も `dwExtraInfo` も読んでいない）。11-29 の挙動はコードどおりで、10-11 に記録されなかったほうが説明を要する。原因は確かめない（試験の自動化の側の事情・参加者の実際の打鍵には関係しない）。

## 変更対象

### 修正するファイル
- `src-tauri/src/input/liveness.rs` — 源の切り替え（Windows は鍵盤の数・macOS は鍵盤の 2 種類）・冒頭の「既知の限界」と関連の doc・テスト
- `src-tauri/src/input/mod.rs` — `liveness_windows` の宣言
- `src-tauri/src/lib.rs` — 生存監視の前に `liveness_windows::start()` を呼ぶ・O1 の表示遅延の doc
- `src-tauri/src/input/observe_windows.rs` — 「キーボードは登録しない」のコメント

### 新規作成するファイル
- `src-tauri/src/input/liveness_windows.rs` — 鍵盤の Raw Input を数だけ取るスレッド

## 影響範囲

- 生存監視の誤検知が減る。マウスだけで読んでいる時間に `Suspect`・`Down`・再設置・O1 のトレイの警告が出なくなる。
- 本当にフックが死んだときの検出は、鍵盤を触れば今と同じ速さで進む。
- 特徴量・`HMM_VERSION`・ゴールデンに触れない（`analysis/` を変えない）。NDJSON の schema も変えない。

## 既存パターンとの整合性

- メッセージ専用窓と `RIDEV_INPUTSINK` は `observe_windows.rs` と同じ作法。
- 中身を読まないことは、`handmark_guard.rs` の `the_windows_read_touches_only_the_left_button` と同じく、ソースの文字列を検査するテストで縛る（`RID_INPUT`・`RAWKEYBOARD`・`GetRawInputBuffer`・`VKey`・`MakeCode`・`ToUnicode` を禁じ、`RID_HEADER` を要求する・陽性対照つき）。

## テスト戦略

- 単体テスト（OS 非依存）: `step()` の既存テストは残す（第 2 引数の意味が「鍵盤の入力があった」になるので doc と名前を直す）。「マウスだけの作業は Down に化ける」のテストは、既知の限界ではなくなるので、源の側のテストに置き換える。
- Windows の対のテスト（`#[cfg(target_os = "windows")]`）: 見出しの型が鍵盤のときだけ数える判定（純関数）・登録の構造体の usage と flags・ソースの検査（中身を読まない）。
- macOS の対のテスト（`#[cfg(target_os = "macos")]`）: 2 種類の秒数から最近のほうを選ぶ純関数（片方が異常値のとき・両方が異常値のとき）。
- 実機: G-GEAR でマウスだけを 3 分動かして ERROR が出ないこと、Ctrl＋Alt などで `CALLBACK_COUNT` と数が両方動くこと。研究者か G-GEAR に頼む。

## ロールバック計画

`liveness_windows::start()` の呼び出しを外すと、登録が無いので `GetLastInputInfo` に戻る（既存の挙動）。macOS は `ANY_INPUT_EVENT_TYPE` に戻す 1 行。
