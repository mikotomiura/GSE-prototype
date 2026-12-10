# 候補版 v0.1.54 の Windows の確かめ（2026-12-07・G-GEAR・Remote Desktop）

引き継ぎ: `.steering/_handoff/next-session-ggear-s1-v0154-recheck.md`。修正はしていない（収集だけ）。結果は行の種類・数・はい/いいえで書く。打鍵の時刻列・メモに打った文字は見ていない。

**この回は研究者が Remote Desktop（RDP）で G-GEAR を操作した。** 途中で研究者と決めて、RDP で確かめられる所だけを進め、実機の入力・実機の画面で確かめる所は後に回した（下の「実機で残すもの」）。

## 結論

配る版にはできない。**Windows でしおりのタブとメモの欄が一度も出ない**（新しい不具合・下の 1）。v0.1.53 で見た 3 つのうち、ポインタは RDP の経路では行が出るようになり、生存監視の誤報は今回の区間では出なかった。ただし、どちらも実機のマウスでの確かめが残る。

1. **タブとメモの窓が起動のときに「使えない」になる。** v0.1.54 の `lib.rs` の setup で、Windows では `s1_tab_window::setup` と `s1_memo_window::setup` が 2 回呼ばれる。手跡の Windows 版を取り込んだマージ `657b8ba7` が、前の `#[cfg(target_os = "macos")]` の塊を `#[cfg(any(target_os = "macos", windows))]` に広げた。そのうえで、すぐ後の `#[cfg(windows)]` の塊（タブとメモだけ）も残った。2 回目は「同じ名前の窓がもうある」で失敗し、`BUILD_FAILED` を立てる。`s1_tab_window_windows.rs` の `apply` は `BUILD_FAILED` なら最初で戻るので、1 回目に作れた窓も出ない。
   - applog（起動の直後・1 回だけ）: `s1 tab: unavailable: window could not be built: a webview with label 's1-tab' already exists` と `s1 memo window: unavailable: ... 's1-memo' already exists`。
   - 窓の列挙: 右の縁のタブの窓（幅 10・高さ 44）は無い。隠れた Tauri の窓が 2 つ（136×44 と 380×84・affinity 0x11）あり、1 回目に作られたタブとメモと見込む。
   - 参加者から見ると、しおりはトレイからしか挟めず、メモの欄は出ない（`shiori_memo` の `closed_by` は `unavailable`）。誘う腕（タブが伸びる）も見えない。今回、`probe_invite` on が 2 回あった（12:42・14:04）が、どちらも参加者には何も見えていない。
   - 同じ重複は `origin/feature/s1-v050` にもある（9189〜9202 行）。`origin/main` にはタブのコードが無い。
2. **「やめる」の後も、手跡の背景と帯の窓が表示中の印のまま（要確認）。** トレイの「やめる」を押すと、日の状態は `off: true`、`toggles` に off が入り、`handmark_day` の行も off を書いた。項目は「描く」に変わり、「ほかの窓をどける」は消えた（駆動役の `window_open` が偽になったときの形）。ところが背景（0,0〜1920×1080）と帯（y 1018〜1032）の窓は、押してから 1 分後も `IsWindowVisible` が真のままだった。駆動役は `CloseWindow` を出し、`handmark_stage::close` と `handmark_edge_strip::close` は窓を隠す作りになっている。なぜ隠れていないかは追っていない。画面の上で絵が消えたかは、RDP では見られない（下の「RDP の限界」）。実機で見る。

## 何で確かめたか

