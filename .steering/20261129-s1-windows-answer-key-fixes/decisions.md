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
