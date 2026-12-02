//! 鏡の机上の点の表（`experiments/20261202-mirror-desk/` の版 3・M7・M8・判断 16〜18）。
//!
//! 本人の記録から、手跡の漏れの机上と同じ 30 秒の窓の終わりごとに、次を作る。
//! - 時刻を持たない攻撃者が見た鏡の面の記号（10 通り・終わりが `(e − 500 ms − 60 秒 − W, e − 500 ms]` の窓）
//! - 量だけの特徴（[`desk::a_features`]・手跡の漏れの机上の A と同じ）
//! - 対象: M7 = T1（手跡の漏れの机上の窓と同じ規則で取れた窓だけ）・M8 = 最後の打鍵からの経過の類
//!
//! 面は本番と同じ [`MirrorStage`]（種は区間の種・起点は区間の始まり）で作り直し、状態の `speed` から段へ戻す。
//! 出力は repo の外に置く中間で、時刻（窓の始まり・打鍵の時刻）は持たない。

use serde::Serialize;

use super::desk::{self, DeskConfig, DeskFile, Exclude, Result};
use super::mirror::replay::MirrorStage;
use super::mirror::symbol::{level_speed, Bits, MirrorParams, WindowSpec, MAX_BITS};
use super::state::LIVE_LAG_MS;

/// 点の表の版（作りを変えたら上げる）。
pub const POINTS_VERSION: &str = "mirror-points-1";
/// 攻撃者が面を見る長さ（M5 の「途中から 60 秒」と同じ）。
pub const VIEW_MS: u64 = 60_000;
/// 経過の類の境（10 秒未満・10〜30・30〜60・60〜180・180 秒以上・判断 17）。
pub const ELAPSED_EDGES_MS: [u64; 4] = [10_000, 30_000, 60_000, 180_000];
/// `feat`（1 秒ごと）がこれより長く空いた区間は、アプリかフックが止まっていて打鍵が記録に残っていないとみなす
/// （止まりの長さが分からない・版 3 の追記・/cross-review の指摘）。
pub const FEAT_GAP_MS: u64 = 5_000;

/// 記録の `feat` の欠け目（`FEAT_GAP_MS` を超える空き）の区間。
pub fn feat_gaps(f: &DeskFile) -> Vec<(u64, u64)> {
    f.feats
        .windows(2)
        .filter(|w| w[1].t - w[0].t > FEAT_GAP_MS)
        .map(|w| (w[0].t + 1, w[1].t))
        .collect()
}

/// 10 通りの条件（b の順・その中で 0.5 秒・2 秒）。
pub fn conditions() -> Vec<MirrorParams> {
    let mut v = Vec::new();
    for b in 0..=MAX_BITS {
        for window in [WindowSpec::Half, WindowSpec::Two] {
            v.push(MirrorParams {
                bits: Bits::try_from(b).expect("b in range"),
                window,
            });
        }
    }
    v
}

/// 1 つの点（30 秒の窓の終わり）。
#[derive(Debug, Clone, PartialEq, Serialize)]
pub struct MirrorPoint {
    pub day: i64,
    /// M7 の対象（手跡の漏れの机上で取れる窓だけ `Some`）。
    pub t1: Option<u8>,
    /// M7 に入らない理由（`away`・`no_feat`）。
    pub m7_excluded: Option<&'static str>,
    /// M8 の対象（0〜4）。分からない点は `None`。
    pub elapsed_class: Option<u8>,
    /// 量だけの特徴（[`desk::A_NAMES`] の順）。
    pub a: Vec<f64>,
    /// 条件ごと（[`conditions`] の順）の、見た窓の記号（古い順）。
    pub sym: Vec<Vec<u8>>,
}

/// 点の表と、落とした数。
#[derive(Debug, Clone, Default, PartialEq, Serialize)]
pub struct PointsOut {
    #[serde(skip)]
    pub points: Vec<MirrorPoint>,
    pub segments: usize,
    pub seed_mismatch_days: Vec<i64>,
    pub overflow_days: Vec<i64>,
    /// 一時停止に重なる窓（M7・M8 とも使わない）。
    pub skipped_pause: usize,
    /// `feat` が少ない窓（アプリが動いていない・M7・M8 とも使わない）。
    pub skipped_few_feats: usize,
    /// M7 に入らず、経過も分からない点。
    pub skipped_unknown: usize,
}

