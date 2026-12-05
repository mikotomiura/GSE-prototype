# メモの欄の直しの Windows の実機の確かめ（2026-12-05・G-GEAR・開発版）

引き継ぎ: `.steering/_handoff/next-session-ggear-s1-memo-windows-check.md`

## 何で確かめたか（配る版ではない）

- 配る版（同意の版 s1-n3-2）はまだ無いので、前回と同じく開発版で下見した。枝 `feature/s1-v050` の d8beb5a1 を `npx tauri build --debug --no-bundle --config '{"identifier":"com.johnd.gse-next.devtab"}'` で作った。同意の版は `s1-self-trial-1`。
- 切り離し: `USERPROFILE`・`HOME`・`GSE_DATASET` を scratchpad の一時フォルダに向け、O1 と段 1 の同意の印もそこにだけ置いた。`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1`。研究者の gse-next は G-GEAR で動いていなかった。
- 進め方: 自動（研究者の 12-05 の許可の範囲）。前面の相手はメモ帳ではなく、scratchpad の PowerShell で作った自分の窓 2 つ（WinForms の文字の欄・中身をファイルに書き出す。A と B）にした。打った文字がどちらに入ったかを機械で読めるため。研究者のメモ帳には触れていない。
  - 押す前に、押す点の下の窓が期待する窓（開発版のタブ・メモの窓・A・B）であることを確かめた。キーは、前面が期待する窓のときだけ `keybd_event` で送った。
  - 最後の段で、押す点の下に別の窓が来ていた（研究者が画面を触っていた）ので、道具が押さずに止まった。そこで自動を終えた。
- 窓の状態は `IsWindowVisible`・`GetWindowLong(GWL_STYLE)`・`DwmGetWindowAttribute(DWMWA_CLOAKED)`・`GetWindowDisplayAffinity`・`GetForegroundWindow` で読んだ。結果は行の種類・`closed_by` の値・はい/いいえ・affinity の値だけで書く。打鍵の時刻列は見ていない。
- 起動は 3 回（1 回目: 閉じ方の一巡、2 回目: 出す・見える の切り分け、3 回目: 手の確かめのため。研究者はこの走行でタブを手で 11 回押した）。

## 結果

| 項目 | 結果 |
|---|---|
| 1. 1 回の起動で欄を 3 回以上続けて出せる（`unavailable` にならない） | 行の上でははい。1 回目の走行で 9 回・2 回目の走行で 3 回続けて出し、`unavailable` は 0 回。**ただし 2 回目以降の欄は見えない**（下の不具合 A） |
| 1. 出している間の display affinity | `0x11`（毎回） |
| 1. 隠した後の display affinity | 本当に見えていた窓（各走行の 1 回目の欄・戻したときのメモの表示）を隠した後は `0x0`。見えていなかった 2 回目以降の欄を隠した後は `0x11` のまま。次に出すときにかけ直すので害は無い |
| 1. applog に `display affinity read back` の警告が出ない | はい（`affinity` を含む行は 0） |
| 1. 戻したときにメモの表示が一度だけ出る | はい。戻すと表示が出て（`WS_VISIBLE` あり・前面は A のまま）、「閉じる」で隠れる |
| 2. Enter で閉じた直後の前面 | A。直後に打った文字は A に入った |
| 2. Esc | `esc`。前面は A。打った文字は A に入った |
| 2. Alt+F4 | `blur`（判断 1 のとおり）。前面は A。打った文字は A に入った |
| 2. 30 秒触れない | `timeout`。前面は A。打った文字は A に入った |
| 2. 研究者の手で、閉じた直後に打つ | 未（研究者の手が空いていなかった。自動では 4 つの閉じ方すべてで A に入った） |
| 3. 欄で Tab | 閉じない・行も出ない（前面はメモの窓のまま）。その後の Enter で `enter`、前面は A |
| 3. 日本語の変換中の Tab | 未（研究者の手） |
| 4. 開いたままタブで戻す | `shiori`（`on:false`）の後に `shiori_memo` の `return`。`blur` の行は出ない。前面は A（自動 1 回）。研究者の手の 10 回もすべて `return`（`blur` は先に出ない） |
| 5. 開いたまま別の窓（B）を押す | `blur`。前面は B のまま（A へ奪い返さない）。打った文字は B に入った |
| 6. 戻した後の表示で「閉じる」を押す | 表示が隠れ、前面は A |
| 7. 2 回目の欄の自動入力の候補 | 見られていない（2 回目以降の欄が見えないため・不具合 A） |
| 7. WebView2 のユーザーデータに文字が残らない | はい。開発版の `gse-next.exe.WebView2`（278 ファイル）を `memo-probe` で UTF-8 と UTF-16 の両方（大文字小文字を問わず）で探して、起動中と終了後とも 0 件。NDJSON 3 本と gse-app.log も 0 件 |
| 7. Snipping Tool・画面の共有 | 未（研究者の手）。GDI で撮る自動の確かめは、上の理由で止まり行っていない |

