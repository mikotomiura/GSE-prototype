# s1-tab-affinity-windows —— 段 1 のしおりのタブが一時停止の後に消える（Windows）

## 背景

候補版 v0.1.53 の Windows の実機の確かめ（`release/s1-n3-2-rc` の
`.steering/20261206-s1-n3-2-candidate-build/verification-windows.md` の 4c）で、一時停止→再開の直後に applog が
`s1 tab: NOT shown: display affinity read back is 0x0, not WDA_EXCLUDEFROMCAPTURE (fail-closed)` を出し、以後タブは
起動し直すまで出なかった。参加者から見ると、一時停止を 1 度使うとしおりを挟めなくなり、誘う腕も見えなくなる。

`src-tauri/src/s1_tab_window_windows.rs` は `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` を窓を作るとき
（`make_tab_window`）に 1 回かけ、出すとき（`show_at`）・出している間（見張り）は読み返すだけ。隠す（`SW_HIDE`）と
affinity が 0 に戻ると見込む（12-05 のメモの窓でも隠した後は `0x0` だった・同じ直しを
`s1_memo_window.rs` に入れた・`.steering/20261205-s1-memo-window-fixes/` 判断 1）。

引き継ぎ: `.steering/_handoff/next-session-ggear-s1-tab-affinity-fix.md`（研究者の決定 2026-12-06: main の取り込みは Mac、
タブの直しは G-GEAR）。

## ゴール

隠した後にタブを出すとき、毎回 affinity をかけ直して読み返してから出す。かけ直しに失敗・読み返しが外れたら出さない
（fail-closed は残す）。一時停止→再開・トレイの一時停止・ロックと解除の後もタブが出る。

## スコープ

### 含むもの
- `s1_tab_window_windows.rs` の出す口（`show_at`・見張りの引っ込めからの出し直し）でかけ直す。
- `s1_tab_guard.rs` の縛り（本文の検査と変異）を足す。
- 開発版での実機の確かめ（研究者の本番の記録・同意の印・HKCU の Run に触れない）。

### 含まないもの
- macOS のタブ（`s1_tab_window.rs` の `imp`）。
- main の取り込み（Mac が行う）。ポインタ 0 行・生存監視の誤報（main 側の直しが入れば消える見込み）。
- PR の作成（枝を push するだけ・Mac 側が `feature/s1-v050` へ入れる）。

## 受け入れ条件

- [x] 出す口が毎回 `SetWindowDisplayAffinity` をかけ直し、読み返してから `SW_SHOWNOACTIVATE` する（本文の検査が縛り、外す変異で赤）。
- [x] 出した後にも読み返し、外れていれば出さない側へ倒す。
- [x] `cargo test`（Windows）緑。clippy 緑。
- [x] 実機（開発版）: 一時停止→再開・トレイの一時停止・ロックと解除の後もタブが出る／出している間 `0x11`／Snipping Tool で写らない。
- [x] `/cross-review`（Codex を加える）。

## 関連ドキュメント

- `.steering/20261205-s1-memo-window-fixes/decisions.md` 判断 1・5
- ADR-026 PC-8（共有・収録に写さない）

## 運用メモ
- /reimagine 適用: No
- 理由: 直し方は 12-05 のメモの窓と同じ型で、引き継ぎが手本を指定している（設計の分岐が無い）。3 問の聞き取りも引き継ぎが答えているので省いた。