- `gh release download v0.1.54 -p gse-next.exe`。11,996,672 バイト・SHA-256 `93207792f08e4cbfbe1966a323f06fedbd187eef6b1da8a0f150c3653d937cc3`。実体の文字列: `s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0・`STAGE 1 MODE ENABLED` 1。リリースはプレリリース。
- 一時フォルダ（Claude の scratchpad の下）に exe・`o1.mode`（0 バイト）・`s1.mode`（`audience=participants`）・`o1.autostart`（exe のパス）・`.gse\o1_consent_ack`。`USERPROFILE`・`HOME`・`GSE_DATASET`・`LOCALAPPDATA`・`APPDATA` を一時フォルダの下にした。`g1-submit.json` は置かない。HKCU の Run は起動の前に `reg export` で控えた。研究者の gse-next は動いていなかった。applog: `O1 autostart: already handled for this folder (marker present)`。
- 手跡の割付の表: worktree（`release/s1-n3-2-rc`・`src-tauri`・`src` はタグ v0.1.54 と同じ）で `gse-handmark-table --seed 1 --s1-start-day 20794 --early-min 0 --early-max 0 --late-days 8`。SHA-256 `8b96de97885753251ef5ca64b51f4bb9a4a3a511ef00eb618495604e4b22f7de`。`local_day` は JST の 12-07（4:00 区切り）で 20794。起動後の `handmark_day` の行は `assigned: late_first`・`table_sha256` が表と一致。
- 進め方: 研究者は同意の画面の「同意」だけを押した。ほかは自動で行った。
  - 窓の列挙（`EnumWindows`・`IsWindowVisible`・`GetWindowDisplayAffinity`・拡張スタイル・大きさ）
  - トレイ: tray-icon の窓（クラス `tray_icon_app`）へ右ボタンを押した通知を直接送り（`WM_USER_TRAYICON`＝6002・lParam `WM_RBUTTONDOWN`）、開いたメニュー（`#32768`）の項目を `MN_GETHMENU` で読んで Esc で閉じた。v0.1.53 では通知領域の合成のクリックでメニューが開かなかったが、この方法で開いた。項目を押すのは、同じ窓への `WM_COMMAND`（項目の ID）で行った。
  - 記録の画面のボタン: UI Automation の Invoke（「すぐ止める」「記録を再開する」）。

## 結果

| # | 確かめること（条件） | 結果 |
|---|---|---|
| 同意 | 段 1 の問いへの同意 | 研究者が押した。`.gse\s1_probe_consent` は `consent_version` `s1-n3-2`。applog `stage 1: consent to the questions acknowledged`。記録は同意で 1 回ローテートした |
| 2 | 4 択のカードと答え方（13・14） | **未（実機へ）。** 約 3 時間 20 分（12:39〜15:59・うち 14:05〜15:58 は一時停止）でカードは出なかった。機会 13 回: 腕を引いたもの 3（invite 2・none 1・ask 0）、抑えられたもの 9（`away` 6・`gap` 2・`bookmark` 2）。一時停止の間は機会の行も 0。答え方（Ctrl＋Alt＋数字・押したままの数字・F/E/V の案内）は、RDP ではキーの届き方が参加者と同じにならないので、実機で見る |
| 3 | ポインタ（15） | **RDP の経路では出る。** `pointer_bin` 25 行（v0.1.53 は 0 行）。ただし入力は RDP の仮想の装置から来ている。#442 の直しは実機のマウスの Raw Input の扱いなので、実機のマウスでの確かめが残る |
| 4a | しおりのタブ・メモの欄（16） | **タブは出ない・メモの欄は出ない**（結論の 1）。トレイの「しおりを挟む」で `shiori` on（`by: person`）と `shiori_memo`（`closed_by: unavailable`）。「しおりから戻る」で `shiori` off |
| 4c | 一時停止の後のタブ | **確かめられない**（タブがそもそも出ない） |
| 5 | トレイ（10・22） | 項目（上から）: `GSE — 計測中`（灰色）・区切り・`記録の画面を開く`・`ほかの窓をどける`・`やめる`・`しおりを挟む`・`GSE を終了`。「やめる」を押すと `描く` に変わり、「ほかの窓をどける」は消える。「描く」で元に戻る。しおりを挟むと `しおりから戻る`。一時停止中は 1 行目が `GSE — 停止中（記録していません）` で、「しおりを挟む」が消える。「カーソル」「クリック」は出ない。段 1 の手跡は鏡の描き方（`handmark_driver.rs` の `LIVE_MODE = Mirror`）で `pointer_allowed()` が偽になるので、設計どおり |
| 6 | 一時停止（12） | 「すぐ止める」で `recording_pause` on、「記録を再開する」で off。止めた約 70 秒（12:52）と約 1 時間 53 分（14:05〜15:58）の間、記録の行は 0（`handmark_day` の行も無い）。止めている間も背景と帯の窓は表示中の印のままで、日の状態の `shown_ms` は増え続けた。**操作に合わせて動かないかは未（実機へ）** |
| 新 | 生存監視 | 全区間で applog の `keyboard hook may be dead` は 0。`starve_window` は 1 行（12:40・`n_lt30` 1・`sum_lt30_ms` 1000）。v0.1.53 の 2 行（30 秒の飢え）とは違う形。ただし「マウスだけの 3 分」は意図して作っていない。RDP の入力は鍵盤のフックと Raw Input の両方を通るので、実機での確かめが残る |
| 新 | どけた回数（条件 4） | 「ほかの窓をどける」で日の状態の `reveal_count` が 0 → 1。項目は「窓を戻す」に変わり、戻しても 1 のまま（戻しは数えない）。2 回目のどけるで 2。行の `reveal_count` は 12:57 の行から 2（2 回のどけるはどちらもその前の 5 分の間） |
| 新 | 止めた 1 枚とアイコン（判断 8） | **未（実機へ）。** しおりを挟み、どけてデスクトップを出したところで研究者に聞き、「アイコンあり・絵は止まっている」と答えをもらった。ただし手跡の窓は `WDA_EXCLUDEFROMCAPTURE` で、RDP の画面に出るかを確かめていないので、この答えは参考に留める |
| 7 | 日の終わりの問い | 出ていない（12:39〜15:59 で時間帯の外と見込む・確かめていない） |
| 新 | 「やめる」の後の窓 | 結論の 2 |