## 不具合（直すのは Mac 側の枝・ここでは直していない）

### A. 2 回目以降に開いた欄が見えない（前面と打鍵は取る）

- 起動して 1 回目の欄は見える（style `0x14CB0000`・`WS_VISIBLE` あり）。2 回目以降は、メモの窓が前面になり打鍵も受ける（Enter・Esc・Tab・戻しの行は正しく出る）のに、style が `0x04CB0000` で `WS_VISIBLE` が無い。cloak もされていない（`DWMWA_CLOAKED` は 0）。開いている間 2 秒・30 秒にわたって変わらない。起動し直して 3 回続けても同じ（1 回目だけ見える）。
- 参加者から見ると、2 回目以降はしおりを挟んでも欄が出ず、そのまま打った文字は見えない欄へ入る（30 秒で `timeout`・Enter で `enter`）。
- 見込み（確かめていない）: 隠すのは `ShowWindow(h, SW_HIDE)` を直に呼び（`hide_now`）、出すのは tauri/tao の `window.show()`（`show_now` の Write）。tao は自分の持つ見える／隠れるの旗が変わったときだけ `ShowWindow` を呼ぶ作りと見込まれ、直に隠したことを知らないので、2 回目の `show()` で何もしない。続く `set_focus()` は隠れた窓を前面にする。戻したときの表示（Read）は `ShowWindow(h, SW_SHOWNOACTIVATE)` を直に呼ぶので見える、という観測と合う。
- 前回の下見では不具合 1（2 回目が `unavailable`）に隠れて見えなかった。
- 研究者が目で確かめた（3 回目の走行・手でタブを押した）: 1 回目の欄は見え、2 回目以降は挟んでも欄が見えなかった。行では、しおりを 11 回挟み、1 回目は `blur`、2 回目以降の 10 回は挟んだ直後にタブで戻して `return`（欄が出ないので押し直した形）。自動の測定と一致する。

## 残っている手の確かめ（次に G-GEAR で・A を直した版で）

- 2 回目以降の欄が目で見えること（A の直しの確かめ・今回は見えないことを研究者が目で確かめた）。
- 日本語の変換中の Tab（変換が働き、欄が閉じない）。
- 閉じた直後にメモ帳へ打った文字が入ること（研究者の手で 1 回）。
- 2 回目の欄で自動入力の候補が出ないこと。
- Snipping Tool（全画面）で欄と表示が写らないこと（対照に後ろは写る）。画面の共有は研究者に聞いてから。

## 残したもの・消したもの

- 一時フォルダの記録（NDJSON・applog・同意の印）と道具の窓は、確かめの後に消した。
- 開発版の exe と `gse-next.exe.WebView2` は worktree `C:\wt\s1-overlay-focus-win` のビルドの出力（`target/debug`）に残る。

## 2 回目（不具合 A の直し・2026-12-05 夜・G-GEAR・開発版）

引き継ぎ: `.steering/_handoff/next-session-ggear-s1-memo-windows-recheck-a.md`

### 何で確かめたか

- 枝 `feature/s1-v050` の e1a88676（直しは 0c6ed9d6）を、1 回目と同じ `npx tauri build --debug --no-bundle --config '{"identifier":"com.johnd.gse-next.devtab"}'` で作った。同意の版は `s1-self-trial-1`。
- 切り離しは 1 回目と同じ（`USERPROFILE`・`HOME`・`GSE_DATASET` を scratchpad の一時フォルダへ・同意の印もそこにだけ置いた・`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1`）。研究者の gse-next は動いていなかった。前面の相手は 1 回目と同じ自分の窓 A・B（WinForms）。押す点の下・前面が期待する窓のときだけ押す・打つ道具も 1 回目と同じ形。
- 起動は 1 回。自動の確かめの後、同じ走行で研究者が手で確かめた。
- 手順の注意: タブを押すと、しおりが無ければ挟み（欄が出る）、あれば外す。欄を Esc などで閉じた後もしおりは残るので、次に欄を出すには一度外してから挟む。最初の自動の 1 巡はこの外しを入れておらず、2 回目の押しが外しになった（行は `shiori` の `on:false`・欄は出ない・前面は A）。不具合ではない。以下は外しを入れて測り直した結果。

### 結果

