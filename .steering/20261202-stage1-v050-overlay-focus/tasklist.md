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
- [x] タグの CI（release）の緑と dmg の中身 —— 2026-12-02 は macOS の build が Disk guard（空き 6.6 GiB・下限 8）で落ちた。研究者の再起動の後（空き 25 GiB）に `gh run rerun 46808011903 --failed` で macOS だけやり直し、緑（リリースに `gse-next_0.1.50_aarch64.dmg` 10984493 バイト）。dmg の中身: `gse-next.app` の版 0.1.50・同意の版の印 `s1-self-trial-1` が実体にある。`check-s1-release-readiness.sh --audience self --os-only macos` を、入れ替えた後のフォルダを模したもの（本人のフォルダの残す 9 つの写し＋新しい app＋`s1-release-tag.txt`=v0.1.50）に当てて通過 20・未達 2。未達の 2 件（[2] のリリースタグと、[4] の `s1-release-tag.txt` が v0.1.44 でない）は、スクリプトが main の祖先のタグしかリリースと数えないためで、枝の版（v0.1.45〜）では構造的に通らない（v0.1.49 の時も通していない）。研究者の選択で既知の 2 件として記録し、スクリプトは変えない（段 1 の凍結の後に main へ寄せるときに解消する）
- [x] 引き継ぎ: Windows のカードの焦点（G-GEAR）・鏡（次のセッション）