## RDP の限界（この回の結果の読み方）

- **入力**: RDP のキーとマウスは、RDP の仮想の装置から来る。鍵盤のフック・Raw Input・合成の印のつき方が、参加者の実機と同じとは限らない。ポインタ・生存監視・カードの答え方は、実機の入力で確かめ直す。
- **画面**: 手跡・タブ・メモの窓は `WDA_EXCLUDEFROMCAPTURE` で、実際のモニタにだけ出る。RDP の画面に出るかは確かめていない。目で見る項目（止めた 1 枚・止めた間の表示・「やめる」の後に絵が消えるか）は実機の画面で見る。画面の大きさ（1920×1080）も RDP のセッションの値。
- 入力にも画面にも依らないもの（窓の状態の印・applog・記録の行・日の状態のファイル・トレイの項目）は、この回の結果をそのまま使える。

## 実機で残すもの（研究者が G-GEAR の前で）

1. 4 択のカード（#2）: 出たら Ctrl＋Alt＋数字とボタンで答える。押したままの数字・F/E/V の案内。
2. ポインタ（#3）: 実際のマウスで `pointer_bin` の行が出る。
3. 生存監視: マウスだけの 3 分で `starve_window` の行と `keyboard hook may be dead` が出ない。
4. 止めた 1 枚とアイコンの写し（判断 8）と、止めた間の表示が動かないか（#6）。
5. 「やめる」の後に、背景と帯の絵が画面から消えるか（結論の 2）。

タブとメモ（4a・4c）は、結論の 1 を直した版でないと確かめられない。

## 実機での確かめ（同日 22:43〜・研究者が G-GEAR の前で）

同じ exe（SHA-256 同じ）・同じ切り離し・同じ表（SHA-256 `8b96de97…` で一致）で起動し直した。起動の直後の applog は前回と同じ（Run は `already handled`・タブとメモは `already exists` で `unavailable`）。起動の後も HKCU の Run は控えと同じ。研究者は同意を押し、目で見た答えを返した。トレイと一時停止は前回と同じ道具で自動で押した。

