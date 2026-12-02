//! 鏡の段（ライブと再生が通る唯一の順路・ADR-060 D6）。
//!
//! 窓は絶対時刻の窓の長さ `W` の倍数で区切る（半開区間 `[jW, (j+1)W)`・境は公開の時計で決まる）。
//! 起点 `t0` が境に乗っていなければ、`t0` から最初の境までの端の窓は打鍵を使わず記号 0 とする。
//! 窓の記号は、窓の終わりの時刻まで `advance_to` が進んだときに確定する。ライブは今の手跡と同じく
//! 「今 − [`LIVE_LAG_MS`]」まで進める。確定した窓に後から届いた打鍵は捨てる（次の窓へ持ち越さない）。
//! 500 ms 以内の遅れで届いた打鍵なら、ライブの出力の列は [`replay_mirror_live`] とビット単位で一致する。
//!
//! 確定の時刻（何回状態が出るか）は窓の境と時計だけで決まり、打鍵に依らない。

use std::collections::VecDeque;

use super::render::MirrorRender;
use super::symbol::{MirrorParams, Quantizer};
use crate::analysis::handmark::state::{StageState, LIVE_LAG_MS};

/// まだ確定していない窓をいくつまで持つか（これより先の打鍵は捨てる。ライブでは数個しか持たない）。
const MAX_OPEN_WINDOWS: u64 = 4_096;

/// 鏡の段。打鍵の時刻を受け、窓の境で記号にして描画の状態を出す。
#[derive(Debug, Clone)]
pub struct MirrorStage {
    quant: Quantizer,
    render: MirrorRender,
    w: u64,
    /// 最初の全部の窓の始まり（`t0` を `W` の倍数へ切り上げた点）。これより前の打鍵は使わない。
    first_full: u64,
    t0: u64,
    /// 次に確定する窓の始まり。
    next_start: u64,
    /// `next_start` から順の、まだ確定していない窓の打鍵の数。
    counts: VecDeque<u32>,
    current: StageState,
}

impl MirrorStage {
    /// `seed` は描画の種、`t0` はこの段を始めた時刻（UTC の ms）。
    pub fn new(seed: u64, params: MirrorParams, t0: u64) -> Self {
        let w = params.window.ms();
        let render = MirrorRender::new(seed, params);
        let current = render.initial();
        Self {
            quant: Quantizer::new(params),
            render,
            w,
            first_full: t0.div_ceil(w) * w,
            t0,
            next_start: t0 / w * w,
            counts: VecDeque::new(),
            current,
        }
    }

    pub fn params(&self) -> MirrorParams {
        self.quant.params()
    }

    /// 今出している状態（最後に確定した窓の状態。まだ無ければ最初の状態）。
    pub fn state(&self) -> StageState {
        self.current
    }

    /// 打鍵の時刻を入れる。起点より前・端の窓・確定した窓・遠すぎる先の打鍵は捨てる。
    /// 時刻の順でなくてよい（窓の中の数しか持たない）。
    pub fn press(&mut self, t: u64) {
        if t < self.t0 || t < self.first_full {
            return;
        }
        let start = t / self.w * self.w;
        if start < self.next_start {
            return;
        }
        let idx = (start - self.next_start) / self.w;
        if idx >= MAX_OPEN_WINDOWS {
            return;
        }
        let idx = idx as usize;
        if self.counts.len() <= idx {
            self.counts.resize(idx + 1, 0);
        }
        self.counts[idx] = self.counts[idx].saturating_add(1);
    }

    /// 終わりが `t` 以下の窓をすべて確定し、確定した順に状態を `f` へ渡す。
    pub fn advance_with(&mut self, t: u64, mut f: impl FnMut(StageState)) {
        while let Some(end) = self.next_start.checked_add(self.w).filter(|e| *e <= t) {
            let count = self.counts.pop_front().unwrap_or(0);
            let count = if self.next_start < self.first_full {
                0
            } else {
                count
            };
            let s = self.quant.encode(count);
            self.current = self.render.next(s);
            self.next_start = end;
            f(self.current);
        }
    }

    /// [`Self::advance_with`] で確定した状態の列を返す。
    pub fn advance_to(&mut self, t: u64) -> Vec<StageState> {
        let mut out = Vec::new();
        self.advance_with(t, |s| out.push(s));
        out
    }
}

