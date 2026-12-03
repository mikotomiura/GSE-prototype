# 設計: s1-main-window-close-hides

## アプローチ

窓の close の要求の扱いを、純粋な関数 `close_request_action(label, o1) -> CloseAction` で決める（`close_request_shuts_down` を置き換える）。

| 窓 | O1（段 1 を含む） | 通常・G1 |
|---|---|---|
| `main` | `Hide`（`prevent_close` して `hide`・ログに 1 行） | `ShutDown`（今のまま） |
| それ以外 | `Ignore`（今のまま） | `Ignore`（今のまま） |

× と Cmd+W はどちらも `WindowEvent::CloseRequested` を通るので、1 か所で両方が変わる。

出し直す道を 2 つ足す。

1. トレイに「記録の画面を開く」を足す（全部のモードで常に出す。通常モードでは最小化したときにも役に立ち、害は無い）。押すと `show_main_window(app)`（`show`・`unminimize`・`set_focus`）を呼ぶ。開いたことは applog に書かない（他の項目と同じ扱い）。
2. macOS: `.run(ctx)` を `.build(ctx).run(|app, ev| ...)` に変え、`RunEvent::Reopen` で `show_main_window` を呼ぶ（Dock のアイコンを押したとき・Finder から開き直したとき）。Windows はスタートから開き直すと single-instance の callback が今も main を出す。

トレイの並びは `[状態, 区切り, (招待), 記録の画面を開く, (手跡・しおり・入力), GSE を終了]`。招待は index 2 に差し込む（区切りの直後）・手跡としおりは「最後の項目の前」・入力は手跡の項目の前に差し込むので、今の位置の決め方のままで食い違わない。EH3 の静的な並びでは「壁紙を元に戻す」の後・終了の前に置く。

## 変更対象ファイル

- `src-tauri/src/lib.rs`: `CloseAction`・`close_request_action`・`show_main_window`。`.on_window_event` の分岐。`.run` を `build`＋`run` にして `Reopen` を扱う。テスト `close_request_tests` を書き直す。
- `src-tauri/src/tray.rs`: `MENU_OPEN_MAIN` の項目と押下の処理。
- `src/App.tsx`: コメントの「× とトレイの『GSE を終了』で終了できる」を、O1 では × で隠れると直す（画面の文言ではなくコメント）。

## 既存パターンとの整合

- 招待の説明と設定の窓は、窓ごとの handler で `prevent_close`＋`hide` している（2026-11-06）。本体も同じ作法で隠す。
- 2026-08-08 の「main を閉じてもプロセスが残る」への対処は、通常モードと G1 では変えない。O1 はトレイに「計測中」がいつも出ているので、気づかずに残ることはない（`tray.rs` のモジュールコメントの趣旨と同じ）。
- 段 1 のトレイの「終了」は日の終わりの問いを overlay に出す（`request_quit`）。本体の窓を隠していても影響しない。今までは本体の × で問いを飛ばして終わっていたので、その抜け道も一緒に塞がる。
- 隠した本体の窓の WebView はタイマーを間引かれうる。O1 では本体の窓の問い合わせ（`App.tsx` の 500ms の `get_intervention_decision` など）は何も進めない（判断 O1-5 で `INTERVENTION_ENABLED=false`・`lib.rs` の O1 の分岐）ので、隠している間に止まっても困らない。O1 に本体の窓の JS が何かを進める処理を足すときは、この前提が崩れる（2026-12-03 の code-reviewer の指摘）。
- トレイが作れなかったとき（`TRAY_READY` が立たない）は O1 でも本体の × で終える。隠すと「計測中」の表示も出し直す道も無いまま記録が続くため（2026-12-03 の security-checker の指摘）。
- single-instance の callback も `show_main_window` を使う（最小化も戻す）。

## テスト戦略

- テストを先に書く: `close_request_action` について、O1 の main は `Hide`・通常の main は `ShutDown`・main 以外は O1 でも通常でも `Ignore`。`main_window_label_matches_tauri_conf` は残す。
- `cargo test`（lib）・`cargo clippy`・`npm run build`（tsc）。
- 開発版で手で確かめる（本人の gse-next v0.1.49 には触れない。`macos-app-verification` Skill の手順で並べて起動し、判定はログの行で）: O1 の開発版で × → `hidden` の行が出てプロセスが残り、記録が続く／トレイの「記録の画面を開く」で出る／Dock の再オープンで出る／トレイの「GSE を終了」で終わる。
- Windows は CI でコンパイルとテスト（`RunEvent::Reopen` は macOS だけの variant なので `#[cfg]` で閉じる）。
- HMM・schema は変えないので `gse-replay`・`emit_schema` は対象外。
