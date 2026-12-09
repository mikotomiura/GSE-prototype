# 要件: Windows でしおりのタブとメモの欄が出ない（setup の重複）を直し、候補版 v0.1.55 を作る

## 背景
G-GEAR の v0.1.54 の確かめ（`.steering/20261206-s1-n3-2-candidate-build/verification-windows-v0154.md`・2026-12-07〜09）で、Windows ではしおりのタブとメモの欄が一度も出なかった。`lib.rs` の setup で、手跡の塊（`#[cfg(any(target_os = "macos", windows))]`）と、そのすぐ後の `#[cfg(windows)]` の塊の両方が `s1_tab_window::setup` と `s1_memo_window::setup` を呼ぶ。2 回目が「同じ名前の窓がもうある」で失敗し `BUILD_FAILED` を立て、1 回目の窓も出ない。main の取り込みのマージ 657b8ba7 で片方を消し忘れた。macOS では 1 回だけなので手元の検査に出なかった。

## ゴール
- Windows でも macOS でも、タブとメモの setup が 1 回だけ呼ばれる
- 同じ重複が戻ったら CI（両 OS）で赤になる検査がある
- 候補版の枝 `release/s1-n3-2-rc` に入れ、v0.1.55 を切る（タグと push は研究者に確かめてから）
- G-GEAR でタブ・メモ（4a・4c）と手跡の絵・止めた 1 枚（判断 8）を確かめ直す引き継ぎ

## 受け入れ条件
- `cargo test`・clippy（macOS）緑、CI の Windows の check 緑
- 新しい検査は、重複を戻す変異で赤になる
- v0.1.55 の exe/dmg の中身: 版 0.1.55・`s1-n3-2` 1・`s1-self-trial-1` 0

## スコープ外
- 一時停止の間も帯が光る件・背景の絵が見えない件の調べ（G-GEAR の確かめ直しの結果を見てから）
- 段 1 の門・台本の変更

## 運用メモ
- /reimagine 適用: No
- 理由: 原因が特定済みの 1 か所の重複の削除で、設計の選択肢が無い
