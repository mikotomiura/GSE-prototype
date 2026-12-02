//! 鏡の本人の課題の純粋な部分（ADR-060 D6・縦切り 2・判断 2〜4・6〜9）。
//!
//! 日の終わりの問いが閉じた直後に 1 日 1 回、2 枚の面のどちらが今の自分の打鍵で動いているかを 6 回選ぶ。
//! もう片方は、本人の過去の日の打鍵の時刻列（端末の記録の `key` 行）の再生である。
//!
//! ## 規則（テストで縛る）
//!
//! - 試行のくじ: 10 通り（b ∈ {0..4} × 窓 ∈ {0.5, 2} 秒）から 6 通りを重複なしに引く。今の面の側は左 3・右 3 を並べ替える。
//!   どちらも課題の種だけから決まる。
//! - 試行の起点 `t0` は、始める操作から [`LEAD_MS`] 以上先の [`START_GRID_MS`] の倍数（両方の窓の長さの公倍数）。
//!   起点が窓の境に乗るので端の窓が無く、観測する窓は `TRIAL_MS / W` 個ちょうど（proof.md §4 の |D| = w）。
//! - 2 枚の面は、どちらも試行ごとの新しい [`MirrorStage`]（同じ種・同じ b・同じ窓・同じ起点）。今の面には本人の打鍵を、
//!   再生の面には元の区間の打鍵を起点へずらして入れ、同じ時刻まで進める（「今 − 500 ms」・`LIVE_LAG_MS`）。
//!   よって面が変わる時刻は 2 枚で同じで、打鍵に依らない。b = 0 では 2 枚はビット単位で同じ。
//! - 面は `t0 + TRIAL_MS` までの窓だけを確定し、最後の窓が確定したら止まる（判断 7）。止まってから選べる。
//!   秒数は止まってから押すまで。
//! - 再生の区間: `[s, s + TRIAL_MS)` の 2 秒の小区間 5 つのうち 3 つ以上が打鍵を含む（判断 6・14）。重ならない区間を引く。
//! - 面が伏せられた（無作為の問い・一時停止）ら、その試行はやり直す（行は書かず、`restarts` を数える）。
//! - 「今日はやめる」で、残りの試行を `skipped` の行にする（判断 8）。
//!
//! ⚠️ OS API・ファイル IO・記録の口を持たない。打鍵の本文は読まない（`key` 行の時刻と押下かだけ）。

use std::collections::BTreeMap;

use serde::Serialize;

use super::replay::MirrorStage;
use super::symbol::{Bits, MirrorParams, WindowSpec, MAX_BITS};
use crate::analysis::handmark::state::{splitmix64, SplitMix64, StageState, LIVE_LAG_MS};

/// 1 日の試行の数（判断 3）。
pub const TRIALS_PER_DAY: usize = 6;
/// 1 回の試行で面が動く長さ（判断 7）。
pub const TRIAL_MS: u64 = 10_000;
/// 試行の起点をそろえる格子（0.5 秒と 2 秒の公倍数）。
pub const START_GRID_MS: u64 = 2_000;
/// 始める操作から起点までの最短の間（本人が打ち始める間）。
pub const LEAD_MS: u64 = 1_000;
/// 打鍵のある区間の判定の小区間。
pub const BLOCK_MS: u64 = 2_000;
/// 区間の始まりの候補の刻み。
pub const SEGMENT_STEP_MS: u64 = 1_000;
/// 打鍵のある区間とみなす、打鍵を含む 2 秒の小区間の数（5 つのうち・判断 14）。
pub const MIN_BLOCKS_WITH_PRESS: u64 = 3;

/// 面の側。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum Side {
    Left,
    Right,
}

impl Side {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Left => "left",
            Self::Right => "right",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "left" => Some(Self::Left),
            "right" => Some(Self::Right),
            _ => None,
        }
    }
}

/// 課題の 10 通り（判断 2）。b の昇順、同じ b では 0.5 秒・2 秒の順。
pub fn conditions() -> Vec<MirrorParams> {
    (0..=MAX_BITS)
        .filter_map(|b| Bits::try_from(b).ok())
        .flat_map(|bits| {
            [WindowSpec::Half, WindowSpec::Two].map(|window| MirrorParams { bits, window })
        })
        .collect()
}

fn shuffle<T>(v: &mut [T], rng: &mut SplitMix64) {
    for i in (1..v.len()).rev() {
        let j = rng.below(i as u64 + 1) as usize;
        v.swap(i, j);
    }
}

/// 課題の種から、6 回の (条件, 今の面の側) を引く。条件は 10 通りから重複なし、側は左 3・右 3。
pub fn draw_trials(seed: u64) -> Vec<(MirrorParams, Side)> {
    let mut rng = SplitMix64::new(seed);
    let mut conds = conditions();
    shuffle(&mut conds, &mut rng);
    let mut sides: Vec<Side> = (0..TRIALS_PER_DAY)
        .map(|i| {
            if i < TRIALS_PER_DAY / 2 {
                Side::Left
            } else {
                Side::Right
            }
        })
        .collect();
    shuffle(&mut sides, &mut rng);
    conds.into_iter().zip(sides).take(TRIALS_PER_DAY).collect()
}

