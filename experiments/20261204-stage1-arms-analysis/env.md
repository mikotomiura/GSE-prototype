# 環境

- 機械: macOS・arm64（研究者の Mac）
- Rust: `src-tauri/Cargo.lock` のまま。`gse-replay` は release で作る（`run.sh`）。版は `rustc --version` を結果の commit と合わせて見る
- Python: Python 3.14.4。標準ライブラリだけ（numpy などに依らない）。`-I` で動かす
- HMM: 使わない（結果の量は打鍵の時刻・しおり・カードの区間だけから出し、推定器の出力を読まない・ADR-060 D7）
- 乱数: `SEED`（無作為化検定の引き直しの種の起点。種 SEED, SEED+1, … を `gse-replay --arm-seed` に渡す）。自己検査は SEED と SEED+1 から作る
