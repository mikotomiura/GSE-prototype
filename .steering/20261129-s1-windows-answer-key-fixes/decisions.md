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

## 判断 3（2026-11-30）: 1（キーの案内）は直さない

- **決定**: 直さない。11-29 のキーの案内は合成の入力（`keybd_event`）の押し方による現象として閉じる。
- **理由**: 研究者の実際のキーで、離す順ア・イ各 3 回とも 0 回だった（G-GEAR の確かめ）。AutoHotkey の `#MenuMaskKey` の「Ctrl＋Alt はメニューバーを開かない」とも合う。直し方 a（割り当ての無い仮想キーを合成で送る）は、合成の打鍵を自分で増やし `key` 行から除く処理まで要るので、出ない現象のために入れない。
- **却下案**: 念のため a を入れる（出ない現象に対して、合成の打鍵と除く処理という新しい失敗の道を足す）。

## 判断 5（2026-11-30）: 答えた後も押したままの数字の繰り返し

- **決定**: 答えでカードが閉じても、押したままの数字のキーは離すまで登録を外さない。上限は押し始めから 10 秒（`S1_ANSWER_RELEASE_WAIT_MS`）。待っているあいだは `S1_ANSWER_ACCEPT` が下りているので、繰り返しは答えにならない。離しの知らせ（`ShortcutState::Released`）と、上限を過ぎたときの tick で外し直す。
- **理由**: G-GEAR で 11 回中 7 回、2 を 0.4〜3 秒押し続け、10〜75 回の繰り返しが出た。答えた時点でキーを外すので、残りの繰り返し（Ctrl＋Alt＋2）が前面の窓に届き、メモ帳では見出し 2 の書式になったと推定する。global-hotkey 0.7.0 の Windows は `MOD_NOREPEAT` で登録し、`WM_HOTKEY` の後に数字のキーの状態を `GetAsyncKeyState` で見て離しを知らせる（`platform_impl/windows/mod.rs`）ので、離しは修飾キーの離す順によらず届く。登録したままなら繰り返しは登録の側で受けて前面の窓に届かない、と読む（11-30 の観察で、外す前の繰り返しが届いていない様子と合う。一次資料の逐語では確かめていない → G-GEAR で確かめる）。
- **上限を置く理由**: 離しの知らせが来なかったときに Ctrl＋Alt＋数字を奪い続けない。押し続けは 3 秒までだったので 10 秒で足りる。壁時計が戻ったら待たない。
- **記録への影響**: 無い。書く行（`realtime_label`・`activity_label`・`key`）は変わらず、同意文書の注 A・注 D の文面に触れない。macOS（⌥＋数字）にも同じく効く。
- **却下案**: (a) 離しを待たずに外し、繰り返しを諦める（本人の作業の窓の書式を変える）。(b) 修飾キーを変える（注 D の承認を取り直す）。

## /cross-review 1 巡目（2026-11-30・Claude と Codex・Codex には src-tauri/src の diff だけ）

採用して直した:
- **離しは別スレッドから来る（Claude・MEDIUM）**: global-hotkey 0.7.0 の Windows は、離しを `GetAsyncKeyState` で待つ `std::thread::spawn` のスレッドから送り、プラグイン（tauri-plugin-global-shortcut 2.3.1 の `set_event_handler`）は登録表のロックを持ったままそのスレッドでハンドラを呼ぶ（一次のソースで確かめた）。前の版は離しの側で「待っているか」を見てから sync を投げたので、sync が押したままと読んでから待つ印を書くまでの間に離されると、10 秒の上限まで Ctrl＋Alt＋数字を奪い続けた。→ 離しの側はいつも sync を投げ直す。doc に「離しの側では Atomic とスレッドの作成以外をしない（`S1_ANSWER_KEYS` や `log` のロックを取るとメインスレッドの sync と待ち合う）」と書いた。
- **待つ上限がキーごとでない（Codex）**: 押し始めの時刻を数字ごとの配列にした。時刻を書いてから押したままの印を立てる。
- **答えた後に外すのに失敗したキーが次のカードまで残る（Claude・元からある穴）**: sync の終わりに「want に無い登録が残っているか」（`S1_ANSWER_LEFTOVER`）を書き、立っているあいだは tick が毎回そろえ直す。上限の判定は sync の側の純関数（`s1_answer_keys_to_unregister`）に寄せた。
- **テストが遷移を縛っていない（両者一致）**: 外す集合を純関数にして、押したまま・離す・上限・次のカード・別の数字の押下の順序をテストで固定した。配線は 4 か所を文字列で縛る。

採らない・記録だけ:
- **Raw Input の登録を他に取られたことを検知しない（Codex）**: 取られると源が「入力なし」のまま止まり、飢えの検出が黙って止まる（誤検知ではなく見逃しの側）。いまプロセスの中で鍵盤を登録し直すものは無い（tao は event loop の生成時だけ・design.md）。`GetRegisteredRawInputDevices` で登録先を定期的に確かめる案は、登録するものを足すときに入れる。
- **macOS の keyDown・keyUp の問い合わせに Input Monitoring の権限がかかるか（Claude・要確認）**: 確かめていない。かかるなら、権限を外されたときに旧い源なら出ていた Down が出ない。tap の側の検出は残る。macOS の実機で権限を外して 1 回見る。
  - → 2026-11-30 に確かめた: 権限を許したことのないプロセスでは、かからない。許した後に外す遷移は見ていない（下の「macOS の確かめ（入力監視の権限なし）」）。
