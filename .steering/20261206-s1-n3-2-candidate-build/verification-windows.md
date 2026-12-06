# 候補版 v0.1.53 の Windows の実機の確かめ（2026-12-06・G-GEAR）

引き継ぎ: `.steering/_handoff/next-session-ggear-20261206.md` の作業 2。修正はしていない（収集だけ）。結果は行の種類・数・はい/いいえで書く。打鍵の時刻列・メモに打った文字は見ていない。

## 結論

配る版にはできない。Windows の 3 つの不具合を実機で見た。

1. **ポインタの行が 1 行も出ない（条件 15）。** v0.1.53 は `feature/s1-v050` から作られ、その枝は main から 11-16 に分かれたまま main を取り込んでいない。Windows のポインタの直し（PR #442・`fbd9df2d`・`6c9822c6`、11-28）が入っていない。
2. **マウスだけの時間を鍵盤のフックの死と数える。** 生存監視の直し（`7a8834bb`）も入っていない。
3. **一時停止の後にしおりのタブが消え、起動し直すまで戻らない（条件 16・21）。** `feature/s1-v050` だけにあるタブのコードの不具合で、main にはタブのコードが無い。

ほかに、main にあって v0.1.53 に無い `src-tauri/src`・`src` のコミットは 29 本ある（`git log --no-merges v0.1.53..origin/main -- src-tauri/src src`・`git cherry` で同じ変更の取り込みも 0）。Windows のキーの直し（`a1e628c4`「答えた後も押したままの数字は離すまで登録を外さない」と `fix/s1-windows-answer-key` の線）も入っていない。手跡の Windows 版（`60d78e1f` ほか）・どけた回数（`c73d45ff`）は main の別の線にある（ADR-060 が段 1 にどれを使うかを決めているかは、ここでは確かめていない）。

直す先は Mac 側の判断: `feature/s1-v050` に main を取り込み、タブの affinity を出すたびにかけ直す（メモの窓の 12-05 の直しと同じ形）。そのうえで候補版を作り直し、G-GEAR で確かめ直す。

## 何で確かめたか

