//! 照合の成功率の上限（ADR-060 D6・証明は `.steering/20261202-stage1-mirror/proof.md`）。
//!
//! 観測した出力が依る窓の数を `w` とする（区間の途中から観測すると、寄せの始まりに前の窓が見えるので `w + 1`）。
//! 出力の列の場合の数は `2^(b·w)` 以下なので、最適な攻撃者の成功率は
//! 一様な事前分布（候補 N 個）で `2^(b·w) / N`、偏った事前分布で `2^(b·w) · max_x P(x)`（= `2^(b·w − H∞)`・[P646]）以下。
//! 系の判断・止まってからの経過には、この上限を当てない。

use super::symbol::{Bits, MirrorParams};

/// `2^(b·w)`（大きすぎれば無限大）。
fn outputs_cap(bits: Bits, windows: u32) -> f64 {
    2f64.powf(f64::from(bits.get()) * f64::from(windows))
}

/// 一様な事前分布（候補 `n` 個）での照合の成功率の上限。
pub fn matching_bound_uniform(bits: Bits, windows: u32, n: u64) -> f64 {
    if n == 0 {
        return 1.0;
    }
    (outputs_cap(bits, windows) / n as f64).min(1.0)
}

/// 偏った事前分布（最も確からしい候補の確率 `max_prior` = `2^(−H∞)`）での上限。
pub fn matching_bound_min_entropy(bits: Bits, windows: u32, max_prior: f64) -> f64 {
    (outputs_cap(bits, windows) * max_prior).min(1.0)
}

/// 一様な候補 `n` 個について、上限が 1 に届くまでの観測の秒数（区間の始まりから見る場合）。
/// b=0 では届かない（無限大）。
pub fn seconds_until_vacuous(params: MirrorParams, n: u64) -> f64 {
    let b = f64::from(params.bits.get());
    if b == 0.0 {
        return f64::INFINITY;
    }
    (n.max(1) as f64).log2() / b * params.window.ms() as f64 / 1000.0
}

#[cfg(test)]
mod tests {
    use super::super::symbol::WindowSpec;
    use super::*;

    fn bits(b: u8) -> Bits {
        Bits::try_from(b).unwrap()
    }

    #[test]
    fn uniform_bound_matches_the_formula_and_caps_at_one() {
        assert_eq!(matching_bound_uniform(bits(1), 3, 64), 8.0 / 64.0);
        assert_eq!(matching_bound_uniform(bits(2), 2, 100), 16.0 / 100.0);
        assert_eq!(matching_bound_uniform(bits(4), 10, 3), 1.0);
        assert_eq!(matching_bound_uniform(bits(0), 1_000, 10), 0.1);
        assert_eq!(matching_bound_uniform(bits(4), u32::MAX, 10), 1.0);
    }

    #[test]
    fn min_entropy_bound_reduces_to_uniform_for_a_flat_prior() {
        for n in [3u64, 10, 10_000] {
            let a = matching_bound_uniform(bits(1), 2, n);
            let b = matching_bound_min_entropy(bits(1), 2, 1.0 / n as f64);
            assert!((a - b).abs() < 1e-15);
        }
    }

    #[test]
    fn seconds_until_vacuous_matches_the_numbers_given_to_the_researcher() {
        // 判断 2・5 の問いに添えた数（候補 3 人と 1 万件）。
        let s = |b: u8, w: WindowSpec, n: u64| {
            seconds_until_vacuous(
                MirrorParams {
                    bits: bits(b),
                    window: w,
                },
                n,
            )
        };
        assert!((s(1, WindowSpec::Two, 3) - 3.17).abs() < 0.01);
        assert!((s(2, WindowSpec::Two, 3) - 1.58).abs() < 0.01);
        assert!((s(2, WindowSpec::Two, 10_000) - 13.29).abs() < 0.01);
        assert!((s(4, WindowSpec::Half, 10_000) - 1.66).abs() < 0.01);
        assert_eq!(s(0, WindowSpec::Two, 3), f64::INFINITY);
    }
}