/// 打鍵の時刻の列から、`upto` までに出る状態の列（最初の状態 ＋ 確定した窓の順）を出す。
/// ライブもこの順で `MirrorStage` に流す。`p < t0` の打鍵は入れない。
pub fn replay_mirror(
    presses: &[u64],
    seed: u64,
    params: MirrorParams,
    t0: u64,
    upto: u64,
) -> Vec<StageState> {
    let mut s = MirrorStage::new(seed, params, t0);
    let mut out = vec![s.state()];
    let mut sorted: Vec<u64> = presses.iter().copied().filter(|p| *p <= upto).collect();
    sorted.sort_unstable();
    for p in sorted {
        s.advance_with(p, |st| out.push(st));
        s.press(p);
    }
    s.advance_with(upto, |st| out.push(st));
    out
}

/// ライブの規則（時刻 `now` には「`now − LIVE_LAG_MS` まで」）を記録から再現する。
pub fn replay_mirror_live(
    presses: &[u64],
    seed: u64,
    params: MirrorParams,
    t0: u64,
    now: u64,
) -> Vec<StageState> {
    replay_mirror(presses, seed, params, t0, now.saturating_sub(LIVE_LAG_MS))
}

#[cfg(test)]
mod tests {
    use std::collections::{HashMap, HashSet};

    use super::super::bound::{matching_bound_min_entropy, matching_bound_uniform};
    use super::super::symbol::{Bits, WindowSpec, MAX_BITS};
    use super::*;
    use crate::analysis::handmark::state::SplitMix64;

    const WINDOWS: [WindowSpec; 2] = [WindowSpec::Half, WindowSpec::Two];

    fn p(b: u8, window: WindowSpec) -> MirrorParams {
        MirrorParams {
            bits: Bits::try_from(b).unwrap(),
            window,
        }
    }

    /// 境に乗った起点（ms）。
    const T0: u64 = 1_700_000_000_000;

    /// 起点から `w` 窓の中に、無作為の数（0〜max_per_window）の打鍵を無作為の時刻で置く。
    fn random_presses(rng: &mut SplitMix64, wl: u64, w: u64, max_per_window: u64) -> Vec<u64> {
        let mut out = Vec::new();
        for k in 0..w {
            let n = rng.below(max_per_window + 1);
            for _ in 0..n {
                out.push(T0 + k * wl + rng.below(wl));
            }
        }
        out.sort_unstable();
        out
    }

    fn traj(presses: &[u64], params: MirrorParams, w: u64) -> Vec<[u64; 5]> {
        let upto = T0 + w * params.window.ms();
        replay_mirror(presses, 9, params, T0, upto)
            .iter()
            .map(StageState::bits)
            .collect()
    }

    fn symbols(presses: &[u64], params: MirrorParams, w: u64) -> Vec<u8> {
        let wl = params.window.ms();
        let q = Quantizer::new(params);
        (0..w)
            .map(|k| {
                let c = presses
                    .iter()
                    .filter(|t| (T0 + k * wl..T0 + (k + 1) * wl).contains(*t))
                    .count();
                q.encode(c as u32).value()
            })
            .collect()
    }

    #[test]
    fn moving_presses_within_windows_keeping_symbols_gives_bit_identical_output() {
        let mut rng = SplitMix64::new(11);
        for case in 0..200u64 {
            let params = p((case % 5) as u8, WINDOWS[(case % 2) as usize]);
            let wl = params.window.ms();
            let w = 6;
            let a = random_presses(&mut rng, wl, w, 12);
            // 各打鍵を同じ窓の中の無作為の時刻へ動かす。
            let mut b: Vec<u64> = a
                .iter()
                .map(|t| (t - T0) / wl * wl + T0 + rng.below(wl))
                .collect();
            b.sort_unstable();
            assert_eq!(symbols(&a, params, w), symbols(&b, params, w));
            assert_eq!(traj(&a, params, w), traj(&b, params, w), "case {case}");
        }
    }

    #[test]
    fn output_sequence_count_le_two_pow_bw_by_enumeration() {
        let mut rng = SplitMix64::new(12);
        for b in 0..=2u8 {
            for wspec in WINDOWS {
                let params = p(b, wspec);
                for w in 1..=4u64 {
                    let mut outs = HashSet::new();
                    let mut syms = HashSet::new();
                    for _ in 0..3_000 {
                        let ps = random_presses(&mut rng, wspec.ms(), w, 40);
                        outs.insert(traj(&ps, params, w));
                        syms.insert(symbols(&ps, params, w));
                    }
                    let cap = 1usize << (u64::from(b) * w);
                    assert!(outs.len() <= cap, "b={b} w={w}: {} > {cap}", outs.len());
                    // 出力の列は記号の列だけで決まる（異なる出力の数 = 異なる記号の列の数）。
                    assert_eq!(outs.len(), syms.len(), "b={b} w={w}");
                }
            }
        }
    }