- `gh release download v0.1.53 -p gse-next.exe`。11,853,312 バイト（Mac の tasklist と一致）・SHA-256 `939850a5aaaf9346754929c2771f71c81e6151e62b0d0230057ed3b4cec27a01`。実体の文字列: `s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0・`STAGE 1 MODE ENABLED` 1。
- 一時フォルダ（Claude の scratchpad の下）に exe・`o1.mode`（0 バイト）・`s1.mode`（`audience=participants`）。`g1-submit.json` と手跡の割付は置かない。`USERPROFILE`・`HOME`・`GSE_DATASET`・`LOCALAPPDATA`・`APPDATA` を一時フォルダの下にして起動した。研究者の gse-next は動いていなかった。
- 引き継ぎに足したこと 2 つ。
  - **自動起動の登録を避けた。** `o1.mode` の O1 は、同意の印があると HKCU の Run の `GSE-O1` を exe へ向け直す（`autostart.rs`・`Repoint`）。HKCU は `USERPROFILE` を変えても切り離せず、研究者の本番の O1 の登録を一時フォルダの exe に書き換えるおそれがある。そこで、フォルダの印 `o1.autostart` に exe のパスを書いて置いた（「このフォルダは処理済み」で `Skip` する）。applog は `O1 autostart: already handled for this folder (marker present)`。Run の `GSE-O1` の値は起動の前後で変わっていない（起動の前に `reg export` で控えた）。
  - O1 の同意の印 `o1_consent_ack` を一時フォルダに置いた（前回までの開発版の確かめと同じ。段 1 の同意の画面を見るため）。
- WebView2 のデータは exe の隣の `gse-next.exe.WebView2` にできた。研究者の本番の `%LOCALAPPDATA%\com.johnd.gse-next\EBWebView` は起動の後も変わっていない。
- 進め方: 前半は研究者の手と目（AskUserQuestion）。後半は研究者の求めで自動に切り替えた。scratchpad の PowerShell で窓を列挙し（`EnumWindows`・`IsWindowVisible`・style・`GetWindowDisplayAffinity`・`DWMWA_CLOAKED`・前面）、UI Automation で通知領域を読み、画面を撮った。合成のクリックは、押す点の下が GSE の要素のときだけ送った。

## 結果

| # | 確かめること（条件） | 結果 |
|---|---|---|
| 1 | 同意の画面の文（6・18） | 研究者の目で、「夕方から夜に」「1 日の終わりの問い」「自動で起動する設定を切って」「後半の期間なら画面の表示も出ます」・キーの名前「Ctrl＋Alt」がすべてあった。押した後の `.gse\s1_probe_consent` は `consent_version` が `s1-n3-2`。applog は `stage 1: consent to the questions acknowledged`、記録は同意で 1 回ローテートした |
| 2 | 4 択のカードと答え方（13・14） | **未。** 約 50 分（17:34 の同意〜）でカードは 1 度も出なかった。機会は 2 回あり、どちらも抑えられた（17:38 `resumption` が `bookmark`・17:56 `random` が `away`）。`away` は 3 分入力が無いとき。ポインタの行が出ない（3）ので、マウスだけ使っていた時間が「離席」と読まれた見込みがある（確かめていない）。実際のキーで F・E・V の案内が出るかも見ていない |
| 3 | ポインタ（15） | **0 行。** 研究者が実際のマウスを動かし・ホイール・クリックし、Claude の合成のクリックも 2 回（通知領域の GSE の項目へ左と右）送ったが、`pointer_bin` は全区間で 0 行。applog は `raw mouse input registered (INPUTSINK)`。tag の `observe_windows.rs` に #442 の直し（`WM_INPUT` を `GetRawInputBuffer` へ残す）が無い |
| 4a | しおりのタブ・メモの欄（16） | 研究者の手と目で、挟むと欄が出て日本語で打て、Enter で閉じると前面がメモ帳に戻り、直後の文字がメモ帳に入った。戻すも動いた。行: `shiori` on → `shiori_memo` `enter` → `shiori` off → on → `shiori_memo` `enter` → off |
| 4b | 撮影に写らない（21） | 研究者が Snipping Tool の全画面で見て、タブと欄は写らず、後ろの窓は写った。画面の共有は見ていない |
| 4c | **一時停止の後のタブ（新しい不具合）** | 一時停止→再開の直後（17:48:57）に applog が `s1 tab: NOT shown: display affinity read back is 0x0, not WDA_EXCLUDEFROMCAPTURE (fail-closed)`。タブの窓（右の縁 1910〜1920・高さ 44）は、その後ずっと `WS_VISIBLE` なし・affinity `0x0`（18:00 にも同じ）。`s1_tab_window_windows.rs` は affinity を窓を作るときに 1 回かけ、出すたびに読み返すだけでかけ直さない。隠す（`SW_HIDE`）と affinity が 0 に戻り、以後は出すたびに読み返しで落ちる、と見込む（12-05 のメモの窓でも、隠した後の affinity は `0x0` だった）。参加者から見ると、一時停止を 1 度使うと、起動し直すまでしおりのタブが消える。挟めないので、誘う腕（タブが伸びる）も見えなくなる |
| 5 | トレイ（10・22） | 研究者の目で、メニューはソースから見込んだ形（状態の行・「しおりを挟む」・「記録の画面を開く」・「GSE を終了」）と合い、「やめる」「描く」（割付が無いので出ない見込み）・「カーソル」「クリック」は無かった。項目の名前の書き写しは取れていない（研究者の答えは「合う」）。自動では、UI Automation で通知領域のあふれの中に `GSE — 計測中` の項目を見つけたが、合成の左右のクリックではメニューが開かなかった（ツールチップだけ）。メニューを自動で読むのはやめた |
| 6 | 一時停止（12） | 記録の画面の「すぐ止める」で `recording_pause` が書かれた（研究者が続けて押し、6 秒の間に止める・再開が 7 回ずつ・最長 1.5 秒）。割付が無いので後半の表示は出ない（研究者の目でも出ない）。トレイの状態は `Stopped`／`Measuring` に切り替わった。表示が出続けるか・動くかは、割付を置いた版で見る必要がある（今回は見られない） |
| 7 | 日の終わりの問いと鏡の課題（20・23） | 17:49 に日の終わりの問いが出て答えた（`day_question` 1 行・`items_version` `dq-draft-2`・`answered` true・`return_asked` true＝その日にしおりを挟んだので戻る時の感じの問いも出た）。その後の鏡の課題は出なかった（研究者の目・課題の行も 0）。設計どおり |
| 8 | 終える | 下の「終わり方」 |

### 生存監視の誤報（2）

- applog の `keyboard hook may be dead: the system saw input but the hook was not called (keystrokes may NOT be recorded) starved_ms=30000` が 2 回（17:37・17:48）。記録には `starve_window` が 2 行。どちらも、マウスだけを使っていた区間と見込む（打鍵の行はその前後に普通に出ている）。main の `7a8834bb`（生存監視の源を鍵盤だけにする）が入っていないことと合う。参加者の記録では、マウスだけの時間が「フックが死んでいた区間」として残る。

## 記録の行の数（参考・全区間）

`feat` 1,571・`key` 310・`focus_transition` 36・`ime_state` 38・`ime_shadow` 17・`hook_health` 3・`meta` 3・`probe_frame` 1・`probe_suppressed` 2・`recording_pause` 14・`shiori` 4・`shiori_memo` 2・`day_question` 1・`starve_window` 2・`pointer_bin` 0（18:00 時点）。

## 終わり方・後始末

- 18:04 に研究者がトレイの「GSE を終了」を押した（applog `tray: quit requested`）。プロセスは残っていない。記録の 2 本（同意の前と後）とも最後の行は `meta` の `session_end`。
- 終えた後も、HKCU の Run の `GSE-O1` は起動の前と同じ値（研究者の本番の exe）。本番の `%LOCALAPPDATA%\com.johnd.gse-next` は変わっていない。
- 一時フォルダ（exe・印・記録・applog・WebView2 のデータ・Run の控え）と、自動の確かめの道具・画面の写しは消した。
- 前面の窓を読んだ出力に研究者の窓の題名（編集中のファイル名）が出たが、記録には書いていない。