/// 試行 `idx` の描画の種（2 枚の面で同じ）。
pub fn trial_render_seed(task_seed: u64, idx: usize) -> u64 {
    splitmix64(task_seed ^ (idx as u64 + 1).wrapping_mul(0xD1B5_4A32_D192_ED03))
}

/// 記録の 1 行が打鍵の押下なら、その時刻を返す。`type` と `press` と `t` だけを読む（`category` は読まない）。
pub fn press_time_of_line(line: &str) -> Option<u64> {
    if !line.contains("\"key\"") {
        return None;
    }
    let v: serde_json::Value = serde_json::from_str(line).ok()?;
    if v.get("type")?.as_str()? != "key" || !v.get("press")?.as_bool()? {
        return None;
    }
    v.get("t")?.as_u64()
}

/// 押下の時刻を現地の日（4:00 区切り）ごとに分け、日の中で昇順にする。
pub fn group_by_day(presses: &[u64], utc_offset_secs: i32) -> BTreeMap<i64, Vec<u64>> {
    let mut out: BTreeMap<i64, Vec<u64>> = BTreeMap::new();
    for &p in presses {
        out.entry(crate::eh3::local_day(p, utc_offset_secs))
            .or_default()
            .push(p);
    }
    for v in out.values_mut() {
        v.sort_unstable();
    }
    out
}

/// 打鍵のある区間の始まりの候補（`SEGMENT_STEP_MS` の倍数）。2 秒の小区間 5 つのうち
/// [`MIN_BLOCKS_WITH_PRESS`] 個以上に打鍵がある区間（判断 14: 5 つすべてを求めると、2 秒の窓・b = 1 で
/// 再生の面がいつも「打った」になり、b = 0 の重複になる）。`sorted` は昇順。
pub fn qualifying_starts(sorted: &[u64]) -> Vec<u64> {
    let (Some(&first), Some(&last)) = (sorted.first(), sorted.last()) else {
        return Vec::new();
    };
    let has_press = |from: u64, to: u64| {
        let i = sorted.partition_point(|&t| t < from);
        sorted.get(i).is_some_and(|&t| t < to)
    };
    let mut out = Vec::new();
    let mut s = first / SEGMENT_STEP_MS * SEGMENT_STEP_MS;
    while s <= last {
        let with_press = (0..TRIAL_MS / BLOCK_MS)
            .filter(|k| {
                let from = s + k * BLOCK_MS;
                has_press(from, from + BLOCK_MS)
            })
            .count() as u64;
        if with_press >= MIN_BLOCKS_WITH_PRESS {
            out.push(s);
        }
        s += SEGMENT_STEP_MS;
    }
    out
}

/// 候補から、互いに重ならない区間を `n` 個引く（引いた順）。足りなければ `None`。
/// 互いに重ならない区間を最大でいくつ取れるか（早い順の貪欲が最大を取る）。
fn max_nonoverlap(sorted: &[u64]) -> usize {
    let mut n = 0;
    let mut next = 0u64;
    for &s in sorted {
        if n == 0 || s >= next {
            n += 1;
            next = s + TRIAL_MS;
        }
    }
    n
}

/// 候補から、互いに重ならない区間を `n` 個引く（引いた順）。取れる最大が `n` 未満なら `None`。
///
/// 無作為の順に見て、選んでも残りの候補でまだ `n` 個に届くときだけ選ぶ（取れるのに取り逃さない・
/// cross-review 指摘: 無作為の貪欲だけでは、足りるのに足りないと言いうる）。
pub fn pick_segments(cands: &[u64], n: usize, rng: &mut SplitMix64) -> Option<Vec<u64>> {
    let mut sorted = cands.to_vec();
    sorted.sort_unstable();
    sorted.dedup();
    if max_nonoverlap(&sorted) < n {
        return None;
    }
    let mut pool = sorted.clone();
    shuffle(&mut pool, rng);
    let mut out: Vec<u64> = Vec::with_capacity(n);
    for s in pool {
        if !out.iter().all(|&o| s.abs_diff(o) >= TRIAL_MS) {
            continue;
        }
        let mut trial = out.clone();
        trial.push(s);
        let free: Vec<u64> = sorted
            .iter()
            .copied()
            .filter(|&c| trial.iter().all(|&o| c.abs_diff(o) >= TRIAL_MS))
            .collect();
        if trial.len() + max_nonoverlap(&free) >= n {
            out = trial;
            if out.len() == n {
                return Some(out);
            }
        }
    }
    None
}

/// 区間 `[s, s + TRIAL_MS)` の打鍵を、区間の始まりからの ms にする。
pub fn segment_offsets(sorted: &[u64], s: u64) -> Vec<u64> {
    let i = sorted.partition_point(|&t| t < s);
    sorted[i..]
        .iter()
        .take_while(|&&t| t < s + TRIAL_MS)
        .map(|&t| t - s)
        .collect()
}

