# 重要な設計判断

## 判断 1（2026-11-29）: 1（キーの案内）を実際のキーで確かめる方法

- **背景**: G-GEAR の確かめは合成の入力（`keybd_event`）だけで、実際のキーでは試していない。出るかどうかは指を離す順で変わりそうである。
- **選択肢**:
  - A: 研究者が G-GEAR で実際のキーで試す（離す順ア: 2→Alt→Ctrl・イ: 2→Ctrl→Alt を各 3 回）
  - B: G-GEAR の Claude に頼む（合成の入力しか使えず、実際のキーの確かめにならない）
  - C: 確かめずに直し a（Alt を押している間に割り当ての無いキーを 1 回押して離す）を入れる
- **採用**: A（研究者が選んだ・Claude の推奨）
- **理由**: 合成の入力だけの現象なら直す必要が無い。直すかどうかは実際のキーの結果で決まる。
- **見直しタイミング**: 結果が出たら判断 3 として記録する。

## 判断 2（2026-11-29）: 2（マウスだけでの誤検知）の扱い

- **背景**: `GetLastInputInfo`（Windows）と `kCGAnyInputEventType`（macOS）はマウスを含むので、マウスだけで読んでいる時間を「フックが呼ばれていない」と数える。P1 の事前登録 #15 で `hook_health` は入力に数えないので停滞の解析は変わらないが、読んでいる時間に再設置・ERROR・O1 のトレイの警告が出て、`alive:false` を「本当にフックが死んだ」と読めない。
- **選択肢**:
  - A: 鍵盤だけの独立の源に替える（Windows は Raw Input の鍵盤を数だけ取り中身を読まない・macOS は鍵盤の種類だけの最終入力時刻）
  - B: マウスが動いた秒は飢えの時間に足さない（`pointer_bin` の Raw Input から）。タッチ・ペンは残り、打鍵とマウスが同じ秒にあると検出が遅れる
  - C: 直さず、段 1 の事前登録に `alive:false` の読み方を書く
- **採用**: A（研究者が選んだ・Claude の推奨）
- **理由**: 誤検知がほぼ消え、本当にフックが死んだときも見つかる。`alive:false` を欠けの判断に使える。
- **トレードオフ**: 変更がいちばん大きい。Windows の Raw Input の鍵盤の登録はフックとは別の経路で鍵盤の入力を受けるので、中身を読まないことを構造とテストで縛り、同意文書の注 A に照らす必要がある。
- **影響範囲**: `input/liveness.rs`・`input/observe_windows.rs`（または新しい源）・`lib.rs` の監視スレッド・`liveness.rs` の冒頭の「既知の限界」

## 判断 4（2026-11-29）: 3（合成の打鍵が `key` 行になった）の読み

- **背景**: 10-11 の記録（`.steering/20261011-portrait-eh3-impl/decisions.md` 判断 8）は「PowerShell の `keybd_event` の合成の Shift は `key` 行にならなかった」。11-29 の G-GEAR では合成の打鍵が `key` 行になった。
- **確かめたこと**: `hook_windows.rs` の `hook_callback` は `KBDLLHOOKSTRUCT` から `vkCode` だけを読み、`flags`（`LLKHF_INJECTED`）も `dwExtraInfo` も読まない。注入を除く処理は無い（10-11 にも grep で 0 件と書いてある）。観測の集合（`is_observed_key`）は汎用の `VK_SHIFT`(0x10) も左右別の `0xA0..=0xA5` も通す（2026-08-24 から）。
- **採用**: 11-29 の挙動がコードどおりで、10-11 に記録されなかったほうが例外と読む。10-11 の原因は確かめない（送り手の PowerShell の権限の違いなど・試験の自動化の側の事情で、参加者の実際の打鍵には関係しない）。
- **影響範囲**: 1 で合成の打鍵を使う直し（候補 a）を採るなら、自分の合成の打鍵は `key` 行に入る。除くなら `dwExtraInfo` の目印で除く（判断 3 で決める）。

## 判断 3 の材料（2026-11-29・結果待ち）: 1 の直し方 a の一次資料

