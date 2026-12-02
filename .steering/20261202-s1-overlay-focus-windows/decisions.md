# 判断の記録

## 判断 1: 直す前の実測 —— 押すと前面を取り、引っ込んだ後も前面のまま

- **判断日時**: 2026-12-02 13:23〜13:28 JST（Claude・G-GEAR）
- **測り方**: identifier を `com.johnd.gse-next.devtab` に変えた開発版（`npx tauri build --debug --no-bundle`）を、`USERPROFILE`・`HOME`・`GSE_DATASET` を scratchpad の一時フォルダにして起動した（O1・段 1 の同意の印もそこだけに置いた）。`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1`。カードを出すため、コミットしない一時の仕掛け（環境変数 `GSE_TMP_FORCE_PROBE=1` のとき 20 秒ごとに `debug_force_s1_probe(…, "random")`）を足した。G-GEAR で本人の GSE は動いていなかった。窓と前面（`GetForegroundWindow`）は scratchpad の PowerShell の道具（`ovprobe.ps1`・アプリのコードではない）で 100 ms ごとに読み、押下は座標の合成クリックで、押す点の下の窓が overlay のときだけ送った。前面の相手は、自分で開いた試しのメモ帳（`fgtarget.txt`）。キーは打っていない。
- **結果**:
  - 押下: 3 回とも、前面がメモ帳から overlay（`GSE Overlay`）に移った。カードが画面外の 1×1 に引っ込んだ後も、前面は overlay のまま（打鍵が見えない窓へ行く）。
  - 出現: メモ帳が前面のときにカードが出た 1 回は、前面が変わらなかった。段 1 の overlay は出したまま隠さない（Overlay.tsx D10）ので、`win.show()` は tao の中で何もしない（`apply_diff` は旗に差が無ければ戻る・tao 0.34.5 を読んだ）。出現の回数は 1 回だけで、ほかの回は前面が既に overlay だった（前面を自分のメモ帳へ戻せなかった・裏のプロセスから前面を取れない）。
  - 拡張スタイル: idle `0x40118`・カード `0xc0138`（クリックの透過の切り替えで `WS_EX_TRANSPARENT|WS_EX_LAYERED` が出入りする）。`WS_EX_NOACTIVATE` は無い。
  - 答えの行: 5 回押して `progress_label`（`debug:true`）が 5 行。
- **読み取り**: tao は旗の切り替えのたびに拡張スタイルを自分の旗から書き直すので、タブの窓のように `SetWindowLongPtrW` で `WS_EX_NOACTIVATE` を足しても消える。tao の `focusable(false)`（旗 `FOCUSABLE`）なら `WS_EX_NOACTIVATE` を tao 自身が付け続ける。

## 判断 2: 直し —— `focusable(false)`・`focused(false)`・`MA_NOACTIVATE` のサブクラス（Windows・段 1 だけ）

- **判断日時**: 2026-12-02（Claude）
- **直し**: `lib.rs` の overlay の窓の作りで、`#[cfg(windows)]` かつ段 1 のときだけ `.focusable(false).focused(false)`。作った直後に `overlay_window_windows::make_overlay_no_activate`（`WM_MOUSEACTIVATE` に `MA_NOACTIVATE` を返すサブクラスを付け、`WS_EX_NOACTIVATE` を読み返す。失敗しても窓は出す・警告を 1 行、付けられたら info を 1 行）。
- **段 1 だけにした理由**: 段 1 の外（Nudge・G1 など）の Windows の overlay は測っていない。段 1 のカード（`S1ProbeCard`・`S1CardHost`）には文字を打つ欄が無く、焦点が要らない。G1 の配布はタグで固定されている。
- **採らなかった案**:
  - `SetWindowLongPtrW` で `WS_EX_NOACTIVATE` を足す（タブの作法）: tao が書き直して消す（判断 1）。
  - JS の `win.show()` を Rust の `SW_SHOWNOACTIVATE` の口に替える: 段 1 では `show()` が何もしない（判断 1）。初めて出す `show_s1_overlay` の `show()` は `focused(false)` で tao が `SW_SHOWNOACTIVATE` にする。tao の旗と窓の実際を食い違わせないため、`ShowWindow` を直接は呼ばない。