/// 経過の類。
pub fn class_of(ms: u64) -> u8 {
    ELAPSED_EDGES_MS.iter().filter(|&&x| ms >= x).count() as u8
}

/// 時点 `e` の、最後の打鍵からの経過の類（conditions.md 版 3 の M8）。
///
/// 記録の中の `e` より前の最後の打鍵から数える。打鍵が無ければ、記録の始まりから 180 秒以上なら最上の類、
/// そうでなければ分からない。最後の打鍵（無ければ記録の始まり）から `e` までに `gaps`（一時停止・区間指定削除）が
/// 重なれば分からない（止まりの長さが記録に残っていない）。
pub fn elapsed_class(f: &DeskFile, e: u64, gaps: &[(u64, u64)]) -> Option<u8> {
    let last = f.presses[..f.presses.partition_point(|&t| t < e)]
        .last()
        .copied();
    let from = last.unwrap_or(f.session_start);
    if gaps.iter().any(|&(a, b)| a < e && b > from) {
        return None;
    }
    match last {
        Some(t) => Some(class_of(e - t)),
        None if e.saturating_sub(f.session_start) >= ELAPSED_EDGES_MS[3] => {
            Some(class_of(ELAPSED_EDGES_MS[3]))
        }
        None => None,
    }
}

/// 区間の面の記号の列（窓の終わりの時刻と記号）。本番の [`MirrorStage`] に打鍵を時刻の順に入れて進める。
pub fn segment_symbols(
    seed: u64,
    params: MirrorParams,
    t0: u64,
    end: u64,
    presses: &[u64],
) -> Result<(Vec<u64>, Vec<u8>)> {
    let w = params.window.ms();
    let speeds: Vec<f64> = (0..params.bits.levels())
        .map(|v| level_speed(params.bits, v as u8))
        .collect();
    let mut stage = MirrorStage::new(seed, params, t0);
    let mut start = t0 / w * w;
    let mut ends = Vec::new();
    let mut syms = Vec::new();
    let mut bad = false;
    let mut take = |s: super::state::StageState, ends: &mut Vec<u64>, syms: &mut Vec<u8>| {
        start += w;
        ends.push(start);
        match speeds.iter().position(|&x| x == s.speed) {
            Some(v) => syms.push(v as u8),
            None => bad = true,
        }
    };
    let a = presses.partition_point(|&t| t < t0);
    let b = presses.partition_point(|&t| t < end);
    for &p in &presses[a..b] {
        stage.advance_with(p, |s| take(s, &mut ends, &mut syms));
        stage.press(p);
    }
    stage.advance_with(end, |s| take(s, &mut ends, &mut syms));
    if bad {
        return Err("面の速さが段の速さのどれとも合わない".to_string());
    }
    Ok((ends, syms))
}

