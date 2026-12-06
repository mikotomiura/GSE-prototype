# タスクリスト
- [x] 枝と作業記録（研究者の決定 2026-12-06）
- [x] 定数 s1-n3-2・版 0.1.53
- [x] cargo test（submission 28 件緑）・readiness [3] 緑（承認の印・版の一致 s1-n3-2・未記入なし）
- [x] /cross-review（Claude・Codex とも HIGH なし・判断 3）
- [x] コミット・push・タグ v0.1.53（研究者の確認 2026-12-06）・プレリリースに（Latest は v0.1.52 に戻した）
- [x] release の緑と dmg の中身 —— run 47623594240 緑（build-macos・build-windows・release）。資産: `gse-next_0.1.53_aarch64.dmg`（11072069 バイト・SHA-256 `580605d51dcae04fc14ee04debcab062e6e60b15f4d20e96bd91519da28f9272`）・`gse-next.exe`（11853312）・`gse-submit.exe`・`gse-unpack(.exe)`。dmg の中身: 版 0.1.53・identifier `com.johnd.gse-next`・実体に `s1-n3-2` が 1・`s1-self-trial-1` が 0・`s1-n3-1` が 0・`STAGE 1 MODE ENABLED` が 1・`main window close requested -> hidden` が 1。この Mac では起動していない
- [x] G-GEAR の引き継ぎ（`.steering/_handoff/next-session-ggear-20261206.md`（公開データの取り直しとまとめた）・zip は添えない・判断 4）
- [x] G-GEAR の Windows の実機の確かめ（2026-12-06）—— 配る版にできない: ポインタの行 0（#442 が無い）・生存監視の誤報（7a8834bb が無い）・一時停止の後にタブが消える。4 択のカードは出ず未。`verification-windows.md`
- [ ] Mac: `feature/s1-v050` に main を取り込み、タブの affinity を出すたびにかけ直してから候補版を作り直す（G-GEAR で確かめ直す）