    #[test]
    fn optimal_attacker_exact_success_le_bound_uniform() {
        let mut rng = SplitMix64::new(13);
        for (b, w, n) in [(1u8, 3u64, 64usize), (2, 2, 100), (1, 5, 200), (0, 4, 10)] {
            let params = p(b, WindowSpec::Two);
            let cands: Vec<Vec<u64>> = (0..n)
                .map(|_| random_presses(&mut rng, 2_000, w, 20))
                .collect();
            // 決定的な出力なので、最適な攻撃者の成功率 = Σ_o max_x P(x)P(o|x) = 異なる出力の数 / N。
            let distinct: HashSet<_> = cands.iter().map(|c| traj(c, params, w)).collect();
            let success = distinct.len() as f64 / n as f64;
            let bound = matching_bound_uniform(params.bits, w as u32, n as u64);
            assert!(
                success <= bound + 1e-12,
                "b={b} w={w} n={n}: {success} > {bound}"
            );
        }
    }

    #[test]
    fn optimal_attacker_exact_success_le_min_entropy_bound() {
        let mut rng = SplitMix64::new(14);
        let (b, w, n) = (1u8, 3u64, 80usize);
        let params = p(b, WindowSpec::Half);
        let cands: Vec<Vec<u64>> = (0..n)
            .map(|_| random_presses(&mut rng, 500, w, 10))
            .collect();
        // 偏った事前分布 P(x) ∝ x + 1。
        let total: f64 = (1..=n).map(|x| x as f64).sum();
        let prior: Vec<f64> = (1..=n).map(|x| x as f64 / total).collect();
        let mut best: HashMap<Vec<[u64; 5]>, f64> = HashMap::new();
        for (x, c) in cands.iter().enumerate() {
            let e = best.entry(traj(c, params, w)).or_insert(0.0);
            *e = e.max(prior[x]);
        }
        let success: f64 = best.values().sum();
        let max_prior = prior.iter().cloned().fold(0.0, f64::max);
        let bound = matching_bound_min_entropy(params.bits, w as u32, max_prior);
        assert!(success <= bound + 1e-12, "{success} > {bound}");
        assert!(bound < 1.0);
    }

    #[test]
    fn b_zero_output_does_not_depend_on_presses() {
        let mut rng = SplitMix64::new(15);
        for wspec in WINDOWS {
            let params = p(0, wspec);
            let base = traj(&[], params, 8);
            for _ in 0..200 {
                let ps = random_presses(&mut rng, wspec.ms(), 8, 30);
                assert_eq!(traj(&ps, params, 8), base);
            }
        }
    }

    #[test]
    fn an_observed_segment_depends_only_on_its_own_windows() {
        // 窓 3..6 の状態は、その窓の打鍵だけに依る（外の打鍵を変えても同じ）。
        let mut rng = SplitMix64::new(16);
        let params = p(MAX_BITS, WindowSpec::Half);
        let wl = 500;
        for _ in 0..200 {
            let a = random_presses(&mut rng, wl, 10, 10);
            let inside: Vec<u64> = a
                .iter()
                .copied()
                .filter(|t| (T0 + 3 * wl..T0 + 6 * wl).contains(t))
                .collect();
            let mut b = inside.clone();
            b.extend(random_presses(&mut rng, wl, 3, 10));
            b.extend(
                random_presses(&mut rng, wl, 4, 10)
                    .into_iter()
                    .map(|t| t + 6 * wl),
            );
            b.sort_unstable();
            // 状態の列の 0 番は最初の状態なので、窓 k の状態は k + 1 番。
            let (ta, tb) = (traj(&a, params, 10), traj(&b, params, 10));
            assert_eq!(ta[4..7], tb[4..7]);
        }
    }