| 項目 | 結果 |
|---|---|
| 1. 1 回の起動で欄を続けて出し、毎回 `WS_VISIBLE` がある | はい。自動で 4 回続けて（その前の 1 回を合わせて 5 回）、出した直後と 2 秒後のどちらも style `0x14CB0000`（`WS_VISIBLE` あり）・`IsWindowVisible` は真・cloak 0・前面はメモの窓。その後の閉じ方の確かめでも、欄を出すたびに同じ（Read の後・Alt+F4 の後・30 秒の後を含む） |
| 1. 研究者の目 | 毎回見えた（手で 3 回以上・挟む→Esc→外す） |
| 1. 隠した後の affinity | 毎回 `0x0`（1 回目の走行で 2 回目以降が `0x11` のままだったのは、見えない窓を隠していたため。直した版では毎回本当に隠れる） |
| 1. applog の `display affinity read back` の警告 | 出ない（`affinity` を含む行は 0） |
| 2. Enter で閉じた直後 | `enter`。前面は A。直後に打った文字は A に入った |
| 2. Esc | `esc`。前面は A |
| 2. Alt+F4 | `blur`（判断 1 のとおり）。前面は A。直後に打った文字は A に入った |
| 2. 30 秒触れない | 約 30 秒で隠れ `timeout`。前面は A。直後に打った文字は A に入った |
| 2. 欄で Tab | 閉じない（前面はメモの窓のまま）。その後の Enter で `enter`、前面は A |
| 2. 開いたままタブで戻す | `shiori`（`on:false`）の後に `shiori_memo` の `return`。`blur` は先に出ない。前面は A |
| 2. 開いたまま B を押す | `blur`。前面は B のまま（奪い返さない）。打った文字は B に入った |
| 2. 出している間の affinity | 毎回 `0x11` |
| 3. 戻したときの表示 | 打って Enter で閉じた後に外すと、表示が出た（`WS_VISIBLE` あり・前面は A のまま）。「閉じる」を押すと隠れ、前面は A |
| 3. 表示の後に挟んだ欄（Read → 隠す → Write） | 見えた（`WS_VISIBLE` あり・前面はメモの窓） |
| 3. 空のメモで外したとき | 表示は出ない（欄で何も打たずに Enter した後。道具は押す点の下に表示が無いので押さずに止まった） |
| 4. Alt+F4 で固まらない・続けて出せる | はい。Alt+F4 の直後に挟んだ欄は見えた（`WS_VISIBLE` あり）。その後も Tab・Enter・戻し・blur・timeout と続けて出せた |
| 5. 日本語の変換中の Tab（研究者の手） | 変換が働き、欄は閉じない |
| 5. 閉じた直後にメモ帳へ打つ（研究者の手） | 入った |
| 5. 2 回目の欄の自動入力の候補（研究者の手） | 出ない |
| 5. Snipping Tool（全画面・研究者の手） | 欄は写らず、後ろの窓は写った |
| 5. 画面の共有 | 研究者に聞いた。今回は行わない |
| 記録に文字が残らない | 自動で欄に打った `memo-probe-1` を UTF-8 と UTF-16 で探して、一時フォルダの NDJSON・applog・同意の印（3 ファイル）と開発版の `gse-next.exe.WebView2`（282 ファイル）とも 0 件 |

行の並び（自動の部分）: `on memo:esc off` を 5 回、続けて `on memo:enter off`・`on memo:blur off`（Alt+F4）・`on memo:enter off`（Tab の後）・`on off memo:return`・`on memo:blur off`（B）・`on memo:timeout off`・`on memo:esc off`。研究者の手の部分は 14 行（挟む 5 回・`esc` 3・`enter` 2）で、手の操作の数と合う。

### 気づいたこと（不具合とは見ていない・直していない）

- applog に tao の `WARN ... NewEvents emitted without explicit RedrawEventsCleared` と `RedrawEventsCleared emitted without explicit MainEventsCleared` の対が出た（自動の部分で 2 対・走行全体で 6 行）。時刻は、戻したときの表示の「閉じる」と、開いたままタブで戻した（`return`）ときに当たる。どちらも、その後の欄は見え、行も正しかった。1 回目の走行で出ていたかは記録していないので、直し（`w.hide()` を足した）で増えたのかは分からない。気になるなら Mac 側で、隠す道の中から `w.hide()` を呼んだときに tao が出すものかを確かめる。

### 残したもの・消したもの

- 一時フォルダの記録（NDJSON・applog・同意の印）と道具の窓は、確かめの後に消した。
- 開発版の exe と `gse-next.exe.WebView2` は worktree `C:\wt\s1-overlay-focus-win` のビルドの出力（`target/debug`）に残る。
