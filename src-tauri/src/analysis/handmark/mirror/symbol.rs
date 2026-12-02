//! 鏡の記号（ADR-060 D6）: 窓の中の打鍵の数を、b ビットの記号に落とす。
//!
//! 打鍵を受けるのはこのファイルの [`Quantizer`] だけ。記号 [`Symbol`] は中身が非公開で、ここでしか作れない。
//! 値は必ず `2^b` 未満になる。描画（`render.rs`）は記号だけを受ける。
//!
//! 記号は窓の中の打鍵の**数**だけから、整数の比べで決める（時刻の並びも間隔も使わない）。
//! 段の境（`levels.rs` の [`THRESHOLDS`]）は公開データから決めた凍結すべき研究の選択で
//! （`.steering/20261202-stage1-mirror/` 判断 10・`experiments/20261202-mirror-desk/`）、
//! 上限の証明は値域しか使わないので、境を変えても上限は変わらない。

use super::levels::THRESHOLDS;

/// 記号のビット数 b。0..=4 だけを通す（判断 2）。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub struct Bits(u8);

/// b の上限。
pub const MAX_BITS: u8 = 4;

impl TryFrom<u8> for Bits {
    type Error = u8;

    fn try_from(b: u8) -> Result<Self, Self::Error> {
        if b <= MAX_BITS {
            Ok(Self(b))
        } else {
            Err(b)
        }
    }
}

impl Bits {
    pub fn get(self) -> u8 {
        self.0
    }

    /// 段の数 `2^b`。
    pub fn levels(self) -> u32 {
        1u32 << self.0
    }
}

/// 窓の長さ（判断 2: 0.5 秒と 2 秒）。どちらも 250 ms の格子の倍数。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub enum WindowSpec {
    Half,
    Two,
}

impl WindowSpec {
    pub fn ms(self) -> u64 {
        match self {
            Self::Half => 500,
            Self::Two => 2_000,
        }
    }

    /// 段の境の表の添字。
    fn table_index(self) -> usize {
        match self {
            Self::Half => 0,
            Self::Two => 1,
        }
    }
}

/// 鏡の作りの値（b と窓の長さ）。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub struct MirrorParams {
    pub bits: Bits,
    pub window: WindowSpec,
}

impl MirrorParams {
    /// 常時の手跡の値（判断 5: b=2・窓 2 秒）。
    pub const ALWAYS_ON: Self = Self {
        bits: Bits(2),
        window: WindowSpec::Two,
    };
}

/// 1 窓の記号。値は `2^b` 未満。[`Quantizer`] の外では作れない。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
pub struct Symbol {
    v: u8,
    bits: Bits,
}

impl Symbol {
    pub fn value(self) -> u8 {
        self.v
    }

    pub fn bits(self) -> Bits {
        self.bits
    }
}

/// 窓の中の打鍵の数を記号へ落とす。
#[derive(Debug, Clone, Copy)]
pub struct Quantizer {
    params: MirrorParams,
}

impl Quantizer {
    pub fn new(params: MirrorParams) -> Self {
        Self { params }
    }

    pub fn params(&self) -> MirrorParams {
        self.params
    }

    /// 打鍵の数 `count` の窓の記号。0 打鍵は 0。b=0 は常に 0。それ以外は 1 + #{境 τ : count > τ}。
    pub fn encode(&self, count: u32) -> Symbol {
        let bits = self.params.bits;
        let levels = u64::from(bits.levels());
        let v = if levels == 1 || count == 0 {
            0
        } else {
            let taus = THRESHOLDS[self.params.window.table_index()][usize::from(bits.get())];
            let above = taus.iter().filter(|&&t| count > t).count() as u64;
            (1 + above).min(levels - 1)
        };
        assert!(v < levels, "symbol {v} out of range for b={}", bits.get());
        Symbol { v: v as u8, bits }
    }
}

/// 描画の風が最大になる速さ（`src/components/handmarkStageDraw.ts` の `FULL_WIND_SPEED`）。
pub const FULL_WIND_SPEED: f64 = 0.6;

