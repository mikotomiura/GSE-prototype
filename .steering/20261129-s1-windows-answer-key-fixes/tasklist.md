# タスクリスト

## 1 キーの案内（Ctrl＋Alt＋数字の直後）
- [x] 研究者に実際のキーで試してもらう方法を決める（判断 1）
- [x] 研究者が G-GEAR で試す（離す順ア・イ 各 3 回）→ 2026-11-30 の G-GEAR: ア 3 回中 0 回・イ 3 回中 0 回出た。次の 1 文字は毎回入った（研究者の申告・decisions.md の「G-GEAR の確かめ」）
- [x] 結果で直すかを決める（判断 3）→ 直さない。合成の入力だけの現象として閉じる（2026-11-30）
- [x] Mac 側で決める: 答えた後も 2 を押し続けると、繰り返しの Ctrl＋Alt＋2 が前面の窓に届く（メモ帳では見出し 2・推定・decisions.md の「G-GEAR の確かめ」）→ 判断 5: 押したままの数字は離すまで（長くて 10 秒）外さない
- [x] 判断 5 の実装（`lib.rs` の `s1_answer_release_waits`・離しの知らせと tick で外し直す）とテスト 2 件・macOS で `cargo test --lib` 1459 件緑・clippy 緑
- [x] G-GEAR: 答えた後に 2 を 2〜3 秒押し続けて、メモ帳の書式が変わらないこと・10 秒以内にキーが外れること（applog）→ 2026-11-30: 押し続け 3 回とすぐ離す 1 回で書式は変わらず、約 10 秒後の Ctrl＋Alt＋2 はメモ帳に届いた。warn・ERROR 0 件（decisions.md「G-GEAR の確かめ 2」）

## 2 生存監視の誤検知（マウスだけ）
- [x] 扱いを決める（判断 2: 鍵盤だけの独立の源）
- [x] design.md
- [x] Windows: `input/liveness_windows.rs`（鍵盤の Raw Input の見出しだけを数える・登録に失敗したら旧い源）
- [x] macOS: `kCGEventKeyDown`/`kCGEventKeyUp` の最近のほう
- [x] `liveness.rs` の doc・テスト（源の選び方の純関数・旧い源を呼ばないことを差し替えで縛る・macOS の対）
- [x] macOS で `cargo test --lib liveness`（47 件緑）・clippy 緑
- [x] Windows の CI（Mac からの Windows 向けの check は tauri のビルドスクリプトで止まる）（PR #449 の CI と merge 後の main の CI（run 46288079420）で `check (gse-win-selfhosted)` が緑）
  - [x] G-GEAR で手元のコンパイル・`cargo test --lib liveness` 51 件緑（新しい 8 件を含む）・`cargo clippy --lib --tests` 警告 0（2026-11-30）。CI そのものは PR を出してから
- [x] 実機: G-GEAR でマウスだけ 3 分で ERROR が出ない・applog に `keyboard raw input registered`（2026-11-30・合成のマウスだけ 3 分 40 秒で ERROR 0 回・その後の手の打鍵で `key` 行が増えた）

## 3 合成の打鍵が key 行になった
- [x] 原因の記録（判断 4）

## 仕上げ
- [x] `/cross-review` 1 巡目（2026-11-30）→ 4 点を直した・3 点は記録だけ（decisions.md）
- [x] macOS: Input Monitoring を外して、keyDown の秒数が止まるかを 1 回見る（/cross-review の要確認・2026-11-30 研究者: PR を先に出し、配る版の前の確かめとして残す）→ 代わりの確かめ: 許したことのないプロセス（LaunchAgent で起動）では止まらない（2026-11-30・decisions.md「macOS の確かめ（入力監視の権限なし）」）。許した後に外す遷移は見ていない（研究者が要ると決めたら次の行を開ける）
- [x] push・PR（2026-11-30 研究者が PR を出すと決めた。merge は CI が緑になってから改めて聞く）
