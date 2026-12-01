# 判断の記録（Windows の窓）

## 判断 1: この枝は main を取り込まずに作る

- **判断日時**: 2026-12-02（Claude）
- **決定**: `origin/feature/s1-tab`（本人の段 1 の版の系統・main から 2026-11-16 に分かれた）の上に、Windows の窓だけを足す。main の 253 コミット（手跡の Windows 版 `handmark_desktop_windows.rs` など）は取り込まない。
- **理由**: 引き継ぎの範囲は Windows の窓の作りと確かめ。main を取り込むと Mac の枝とぶつかる（引き継ぎ §0 の懸念）。main の手跡の Windows 版の作法（`WDA_EXCLUDEFROMCAPTURE` の読み返し・`SW_SHOWNOACTIVATE`・入力のデスクトップの名前でロックを読む）は写して使う。
- **残ること**: main へ移すときに、`check_excluded_from_capture`・`read_locked` が手跡の Windows 版と二重になる。そのときに 1 つにまとめる。

## 判断 2: 見えているかは自窓とロックだけで読み、前面の窓は読まない

- **判断日時**: 2026-12-02（Claude）
- **決定**: `seen = 自窓が見えている && 自窓が cloak されていない && ロックされていない`。読めないものは見えていない側。
- **理由**: 引き継ぎは「前面の窓の矩形で近似」も挙げたが、タブの窓は最前面（topmost）なので、ウィンドウの全画面のアプリより上に出る。前面の窓（他のアプリの窓）を読む理由が無く、M11 の 2（他のアプリの窓を読まない）の趣旨にも沿う。`GetForegroundWindow` は M11 の検査で禁じた。
- **限界**: 排他的全画面（ゲームなど）・他の最前面の窓に覆われた場合も「見えていた」と数えうる。画面の眠りは読まない（main の手跡の帯と同じ・眠ると描画も止まる）。

## 判断 3: 共有から外す印が効かなければ出さない（fail-closed）

- **判断日時**: 2026-12-02（Claude・引き継ぎ「Mac の決め方に合わせる」）
- **決定**: `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` の後と、出すたびに `GetWindowDisplayAffinity` で読み返し、違えば出さない（理由を 1 行警告）。Windows 10 2004 より前は効かないので、タブは出ない。
- **理由**: Mac（`sharingType` の読み返し）と手跡の窓と同じ。タブは従で、出ないことより共有に写ることのほうが重い。

## 判断 4: 実機の確かめ（G-GEAR・開発版・切り離したホーム）

- **判断日時**: 2026-12-02 01:11〜01:15 JST（Claude）
- **やり方**: identifier を `com.johnd.gse-next.devtab` に変えた開発版（`npx tauri build --debug --no-bundle`）を、`USERPROFILE`・`HOME`・`GSE_DATASET` を scratchpad の一時フォルダにして起動した（O1・段 1 の同意の印もそこだけに置いた）。段 1 は O1 の上でしか立たないので `GSE_O1_MODE=1 GSE_S1_MODE=1`（環境変数の O1 は自動起動の対象外＝レジストリに触れない）。`GSE_DEBUG=1 GSE_DEBUG_S1_TAB_CYCLE=1` で 8 秒ごとに誘いを開閉した。G-GEAR で本人の GSE は動いていなかった。窓・前面・押下は scratchpad の PowerShell の道具（`tabprobe.ps1`・アプリのコードではない）で読み、押下は座標の合成クリックで送った。キーは打っていない。
- **結果**:
  - 置き場: 主画面（1920×1080・倍率 1.0・作業領域の下端 1032）の右端に接し、縦の中ほど（y=494〜538）。普段 10×44 px、伸びて 22×44（約 1.6 秒）、挟むと 12×76（上端はそのまま・下へ垂れる）。
  - 窓の印: `GetWindowDisplayAffinity` = `0x11`（`WDA_EXCLUDEFROMCAPTURE`）・拡張スタイルに `WS_EX_NOACTIVATE`・`WS_EX_TOOLWINDOW`・`WS_EX_TOPMOST`。
  - 焦点: 押す前と後で `GetForegroundWindow` は変わらなかった（9 回の押下すべて・前面は Chrome）。
  - 押下の記録: 9 回押して `shiori` の `by:"tab"` が 8 行（挟む・戻すが交互）。最初の起動の最初の 1 回だけが落ちた。起動し直した後の最初の 1 回は記録されたので、起動直後にいつも落ちるのではない（原因は分かっていない・再現しない）。
  - 提示の記録: 見張りは伸びの間に提示の記録を呼んでいる（診断「tab presence row in the DEBUG cycle; not written」が伸びと戻りで出た）。周期の間は行を書かない約束（Mac 判断 10 の 9）なので、本物の誘いでの `s1_tab` の行は未確認（単体テストが縛る）。
  - 取り込み: GDI の画面の写し（`CopyFromScreen`）で、挟んだ形のタブ（臙脂）の場所に後ろの Chrome だけが写った。
  - タブの外のクリック: 窓の矩形がタブの大きさに一致する（上）ので、窓の外は後ろの窓に届く。⚠️ 確かめ用の窓を後ろに置けず（裏のプロセスから前面を取れなかった）、タブの 3 px 左の合成クリックが研究者の Chrome（右端のスクロールバーの辺り）に 1 回当たった。前面は Chrome のまま。研究者に報告した。
- **残り**: 研究者の目で形・色・伸びを見る（タブは取り込みから外れるのでスクリーンショットでは見せられない）。Teams／Zoom の画面共有と Snipping Tool の録画は研究者に聞く（Mac 判断 9 と同じ扱いにするか）。