| 項目 | 結果 |
|---|---|
| ポインタ（#3） | **出る。** 実機のマウスで `pointer_bin` 57 行（同意の後の記録）。 |
| 生存監視 | **誤報なし。** マウスだけの約 3 分を含めて applog の `keyboard hook may be dead` は 0。`starve_window` は 1 行で、起動から約 2 分後（`n_lt30` 1・`sum_lt30_ms` 1000・前回の RDP と同じ形）。マウスだけの区間には出ていない。 |
| 手跡の背景の絵 | **見えない。** 起動から約 18 分の時点で、研究者の答えは「見えるのは下の光っていない帯だけ」。「しおりを挟む」と「ほかの窓をどける」でデスクトップを出しても絵は見えない。打鍵が少ない（`key` 32 行）ので描かれた量が薄いだけか、描かれていないかは分けていない。 |
| 止めた 1 枚とアイコン（判断 8） | アイコンは「あり」、操作しても「止まっている」。ただし絵が見えないので、このアイコンが手跡の写しか、デスクトップのアイコンそのものかは分けられない。**判断 8 の確かめにはならない。** |
| 一時停止の間の表示（#6） | **帯が操作に合わせて光る。** 「すぐ止める」の後（トレイは停止中・記録の行は 0）、マウスとキーで下の帯が光る・変わる。再開した後と見た目の違いは無い（「同じように光る」）。記録は止まるが、表示は止まっていない。設計の意図と合うかは確かめていない。 |
| 「やめる」の後（結論の 2） | **帯は画面から消えた。** 窓の印は `IsWindowVisible` 真のまま（前回と同じ）。窓は隠れず、中身が消える形と見込む。「描く」で戻した。 |
| 4 択のカード（#2） | **出た・答えられた。** 12-07 22:43〜12-09 23:10 の連続の起動で、腕を引いたもの 14（`ask` 2）。2 回とも `probe_assignment`・`progress_label`・`realtime_label`（`answered` 真・`skip_reason` none）が揃った。答えるまでの時間は約 154 秒と約 13 秒。研究者の答え: 2 回とも Ctrl＋Alt＋数字で答えた・押したままの数字と F/E/V の案内は両方見えた・作業の窓のフォーカスは奪われなかった。抑えられた機会は 259（多くは `away`）。 |
| 日の終わりの問い（#7） | `day_question` 2 行（12-08・12-09）。中身は読んでいない。 |

この起動の全区間の行の数（4 本の合計）: `feat` 174,378・`key` 15,379・`pointer_bin` 1,587・`handmark_day` 587・`ime_state` 361・`probe_suppressed` 259・`focus_transition` 245・`ime_shadow` 170・`probe_arm` 14・`probe_invite` 12・`meta` 7・`probe_frame` 3・`shiori` 2・`recording_pause` 2・`realtime_label` 2・`progress_label` 2・`probe_assignment` 2・`day_question` 2・`starve_window` 1・`shiori_memo` 1・`session_meta` 1。applog の `keyboard hook may be dead` は全区間で 0。

終わり方: 12-09 23:10 にトレイの「GSE を終了」を `WM_COMMAND` で押した。プロセスは残らず、記録の 4 本とも最後の行は `session_end`。HKCU の Run の `GSE-O1` の値は起動の前と同じ（Run 全体の書き出しの違いは、Firefox が自分の項目を書き直して並びが変わった 1 件だけ）。本番の `%LOCALAPPDATA%\com.johnd.gse-next` に 12-07 22:00 より後に変わったファイルは無い。一時フォルダと道具は消した。

### 実機の確かめのまとめ

- 実機で閉じたもの: ポインタ・生存監視・4 択のカードと答え方・「やめる」の後に帯が消えること。
- 残るもの: 結論の 1（タブとメモ）は直した版で。背景の絵が見えなかったので、止めた 1 枚とアイコンの写し（判断 8）は確かめられていない。
- 新しく見えたもの: 一時停止の間も下の帯が操作に合わせて光る（記録の行は 0）。意図どおりかは Mac 側で設計と照らす。

## 記録の行の数（参考・全区間・2 本の合計）

`feat` 5,255・`key` 754・`ime_state` 63・`ime_shadow` 31・`focus_transition` 28・`pointer_bin` 25・`handmark_day` 19・`probe_suppressed` 9・`probe_invite` 4・`probe_arm` 3・`recording_pause` 4・`meta` 3・`shiori` 2・`shiori_memo` 1・`probe_frame` 1・`starve_window` 1・`day_question` 0・`progress_label` 0・`realtime_label` 0・`hook_health` 0。

## 終わり方・後始末

- 15:59 にトレイの「GSE を終了」を `WM_COMMAND` で押した（applog `tray: quit requested`）。プロセスは残っていない。記録の 2 本（同意の前と後）とも最後の行は `meta` の `session_end`。終了のときに、記録のフォルダがエクスプローラーで開かれた（`Opening session folder`・既存の振る舞い）。
- 終えた後も、HKCU の Run は起動の前の控えとバイト単位で同じ。研究者の本番の `%LOCALAPPDATA%\com.johnd.gse-next` は 11-17 のままで、起動の後に変わったファイルは無い。
- 一時フォルダ（exe・印・表・記録・applog・WebView2 のデータ・Run の控え）と、窓の列挙・トレイ・UI Automation の道具は消した。手跡の表を作るために worktree `C:\wt\s1-v0154-recheck` に debug のビルドの成果物が残る。
