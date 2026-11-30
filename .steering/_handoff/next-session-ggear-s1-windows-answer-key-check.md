# G-GEAR の次のセッション: 段 1（3 名の版）の Windows の直しを確かめる（収集だけ）

作成: 2026-11-29（Mac）。枝 `fix/s1-windows-answer-key`。作業記録は `.steering/20261129-s1-windows-answer-key-fixes/`（requirement・design・decisions の判断 1〜4・tasklist）。

このセッションでは **確かめて記録するだけ** にする。コードは直さない。見つかったことは Mac 側で直す（memory の windows-agent-collection-only）。記録の中身・個々の申告・NDJSON の生ログは外部の LLM に送らない。

## 始め方

- 枝 `fix/s1-windows-answer-key` を取り込む（`git fetch` → 新しい worktree か checkout）。
- 開発版の起動は前回（PR #448）と同じにする。`npx tauri dev`、環境変数は `GSE_O1_MODE=1`・`GSE_S1_MODE=1`・`GSE_DEBUG=1`・`VITE_GSE_DEBUG=1`、`USERPROFILE` と `GSE_DATASET` は一時フォルダ。カードはダッシュボードの「段1 プローブ (random)」で出す。

## 1 ビルドとテスト

- `cd src-tauri` → `cargo test --lib liveness` と `cargo clippy --lib --tests`。Mac からの Windows 向けの check は tauri のビルドスクリプトで止まったので、Windows で 1 度もコンパイルしていない。ここが最初の関門になる。
- 新しいテスト: `input::liveness_windows::tests`（4 件）、`input::liveness::windows_tick_tests` の 2 件（`one_key_event_on_the_key_only_source_is_input`・`falls_back_to_get_last_input_info_without_the_sink`）、`input::liveness::source_pick_tests`（2 件）。
- 赤やコンパイルエラーが出たら、エラーの全文を記録して止める（直さない）。

## 2 生存監視の源を鍵盤だけにした直し（判断 2）

- 起動の後、applog に `liveness: keyboard raw input registered (INPUTSINK, header only)` が 1 行出ること。代わりに `falling back to GetLastInputInfo` が出たら、その行を記録する。
- マウスだけを 3 分以上動かし続け、キーには触れない。applog に「the system saw input but the hook was not called」（ERROR）が **出ない** こと。前は 30 秒で出ていた。
- 対照: そのあと普通に打鍵して、`key` 行が増えること（フックが生きている）。
- 合成の入力（`mouse_event`）でマウスを動かしてもよい。合成の打鍵（`keybd_event`）も鍵盤の Raw Input に入る点に注意する（判断 4）。
- できれば: 30 分ほど普段どおり使い、ERROR の回数を数える（前は約 1 時間に 10 回）。

## 3 Ctrl＋Alt＋数字の直後のキーの案内（判断 1・研究者の手が要る）

ここは実際のキーで確かめる必要があるので、**研究者に手で押してもらう**。合成の入力では代わりにならない。

1. カードを出す → メモ帳をクリックして前面にし、何文字か打っておく。
2. 研究者が手で Ctrl を押したまま Alt を押し、2 を押す。離す順は 2 通りで、それぞれ 3 回ずつ行う（1 回ごとにカードを出し直す）。
   - ア: 2 → Alt → Ctrl の順に離す
   - イ: 2 → Ctrl → Alt の順に離す
3. 毎回、メモ帳にキーの案内（下線や F・E・V などの文字）が出たか、次に打った 1 文字がメモ帳に入ったかを記録する。
4. 記録の形: 「ア: 3 回中 n 回出た、イ: 3 回中 m 回出た」。Windows の版（`winver`）とメモ帳の版も添える。

参考（判断 3 の材料）: AutoHotkey の `#MenuMaskKey` の説明では、Ctrl＋Alt ならメニューバーは開かない。出るなら、Windows 11 のメモ帳のアクセスキーの規則が違う可能性がある。

## 記録と push

- 結果は `.steering/20261129-s1-windows-answer-key-fixes/tasklist.md` の該当の行と、`decisions.md` の末尾（「G-GEAR の確かめ（日付）」の節）に書く。
- 枝に commit して push する。PR は出さない（研究者に確かめてから・memory の feedback-push-only-no-pr-during-runs）。
