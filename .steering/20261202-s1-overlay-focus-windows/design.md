# 設計

## アプローチ

直す前に測り（decisions 判断 1）、tao が拡張スタイルを書き直すことを踏まえて、tao の旗で `WS_EX_NOACTIVATE` を持たせる。
押下の起動の問いはサブクラスで断る（タブの窓と同じ）。段 1 の Windows だけに効かせる。

## 変更対象

- `src-tauri/src/lib.rs`: overlay の窓の作りを `overlay_builder` に分け、`#[cfg(windows)]` かつ段 1 のとき `.focusable(false).focused(false)`。作った直後に `overlay_window_windows::make_overlay_no_activate`。モジュールの宣言。
- `src-tauri/src/overlay_window_windows.rs`（新規・`#[cfg(windows)]`）: `MA_NOACTIVATE` のサブクラス・`WS_EX_NOACTIVATE` の読み返し・検査。
- `docs/repository-structure.md`・`docs/agent-shared.md`: OS 依存のファイルの一覧に足す。

## テスト戦略

- 単体: 拡張スタイルの読み・`WM_MOUSEACTIVATE` の答え。
- 配線の検査: `lib.rs` とモジュールを読み、10 個の仕込みで赤になることを検査の中で確かめる。
- 実機: 切り離した開発版で、出る前・出た後・押した後の前面の窓（判断 1・3）。