/// やり直しのための予備の区間の数（伏せられた試行は別の再生でやり直す・cross-review 指摘）。
pub const SPARE_SEGMENTS: usize = 6;

/// 1 日ぶんの押下（昇順）から、再生の区間を引く。予備を含めて 12 取れればそれを、取れなければ 6 つ、
/// それも取れなければ `None`。先頭の 6 つが試行、残りが予備。
pub fn segments_from_day(sorted: &[u64], rng: &mut SplitMix64) -> Option<Vec<(u64, Vec<u64>)>> {
    let cands = qualifying_starts(sorted);
    let starts = pick_segments(&cands, TRIALS_PER_DAY + SPARE_SEGMENTS, rng)
        .or_else(|| pick_segments(&cands, TRIALS_PER_DAY, rng))?;
    Some(
        starts
            .into_iter()
            .map(|s| (s, segment_offsets(sorted, s)))
            .collect(),
    )
}

/// 1 回の試行の計画。
#[derive(Debug, Clone, PartialEq)]
pub struct TrialPlan {
    pub params: MirrorParams,
    pub live_side: Side,
    /// 再生の区間の始まり（元の日の UTC の ms）。
    pub source_t0: u64,
    /// 再生の打鍵（区間の始まりからの ms・`< TRIAL_MS`）。
    pub offsets: Vec<u64>,
}

/// 課題の種と再生の区間から、6 回の計画を作る（7 つ目からの区間は使わない・予備は [`MirrorTask::new`] へ）。
/// 区間が 6 つ未満なら `None`。
pub fn build_plans(task_seed: u64, segments: Vec<(u64, Vec<u64>)>) -> Option<Vec<TrialPlan>> {
    if segments.len() < TRIALS_PER_DAY {
        return None;
    }
    Some(
        draw_trials(task_seed)
            .into_iter()
            .zip(segments)
            .map(|((params, live_side), (source_t0, offsets))| TrialPlan {
                params,
                live_side,
                source_t0,
                offsets: offsets.into_iter().filter(|o| *o < TRIAL_MS).collect(),
            })
            .collect(),
    )
}

/// 画面に送る段階。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Serialize)]
#[serde(rename_all = "snake_case")]
pub enum PhaseView {
    /// 「始める」を待つ。
    Ready,
    /// 面が動いている（起点の前を含む）。
    Running,
    /// 面が止まり、左右を選ぶ。
    Choose,
    /// 終わった（6 回答えたか、やめた）。
    Done,
}

/// 画面に送る課題の様子。正誤・今の面の側・条件は持たない（本人に返さない・ADR-060 D6）。
#[derive(Debug, Clone, Copy, PartialEq, Serialize)]
pub struct TaskView {
    /// 今の試行（0 から）。
    pub trial: usize,
    pub trials: usize,
    pub phase: PhaseView,
    pub left: StageState,
    pub right: StageState,
    /// 前に受け取った目標から寄せる時間（ms・常時の手跡と同じ式）。
    pub span_ms: u64,
}

/// `mirror_trial` 行の中身（`lib.rs` が記録の行に写す）。本文を持たない。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct TrialRow {
    /// 選んだ（やめた）時刻。
    pub t: u64,
    pub task_seed: u64,
    pub trial: u8,
    pub bits: u8,
    pub window_ms: u64,
    pub live_side: Side,
    pub chose: Option<Side>,
    pub correct: Option<bool>,
    /// 面が止まってから押すまで。
    pub rt_ms: Option<u64>,
    pub skipped: bool,
    /// 伏せられてやり直した回数。
    pub restarts: u32,
    /// 試行の起点（答えた試行だけ）。
    pub trial_t0: Option<u64>,
    pub source_t0: u64,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Phase {
    Ready,
    Running { t0: u64 },
    Choose { t0: u64, frozen_at: u64 },
    Done,
}

/// 課題の状態機械。
#[derive(Debug, Clone)]
pub struct MirrorTask {
    task_seed: u64,
    plans: Vec<TrialPlan>,
    idx: usize,
    phase: Phase,
    live: Option<MirrorStage>,
    replay: Option<MirrorStage>,
    restarts: u32,
    /// やり直しで使う予備の再生の区間（使えば減る）。
    spares: Vec<(u64, Vec<u64>)>,
    /// 面の状態が最後に変わった時刻（止まるのは、ここから寄せの時間が経ってから）。
    last_update: u64,
    left: StageState,
    right: StageState,
}

/// 窓の長さから寄せる時間（`handmark_driver::StageMode::span_ms` と同じ式）。
pub fn span_ms_for(params: MirrorParams) -> u64 {
    params.window.ms().saturating_sub(250).max(250)
}

impl MirrorTask {
    /// 計画が空なら `None`。
    pub fn new(task_seed: u64, plans: Vec<TrialPlan>) -> Option<Self> {
        let first = plans.first()?;
        let init = MirrorStage::new(trial_render_seed(task_seed, 0), first.params, 0).state();
        Some(Self {
            task_seed,
            plans,
            idx: 0,
            phase: Phase::Ready,
            live: None,
            replay: None,
            restarts: 0,
            spares: Vec::new(),
            last_update: 0,
            left: init,
            right: init,
        })
    }