/// 点の表を作る（`cfg` の表・時差は [`desk::build`] と同じ）。`redactions` は区間指定削除の区間。
pub fn points(files: &[DeskFile], cfg: &DeskConfig) -> Result<PointsOut> {
    desk::check_table(files, &cfg.table_sha256_hex)?;
    let hm_days = desk::merged_hm_days(files);
    let mut out = PointsOut::default();
    let segs = desk::segments(
        files,
        &hm_days,
        &cfg.table_sha256_hex,
        cfg.utc_offset_secs,
        &mut out.seed_mismatch_days,
        &mut out.overflow_days,
    );
    out.segments = segs.len();
    let conds = conditions();
    for seg in &segs {
        let f = &files[seg.file];
        let mut gaps = f.pauses.clone();
        gaps.extend_from_slice(&cfg.redactions);
        gaps.extend(feat_gaps(f));
        let faces: Vec<(Vec<u64>, Vec<u8>)> = conds
            .iter()
            .map(|&p| segment_symbols(seg.seed, p, seg.t0, seg.end, &f.presses))
            .collect::<Result<_>>()?;
        for w in desk::window_starts(seg) {
            let e = w + desk::WINDOW_MS;
            let ex = desk::exclusion(f, w);
            if ex == Some(Exclude::Pause) {
                out.skipped_pause += 1;
                continue;
            }
            // feat が少ない窓はアプリが動いていない（スリープ・終了の間）ので面が出ていない（版 3 の追記）
            if ex == Some(Exclude::FewFeats) {
                out.skipped_few_feats += 1;
                continue;
            }
            let (t1, m7_excluded) = match ex {
                Some(Exclude::Away) => (None, Some("away")),
                _ => {
                    let a = f.feats.partition_point(|x| x.t < w);
                    let b = f.feats.partition_point(|x| x.t < e);
                    match desk::targets(&f.feats[a..b]) {
                        Some(tg) => (Some(tg.t1), None),
                        None => (None, Some("no_feat")),
                    }
                }
            };
            let elapsed_class = elapsed_class(f, e, &gaps);
            if t1.is_none() && elapsed_class.is_none() {
                out.skipped_unknown += 1;
                continue;
            }
            let hi = e - LIVE_LAG_MS;
            let sym = conds
                .iter()
                .zip(&faces)
                .map(|(p, (ends, syms))| {
                    let lo = hi.saturating_sub(VIEW_MS + p.window.ms());
                    let i = ends.partition_point(|&x| x <= lo);
                    let j = ends.partition_point(|&x| x <= hi);
                    syms[i..j].to_vec()
                })
                .collect();
            out.points.push(MirrorPoint {
                day: seg.day,
                t1,
                m7_excluded,
                elapsed_class,
                a: desk::a_features(&f.presses, &f.bins, e, seg.t0).to_vec(),
                sym,
            });
        }
    }
    Ok(out)
}

/// 課題の 1 回の試行の刺激（判断 13）: 2 枚の面の記号の列（窓の順・`TRIAL_MS / W` 個）。
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct TrialStimulus {
    pub live: Vec<u8>,
    pub replay: Vec<u8>,
}

