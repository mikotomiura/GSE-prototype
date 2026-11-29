# タスクリスト

## 1 キーの案内（Ctrl＋Alt＋数字の直後）
- [x] 研究者に実際のキーで試してもらう方法を決める（判断 1）
- [ ] 研究者が G-GEAR で試す（離す順ア・イ 各 3 回）
- [ ] 結果で直すかを決める（判断 3）・直すなら一次資料で確かめて入れる

## 2 生存監視の誤検知（マウスだけ）
- [x] 扱いを決める（判断 2: 鍵盤だけの独立の源）
- [x] design.md
- [x] Windows: `input/liveness_windows.rs`（鍵盤の Raw Input の見出しだけを数える・登録に失敗したら旧い源）
- [x] macOS: `kCGEventKeyDown`/`kCGEventKeyUp` の最近のほう
- [x] `liveness.rs` の doc・テスト（源の選び方の純関数・旧い源を呼ばないことを差し替えで縛る・macOS の対）
- [x] macOS で `cargo test --lib liveness`（47 件緑）・clippy 緑
- [ ] Windows の CI（Mac からの Windows 向けの check は tauri のビルドスクリプトで止まる）
- [ ] 実機: G-GEAR でマウスだけ 3 分で ERROR が出ない・applog に `keyboard raw input registered`

## 3 合成の打鍵が key 行になった
- [x] 原因の記録（判断 4）

## 仕上げ
- [ ] `/cross-review`
- [ ] push・PR（研究者に確かめてから）