    /// やり直しで使う予備の再生の区間を渡す。
    pub fn with_spares(mut self, spares: Vec<(u64, Vec<u64>)>) -> Self {
        self.spares = spares
            .into_iter()
            .map(|(s, o)| (s, o.into_iter().filter(|x| *x < TRIAL_MS).collect()))
            .collect();
        self
    }

    pub fn task_seed(&self) -> u64 {
        self.task_seed
    }

    pub fn is_done(&self) -> bool {
        self.phase == Phase::Done
    }

    /// 今の試行の起点（動いている・選んでいる間だけ）。
    pub fn trial_t0(&self) -> Option<u64> {
        match self.phase {
            Phase::Running { t0 } | Phase::Choose { t0, .. } => Some(t0),
            _ => None,
        }
    }

    pub fn view(&self) -> TaskView {
        let params = self
            .plans
            .get(self.idx.min(self.plans.len().saturating_sub(1)))
            .map(|p| p.params)
            .unwrap_or(MirrorParams::ALWAYS_ON);
        TaskView {
            trial: self.idx.min(self.plans.len()),
            trials: self.plans.len(),
            phase: match self.phase {
                Phase::Ready => PhaseView::Ready,
                Phase::Running { .. } => PhaseView::Running,
                Phase::Choose { .. } => PhaseView::Choose,
                Phase::Done => PhaseView::Done,
            },
            left: self.left,
            right: self.right,
            span_ms: span_ms_for(params),
        }
    }

    fn reset_panels(&mut self) {
        self.live = None;
        self.replay = None;
        if let Some(p) = self.plans.get(self.idx) {
            let init =
                MirrorStage::new(trial_render_seed(self.task_seed, self.idx), p.params, 0).state();
            self.left = init;
            self.right = init;
        }
    }

    fn set_panels(&mut self) {
        let (Some(live), Some(replay), Some(p)) = (
            self.live.as_ref(),
            self.replay.as_ref(),
            self.plans.get(self.idx),
        ) else {
            return;
        };
        let (l, r) = match p.live_side {
            Side::Left => (live.state(), replay.state()),
            Side::Right => (replay.state(), live.state()),
        };
        self.left = l;
        self.right = r;
    }

    /// 「始める」。起点は `now + LEAD_MS` 以上の `START_GRID_MS` の倍数。待っていなければ何もしない。
    pub fn begin(&mut self, now: u64) -> bool {
        if self.phase != Phase::Ready {
            return false;
        }
        let Some(p) = self.plans.get(self.idx) else {
            return false;
        };
        let t0 = (now + LEAD_MS).div_ceil(START_GRID_MS) * START_GRID_MS;
        let seed = trial_render_seed(self.task_seed, self.idx);
        let live = MirrorStage::new(seed, p.params, t0);
        let mut replay = MirrorStage::new(seed, p.params, t0);
        for &o in &p.offsets {
            replay.press(t0 + o);
        }
        self.live = Some(live);
        self.replay = Some(replay);
        self.phase = Phase::Running { t0 };
        self.set_panels();
        self.last_update = now;
        true
    }

    /// 本人の打鍵の時刻（動いている間だけ使う。起点の前・試行の後は面に届かない）。
    pub fn on_press(&mut self, t: u64) {
        if let (Phase::Running { t0 }, Some(live)) = (self.phase, self.live.as_mut()) {
            if t < t0 + TRIAL_MS {
                live.press(t);
            }
        }
    }

    /// 時計を進める。面か段階が変わったら `true`。
    pub fn tick(&mut self, now: u64) -> bool {
        let Phase::Running { t0 } = self.phase else {
            return false;
        };
        let end = t0 + TRIAL_MS;
        let upto = now.saturating_sub(LIVE_LAG_MS).min(end);
        let mut changed = false;
        if let (Some(live), Some(replay)) = (self.live.as_mut(), self.replay.as_mut()) {
            let a = live.advance_to(upto);
            let b = replay.advance_to(upto);
            debug_assert_eq!(a.len(), b.len());
            changed = !a.is_empty() || !b.is_empty();
        }
        if changed {
            self.set_panels();
            self.last_update = now;
        }
        // ★ 最後の窓の状態は `end + LIVE_LAG_MS` に届き、画面はそこから `span_ms` かけて寄せる。
        //   寄せ終わって面が本当に止まってから選べるようにし、秒数もそこから数える（cross-review 指摘）。
        // ★ 刻みが遅れて最後の窓の状態と止まる時刻が同じ刻みに来ても、画面はそこから寄せ始めるので、
        //   最後に面が変わってから寄せの時間が経つまでは止めない（Codex 指摘）
        let span = self
            .plans
            .get(self.idx)
            .map_or(0, |p| span_ms_for(p.params));
        if now >= self.freeze_at(t0) && now >= self.last_update.saturating_add(span) {
            self.phase = Phase::Choose { t0, frozen_at: now };
            changed = true;
        }
        changed
    }

