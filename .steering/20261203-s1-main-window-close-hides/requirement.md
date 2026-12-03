# s1-main-window-close-hides

## 背景

本人の gse-next（v0.1.49）が 2026-12-03 01:04〜16:23 JST に止まっていた（約 15 時間の記録の穴・`.steering/20261202-stage1-mirror/tasklist.md` の末尾）。

- `gse-app.log` では、01:04 に 2 回起動し、どちらも作業の種類（vibe_coding）を選んだ約 1 秒後に `main window close requested -> shutting down` で終わった（2026-12-02T16:04:24→16:04:25、16:04:37→16:04:39 UTC）。
- コードの上では、作業の種類を選んでも窓は閉じない（`RecordingControls.tsx` の `declare` は `declare_task_kind` を呼んで選択欄を畳むだけ。frontend に窓を閉じる呼び出しは無い）。
- 止まった 2 本の記録（行種を数えただけ）には打鍵の行が無く、`pointer_bin` は `buttons: 0`。Cmd+W ではなく × か合成の操作と見られるが、どちらかは決められない。
- 原因の芯は設計にある: 本体（`main`）の窓の × はアプリ全体を終える（2026-08-08 に入れた。main を閉じてもプロセスが 3 時間残った実例への対処）。O1・段 1 は何日も続ける記録なので、× を「片づける」つもりで押すと黙って記録が止まる。
- 今は本体の窓を出し直す道が無い（トレイに項目が無い・macOS の Dock からの開き直し `RunEvent::Reopen` を扱っていない。二重起動のときだけ single-instance の callback が出す）。

## ゴール

O1・段 1 のモード（`crate::o1::is_o1()` が真）では、本体の窓を閉じても記録が止まらない。窓は隠れるだけで、トレイと Dock から出し直せる。

## スコープ

### 含むもの
- O1（段 1 を含む）では本体の窓の close の要求を `prevent_close` して隠す（× と Cmd+W の両方が `CloseRequested` を通る）。
- 判定を純粋な関数にしてテストを先に書く（`close_request_shuts_down` を「終える／隠す／何もしない」の 3 つに広げる）。
- トレイに「記録の画面を開く」を足す（押すと本体の窓を show＋focus）。
- macOS の Dock から開き直したとき（`RunEvent::Reopen`）に本体の窓を出す。
- 窓を隠したことをログに 1 行残す（後から穴でないと確かめられるように）。
- 画面の説明文で「× で終了」と書いているところがあれば直す。
- v0.1.52 に入れる（研究者の選択・2026-12-03）。

### 含まないもの
- 通常モードと G1 の振る舞い（× で終わるまま。2026-08-08 の対処を変えない）。
- 次の起動で「前回は○時間止まっていた」と知らせる仕組み（研究者が選ばなかった）。
- 同意の版 `S1_PROBE_CONSENT_VERSION` の変更。
- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49）を止めること・その窓を閉じること。
- push・PR（push は研究者に確かめてから・PR は作らない）。

## 受け入れ条件

- [ ] O1 のとき本体の窓の close の要求で終わらず隠れる（判定関数の単体テスト）
- [ ] 通常モード・G1 では今のまま終わる（同じテスト）
- [ ] 本体以外の窓の振る舞いは変わらない（既存のテスト `close_request_shuts_down` 相当が緑）
- [ ] トレイの「記録の画面を開く」で本体の窓が出る（開発版で確かめる）
- [ ] Dock から開き直すと本体の窓が出る（macOS の開発版で確かめる）
- [ ] × の後もプロセスが残り、記録が続く（開発版の `gse-app.log` の行で確かめる）
- [ ] `cargo test`・clippy・tsc が緑。Windows は CI で

## 関連ドキュメント

- `src-tauri/src/lib.rs` の `.on_window_event`・`close_request_shuts_down`
- `src-tauri/src/tray.rs`
- `.steering/20261106-settings-window-close-quits/`
- `.steering/_handoff/next-session-gse-s1-main-window-and-consent.md` の A

## 運用メモ
- /reimagine 適用: No
- 理由: 直し方は研究者が AskUserQuestion で選んだ（× で隠す・v0.1.52）。複数案の比較は済んでいる。
