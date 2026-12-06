# 実機の確かめ（2026-12-06・G-GEAR・開発版）

## 何で確かめたか

- 枝 `fix/s1-tab-affinity-windows` の 13cc29d4（直しと /cross-review 1 巡目の直し）を
  `npx tauri build --debug --no-bundle --config '{"identifier":"com.johnd.gse-next.devtab"}'` で作った（同意の版は `s1-self-trial-1`）。
  2 巡目の直し（検査だけ・実行コードは変わらない）は、この後のコミット。
- 切り離し: scratchpad の一時フォルダに exe を写し、`USERPROFILE`・`HOME`・`GSE_DATASET`・`LOCALAPPDATA`・`APPDATA` をその下へ。
  O1 と段 1 の同意の印もそこにだけ置いた。`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1`（環境変数の O1 はレジストリに触れない）。
  念のため exe の隣に `o1.autostart` も置いた。研究者の gse-next は動いていなかった。
- HKCU の Run は起動の前に `reg export` で控え、終えた後に控えとバイトで同じだった。
- 窓の状態は、研究者の許可（12-06・「自動＋手の一部」）の下で、開発版の PID の最上位の窓だけを `EnumWindows` で列挙し、
  `IsWindowVisible`・`GetWindowDisplayAffinity`・矩形を読んだ。一時停止と再開は、開発版の記録の画面の
  「すぐ止める」「記録を再開する」を UI Automation の Invoke で押した（WebView2 の中身は子のプロセスの PID を名乗るので、
  開発版の最上位の窓の子孫であることで縛った）。トレイ・ロック・撮影は研究者の手。

## 結果

| 項目 | 結果 |
|---|---|
| 起動の後のタブ | 右の縁 (1910,494)-(1920,538)・10x44・見える・affinity `0x11` |
| 見立て: 隠した後の affinity | 一時停止で隠した直後は `visible=False affinity=0x0`（3 巡とも）。**隠すと 0 に戻る**ことを確かめた |
| 一時停止→再開（記録の画面・自動 3 巡） | 再開の 2 秒後と 5 秒後とも `visible=True affinity=0x11`（3 巡とも）。記録の `recording_pause` は 8 行 |
| トレイの一時停止→再開（研究者の手） | applog `tray state -> Stopped` → `Measuring`。研究者の目でタブが出た |
| ロックと解除（研究者の手） | 研究者の目でタブが出た。applog はロック中に `s1 tab: input desktop unavailable (the screen may be locked)` が 1 行（直す前からある情報の警告・見えていない側に倒れる） |
| Snipping Tool の全画面（研究者の手） | タブは写らなかった（研究者の目） |
| 手の確かめの後の窓 | `visible=True affinity=0x11` |
| `NOT shown`・`hidden:` の警告 | 0 行 |

## 終わり方・後始末

- 開発版は普通の終了の求めで閉じなかったので、開発版の PID だけを強制終了した（記録は一時フォルダのもので、捨てる）。
- 一時フォルダ（exe・印・記録・applog・WebView2 のデータ・Run の控え・道具）を消した。記録の中身・打鍵の時刻列は見ていない
  （行の種類の数だけを数えた）。