    /// 面が止まる時刻（最後の窓の状態が届き、寄せ終わる時刻）。
    pub fn freeze_at(&self, t0: u64) -> u64 {
        let span = self
            .plans
            .get(self.idx)
            .map_or(0, |p| span_ms_for(p.params));
        t0 + TRIAL_MS + LIVE_LAG_MS + span
    }

    /// 左右を選ぶ（止まっている間だけ）。行を返し、次の試行へ進む。
    pub fn choose(&mut self, side: Side, now: u64) -> Option<TrialRow> {
        let Phase::Choose { t0, frozen_at } = self.phase else {
            return None;
        };
        let p = self.plans.get(self.idx)?;
        let row = TrialRow {
            t: now.max(frozen_at),
            task_seed: self.task_seed,
            trial: self.idx as u8,
            bits: p.params.bits.get(),
            window_ms: p.params.window.ms(),
            live_side: p.live_side,
            chose: Some(side),
            correct: Some(side == p.live_side),
            rt_ms: Some(now.saturating_sub(frozen_at)),
            skipped: false,
            restarts: self.restarts,
            trial_t0: Some(t0),
            source_t0: p.source_t0,
        };
        self.idx += 1;
        self.restarts = 0;
        self.phase = if self.idx >= self.plans.len() {
            Phase::Done
        } else {
            Phase::Ready
        };
        self.reset_panels();
        Some(row)
    }

    /// 面が伏せられた（無作為の問い・一時停止）。動いている・選んでいる試行はやり直す。変わったら `true`。
    ///
    /// ★ やり直しでは、同じ再生がもう一度出ると「前と同じ動きの方が再生」と分かる（1 回の観測を前提にした
    /// 上限の外に出る）。予備があれば再生の区間を替え、今の面の側も引き直す。予備が尽きたら同じ区間で
    /// やり直し、行の `restarts` で解析から外せるようにする（cross-review 指摘）。
    pub fn on_hidden(&mut self) -> bool {
        if matches!(self.phase, Phase::Running { .. } | Phase::Choose { .. }) {
            self.restarts = self.restarts.saturating_add(1);
            let side_bit = splitmix64(
                self.task_seed ^ (self.idx as u64).rotate_left(17) ^ u64::from(self.restarts),
            ) & 1;
            if let (Some((s, o)), Some(p)) = (self.spares.pop(), self.plans.get_mut(self.idx)) {
                p.source_t0 = s;
                p.offsets = o;
                p.live_side = if side_bit == 0 {
                    Side::Left
                } else {
                    Side::Right
                };
            }
            self.phase = Phase::Ready;
            self.reset_panels();
            true
        } else {
            false
        }
    }

    /// 「今日はやめる」。残りの試行を `skipped` の行にして終える。
    pub fn quit(&mut self, now: u64) -> Vec<TrialRow> {
        if self.phase == Phase::Done {
            return Vec::new();
        }
        let rows = self.plans[self.idx..]
            .iter()
            .enumerate()
            .map(|(k, p)| TrialRow {
                t: now,
                task_seed: self.task_seed,
                trial: (self.idx + k) as u8,
                bits: p.params.bits.get(),
                window_ms: p.params.window.ms(),
                live_side: p.live_side,
                chose: None,
                correct: None,
                rt_ms: None,
                skipped: true,
                restarts: if k == 0 { self.restarts } else { 0 },
                trial_t0: None,
                source_t0: p.source_t0,
            })
            .collect();
        self.idx = self.plans.len();
        self.phase = Phase::Done;
        self.live = None;
        self.replay = None;
        rows
    }
}

#[cfg(test)]
mod tests {
    use std::collections::HashSet;

    use super::super::replay::replay_mirror;
    use super::*;

    /// 2 秒の格子に乗る時刻。
    const T: u64 = 1_800_000_000_000;

    fn steady(from: u64, to: u64, every: u64) -> Vec<u64> {
        (from..to).step_by(every as usize).collect()
    }

    fn plans_with(seed: u64, offsets: Vec<u64>) -> Vec<TrialPlan> {
        let segs = (0..TRIALS_PER_DAY as u64)
            .map(|k| (T - 86_400_000 + k * 60_000, offsets.clone()))
            .collect();
        build_plans(seed, segs).unwrap()
    }

    #[test]
    fn conditions_are_the_ten_of_decision_two() {
        let c = conditions();
        assert_eq!(c.len(), 10);
        let set: HashSet<(u8, u64)> = c.iter().map(|p| (p.bits.get(), p.window.ms())).collect();
        assert_eq!(set.len(), 10);
        for b in 0..=4u8 {
            assert!(set.contains(&(b, 500)) && set.contains(&(b, 2_000)));
        }
    }