- **テストが「このテストのプロセスでは `liveness_windows::start()` を呼ばない」に依存する（Claude・LOW）**: いまは呼ぶテストが無い。呼ぶテストを足すときに分ける。

## G-GEAR の確かめ 2（2026-11-30・判断 5 の押したままの数字）

- **版**: 枝 `fix/s1-windows-answer-key` の `a1e628c4`・開発版（`npx tauri dev`・`GSE_O1_MODE=1`・`GSE_S1_MODE=1`・`GSE_DEBUG=1`・`VITE_GSE_DEBUG=1`・`USERPROFILE`・`HOME`・`GSE_DATASET` は一時フォルダ）。Windows 11 Home build 26300.10075・メモ帳 11.2609.11.0・配列は JIS。見たのは G-GEAR の Claude（行の種類と数・applog）と研究者（画面・手の打鍵）。行の中身と個々の答えは見ていない（数と時刻だけ）。
- **ビルドとテスト**: `cargo test --lib s1_driver_wiring_tests` 19 件通過・`cargo test --lib liveness` 51 件通過・`cargo clippy --lib --tests` 警告 0。
- **押したままの数字**（研究者の手・カードは 2026-11-30 01:25〜01:27 JST に 6 回出て、答えの `realtime_label` は 6 行）:
  - 答えた後に 2 を 2〜3 秒押し続けてから離す: 3 回とも、メモ帳の文字の大きさ・書式は変わらなかった（前は 11 回中 7 回の押し続けで見出し 2 の書式になった）。
  - 対照（答えた後すぐ 2 を離す）: 1 回、変わらなかった。
  - 答えてから約 10 秒待ってメモ帳で Ctrl＋Alt＋2: 書式が変わった（メモ帳の見出しが効いた）。キーは外れていた。10 秒より前のどの時点で外れたかは測っていない。
  - applog に `answer key ... not unregistered` の warn は 0 件。ERROR も 0 件（55 行）。
- **読み**: 判断 5 の直し（離すまで登録を外さない）で、押し続けの繰り返しが前面の窓に届かなくなった、と 3 回の観察は合う。押し続けの回数は 3 回だけで、前の 11 回の条件（0.4〜3 秒）を全部は覆っていない。

## macOS の確かめ（入力監視の権限なし・2026-11-30）

- **問い**: 入力監視（Input Monitoring）の権限が無いプロセスで、`CGEventSourceSecondsSinceLastEventType(kCGEventSourceStateCombinedSessionState, kCGEventKeyDown / kCGEventKeyUp)` の秒数は打鍵で 0 近くに戻るか（`liveness.rs` の macOS の `last_system_input_tick()` の源）。
- **一次資料**: Apple の Quartz Event Services の説明（developer.apple.com/documentation/coregraphics/quartz-event-services）に、この関数と入力監視の権限の関係の記述は見当たらなかった。検索で見つかった Apple の開発者フォーラムの入力監視の話題にも、この関数への言及は無かった。→ 実測した。
- **道具**: Swift の 1 ファイル（`macos-liveness-im/kbprobe.swift`・生ログは同じ所の `nopriv.txt`（権限なし）と `priv.txt`（権限あり）。ログは秒数だけで打鍵の中身は無い）。1 秒ごとに keyDown・keyUp・mouseMoved（対照）・全種の秒数と、起動時に `CGPreflightListenEventAccess()` を出す。打鍵の中身は読まない（CGEventSource の秒数だけで、tap を張らない）。ad-hoc 署名。
- **2 つの条件を同時に**: 権限なし＝LaunchAgent（`launchctl bootstrap gui/$UID`）で起動。TCC の責任者が道具自身になり、`listen_access=false`・`post_access=false`（入力監視もアクセシビリティも無い）。権限あり＝権限を持つ端末から起動、`listen_access=true`。同じ時刻に同じ OS の値を 5 分読んだ。印の切り替えはしていない（システム設定は触っていない）。
- **結果**（研究者がマウスを動かしてから返事を打った・macOS 27.0.1）:
  - マウス: 権限なし 02:28:07Z、権限あり 02:28:06Z に mouse が 0 に戻った。
  - 打鍵: 権限なし 02:28:13Z に keyDown 138.84 → 0.08、keyUp 138.74 → 0.08。権限あり 02:28:12Z に keyDown 138.19 → 0.18、keyUp 138.09 → 0.07。その後どちらも 1 秒に約 1 ずつ増えた。
  - 1 秒前後のずれは読む時刻のずれ（launchd 側は 1 回の読みが約 1.07 秒かかっていた）。
- **読み**: 入力監視もアクセシビリティも許したことのないプロセスでも、keyDown・keyUp の秒数は打鍵で 0 近くに戻る。この問い合わせは、権限の有無で値が止まる形ではかかっていない。許した後に外された場合も同じ状態になると推すが、その遷移は実測していない（下の限界）。いまの材料では旧い源（`kCGAnyInputEventType`）に戻す理由は無い。コードを変えないので、記録の行と同意文書の注 A（記録するキーの種類）は変わらない。
- **限界**: 1 回・1 台（この Mac）。権限の印を外す操作そのもの（一度許したアプリから外す）は見ていない。見たのは、許したことのないプロセス。tap の側は権限が無ければ張れないので、その場合の検出は源の側だけが担う。