    #[test]
    fn live_ticks_match_replay_mirror_live_with_late_presses_in_200_cases() {
        let mut rng = SplitMix64::new(17);
        for case in 0..200u64 {
            let params = p((case % 5) as u8, WINDOWS[(case % 2) as usize]);
            let wl = params.window.ms();
            // 起点は境に乗らない時刻も混ぜる。
            let t0 = T0 + rng.below(3 * wl);
            let presses = random_presses(&mut rng, wl, 12, 15);
            let mut arrivals: Vec<(u64, u64)> = presses
                .iter()
                .map(|t| (t + rng.below(LIVE_LAG_MS + 1), *t))
                .collect();
            arrivals.sort_unstable();
            let mut s = MirrorStage::new(3, params, t0);
            let mut live = vec![s.state()];
            let mut i = 0;
            // 刻みは 250 ms の格子から少し揺らす（ライブの駆動のスレッド）。
            let mut now = t0;
            let end = T0 + 14 * wl;
            while now < end {
                now += 250 + rng.below(40);
                while i < arrivals.len() && arrivals[i].0 <= now {
                    s.press(arrivals[i].1);
                    i += 1;
                }
                s.advance_with(now.saturating_sub(LIVE_LAG_MS), |st| live.push(st));
            }
            let want = replay_mirror_live(&presses, 3, params, t0, now);
            let bits = |v: &[StageState]| v.iter().map(StageState::bits).collect::<Vec<_>>();
            assert_eq!(bits(&live), bits(&want), "case {case}");
        }
    }

    #[test]
    fn presses_after_a_window_is_confirmed_are_dropped_not_carried() {
        let params = p(2, WindowSpec::Two);
        let mut s = MirrorStage::new(1, params, T0);
        s.advance_to(T0 + 2_000);
        // 確定した窓 0 の打鍵が遅れて届く。
        for i in 0..30 {
            s.press(T0 + i * 10);
        }
        let next = s.advance_to(T0 + 4_000);
        assert_eq!(next.len(), 1);
        assert_eq!(next[0].speed, 0.0);
    }

    #[test]
    fn the_number_of_states_does_not_depend_on_presses() {
        let mut rng = SplitMix64::new(18);
        let params = p(3, WindowSpec::Half);
        let ticks: Vec<u64> = (1..80u64).map(|i| T0 + i * 250 + rng.below(30)).collect();
        let counts = |ps: &[u64]| {
            let mut s = MirrorStage::new(2, params, T0 + 120);
            for &t in ps {
                s.press(t);
            }
            ticks
                .iter()
                .map(|t| s.advance_to(*t).len())
                .collect::<Vec<_>>()
        };
        let base = counts(&[]);
        for _ in 0..50 {
            let ps = random_presses(&mut rng, 500, 40, 10);
            assert_eq!(counts(&ps), base);
        }
    }

    #[test]
    fn grid_is_aligned_to_absolute_multiples_of_window() {
        let params = p(2, WindowSpec::Two);
        // 起点 10.1 秒と 10.9 秒は同じ端の窓 [10, 12) に入る。端の窓の打鍵は使わない。
        let (a0, b0) = (T0 + 100, T0 + 900);
        let presses: Vec<u64> = (0..40u64).map(|i| T0 + 950 + i * 100).collect();
        let upto = T0 + 8_000;
        let a = replay_mirror(&presses, 5, params, a0, upto);
        let b = replay_mirror(&presses, 5, params, b0, upto);
        let bits = |v: &[StageState]| v.iter().map(StageState::bits).collect::<Vec<_>>();
        assert_eq!(bits(&a), bits(&b));
        // 端の窓（T0..T0+2000）は記号 0、次の窓は打鍵がある。
        assert_eq!(a[1].speed, 0.0);
        assert!(a[2].speed > 0.0);
        // 境に乗った起点では端の窓が無く、最初の窓から打鍵を使う。
        let c = replay_mirror(&presses, 5, params, T0 + 2_000, upto);
        assert!(c[1].speed > 0.0);
    }

    #[test]
    fn replay_mirror_is_independent_of_advance_call_pattern() {
        let mut rng = SplitMix64::new(19);
        let params = p(4, WindowSpec::Half);
        for _ in 0..100 {
            let presses = random_presses(&mut rng, 500, 10, 8);
            let upto = T0 + 5_000;
            let want = replay_mirror(&presses, 4, params, T0, upto);
            let mut s = MirrorStage::new(4, params, T0);
            let mut got = vec![s.state()];
            for &t in &presses {
                s.press(t);
            }
            let mut t = T0;
            while t < upto {
                t = (t + 1 + rng.below(900)).min(upto);
                s.advance_with(t, |st| got.push(st));
            }
            let bits = |v: &[StageState]| v.iter().map(StageState::bits).collect::<Vec<_>>();
            assert_eq!(bits(&got), bits(&want));
        }
    }
}