- AutoHotkey v2 の `#MenuMaskKey`（https://www.autohotkey.com/docs/v2/lib/_MenuMaskKey.htm・Claude が web-fetch で全文を読ませた）: マスクのキーは「Start メニューや前面の窓のメニューバーが思わぬときに開くのを防ぐ」ために送る。Alt については逐語で「Alt is not masked if Ctrl was down when the hotkey was pressed, since Ctrl+Alt does not activate the menu bar」。推奨のマスクのキーは `vkE8`（Microsoft の文書で unassigned）か `vkFF`（no mapping）。既定は左 Ctrl。送るタイミング（Alt の離しの前か）と押下＋離しの別は書いていない。
- 読み: 従来の Win32 のメニューバーなら、今の組（Ctrl＋Alt＋数字）は出ない組である。それでも G-GEAR で出たのは、(i) 合成の入力の押し方（Ctrl を Alt より先に離した・Ctrl が押されていない扱いになった）か、(ii) Windows 11 のメモ帳（WinUI のアクセスキー）が Win32 のメニューバーと違う規則で動くか、のどちらかと見る。実際のキーの結果（離す順ア・イ）で分ける。

## G-GEAR の確かめ（2026-11-30）

- **版**: 枝 `fix/s1-windows-answer-key` の `7a8834bb`・開発版（`npx tauri dev`・`GSE_O1_MODE=1`・`GSE_S1_MODE=1`・`GSE_DEBUG=1`・`VITE_GSE_DEBUG=1`・`USERPROFILE`・`HOME`・`GSE_DATASET` は一時フォルダ）。Windows 11 Home 26H2（build 26300.10075・レジストリの ProductName は「Windows 10 Home」と出る）・メモ帳 11.2609.11.0・配列は JIS。見たのは G-GEAR の Claude（行の種類と数・applog）と研究者（画面・手の打鍵）。行の中身と個々の答えは見ていない（数と時刻だけ）。
- **1 ビルドとテスト**: Windows で初めてコンパイルが通った。`cargo test --lib liveness` 51 件緑（`input::liveness_windows::tests` 4 件・`windows_tick_tests` の新しい 2 件・`source_pick_tests` 2 件を含む）。`cargo clippy --lib --tests` は警告 0。
- **2 鍵盤だけの源（判断 2）**:
  - 起動のとき applog に `liveness: keyboard raw input registered (INPUTSINK, header only)` が 1 行出た。`falling back to GetLastInputInfo` は出ていない。
  - 合成のマウス（`mouse_event`）だけを 3 分 40 秒動かした（キーに触れない・`pointer_bin` 221 行・`key` 0 行）。「the system saw input but the hook was not called」の ERROR は 0 回。フックと生存監視の WARN も無い。
  - 対照: そのあと研究者が手で打鍵し、`key` 行が増えた（フックは生きている）。
  - 起動から約 18 分（マウスだけの時間と研究者の打鍵を含む）で ERROR は 0 回。前（main `f986d3b9`・11-29）は約 1 時間に 10 回ほどだった。閉じるまでの通し（2026-11-30 00:16:41〜00:46:11 JST・約 29.5 分・マウスだけの 3 分 40 秒と研究者の試しを含む）でも ERROR は 0 回（applog の `hook was not called` 0 件・ERROR の行 0 件）。普段どおりの作業だけの 30 分ではない。
- **3 キーの案内（判断 1・研究者の手の打鍵）**:
  - 研究者がメモ帳を前面にして、実際のキーで Ctrl を押したまま Alt、2 の順に押した。離す順ア（2→Alt→Ctrl）・イ（2→Ctrl→Alt）を各 3 回（研究者の申告）。
  - 結果: **ア 3 回中 0 回・イ 3 回中 0 回出た**。答えた直後に打った次の 1 文字は毎回メモ帳に入った（研究者の申告）。
  - 行で見たこと: 研究者の試しの間にカードは 11 回出て 11 回とも答えの行が書かれ、どれも答えの時刻に数字キーの押下の行が重なる（キーで答えた）。表示から答えまで 2〜37 秒。離す順は行から分けられない（Ctrl と Alt は同じ `modifier` の区分）。
  - 読み: 11-29 に出たキーの案内は合成の入力（`keybd_event`）の押し方によるものだった見込みが高い。判断 3（直すか）の材料として返す。決めるのは Mac 側。
- **新しく気づいたこと（Mac 側に返す）**: 研究者は「メモ帳の文字の大きさが変わった程度」と言った。行では 11 回中 7 回、2 を 0.4〜3 秒押し続けて自動の繰り返しが 10〜75 回出ていた。答えた時点でカードが閉じ、Ctrl＋Alt＋数字の登録が外れる（`s1_sync_answer_keys`）ので、押し続けた分の Ctrl＋Alt＋2 がメモ帳に届いて「見出し 2」の書式になったと推定する（メモ帳の Ctrl＋Alt＋数字は見出しの書式）。カードが出ていないときの Ctrl＋Alt＋2 も 3 か所あった。キーの案内とは別の現象。どの回で大きさが変わったかは研究者に聞いていないので、推定は確かめていない。
