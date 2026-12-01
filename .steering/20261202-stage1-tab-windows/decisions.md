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

## 判断 5: /cross-review（Codex・Claude）と security-checker の指摘を直す（1 巡目）

- **判断日時**: 2026-12-02（Claude。指摘はコードと実機の記録で裏を取ってから採った）
- **Codex**: 34 511 トークン（作業ツリーの台帳に記録・今日の 1 回目）。Claude（code-reviewer）は入れ子にせず、メインから並列に起動した（memory の入れ子禁止）。
- **直したもの**:
  1. Codex P2・Claude M4 の一致: 動きの段で置けないと `Ok(false)` で終わり、伸びかけのまま止まる（見張りは途中の大きさを当て直すだけ）。→ 段の結果を「置けた・古い・置けなかった」に分け、置けなかったら待ち切れと同じくやり直す（続けば諦めて警告）。
  2. Codex P2・Claude L10: 見張りが、見えているかの読みと伸びきったかの読みを別の時点で組み合わせていた／伸びきった印の書き込みが世代の確かめと原子的でなかった。→ 伸びきった印を世代の番号（`EXTENDED_GEN`）で持ち、今の世代と同じときだけ伸びきったと読む。見張りは affinity・置き直し・自窓の読み・伸びきったかを、メインスレッドの同じ処理の中で読む。
  3. security M1: affinity の読み返しが出す瞬間だけだった。→ 見張りが 250ms ごとに読み返し、外れていたら隠す。
  4. Claude M1・M2: 置いた後の矩形・出すたびの拡張スタイルを読み返していなかった。→ `set_frame` は置いた後に矩形を読み返し（違えば失敗）、`show_at` は拡張スタイルも読み返す（どちらも出さない側）。
  5. Claude M3: 画面が切れている間も見えていたと数えていた（macOS は `is_asleep` で落とす）。→ 自窓で `GUID_CONSOLE_DISPLAY_STATE` の知らせを受け（`RegisterPowerSettingNotification`・サブクラスで `WM_POWERBROADCAST`）、点いている・暗いときだけ見えている。知らないとき（登録の直後まで・登録の失敗）は見えていない側。GUID は feature を増やさず値を写した。
  6. Claude M5・security L1: M11 の禁止の一覧に抜け。→ Windows の名前を 15 足した（39 個）。焦点の検査に Tauri の `.show()`・`.set_*`・`SW_RESTORE` などと `SWP_SHOWWINDOW` を足し、`SetWindowPos(` を 2 か所に固定し、今回の読み返しと画面の状態を外す変異で赤になることを確かめた。
  7. Claude L8・L9・L11: サブクラスを `WM_NCDESTROY` で外す・WDA の注釈（2004 より前は WDA_MONITOR として振る舞う）・ロック中の警告の文面。
  8. 確かめのために、DEBUG の周期の間だけ出る診断の行に行の中身（on・seen・shown_ms・seen_ms）を足した（記録には書かない）。
- **採らなかったもの（根拠）**:
  - security L2（権限 0 の `OpenInputDesktop` ではロックが常に読めない）: 実機の 3 回の起動で「input desktop unavailable」の警告が 1 度も出ず、直した後の診断で `seen=true`。当たらない。
  - Claude L6（WebView2 が押下で焦点を取る）: 実機の 11 回の押下で、前面の窓は 1 度も変わらなかった。
  - Claude L12（CRLF の作業ツリーで `\n` の照合が赤）: 既存の M11 の検査も `\n` で照合しており、Windows の CI で緑。
  - security M2（s1-tab の窓が全アプリのコマンドを呼べる）: macOS から引き継いだ作り（Mac の design.md）で、このタスクの範囲の外。main へ移すときの論点として残す。
  - Codex P2（検査が文字列の存在だけ）: M11 の検査は Mac と同じ静的な型。動作は実機の確かめで見た（判断 4・6）。
- **残ること**: Claude L7（仮想デスクトップでの出方）と排他的全画面は、モジュールの冒頭の注釈に限界として書いた。

## 判断 6: 直した版の実機の確かめ

- **判断日時**: 2026-12-02 01:28 JST（Claude）
- **結果**: 診断で `on=true seen=true` → `on=false seen=true shown_ms=6241 seen_ms=6241`（画面の状態の知らせ・ロック・cloak がどれも値を返し、見えていたと数えた）。窓の印は前と同じ（affinity 0x11・NOACTIVATE・TOOLWINDOW・TOPMOST）。2 回押して前面は変わらず、記録は 1 行。落ちた 1 回は、前面が Windows のクイック設定（`ShellHost` の `ControlCenterWindow`）だった時の押下で、浮き出る小窓は外側の押下を閉じるのに使って飲み込む。判断 4 の最初の 1 回もこれだった可能性がある（未確認）。前面がクイック設定に変わったので研究者が G-GEAR を触っている可能性があり、合成のクリックはここで止めた。