    #[test]
    fn draw_gives_six_distinct_conditions_and_three_per_side() {
        let mut seen: HashSet<(u8, u64)> = HashSet::new();
        for seed in 0..500u64 {
            let d = draw_trials(seed);
            assert_eq!(d.len(), TRIALS_PER_DAY);
            let conds: HashSet<(u8, u64)> = d
                .iter()
                .map(|(p, _)| (p.bits.get(), p.window.ms()))
                .collect();
            assert_eq!(conds.len(), TRIALS_PER_DAY, "seed {seed}");
            assert_eq!(d.iter().filter(|(_, s)| *s == Side::Left).count(), 3);
            assert_eq!(draw_trials(seed), d, "deterministic in the seed");
            seen.extend(conds);
        }
        assert_eq!(seen.len(), 10, "every condition is drawn over days");
    }

    #[test]
    fn press_time_of_line_reads_only_key_presses() {
        assert_eq!(
            press_time_of_line(r#"{"type":"key","t":12,"category":"alphabetic","press":true}"#),
            Some(12)
        );
        assert_eq!(
            press_time_of_line(r#"{"type":"key","t":12,"category":"alphabetic","press":false}"#),
            None
        );
        assert_eq!(
            press_time_of_line(r#"{"type":"feat","t":12,"key":"x"}"#),
            None
        );
        assert_eq!(press_time_of_line(r#"{"type":"key","press":true}"#), None);
        assert_eq!(press_time_of_line("not json \"key\""), None);
    }

    #[test]
    fn qualifying_requires_a_press_in_every_two_second_block() {
        // 0〜5 秒に 1 秒ごと（小区間 [0,2) [2,4) [4,6) の 3 つ）→ 始まり 0 は通る。2 秒の打鍵だけの区間は通らない
        let ps: Vec<u64> = (0..6).map(|k| T + k * 1_000).collect();
        assert!(qualifying_starts(&ps).contains(&T));
        let two: Vec<u64> = vec![T, T + 2_500];
        assert!(
            qualifying_starts(&two).is_empty(),
            "小区間 2 つでは足りない"
        );
        // 止まりを含む区間も通る（判断 14: 5 つのうち 3 つ）
        let gappy: Vec<u64> = vec![T, T + 2_000, T + 8_000];
        assert_eq!(qualifying_starts(&gappy), vec![T]);
        assert!(qualifying_starts(&[]).is_empty());
    }

    #[test]
    fn picked_segments_do_not_overlap_and_too_few_gives_none() {
        let ps = steady(T, T + 600_000, 300);
        let cands = qualifying_starts(&ps);
        for seed in 0..50 {
            let mut rng = SplitMix64::new(seed);
            let got = pick_segments(&cands, TRIALS_PER_DAY, &mut rng).unwrap();
            for (i, a) in got.iter().enumerate() {
                for b in &got[i + 1..] {
                    assert!(a.abs_diff(*b) >= TRIAL_MS);
                }
            }
        }
        // 50 秒ぶんでは重ならない 10 秒を 6 つ取れない
        let short = steady(T, T + 50_000, 300);
        let mut rng = SplitMix64::new(1);
        assert!(segments_from_day(&short, &mut rng).is_none());
        let offs = segment_offsets(&ps, T + 1_000);
        assert!(offs.iter().all(|o| *o < TRIAL_MS));
        assert!(offs.first().is_some_and(|o| *o < 300));
    }

    #[test]
    fn picking_never_misses_a_feasible_set() {
        // 5 秒を先に選ぶと 5 つしか取れないが、取れる最大は 6（cross-review の反例）
        let cands = [0u64, 5_000, 10_000, 20_000, 30_000, 40_000, 50_000];
        for seed in 0..200 {
            let mut rng = SplitMix64::new(seed);
            let got = pick_segments(&cands, TRIALS_PER_DAY, &mut rng).expect("feasible");
            assert_eq!(got.len(), TRIALS_PER_DAY);
            for (i, a) in got.iter().enumerate() {
                for b in &got[i + 1..] {
                    assert!(a.abs_diff(*b) >= TRIAL_MS);
                }
            }
        }
        let mut rng = SplitMix64::new(0);
        assert!(pick_segments(&cands[..6], TRIALS_PER_DAY, &mut rng).is_none());
    }

    #[test]
    fn group_by_day_splits_at_four_am_local() {
        let jst = 9 * 3600;
        // 2026-11-06 18:59 UTC = JST 03:59（前の日）と 19:00 UTC = JST 04:00（次の日）
        let a = 1_793_991_540_000u64;
        let b = a + 60_000;
        let g = group_by_day(&[b, a], jst);
        assert_eq!(g.len(), 2);
        assert!(g.values().all(|v| v.len() == 1));
    }

    /// 試行を最後の窓まで進め、寄せの時間の後に止める。
    fn finish(task: &mut MirrorTask, t0: u64) {
        let f = task.freeze_at(t0);
        task.tick(f);
        task.tick(f + task.view().span_ms);
        assert_eq!(task.view().phase, PhaseView::Choose);
    }

    /// 左右の面の状態のビット列。
    type Pair = ([u64; 5], [u64; 5]);

    /// 試行を 1 回まわし、面が変わった時刻と (左, 右) の列を返す。
    fn run_trial(task: &mut MirrorTask, begin_at: u64, presses: &[u64]) -> (Vec<u64>, Vec<Pair>) {
        assert!(task.begin(begin_at));
        let t0 = task.trial_t0().unwrap();
        let mut ps = presses.to_vec();
        ps.sort_unstable();
        let mut times = Vec::new();
        let mut panels = Vec::new();
        let mut last = (task.view().left.bits(), task.view().right.bits());
        let mut now = begin_at;
        let mut i = 0;
        while task.view().phase == PhaseView::Running {
            now += 50;
            while i < ps.len() && ps[i] <= now {
                task.on_press(ps[i]);
                i += 1;
            }
            if task.tick(now) {
                // 窓は毎回 phase が進むので、面が変わった刻みだけを数える（止まるだけの刻みは数えない）
                let v = task.view();
                let cur = (v.left.bits(), v.right.bits());
                if cur != last {
                    times.push(now);
                    panels.push(cur);
                    last = cur;
                }
            }
            assert!(now < t0 + 3 * TRIAL_MS, "the trial must stop");
        }
        (times, panels)
    }

    #[test]
    fn the_trial_starts_on_the_grid_and_shows_exactly_trial_over_w_windows() {
        for seed in 0..20u64 {
            let mut task =
                MirrorTask::new(seed, plans_with(seed, steady(0, TRIAL_MS, 150))).unwrap();
            for k in 0..TRIALS_PER_DAY {
                let begin_at = T + k as u64 * 60_000 + 777;
                let w = task.plans[k].params.window.ms();
                let (times, _) = run_trial(&mut task, begin_at, &steady(T, T + 10 * 60_000, 120));
                let t0 = (begin_at + LEAD_MS).div_ceil(START_GRID_MS) * START_GRID_MS;
                assert_eq!(t0 % START_GRID_MS, 0);
                assert!(t0 >= begin_at + LEAD_MS);
                assert_eq!(times.len() as u64, TRIAL_MS / w, "seed {seed} trial {k}");
                assert_eq!(task.view().phase, PhaseView::Choose);
                let row = task.choose(Side::Left, begin_at + 20_000).unwrap();
                assert_eq!(row.trial_t0, Some(t0));
            }
            assert!(task.is_done());
        }
    }

    #[test]
    fn update_instants_do_not_depend_on_presses() {
        let mut a = MirrorTask::new(5, plans_with(5, steady(0, TRIAL_MS, 333))).unwrap();
        let mut b = a.clone();
        let (ta, _) = run_trial(&mut a, T + 123, &[]);
        let (tb, _) = run_trial(&mut b, T + 123, &steady(T, T + 30_000, 90));
        assert_eq!(ta, tb);
    }

    #[test]
    fn each_panel_equals_replay_mirror_of_its_presses() {
        for seed in 0..30u64 {
            let offsets: Vec<u64> = steady(0, TRIAL_MS, 100 + seed * 7);
            let mut task = MirrorTask::new(seed, plans_with(seed, offsets.clone())).unwrap();
            let p = task.plans[0].clone();
            let begin_at = T + 1_000 + seed;
            let mine = steady(T - 5_000, T + 30_000, 170 + seed);
            let (_, panels) = run_trial(&mut task, begin_at, &mine);
            let t0 = (begin_at + LEAD_MS).div_ceil(START_GRID_MS) * START_GRID_MS;
            let rs = trial_render_seed(seed, 0);
            let end = t0 + TRIAL_MS;
            let live_ps: Vec<u64> = mine.iter().copied().filter(|t| *t < end).collect();
            let live = replay_mirror(&live_ps, rs, p.params, t0, end);
            let rep_ps: Vec<u64> = offsets.iter().map(|o| t0 + o).collect();
            let rep = replay_mirror(&rep_ps, rs, p.params, t0, end);
            // 最初の状態（公開の定数）の後の、確定した窓の列
            let (l, r): (Vec<_>, Vec<_>) = panels.into_iter().unzip();
            let (lv, rv) = match p.live_side {
                Side::Left => (l, r),
                Side::Right => (r, l),
            };
            let bits = |v: &[StageState]| v[1..].iter().map(StageState::bits).collect::<Vec<_>>();
            assert_eq!(lv, bits(&live), "seed {seed}");
            assert_eq!(rv, bits(&rep), "seed {seed}");
        }
    }

    #[test]
    fn b_zero_panels_are_bit_identical_whatever_the_presses() {
        let mut found = false;
        for seed in 0..200u64 {
            let mut task =
                MirrorTask::new(seed, plans_with(seed, steady(0, TRIAL_MS, 50))).unwrap();
            for k in 0..TRIALS_PER_DAY {
                let is_zero = task.plans[k].params.bits.get() == 0;
                let (_, panels) = run_trial(
                    &mut task,
                    T + k as u64 * 60_000,
                    &steady(T, T + 400_000, 80),
                );
                if is_zero {
                    found = true;
                    assert!(panels.iter().all(|(l, r)| l == r), "seed {seed}");
                }
                task.choose(Side::Right, T + k as u64 * 60_000 + 15_000);
            }
        }
        assert!(found);
    }

    #[test]
    fn choose_is_only_accepted_after_the_panels_stop() {
        let mut task = MirrorTask::new(3, plans_with(3, vec![10, 20])).unwrap();
        assert!(task.choose(Side::Left, T).is_none());
        assert!(task.begin(T));
        assert!(!task.begin(T + 10), "begin twice does nothing");
        assert!(task.choose(Side::Left, T + 100).is_none());
        let t0 = task.trial_t0().unwrap();
        // 最後の窓が届いた刻みではまだ選べない（寄せの途中）
        task.tick(t0 + TRIAL_MS + LIVE_LAG_MS);
        assert_eq!(task.view().phase, PhaseView::Running);
        assert!(task
            .choose(Side::Left, t0 + TRIAL_MS + LIVE_LAG_MS)
            .is_none());
        let frozen = task.freeze_at(t0);
        assert_eq!(frozen, t0 + TRIAL_MS + LIVE_LAG_MS + task.view().span_ms);
        assert!(task.tick(frozen));
        let live = task.plans[0].live_side;
        let row = task.choose(live, frozen + 1_234).unwrap();
        assert_eq!(row.correct, Some(true));
        assert_eq!(row.rt_ms, Some(1_234));
        assert_eq!(row.trial, 0);
        assert!(!row.skipped);
        assert_eq!(task.view().phase, PhaseView::Ready);
        assert_eq!(task.view().trial, 1);
    }

    #[test]
    fn a_late_tick_still_waits_for_the_last_blend() {
        let mut task = MirrorTask::new(9, plans_with(9, vec![10, 600, 1_200])).unwrap();
        task.begin(T);
        let t0 = task.trial_t0().unwrap();
        let late = task.freeze_at(t0) + 5_000;
        // 刻みが大きく遅れ、最後の窓の状態と止まる時刻が同じ刻みに来た
        assert!(task.tick(late));
        assert_eq!(task.view().phase, PhaseView::Running, "まだ寄せている");
        let span = task.view().span_ms;
        task.tick(late + span - 1);
        assert_eq!(task.view().phase, PhaseView::Running);
        task.tick(late + span);
        assert_eq!(task.view().phase, PhaseView::Choose);
    }

    #[test]
    fn hiding_restarts_the_trial_without_a_row() {
        let mut task = MirrorTask::new(4, plans_with(4, vec![10])).unwrap();
        assert!(task.begin(T));
        assert!(task.on_hidden());
        assert_eq!(task.view().phase, PhaseView::Ready);
        assert_eq!(task.view().trial, 0);
        assert!(!task.on_hidden(), "already ready");
        assert!(task.begin(T + 60_000));
        let t0 = task.trial_t0().unwrap();
        finish(&mut task, t0);
        let row = task.choose(Side::Left, t0 + 20_000).unwrap();
        assert_eq!(row.restarts, 1);
        assert_eq!(row.trial_t0, Some(t0));
    }

    #[test]
    fn a_restart_uses_a_spare_replay_and_redraws_the_side() {
        let spare = vec![
            (T - 5_000_000, vec![1u64, 2, 3]),
            (T - 6_000_000, vec![4u64]),
        ];
        let mut task = MirrorTask::new(8, plans_with(8, vec![10]))
            .unwrap()
            .with_spares(spare);
        let before = task.plans[0].clone();
        assert!(task.begin(T));
        assert!(task.on_hidden());
        let after = task.plans[0].clone();
        assert_eq!(
            after.source_t0,
            T - 6_000_000,
            "the last spare is used first"
        );
        assert_eq!(after.offsets, vec![4]);
        assert_ne!(after.source_t0, before.source_t0);
        assert_eq!(task.spares.len(), 1);
        // 予備が尽きたら同じ区間でやり直す
        let mut bare = MirrorTask::new(8, plans_with(8, vec![10])).unwrap();
        let src = bare.plans[0].source_t0;
        bare.begin(T);
        bare.on_hidden();
        assert_eq!(bare.plans[0].source_t0, src);
    }

    #[test]
    fn quit_writes_the_rest_as_skipped_rows() {
        let mut task = MirrorTask::new(6, plans_with(6, vec![10])).unwrap();
        task.begin(T);
        let t0 = task.trial_t0().unwrap();
        finish(&mut task, t0);
        task.choose(Side::Left, t0 + 20_000).unwrap();
        let rows = task.quit(T + 90_000);
        assert_eq!(rows.len(), TRIALS_PER_DAY - 1);
        assert!(rows
            .iter()
            .all(|r| r.skipped && r.chose.is_none() && r.correct.is_none()));
        assert_eq!(rows.first().map(|r| r.trial), Some(1));
        assert!(task.is_done());
        assert!(task.quit(T + 91_000).is_empty());
        assert!(!task.begin(T + 92_000));
    }

    #[test]
    fn the_view_does_not_carry_the_answer() {
        let task = MirrorTask::new(7, plans_with(7, vec![10])).unwrap();
        let json = serde_json::to_string(&task.view()).unwrap();
        for word in ["live", "correct", "bits", "window", "source"] {
            assert!(!json.contains(word), "{word} in {json}");
        }
    }
}