/// `mirror_trial` の行（`task_seed`・`trial`・`bits`・`window_ms`・`trial_t0`・`source_t0`）と記録の押下の時刻
/// （昇順・端末の生の記録の `key` 行）から、本人が見た 2 枚の面を作り直す。本番の [`MirrorStage`] と
/// 試行の描画の種（`task::trial_render_seed`）を使う。今の面は `[trial_t0, trial_t0 + TRIAL_MS)` の押下、再生の面は
/// `[source_t0, source_t0 + TRIAL_MS)` の押下を起点へずらしたもの。
/// 行の `bits`・`window_ms` が課題の種から引いた条件と違えば誤り（別の課題の行と取り違えない）。
pub fn trial_stimulus(
    task_seed: u64,
    trial: u8,
    bits: u8,
    window_ms: u64,
    trial_t0: u64,
    source_t0: u64,
    presses: &[u64],
) -> Result<TrialStimulus> {
    use super::mirror::task::{draw_trials, segment_offsets, trial_render_seed, TRIAL_MS};
    let idx = usize::from(trial);
    let (params, _) = *draw_trials(task_seed)
        .get(idx)
        .ok_or_else(|| format!("試行の番号 {trial} が範囲の外"))?;
    if params.bits.get() != bits || params.window.ms() != window_ms {
        return Err(format!(
            "行の条件（b = {bits}・{window_ms} ms）が課題の種から引いた条件と違う"
        ));
    }
    let seed = trial_render_seed(task_seed, idx);
    let end = trial_t0 + TRIAL_MS;
    let live_presses: Vec<u64> = segment_offsets(presses, trial_t0)
        .into_iter()
        .map(|o| trial_t0 + o)
        .collect();
    let replay_presses: Vec<u64> = segment_offsets(presses, source_t0)
        .into_iter()
        .map(|o| trial_t0 + o)
        .collect();
    let (_, live) = segment_symbols(seed, params, trial_t0, end, &live_presses)?;
    let (_, replay) = segment_symbols(seed, params, trial_t0, end, &replay_presses)?;
    Ok(TrialStimulus { live, replay })
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::analysis::handmark::desk::{DeskFile, Feat};

    const T: u64 = 1_700_000_040_000; // 2 秒・30 秒の倍数
    const SHA: &str = "ab";

    fn cfg() -> DeskConfig {
        DeskConfig {
            utc_offset_secs: 0,
            table_sha256_hex: SHA.to_string(),
            samples: desk::DEFAULT_SAMPLES,
            redactions: Vec::new(),
        }
    }

    /// 10 分の記録: 最初の 4 分は 1 秒おきに打ち、その後は止まる。feat は 1 秒おき。
    fn file() -> DeskFile {
        let start = T;
        let end = T + 600_000;
        DeskFile {
            name: "x".to_string(),
            session_start: start,
            end,
            presses: (0..240).map(|i| start + 300 + i * 1_000).collect(),
            feats: (0..600)
                .map(|i| Feat {
                    t: start + i * 1_000,
                    p: [0.5, 0.2, 0.3],
                })
                .collect(),
            ..DeskFile::default()
        }
    }

    #[test]
    fn overlaps_are_clipped_only_without_rows_past_the_next_start() {
        let a = file();
        let mut b = file();
        b.session_start = T + 600_000 - 5;
        b.end = T + 700_000;
        // 前の記録の行は次の始まりより前で終わり、終わりだけが重なる
        let mut xs = vec![a.clone(), b.clone()];
        assert_eq!(desk::clip_overlaps(&mut xs).unwrap(), (1, 5));
        assert_eq!(xs[0].end, b.session_start);
        // session_end だけが遠い先にある
        let mut far = a.clone();
        far.end = T + 10_000_000;
        let mut xs = vec![far, b.clone()];
        assert_eq!(desk::clip_overlaps(&mut xs).unwrap().0, 1);
        // 前の記録の打鍵が次の始まりより後にあれば止める
        let mut mixed = a.clone();
        mixed.presses.push(T + 599_999);
        mixed.end = T + 600_000;
        let mut c = b.clone();
        c.session_start = T + 599_000;
        assert!(desk::clip_overlaps(&mut [mixed, c]).is_err());
        // 重ならなければ何もしない
        let mut xs = vec![a.clone(), {
            let mut d = b.clone();
            d.session_start = a.end;
            d
        }];
        assert_eq!(desk::clip_overlaps(&mut xs).unwrap(), (0, 0));
    }

    #[test]
    fn few_feat_windows_are_not_points() {
        let mut f = file();
        // 300〜420 秒の feat を消す（アプリが動いていない）
        f.feats.retain(|x| x.t < T + 300_000 || x.t >= T + 420_000);
        let out = points(&[f], &cfg()).unwrap();
        assert!(out.skipped_few_feats >= 3);
        assert!(out
            .points
            .iter()
            .all(|p| p.m7_excluded != Some("few_feats")));
    }

    #[test]
    fn trial_stimulus_matches_what_the_task_showed() {
        use crate::analysis::handmark::mirror::task::{
            build_plans, segment_offsets, MirrorTask, PhaseView, Side, TRIAL_MS,
        };
        use crate::analysis::handmark::state::splitmix64;
        // 過去の日の押下（再生の元）と、今日の押下
        let src_day: Vec<u64> = (0..3_000u64)
            .map(|i| T - 86_400_000 + i * 700 + (splitmix64(i) % 300))
            .collect();
        for task_seed in [1u64, 7, 42] {
            let segs: Vec<(u64, Vec<u64>)> = (0..6u64)
                .map(|k| {
                    let s0 = T - 86_400_000 + 20_000 + k * 40_000;
                    (s0, segment_offsets(&src_day, s0))
                })
                .collect();
            let plans = build_plans(task_seed, segs).unwrap();
            let mut task = MirrorTask::new(task_seed, plans).unwrap();
            let mut now = T + 1_000_000 + task_seed * 13;
            let mut today: Vec<u64> = Vec::new();
            let mut rows = Vec::new();
            let mut shown: Vec<(Vec<u64>, Vec<u64>)> = Vec::new();
            for trial in 0..6u64 {
                assert!(task.begin(now));
                let (mut lv, mut rv) = (Vec::new(), Vec::new());
                let stop = now + 20_000;
                while now < stop && task.view().phase != PhaseView::Choose {
                    now += 50;
                    if splitmix64(now ^ trial).is_multiple_of(5) {
                        task.on_press(now);
                        today.push(now);
                    }
                    if task.tick(now) {
                        let v = task.view();
                        lv.push(v.left.speed.to_bits());
                        rv.push(v.right.speed.to_bits());
                    }
                }
                shown.push((lv, rv));
                let row = task.choose(Side::Left, now + 300).unwrap();
                rows.push(row);
                now += 2_000;
            }
            let mut all: Vec<u64> = src_day.iter().copied().chain(today).collect();
            all.sort_unstable();
            for (row, (lv, rv)) in rows.iter().zip(&shown) {
                let st = trial_stimulus(
                    row.task_seed,
                    row.trial,
                    row.bits,
                    row.window_ms,
                    row.trial_t0.unwrap(),
                    row.source_t0,
                    &all,
                )
                .unwrap();
                let w = row.window_ms;
                assert_eq!(st.live.len() as u64, TRIAL_MS / w);
                let p = MirrorParams {
                    bits: Bits::try_from(row.bits).unwrap(),
                    window: if w == 500 {
                        WindowSpec::Half
                    } else {
                        WindowSpec::Two
                    },
                };
                let speed = |v: &u8| level_speed(p.bits, *v).to_bits();
                let (l, r) = match row.live_side {
                    Side::Left => (&st.live, &st.replay),
                    Side::Right => (&st.replay, &st.live),
                };
                // 画面に出た面の速さの組の列（変わった刻みごと）は、作り直した記号の速さの組の列の、続く同じ値をまとめたもの
                let pairs_shown: Vec<(u64, u64)> =
                    lv.iter().copied().zip(rv.iter().copied()).collect();
                let pairs_made: Vec<(u64, u64)> =
                    l.iter().map(speed).zip(r.iter().map(speed)).collect();
                let mut ds: Vec<(u64, u64)> = Vec::new();
                for x in pairs_shown {
                    if ds.last() != Some(&x) {
                        ds.push(x);
                    }
                }
                let mut dm: Vec<(u64, u64)> = Vec::new();
                for x in pairs_made {
                    if dm.last() != Some(&x) {
                        dm.push(x);
                    }
                }
                assert_eq!(ds, dm, "seed {task_seed} trial {}", row.trial);
            }
            // 条件が合わない行は誤り
            let r0 = rows[0];
            let other_bits = (r0.bits + 1) % 5;
            assert!(trial_stimulus(
                r0.task_seed,
                r0.trial,
                other_bits,
                r0.window_ms,
                r0.trial_t0.unwrap(),
                r0.source_t0,
                &all
            )
            .is_err());
        }
    }

    #[test]
    fn a_feat_gap_since_the_last_press_makes_the_elapsed_unknown() {
        let mut f = file();
        let last = *f.presses.last().unwrap();
        // 最後の打鍵の 20 秒後から 60 秒、feat が無い（アプリかフックが止まっていた）
        f.feats
            .retain(|x| x.t < last + 20_000 || x.t >= last + 80_000);
        let gaps = feat_gaps(&f);
        assert_eq!(gaps.len(), 1);
        assert_eq!(elapsed_class(&f, last + 200_000, &gaps), None);
        // 欠け目より前の時点は分かる
        assert_eq!(elapsed_class(&f, last + 15_000, &gaps), Some(1));
        // 5 秒ちょうどの空きは欠け目にしない
        let mut g = file();
        g.feats
            .retain(|x| !(T + 101_000..=T + 104_000).contains(&x.t));
        assert!(feat_gaps(&g).is_empty());
        g.feats.retain(|x| x.t != T + 105_000);
        assert_eq!(feat_gaps(&g).len(), 1);
    }

    #[test]
    fn classes_follow_edges() {
        assert_eq!(class_of(0), 0);
        assert_eq!(class_of(9_999), 0);
        assert_eq!(class_of(10_000), 1);
        assert_eq!(class_of(59_999), 2);
        assert_eq!(class_of(60_000), 3);
        assert_eq!(class_of(180_000), 4);
    }

    #[test]
    fn elapsed_is_unknown_across_a_gap_or_without_history() {
        let f = file();
        let last = *f.presses.last().unwrap();
        let e = last + 100_000;
        assert_eq!(elapsed_class(&f, e, &[]), Some(3));
        // 止まりの途中の一時停止・削除
        assert_eq!(elapsed_class(&f, e, &[(last + 10, last + 20)]), None);
        // 最後の打鍵より前の一時停止は関わらない
        assert_eq!(elapsed_class(&f, e, &[(T, T + 100)]), Some(3));
        // 打鍵が無い: 記録の始まりから 180 秒で最上の類、それより前は分からない
        let mut g = f.clone();
        g.presses.clear();
        assert_eq!(elapsed_class(&g, T + 179_999, &[]), None);
        assert_eq!(elapsed_class(&g, T + 180_000, &[]), Some(4));
    }

    #[test]
    fn symbols_match_a_fresh_stage_and_view_length() {
        let f = file();
        let p = MirrorParams::ALWAYS_ON;
        let (ends, syms) = segment_symbols(7, p, T, f.end, &f.presses).unwrap();
        assert_eq!(ends.len(), syms.len());
        assert_eq!(ends.len() as u64, 600_000 / 2_000);
        // 打鍵のある間は 0 でない・止まった後は 0
        assert!(syms[5] > 0);
        assert_eq!(*syms.last().unwrap(), 0);
        let out = points(&[f], &cfg()).unwrap();
        let ci = conditions().iter().position(|c| *c == p).unwrap();
        // 区間の始まりから十分あとの点は 31 窓（0.5 秒は 121 窓）を見る
        let late = out.points.last().unwrap();
        assert_eq!(late.sym[ci].len(), 31);
        let half = conditions()
            .iter()
            .position(|c| c.bits.get() == 2 && c.window == WindowSpec::Half)
            .unwrap();
        assert_eq!(late.sym[half].len(), 121);
        // b = 0 は常に 0
        assert!(late.sym[0].iter().all(|&s| s == 0));
    }

    #[test]
    fn face_does_not_see_presses_after_the_lag() {
        let f = file();
        let base = points(std::slice::from_ref(&f), &cfg()).unwrap();
        // 各点の e − 500 ms 以後の打鍵を足しても、その点の面は変わらない
        let mut g = f.clone();
        g.presses.extend((0..50).map(|i| T + 560_000 + i * 200));
        g.presses.sort_unstable();
        let moved = points(&[g], &cfg()).unwrap();
        // e − 500 ms が 560 秒より前の点
        let n_before = desk::window_starts(
            &desk::segments(
                std::slice::from_ref(&f),
                &Default::default(),
                SHA,
                0,
                &mut Vec::new(),
                &mut Vec::new(),
            )[0],
        )
        .iter()
        .filter(|&&w| w + desk::WINDOW_MS - LIVE_LAG_MS < T + 560_000)
        .count();
        assert!(n_before > 0);
        for k in 0..n_before {
            assert_eq!(base.points[k].sym, moved.points[k].sym, "point {k}");
        }
        assert_ne!(
            base.points.last().unwrap().sym,
            moved.points.last().unwrap().sym
        );
    }

    #[test]
    fn m7_points_equal_the_leak_desk_windows() {
        let f = file();
        let built =
            desk::build(std::slice::from_ref(&f), &cfg(), &|s, _| s, &mut |_, _| {}).unwrap();
        let out = points(&[f], &cfg()).unwrap();
        let m7: Vec<u8> = out.points.iter().filter_map(|p| p.t1).collect();
        let desk_t1: Vec<u8> = built.windows.iter().map(|w| w.t1).collect();
        assert_eq!(m7, desk_t1);
        let a7: Vec<&Vec<f64>> = out
            .points
            .iter()
            .filter(|p| p.t1.is_some())
            .map(|p| &p.a)
            .collect();
        let da: Vec<&Vec<f64>> = built.windows.iter().map(|w| &w.a).collect();
        assert_eq!(a7, da);
        // 止まった後の離席の候補も M8 の点に入る
        assert!(out
            .points
            .iter()
            .any(|p| p.m7_excluded == Some("away") && p.elapsed_class == Some(4)));
    }
}
