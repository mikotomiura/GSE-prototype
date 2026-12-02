//! 鏡の描画の状態（ADR-060 D6・判断 5）: 記号と窓の番号と種だけから [`StageState`] を作る。
//!
//! 記憶を持たない。窓の番号 `m` の状態は `(記号, m, 種)` だけの関数で、前の記号に依らない。
//! 今の手跡（`state.rs`）は `phase` を速さで積分するので、観測した窓の出力が起点からのすべての打鍵に依る。
//! ここでは `phase` も `drift` も公開の時計（窓の番号）で進め、打鍵は `speed`（揺れの強さ）にだけ出す。
//!
//! このファイルは打鍵を受けない。記号を作る側（`symbol.rs` の量子化）を use しない（`handmark_guard` の本文の
//! 検査で縛る）。

use super::symbol::{level_rate_per_s, MirrorParams, Symbol};
use crate::analysis::handmark::state::{splitmix64, StageState};

/// 1 打鍵あたりの速さ（今の手跡の `SPEED_PER_KEY` と同じ値。定常の速さ = 毎秒の打鍵 × この値）。
const SPEED_PER_KEY: f64 = 0.05;
/// 公開の時計で進める位相の速さ（1 秒あたり）。今の手跡でふつうに打つときの速さに近い値。
const PHASE_RATE: f64 = 0.2;
/// 漂いの種からのずれの幅（秒・`state.rs` と同じ）。
const DRIFT_SPAN_S: f64 = 1_000.0;

/// 記号の列を描画の状態に変える。
#[derive(Debug, Clone)]
pub struct MirrorRender {
    params: MirrorParams,
    drift_offset: f64,
    layout_seed: u32,
    /// 次に出す状態の窓の番号（0 は最初の窓が確定する前の状態）。
    m: u64,
}

impl MirrorRender {
    /// `seed` は描画の種（今の `Stage::new` と同じ導き方で、漂いのずれと配置の種を作る）。
    pub fn new(seed: u64, params: MirrorParams) -> Self {
        let a = splitmix64(seed);
        let b = splitmix64(a ^ 0xA5A5_A5A5_5A5A_5A5A);
        Self {
            params,
            drift_offset: (a >> 11) as f64 / (1u64 << 53) as f64 * DRIFT_SPAN_S,
            layout_seed: (b >> 32) as u32,
            m: 0,
        }
    }

    pub fn params(&self) -> MirrorParams {
        self.params
    }

    /// 最初の窓が確定する前の状態（記号 0・番号 0）。
    pub fn initial(&self) -> StageState {
        self.at(0, 0)
    }

    /// 次の窓の記号を受け、その窓の状態を返す。
    pub fn next(&mut self, s: Symbol) -> StageState {
        assert_eq!(s.bits(), self.params.bits, "symbol of another b");
        self.m += 1;
        self.at(s.value(), self.m)
    }

    /// 記号の値 `v` と番号 `m` の状態（記憶を持たない純関数）。
    fn at(&self, v: u8, m: u64) -> StageState {
        let t_s = m as f64 * self.params.window.ms() as f64 / 1000.0;
        StageState {
            speed: level_rate_per_s(self.params.bits, v) * SPEED_PER_KEY,
            irreg: 0.0,
            phase: t_s * PHASE_RATE,
            drift: t_s + self.drift_offset,
            layout_seed: self.layout_seed,
        }
    }
}

#[cfg(test)]
mod tests {
    use super::super::symbol::{Bits, Quantizer, WindowSpec};
    use super::*;

    fn p(b: u8, window: WindowSpec) -> MirrorParams {
        MirrorParams {
            bits: Bits::try_from(b).unwrap(),
            window,
        }
    }

    #[test]
    fn render_is_memoryless_given_symbol_and_index() {
        let params = p(3, WindowSpec::Half);
        let q = Quantizer::new(params);
        // 2 つの違う過去の後、同じ番号で同じ記号を受けると、状態がビット単位で同じ。
        let mut a = MirrorRender::new(7, params);
        let mut b = MirrorRender::new(7, params);
        for c in [0u32, 5, 1, 9] {
            a.next(q.encode(c));
        }
        for c in [3u32, 0, 0, 2] {
            b.next(q.encode(c));
        }
        assert_eq!(a.next(q.encode(4)).bits(), b.next(q.encode(4)).bits());
    }

    #[test]
    fn same_seed_gives_the_same_layout_as_the_continuous_stage() {
        use crate::analysis::handmark::state::Stage;
        for seed in [0u64, 1, 42, u64::MAX] {
            let r = MirrorRender::new(seed, MirrorParams::ALWAYS_ON);
            let s = Stage::new(seed, 0).state();
            assert_eq!(r.initial().layout_seed, s.layout_seed);
            assert_eq!(r.initial().drift.to_bits(), s.drift.to_bits());
        }
    }

    #[test]
    fn phase_and_drift_follow_the_public_clock_only() {
        let params = p(2, WindowSpec::Two);
        let q = Quantizer::new(params);
        let mut r = MirrorRender::new(1, params);
        let s0 = r.initial();
        let s1 = r.next(q.encode(30));
        let s2 = r.next(q.encode(0));
        assert_eq!(s0.phase, 0.0);
        assert!((s1.phase - 2.0 * PHASE_RATE).abs() < 1e-12);
        assert!((s2.phase - 4.0 * PHASE_RATE).abs() < 1e-12);
        assert!((s2.drift - s0.drift - 4.0).abs() < 1e-9);
        assert_eq!(s2.speed, 0.0);
        assert!(s1.speed > 0.0);
        assert_eq!(s1.irreg, 0.0);
    }

    #[test]
    #[should_panic(expected = "symbol of another b")]
    fn a_symbol_of_another_b_is_refused() {
        let mut r = MirrorRender::new(1, p(2, WindowSpec::Two));
        let other = Quantizer::new(p(3, WindowSpec::Two)).encode(1);
        r.next(other);
    }
}