- **検査**: `overlay_window_windows::tests::the_stage1_overlay_is_wired_not_to_take_the_focus_on_windows`（`lib.rs` の窓の作りと呼び出し・サブクラスの答え・成功の経路を読む）。10 個の仕込み（`focusable` を消す・`true` にする・`focused` を消す・段 1 の条件を `false` に・呼び出しを消す・呼び出しの条件を `false` に・`MA_NOACTIVATE` を別の値に・`WM_MOUSEACTIVATE` の条件を外す・`SetWindowSubclass` を消す・成功で Err を返す）でそれぞれ赤になることを検査の中で確かめる。CRLF はそろえてから読む（タブの判断 9）。

## 判断 3: 直した後の実測

- **判断日時**: 2026-12-02 13:37〜13:41 JST（Claude・判断 1 と同じ切り離しと道具）
- **起動**: `stage 1 overlay: no-activate is set (WS_EX_NOACTIVATE read back, WM_MOUSEACTIVATE -> MA_NOACTIVATE)` が 1 行。拡張スタイルは idle `0x80c0138`・カード `0x8040118`（`WS_EX_NOACTIVATE` がクリックの透過の切り替えの後も残る）。
- **前面がメモ帳**: カードが出た 3 回・押した 4 回のどれも、前面はメモ帳のまま。押した後にカードは引っ込んだ（ボタンに 1 回目のクリックで届いた）。
- **答えの行**: 5 回押して `progress_label`（`debug:true`）が 5 行。
- **前面が開発版自身の窓のとき**: 起動で開発版の本体の窓（`gse-next`・816×639）が前面に出ていた（直す前も同じ起動の経路で、このタスクの外）。その状態で 1 回押すと、前面は本体の窓から overlay へ移った。同じプロセスの中の切り替え（前面のプロセスは自分の窓を前に出せる）で、他のアプリから焦点を奪う問題ではない。本人が書いているアプリが前面の通常の使い方では起きない。
- **限界**: 前面を自分のメモ帳へ戻すには、自分のメモ帳の見えている点を合成クリックした（`WindowFromPoint` が自分のメモ帳のときだけ）。研究者の窓は押していない。

## 判断 4: 版

- 版の番号は Mac が上げる（引き継ぎ §3）。Windows の直しを 0.1.51 にするかは研究者に聞く（未決）。

## 判断 5: /cross-review（Codex・Claude）と security-checker の指摘

- **判断日時**: 2026-12-02（Claude。指摘はコードと tao 0.34.5 のソースで裏を取ってから採った）
- **Codex**: 1 回（範囲 `d963ce37~1..d963ce37`・`lib.rs` と `overlay_window_windows.rs`）。P2 が 2 件。Claude（code-reviewer）・security-checker は HIGH・MEDIUM なし。
- **直したもの**:
  1. Codex P2（検査は文字列を読むだけで、前面が変わらないことを見ていない・名前が保証より広い）: 名前を `the_stage1_overlay_is_wired_not_to_take_the_focus_on_windows` に変え、配線の検査であることと、振る舞いは実機で測った（判断 1・3）ことを注釈に書いた。前面を見る統合の検査は作らない: Windows の CI は自前ランナーがサービス（NetworkService）として動き、前面の窓を持たない。
- **採らなかったもの（根拠）**:
  - Codex P2・Claude LOW の一致（印を付けられなかった機械の記録を、後から見分けられない）: 失敗は applog（`gse-app.log`）に警告 1 行で残る。段 1 は本人の試行で、applog は手元にある。Mac の判断 2・タブと同じ扱い（カードを出さないほうが記録を失う）。記録の行（NDJSON）に診断を足すのは記録の形の変更で、このタスクの外。
  - security LOW（`WS_EX_NOACTIVATE` を起動の 1 回しか読み返さない）: tao が旗から計算し直すので、クリックの透過の切り替えの後も残ることを実機で読んだ（判断 3 の `0x80c0138`・`0x8040118`）。
  - Claude LOW（カードのボタンをキーボードで操作できない）: 段 1 のカードは押すだけで、焦点を取らないことが目的。割り切りとしてここに書く。
- **残すこと（研究者へ）**: security LOW（今回の差分より前から）: overlay の `set_content_protected(true)` は失敗しても警告だけで窓を出す（fail-open）。タブの窓は affinity を読み返し、違えば出さない（fail-closed）。別のタスクで揃えるかを研究者が決める。

## 判断 6: 研究者の決定（push・版）

- **判断日時**: 2026-12-02（研究者が AskUserQuestion で答えた）
- **push**: 枝 `feature/s1-v050` を origin へ push する（PR は作らない）。
- **版**: 0.1.51 に上げる（記録の meta 行の `app_version` で、直す前の Windows の版と直した版を見分けるため）。上げるのは Mac の側（引き継ぎ §3）。
