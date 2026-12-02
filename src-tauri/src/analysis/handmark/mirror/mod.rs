//! 鏡（本人にだけ分かる手跡・ADR-060 D6）の純粋な部分。
//!
//! 打鍵の時刻は `symbol.rs` で窓ごとに b ビットの記号に落ち、描画（`render.rs`）は記号と窓の番号と種だけを受ける。
//! 窓の出力の場合の数が `2^b` 以下になり、照合の成功率の上限（`bound.rs`）が成り立つ。
//! 証明は `.steering/20261202-stage1-mirror/proof.md`。1a では駆動に配線しない。

pub mod bound;
pub mod levels;
pub mod render;
pub mod replay;
pub mod symbol;
pub mod task;
