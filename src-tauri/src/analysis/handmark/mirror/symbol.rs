//! 鏡の記号（ADR-060 D6）: 窓の中の打鍵の数を、b ビットの記号に落とす。
//!
//! 打鍵を受けるのはこのファイルの [`Quantizer`] だけ。記号 [`Symbol`] は中身が非公開で、ここでしか作れない。
//! 値は必ず `2^b` 未満になる。描画（`render.rs`）は記号だけを受ける。
//!
//! 記号は窓の中の打鍵の**数**だけから、整数の計算で決める（時刻の並びも間隔も使わない）。
//! 段の切り方（[`R_MAX_MILLI_PER_S`]）は凍結すべき研究の選択で、上限の証明は値域しか使わないので、
//! 切り方を変えても上限は変わらない。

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

/// 速さの段の上の端（1 秒あたりのミリ打鍵）。これ以上は最上段。今の手跡の `MAX_KEYS_PER_SEC`（14）に合わせた。
/// ⚠️ 仮の値。凍結の前に公開データから切り方を決め直す（上限には響かない）。
pub const R_MAX_MILLI_PER_S: u64 = 14_000;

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

    /// 打鍵の数 `count` の窓の記号。0 打鍵は 0。b=0 は常に 0。
    pub fn encode(&self, count: u32) -> Symbol {
        let bits = self.params.bits;
        let levels = u64::from(bits.levels());
        let v = if levels == 1 || count == 0 {
            0
        } else {
            let r = u64::from(count) * 1_000_000 / self.params.window.ms();
            let step = r.saturating_mul(levels - 1) / R_MAX_MILLI_PER_S;
            1 + step.min(levels - 2)
        };
        assert!(v < levels, "symbol {v} out of range for b={}", bits.get());
        Symbol { v: v as u8, bits }
    }
}

/// 段 `v` の代表の速さ（1 秒あたりの打鍵）。段 0 は 0、ほかは段の幅の中ほど。
pub fn level_rate_per_s(bits: Bits, v: u8) -> f64 {
    let levels = bits.levels();
    if v == 0 || levels == 1 {
        return 0.0;
    }
    let width = R_MAX_MILLI_PER_S as f64 / 1000.0 / f64::from(levels - 1);
    (f64::from(v) - 0.5) * width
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
    fn levels_split_the_rate_evenly_up_to_r_max() {
        // b=2・窓 2 秒: 0 打鍵 → 0。毎秒 14/3 打未満 → 1。14/3〜28/3 → 2。それ以上 → 3。
        let q = Quantizer::new(params(2, WindowSpec::Two));
        assert_eq!(q.encode(9).value(), 1); // 4.5/秒
        assert_eq!(q.encode(10).value(), 2); // 5/秒
        assert_eq!(q.encode(18).value(), 2); // 9/秒
        assert_eq!(q.encode(19).value(), 3); // 9.5/秒
        assert_eq!(level_rate_per_s(Bits(2), 0), 0.0);
        assert!((level_rate_per_s(Bits(2), 2) - 7.0).abs() < 1e-12);
    }
}
