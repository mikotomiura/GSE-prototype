# 次のセッション（G-GEAR）: 段 1 のしおりのタブが一時停止の後に消える不具合を直す（Windows）

実行するマシン: G-GEAR（Windows）。書いた日: 2026-12-06（Mac）。研究者の決定（2026-12-06）: main の取り込みは Mac、タブの直しは G-GEAR。Mac の取り込みと同時に進める（タブのファイルは段 1 の枝にしかなく main とぶつからない）。

## 入口の文

```
git fetch origin && git checkout -b fix/s1-tab-affinity-windows origin/feature/s1-v050 して、.steering/_handoff/next-session-ggear-s1-tab-affinity-fix.md を読んで進めて。
```

## 背景（12-06 の G-GEAR の確かめ）
- `release/s1-n3-2-rc` の `.steering/20261206-s1-n3-2-candidate-build/verification-windows.md` の 4c（`git show origin/release/s1-n3-2-rc:<path>`）。一時停止→再開の直後に applog `s1 tab: NOT shown: display affinity read back is 0x0, not WDA_EXCLUDEFROMCAPTURE (fail-closed)`。以後タブは出ず、起動し直すまで戻らない。
- 見立て: `src-tauri/src/s1_tab_window_windows.rs` は `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` を窓を作るとき（213 行付近）に 1 回かけ、`show_at`（404 行付近）・出している間（689 行付近）・775 行付近で読み返すだけ。`SW_HIDE` の後に affinity が 0 に戻る。
- 手本: メモの窓の 12-05 の直し（`src-tauri/src/s1_memo_window.rs`・`.steering/20261205-s1-memo-window-fixes/` 判断 1）。出すたびにかけ直し、読み返してから出す。

## やること
1. `/start-task`（`.steering/20261207-s1-tab-affinity-windows/` など）。
2. 見立てを実機で確かめる（開発版・一時フォルダの切り離しは 12-06 と同じ。HKCU の Run の `GSE-O1` を守るため `o1.autostart` の印を置く）: 隠した後の affinity を読み、0 に戻るかを見る。
3. テストを先に: 出す口が毎回 affinity をかけ直す（`s1_tab_guard.rs` の縛りの形に合わせる）。かけ直しに失敗したら出さない（fail-closed は残す）。
4. 直して、実機で: 一時停止→再開・トレイの一時停止・ロックと解除の後もタブが出る、出している間 `0x11`、Snipping Tool で写らない。
5. `/cross-review`（Codex を加える）。`cargo test`（Windows）。
6. 研究者に確かめてから枝 `fix/s1-tab-affinity-windows` を push（PR は作らない）。Mac 側が `feature/s1-v050` へ入れる。

## 守ること
- 研究者の本番の記録・同意の印・HKCU の Run の値に触れない。
- NDJSON の生ログ・打鍵の時刻列を外部に送らない。
- タブのファイルと、そのテスト・作業記録だけを変える（main の取り込みは Mac が行う）。