/// 段 `v` の描画の速さ。段の順位に比例し、最上段がちょうど風の最大（逸脱 2: 段の代表の打鍵の速さで描くと
/// 上の段が風の最大を超えて画面で重なる）。段 0 は 0。
pub fn level_speed(bits: Bits, v: u8) -> f64 {
    let levels = bits.levels();
    if v == 0 || levels == 1 {
        return 0.0;
    }
    FULL_WIND_SPEED * f64::from(v) / f64::from(levels - 1)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn params(b: u8, window: WindowSpec) -> MirrorParams {
        MirrorParams {
            bits: Bits::try_from(b).unwrap(),
            window,
        }
    }

    const WINDOWS: [WindowSpec; 2] = [WindowSpec::Half, WindowSpec::Two];

    #[test]
    fn bits_accepts_only_zero_to_four() {
        for b in 0..=MAX_BITS {
            assert_eq!(Bits::try_from(b).map(Bits::get), Ok(b));
        }
        for b in (MAX_BITS + 1)..=u8::MAX {
            assert_eq!(Bits::try_from(b), Err(b));
        }
    }

    #[test]
    fn symbol_value_is_below_two_pow_b_for_all_counts() {
        for b in 0..=MAX_BITS {
            for w in WINDOWS {
                let q = Quantizer::new(params(b, w));
                for c in (0..=10_000u32).chain([u32::MAX - 1, u32::MAX]) {
                    let s = q.encode(c);
                    assert!(
                        u32::from(s.value()) < (1u32 << b),
                        "b={b} c={c} -> {}",
                        s.value()
                    );
                    assert_eq!(s.bits().get(), b);
                }
            }
        }
    }

    #[test]
    fn b_zero_always_gives_symbol_zero() {
        for w in WINDOWS {
            let q = Quantizer::new(params(0, w));
            for c in 0..=1_000u32 {
                assert_eq!(q.encode(c).value(), 0);
            }
        }
    }

    #[test]
    fn empty_window_is_symbol_zero_and_any_press_is_not() {
        for b in 1..=MAX_BITS {
            for w in WINDOWS {
                let q = Quantizer::new(params(b, w));
                assert_eq!(q.encode(0).value(), 0);
                assert!(q.encode(1).value() >= 1, "b={b}");
            }
        }
    }

    #[test]
    fn quantizer_is_monotone_in_count() {
        for b in 0..=MAX_BITS {
            for w in WINDOWS {
                let q = Quantizer::new(params(b, w));
                let mut last = 0u8;
                for c in 0..=200u32 {
                    let v = q.encode(c).value();
                    assert!(v >= last, "b={b} c={c}");
                    last = v;
                }
                // 速い打鍵では最上段に届く。
                assert_eq!(u32::from(last), (1u32 << b) - 1, "b={b}");
            }
        }
    }

    #[test]
    fn thresholds_have_two_pow_b_minus_two_increasing_entries() {
        for w in WINDOWS {
            for b in 0..=MAX_BITS {
                let t = THRESHOLDS[w.table_index()][usize::from(b)];
                let want = if b <= 1 { 0 } else { (1usize << b) - 2 };
                assert_eq!(t.len(), want, "w={} b={b}", w.ms());
                assert!(
                    t.windows(2).all(|x| x[0] < x[1]),
                    "w={} b={b}: 境が重なる（届かない段）",
                    w.ms()
                );
                assert!(t.iter().all(|&x| x >= 1));
            }
        }
    }

    #[test]
    fn encode_follows_the_table() {
        // 2 秒・b=2 の境は [3, 7]: 1〜3 → 1、4〜7 → 2、8〜 → 3
        let q = Quantizer::new(params(2, WindowSpec::Two));
        assert_eq!(THRESHOLDS[1][2], &[3, 7]);
        let got: Vec<u8> = [0u32, 1, 3, 4, 7, 8, 100]
            .iter()
            .map(|&c| q.encode(c).value())
            .collect();
        assert_eq!(got, vec![0, 1, 1, 2, 2, 3, 3]);
        assert_eq!(level_speed(Bits(2), 0), 0.0);
        assert!((level_speed(Bits(2), 3) - FULL_WIND_SPEED).abs() < 1e-12);
        assert!((level_speed(Bits(2), 1) - FULL_WIND_SPEED / 3.0).abs() < 1e-12);
    }
}
