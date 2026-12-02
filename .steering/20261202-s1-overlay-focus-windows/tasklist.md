# タスクリスト

## 測る
- [x] 切り離した開発版で、直す前の前面の窓を測る（判断 1）

## 直す
- [x] overlay の窓を `focusable(false)`・`focused(false)`（Windows・段 1）
- [x] `MA_NOACTIVATE` のサブクラス・`WS_EX_NOACTIVATE` の読み返し
- [x] 直した後に同じく測る・答えの行を見る（判断 3）
- [x] 一時の仕掛け（`GSE_TMP_FORCE_PROBE`）を外す

## 検査
- [x] 配線の検査（10 個の仕込みで赤）
- [x] `cargo test --workspace`・clippy `-D warnings`・fmt
- [x] `/cross-review`（Codex）・security-checker（判断 5）

## 完了処理
- [ ] 研究者の確認（版を 0.1.51 にするか）
- [ ] push（PR は作らない）
