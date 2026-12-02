# タスクリスト

- [x] 枝 `feature/s1-v050`（dcf089ed から）
- [x] overlay の作りを読む（mac・Windows）
- [x] 開発版（identifier を変え・HOME を切り離す）でカードを出し、押す前後の前面の pid を測る
- [x] 直す（`_setPreventsActivation:`）と検査
- [x] 直した版で測り直す
- [x] テスト・clippy・fmt・tsc・schema・golden
- [x] `/cross-review` と security-checker（判断 2）
- [x] 版 0.1.50（837c7452・タグ v0.1.50）・入れ替えの手順書（swap-runbook.md）
- [x] 研究者の確認（枝とタグ v0.1.50 を push・2026-12-02）
- [ ] タグの CI（release）の緑と dmg の中身 —— 2026-12-02 は macOS の build が Disk guard（空き 6.6 GiB・下限 8）で落ちた。Windows の build と release は緑。研究者の再起動でスワップを縮めた後に、`gh run rerun <id> --failed` で macOS だけやり直す（研究者の選択）
- [x] 引き継ぎ: Windows のカードの焦点（G-GEAR）・鏡（次のセッション）
