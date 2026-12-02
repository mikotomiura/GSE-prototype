//! gse-mirror-desk: 鏡の机上の道具（ADR-060 D6・`experiments/20261202-mirror-desk/`）の刺激を、本番と同じ
//! `MirrorStage` で作る研究者の道具。
//!
//! 使い方: `gse-mirror-desk < segments.jsonl > states.jsonl`
//!
//! 入力の 1 行: `{"id":"...","offsets":[区間の始まりからの ms, ...],"len_ms":10000}`（`offsets` は `len_ms` 未満）。
//! 出力の 1 行（入力 1 行に条件 10 通りぶん 10 行）:
//! `{"id":"...","b":2,"w":2000,"v":[段, ...]}`。`v` は確定した窓ごとの面の段（`len_ms / W` 個）で、
//! 面の状態の `speed` から戻す（`speed = 0.6 × v / (2^b − 1)`）。起点は 2 秒の倍数（端の窓が無い）・種は 0。
//! 2 枚の面の比べ・照合は、同じ種なら段の列の比べと同じ（描画は段と窓の番号と種だけの関数）。
//!
//! 読めない行があれば止める（終了コード 2）。打鍵の本文は扱わない（時刻だけ）。

use std::io::{self, BufRead, Write};
use std::process::ExitCode;

use gse_next_lib::analysis::handmark::mirror::replay::MirrorStage;
use gse_next_lib::analysis::handmark::mirror::symbol::{
    Bits, MirrorParams, WindowSpec, FULL_WIND_SPEED, MAX_BITS,
};

/// 起点（2 秒の倍数・2033 年ごろ）。
const T0: u64 = 2_000_000_000_000;
/// 1 区間の長さの上限（1 時間・巨大な値で窓の列を際限なく作らない・桁あふれさせない）。
const MAX_LEN_MS: u64 = 3_600_000;

#[derive(serde::Deserialize)]
struct Segment {
    id: String,
    offsets: Vec<u64>,
    len_ms: u64,
}

#[derive(serde::Serialize)]
struct Out<'a> {
    id: &'a str,
    b: u8,
    w: u64,
    v: Vec<u8>,
}

fn levels_of(seg: &Segment, params: MirrorParams) -> Vec<u8> {
    let mut stage = MirrorStage::new(0, params, T0);
    for &o in &seg.offsets {
        stage.press(T0 + o);
    }
    let top = f64::from(params.bits.levels().saturating_sub(1).max(1));
    stage
        .advance_to(T0 + seg.len_ms)
        .iter()
        .map(|s| (s.speed / FULL_WIND_SPEED * top).round() as u8)
        .collect()
}

/// 区間の検証（長さは 1..=上限・打鍵は長さ未満）。
fn validate(seg: &Segment) -> Result<(), String> {
    if seg.len_ms == 0 || seg.len_ms > MAX_LEN_MS {
        return Err(format!("len_ms must be 1..={MAX_LEN_MS}"));
    }
    if seg.offsets.iter().any(|o| *o >= seg.len_ms) {
        return Err("an offset is not below len_ms".to_string());
    }
    Ok(())
}

fn run() -> Result<(), String> {
    let stdin = io::stdin();
    let stdout = io::stdout();
    let mut out = io::BufWriter::new(stdout.lock());
    let conds: Vec<MirrorParams> = (0..=MAX_BITS)
        .filter_map(|b| Bits::try_from(b).ok())
        .flat_map(|bits| {
            [WindowSpec::Half, WindowSpec::Two].map(|window| MirrorParams { bits, window })
        })
        .collect();
    for (n, line) in stdin.lock().lines().enumerate() {
        let line = line.map_err(|e| format!("line {}: {e}", n + 1))?;
        if line.trim().is_empty() {
            continue;
        }
        let seg: Segment =
            serde_json::from_str(&line).map_err(|e| format!("line {}: {e}", n + 1))?;
        validate(&seg).map_err(|e| format!("line {}: {e}", n + 1))?;
        for &params in &conds {
            let rec = Out {
                id: &seg.id,
                b: params.bits.get(),
                w: params.window.ms(),
                v: levels_of(&seg, params),
            };
            let s = serde_json::to_string(&rec).map_err(|e| e.to_string())?;
            writeln!(out, "{s}").map_err(|e| e.to_string())?;
        }
    }
    out.flush().map_err(|e| e.to_string())
}

fn main() -> ExitCode {
    match run() {
        Ok(()) => ExitCode::SUCCESS,
        Err(e) => {
            let _ = writeln!(io::stderr(), "gse-mirror-desk: {e}");
            ExitCode::from(2)
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn levels_count_windows_and_follow_the_quantizer() {
        let seg = Segment {
            id: "x".into(),
            // 2 秒の窓: 0 打・2 打・9 打・0 打・5 打
            offsets: [2_100, 2_200]
                .into_iter()
                .chain((0..9).map(|k| 4_000 + k * 100))
                .chain((0..5).map(|k| 8_000 + k * 100))
                .collect(),
            len_ms: 10_000,
        };
        let p = MirrorParams {
            bits: Bits::try_from(2).unwrap(),
            window: WindowSpec::Two,
        };
        // 境 [3, 7]: 0→0、2→1、9→3、0→0、5→2
        assert_eq!(levels_of(&seg, p), vec![0, 1, 3, 0, 2]);
        let half = MirrorParams {
            bits: Bits::try_from(0).unwrap(),
            window: WindowSpec::Half,
        };
        assert_eq!(levels_of(&seg, half), vec![0; 20]);
    }

    #[test]
    fn huge_or_empty_lengths_are_refused() {
        assert!(MAX_LEN_MS.checked_add(T0).is_some());
        let seg = |len_ms: u64, offsets: Vec<u64>| Segment {
            id: "x".into(),
            offsets,
            len_ms,
        };
        assert!(validate(&seg(0, vec![])).is_err());
        assert!(validate(&seg(u64::MAX, vec![1])).is_err());
        assert!(validate(&seg(MAX_LEN_MS + 1, vec![])).is_err());
        assert!(validate(&seg(10_000, vec![10_000])).is_err());
        assert!(validate(&seg(62_000, vec![0, 61_999])).is_ok());
    }
}
