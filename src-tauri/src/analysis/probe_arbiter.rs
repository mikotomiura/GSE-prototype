//! 段 1（ADR-043）の問いの調停器 —— C4 のプローブ（無作為の枠が主・層化は補い）と日の終わりの問い。
//!
//! ★ 純粋なロジックだけを持つ（OS API・時刻の取得・entropy・IO・推定器を持たない）。駆動役（`lib.rs`）が
//! 1 秒ごとに [`TickInput`] を作って [`Arbiter::tick`] に渡し、返ってきた [`Action`] を行と画面に変える。
//! `gse-replay --probes` は記録から同じ調停器を回す（M5 の 3 本目）。
//!
//! 設計の一次は `.steering/20261105-gse-m5-probe-wiring-plan/design.md` §2・§3 と、
//! `.steering/20261106-gse-m5-s1-core/design.md`（計画から変えた 4 点）。
//!
//! ## 3 つの部品と順序（1 tick の中）
//!
//! 1. 無作為の枠 [`RandomFrame`]（主）。候補の時刻の列は `frame_seed` と起点 `anchor_ms` だけで決まる
//!    （`c_{k+1} = c_k + interval_k`）。ポーリングの時刻にも、他の部品の状態にも左右されない。
//! 2. 層化 [`StrataDetector`]（補い）。打鍵の途切れの後の最初の押下で引き金を出す。無作為の枠は `&` で読むだけ。
//! 3. 日の問い [`DayQuestion`]。無作為を動かさない（次の候補が近ければ待つ）。
//!
//! 「② ③ を外しても ① の出力の列が等しい」ことを検査で固定する
//! （`strata_never_change_random_candidates_or_fires`）。
//!
//! ## 推定器を入れない（ADR-031 D2・ADR-047）
//!
//! [`TickInput`] は打鍵とフォーカスの遷移の時刻・一時停止・開いているカード・現地の日と分だけを持つ。
//! 推定器の確率や状態を入れる欄を持たない（`arbiter_input_has_no_estimator_fields`）。
//!
//! ## 仮の定数
//!
//! 頻度と閾値は探索用の仮の値である（確定は R6 の後の R6′）。値と出典は計画の design.md §6 の表。

use std::collections::BTreeMap;

use rand::rngs::StdRng;
use rand::SeedableRng;
use serde::{Deserialize, Serialize};

use crate::analysis::invitation::SplitMix64;
use crate::analysis::probe_scheduler::{ProbeConfig, ProbeScheduler};

/// 調停器の版。★ 判定の規則を変えたら上げる（`probe_frame` 行に書き、再現の照合に使う）。
///
/// - `s1-arbiter-1`: 連鎖を通った機会はすべて問う（v0.1.49 まで）。
/// - `s1-arbiter-2`: 機会ごとに 3 つの腕をくじで割り付ける（ADR-060 D2）。腕を外した設定
///   （`arms_enabled = false`）は `s1-arbiter-1` と同じ振る舞いになる（再生は v1 の行をこれで読む）。
pub const ARBITER_VERSION: &str = "s1-arbiter-2";

/// 腕の無い前の版（再生が古い記録を読むためだけに使う）。
pub const ARBITER_VERSION_V1: &str = "s1-arbiter-1";

/// `frame_seed` の上限（2^53 − 1）。★ JS の数値で丸められない範囲（R1 の招待の seed と同じ制約）。
pub const FRAME_SEED_MAX: u64 = (1u64 << 53) - 1;

/// 層化: 押下の間がこれ以上空いた後の最初の押下を `low_operation_end` にする（離席の 180 秒より短い）。
pub const STRAT_LOW_OP_MIN_GAP_MS: u64 = 90_000;
/// 層化: 押下の間がこれ以上空き、その間に自分の窓でないフォーカスの遷移があった後の最初の押下を `resumption` にする。
pub const STRAT_RESUME_MIN_GAP_MS: u64 = 15_000;
/// 層化: 前の発火（無作為か層化）からこの時間以内なら出さない（無作為の空け 6 分に揃える）。
pub const STRAT_GUARD_AFTER_ANY_MS: u64 = 360_000;
/// 層化だけの上限の回数。
pub const STRAT_CAP_COUNT: usize = 1;
/// 層化だけの上限の窓。
pub const STRAT_CAP_WINDOW_MS: u64 = 1_200_000;
/// 層化: 次の無作為の候補がこの時間以内なら譲る（`yielded`）。
pub const STRAT_YIELD_BEFORE_RANDOM_MS: u64 = 120_000;
/// 1 時間の問いの最大の合計（無作為 6 ＋ 層化 3）。★ 同意文書（R4）に書く数と一致させる。
pub const S1_MAX_PROBES_PER_HOUR: u64 = 9;
/// 溜まった最古の候補が今よりこれを超えて古ければ、時計の飛びとして行を書かずに枠を今まで進める（判断 23）。
/// 2026-11-22 に時計が 1976 年のまま起動し、2026 年へ飛んだ tick で 50 年分の候補（約 190 万行）を
/// 抑制の行にしてログの通り道をあふれさせた。週末や連休のスリープの復帰はこれまでどおり行を書く。
pub const CLOCK_JUMP_SKIP_MS: u64 = 30 * 86_400_000;
/// 申告を求めない区間を使うか（既定は無効・計画の判断 2）。
pub const NO_ASK_ENABLED: bool = false;
/// 申告を求めない区間の区画の長さ。
pub const NO_ASK_BLOCK_MS: u64 = 3_600_000;
/// 申告を求めない区画の割合。
pub const NO_ASK_FRACTION: f64 = 0.2;
/// 日の問いの時間帯の始まり（現地の分・17:00）。
pub const EOD_WINDOW_START_MIN: u32 = 1020;
/// 日の問いの時間帯の終わり（現地の分・23:00・この分は含まない）。
pub const EOD_WINDOW_END_MIN: u32 = 1380;
/// 日の問い: 押下がこの時間以上途切れたら出す（離席の 180 秒と分ける）。
pub const EOD_IDLE_MS: u64 = 1_200_000;
/// 日の問い: 次の無作為の候補がこの時間以内なら出すのを待つ。
pub const EOD_YIELD_BEFORE_RANDOM_MS: u64 = 120_000;
/// 日の問い: 拾い直しで尋ねる対象の日の古さの上限（前日だけ）。
pub const PICKUP_MAX_TARGET_AGE_DAYS: i64 = 1;
/// 日の問いの状態に残す日数。
pub const DAY_STATE_KEEP_DAYS: i64 = 7;
/// 腕 (a) 問う の確率（ADR-060 D2・1/3 ずつ）。
pub const ARM_P_ASK: f64 = 1.0 / 3.0;
/// 腕 (b) 誘う の確率。
pub const ARM_P_INVITE: f64 = 1.0 / 3.0;
/// 腕 (c) 何もしない の確率。
pub const ARM_P_NONE: f64 = 1.0 / 3.0;
/// 誘いの窓（タブが伸びている長さ・仮の値・本タスクの判断 1）。★ 空け（6 分）より短くする。
pub const INVITE_WINDOW_MS: u64 = 180_000;
/// 区切りか最中かの生の量（直前の押下・遷移からの経過）の頭打ち（本タスクの判断 5）。
pub const SINCE_CAP_MS: u64 = 600_000;
/// くじの乱数の塩（候補の時刻の乱数の流れと分ける・本タスクの判断 4）。
const ARM_SALT: u64 = 0xA2B3_C4D5_E6F7_0819;

/// 調停器の設定（仮の定数の組）。`probe_frame` 行にそのまま書く。
#[derive(Debug, Clone, Copy)]
pub struct ArbiterConfig {
    /// 無作為の枠の分布と抑制（`ProbeConfig::default()`・S1-A1）。
    pub random: ProbeConfig,
    /// 層化を使うか（★ 検査で外して ① の列が変わらないことを見るために置く。本番は常に真）。
    pub strata_enabled: bool,
    pub strat_low_op_min_gap_ms: u64,
    pub strat_resume_min_gap_ms: u64,
    pub strat_guard_after_any_ms: u64,
    pub strat_cap_count: usize,
    pub strat_cap_window_ms: u64,
    pub strat_yield_before_random_ms: u64,
    pub no_ask_enabled: bool,
    pub no_ask_block_ms: u64,
    pub no_ask_fraction: f64,
    pub eod_window_start_min: u32,
    pub eod_window_end_min: u32,
    pub eod_idle_ms: u64,
    pub eod_yield_before_random_ms: u64,
    /// 機会ごとに腕をくじで割り付けるか（ADR-060 D2）。★ 偽なら `s1-arbiter-1` と同じ（すべて問う）。
    pub arms_enabled: bool,
    pub arm_p_ask: f64,
    pub arm_p_invite: f64,
    pub arm_p_none: f64,
    /// 誘いの窓（駆動役がタブを伸ばしておく長さ）。
    pub invite_window_ms: u64,
}

impl Default for ArbiterConfig {
    fn default() -> Self {
        Self {
            random: ProbeConfig::default(),
            strata_enabled: true,
            strat_low_op_min_gap_ms: STRAT_LOW_OP_MIN_GAP_MS,
            strat_resume_min_gap_ms: STRAT_RESUME_MIN_GAP_MS,
            strat_guard_after_any_ms: STRAT_GUARD_AFTER_ANY_MS,
            strat_cap_count: STRAT_CAP_COUNT,
            strat_cap_window_ms: STRAT_CAP_WINDOW_MS,
            strat_yield_before_random_ms: STRAT_YIELD_BEFORE_RANDOM_MS,
            no_ask_enabled: NO_ASK_ENABLED,
            no_ask_block_ms: NO_ASK_BLOCK_MS,
            no_ask_fraction: NO_ASK_FRACTION,
            eod_window_start_min: EOD_WINDOW_START_MIN,
            eod_window_end_min: EOD_WINDOW_END_MIN,
            eod_idle_ms: EOD_IDLE_MS,
            eod_yield_before_random_ms: EOD_YIELD_BEFORE_RANDOM_MS,
            arms_enabled: true,
            arm_p_ask: ARM_P_ASK,
            arm_p_invite: ARM_P_INVITE,
            arm_p_none: ARM_P_NONE,
            invite_window_ms: INVITE_WINDOW_MS,
        }
    }
}

impl ArbiterConfig {
    /// 腕の無い前の版（`s1-arbiter-1`）の設定。★ 腕の欄だけを外し、他は引数のまま。
    pub fn without_arms(mut self) -> Self {
        self.arms_enabled = false;
        self
    }
}

impl ArbiterConfig {
    /// 設定から導いた 1 時間の最大の合計（半開の 1 時間に収まる発火の数の上限）。
    pub fn hourly_max_total(&self) -> u64 {
        const HOUR: u64 = 3_600_000;
        // ★ 切り上げる（窓が 60 分を割り切らないとき、切り捨てだと上限を過小に出す・同意文書の数の根拠）
        let random = HOUR.div_ceil(self.random.cap_window_ms) * self.random.cap_count as u64;
        let strata = if self.strata_enabled {
            HOUR.div_ceil(self.strat_cap_window_ms) * self.strat_cap_count as u64
        } else {
            0
        };
        random + strata
    }

    /// 日の問いの時間帯の中か（現地の分）。
    fn in_eod_window(&self, local_minute: u32) -> bool {
        (self.eod_window_start_min..self.eod_window_end_min).contains(&local_minute)
    }
}

/// 機会に割り付けた腕（ADR-060 D2・`probe_arm.arm`）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Arm {
    /// (a) 問う（手応えのカードを出す）。
    Ask,
    /// (b) 誘う（右の縁のタブが伸びる・問わない）。
    Invite,
    /// (c) 何もしない（記録だけ）。
    None,
}

impl Arm {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Ask => "ask",
            Self::Invite => "invite",
            Self::None => "none",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        Some(match s {
            "ask" => Self::Ask,
            "invite" => Self::Invite,
            "none" => Self::None,
            _ => return None,
        })
    }

    pub const ALL: [Self; 3] = [Self::Ask, Self::Invite, Self::None];
}

/// 機会のくじの結果と、区切りか最中かの生の量（本タスクの判断 2）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct ArmDraw {
    pub arm: Arm,
    /// 機会の時刻より前の最後の押下からの経過（頭打ち [`SINCE_CAP_MS`]・無ければ `None`）。
    pub since_press_ms: Option<u64>,
    /// 機会の時刻より前の最後のフォーカスの遷移からの経過（同上）。
    pub since_focus_ms: Option<u64>,
}

/// 層の符号（くじの鍵に混ぜる）。
fn stratum_code(s: Stratum) -> u64 {
    match s {
        Stratum::Random => 0,
        Stratum::LowOperationEnd => 1,
        Stratum::Resumption => 2,
    }
}

/// 機会の腕を引く（純関数・本タスクの判断 4）。★ `frame_seed`・層・機会の時刻だけで決まる。
/// 候補の時刻の乱数（`StdRng`）とは別の流れなので、くじを足しても候補の時刻は動かない。
pub fn draw_arm(config: &ArbiterConfig, frame_seed: u64, stratum: Stratum, ts: u64) -> Arm {
    let key = frame_seed
        ^ ARM_SALT
        ^ ts.wrapping_mul(0x9E37_79B9_7F4A_7C15)
        ^ stratum_code(stratum).rotate_left(56);
    let mut r = SplitMix64(key);
    // 1 つ捨てる（鍵の近い値どうしの相関を薄める）
    let _ = r.next_u64();
    let u = r.next_unit();
    let total = config.arm_p_ask + config.arm_p_invite + config.arm_p_none;
    let x = u * total;
    if x < config.arm_p_ask {
        Arm::Ask
    } else if x < config.arm_p_ask + config.arm_p_invite {
        Arm::Invite
    } else {
        Arm::None
    }
}

/// `t` より厳密に前の最後の時刻（今の tick の列 `in_tick` と前の tick までの最後 `prev`）から、経過を出す。
fn since_before(t: u64, in_tick: &[u64], prev: Option<u64>) -> Option<u64> {
    let last = in_tick
        .iter()
        .copied()
        .filter(|&x| x < t)
        .max()
        .max(prev.filter(|&x| x < t))?;
    Some(t.saturating_sub(last).min(SINCE_CAP_MS))
}

/// 問いが出た理由（`probe_assignment.stratum`）。★ `logger::ProbeStratum` に写す。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Stratum {
    Random,
    LowOperationEnd,
    Resumption,
}

/// 候補を出さなかった理由（`probe_suppressed.reason`・計画の判断 9）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum SuppressReason {
    /// 離席（押下が離席の閾値以上途切れている）。
    Away,
    /// 起点か一時停止の再開から、分析窓の全長が経っていない。
    Warmup,
    /// 前の発火から空けの時間が経っていない。
    Gap,
    /// 上限の窓の中の回数に達した。
    Cap,
    /// 層化が次の無作為の候補に譲った。
    Yielded,
    /// 別のカードが開いている（無作為は無作為のカードだけを見る）。
    CardOpen,
    /// 申告を求めない区画の中。
    NoAsk,
    /// 本人がしおりを挟んでいる間（ADR-059・コンセプトの判断 22）。★ 判定の連鎖の先頭に置く。
    Bookmark,
}

impl SuppressReason {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Away => "away",
            Self::Warmup => "warmup",
            Self::Gap => "gap",
            Self::Cap => "cap",
            Self::Yielded => "yielded",
            Self::CardOpen => "card_open",
            Self::NoAsk => "no_ask",
            Self::Bookmark => "bookmark",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        Some(match s {
            "away" => Self::Away,
            "warmup" => Self::Warmup,
            "gap" => Self::Gap,
            "cap" => Self::Cap,
            "yielded" => Self::Yielded,
            "card_open" => Self::CardOpen,
            "no_ask" => Self::NoAsk,
            "bookmark" => Self::Bookmark,
            _ => return None,
        })
    }

    pub const ALL: [Self; 8] = [
        Self::Away,
        Self::Warmup,
        Self::Gap,
        Self::Cap,
        Self::Yielded,
        Self::CardOpen,
        Self::NoAsk,
        Self::Bookmark,
    ];
}

/// 日の終わりの問いを出した契機（`day_question.trigger`）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum DayTrigger {
    /// 時間帯の中で押下が途切れた。
    EveningIdle,
    /// 時間帯の中のトレイの終了。
    Quit,
    /// 時間帯の中で一時停止し、同じ日に再開した直後。
    PauseResume,
    /// 翌日の最初の利用（拾い直し）。
    Pickup,
}

impl DayTrigger {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::EveningIdle => "evening_idle",
            Self::Quit => "quit",
            Self::PauseResume => "pause_resume",
            Self::Pickup => "pickup",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        Some(match s {
            "evening_idle" => Self::EveningIdle,
            "quit" => Self::Quit,
            "pause_resume" => Self::PauseResume,
            "pickup" => Self::Pickup,
            _ => return None,
        })
    }

    pub const ALL: [Self; 4] = [
        Self::EveningIdle,
        Self::Quit,
        Self::PauseResume,
        Self::Pickup,
    ];
}

/// 日の終わりの問いのカードが閉じた理由（`day_question.closed_by`）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum DayClosedBy {
    Answer,
    Dismiss,
    /// 日の切れ目まで開いていた（拾い直しの対象になる）。
    DayEnd,
    /// トレイの終了で閉じた（「答えずに終了」・待ちの切れ）。
    Quit,
}

impl DayClosedBy {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Answer => "answer",
            Self::Dismiss => "dismiss",
            Self::DayEnd => "day_end",
            Self::Quit => "quit",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        Some(match s {
            "answer" => Self::Answer,
            "dismiss" => Self::Dismiss,
            "day_end" => Self::DayEnd,
            "quit" => Self::Quit,
            _ => return None,
        })
    }

    pub const ALL: [Self; 4] = [Self::Answer, Self::Dismiss, Self::DayEnd, Self::Quit];
}

/// いま開いているカード（駆動役が画面の状態から渡す）。
///
/// ⚠️ 駆動役の約束: `ShowDayQuestion` を受けた次の tick からは、閉じるまで必ず `Day`
/// （無作為の問いに伏せている間は `Random`）を渡す。表示の遅れで `None` を渡さない
/// （`None` を受けると調停器は日の問いの覚えを捨てる）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum OpenCard {
    /// 無作為の問いのカード（未回答）。
    Random,
    /// 層化の問いのカード（未回答）。
    Strat,
    /// 日の終わりの問いのカード。
    Day { target_day: i64 },
}

/// 1 tick の入力。★ 推定器の欄を持たない（ADR-031 D2）。
#[derive(Debug, Clone, Copy)]
pub struct TickInput<'a> {
    pub now_ms: u64,
    /// 前の tick からの押下の時刻（特徴量に流れるキーの押下・昇順）。
    pub key_presses_ms: &'a [u64],
    /// 前の tick からのフォーカスの遷移の時刻（★ 自分の窓へ移る遷移・戻る遷移を除いたもの・昇順）。
    pub focus_transitions_ms: &'a [u64],
    /// 一時停止の間か。★ 一時停止の間は入力を見ず、候補を判定しない（行を書けないため）。
    pub paused: bool,
    /// この tick で一時停止から再開したか。
    pub resumed: bool,
    pub open_card: Option<OpenCard>,
    /// 現地の日（4:00 区切り・1970-01-01 からの日数・`eh3::local_day`）。
    pub local_day: i64,
    /// 現地の暦の分（0..1440・`eh3::local_minute_of_day`）。
    pub local_minute: u32,
    /// 起動して最初の tick か。
    pub app_started: bool,
    /// スリープから戻った tick か（`PowerEvent::Resumed`）。
    pub power_resumed: bool,
    /// この tick の切り替えより前のしおりの状態（ADR-059）。★ 状態は駆動役（と再生）が持つ。
    ///   調停器は枠を作り直すたびに新しくなるので、状態を持たせると作り直しで消える。
    pub bookmarked_before: bool,
    /// 前の tick からのしおりの切り替え（時刻と、挟んだなら true・昇順）。
    /// ★ 候補の時刻で判定する（スリープの後に溜まった候補も時刻で分かれる）。
    pub bookmark_toggles_ms: &'a [(u64, bool)],
}

/// 調停器の出力。駆動役が行（`probe_assignment`・`probe_suppressed`・`day_question`）と画面に変える。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Action {
    /// 機会が連鎖を通った。`scheduled_ts` は無作為なら候補の時刻、層化なら引き金の押下の時刻。
    /// `arm` は腕のくじ（`arms_enabled` のときだけ `Some`）。`None` か `Some(Ask)` ならカードを出す。
    FireProbe {
        stratum: Stratum,
        scheduled_ts: u64,
        arm: Option<ArmDraw>,
    },
    /// 候補を出さなかった。
    Suppress {
        stratum: Stratum,
        candidate_ts: u64,
        reason: SuppressReason,
    },
    /// 開いている層化のカードを閉じ、`skip_reason = "superseded"` で記録する（無作為が出たため）。
    SupersedeOpenStrat,
    /// 日の終わりの問いを出す。`in_window` は出した時点が時間帯の中だったか（`day_question.in_eod_window`）。
    /// `card_id` はこの走行の中のカードの通し番号（駆動役は閉じたときに [`DayQuestion::on_closed`] へ返す）。
    ShowDayQuestion {
        card_id: u64,
        target_day: i64,
        trigger: DayTrigger,
        delayed: bool,
        in_window: bool,
    },
    /// 日の終わりの問いのカードを閉じる（日の切れ目）。駆動役は、持っていない `card_id` の指示は無視する。
    /// ★ 調停器は自分の覚えを既に捨てているので、
    /// 駆動役はこのカードについて `on_closed` を呼ばなくてよい（呼んでも通し番号が違えば何も起きない）。
    /// `card_id` は、調停器が覚えていなかったカード（駆動役だけが開いていると言った）なら `None`。
    CloseDayQuestion {
        card_id: Option<u64>,
        target_day: i64,
        closed_by: DayClosedBy,
    },
}

/// 外部の entropy から `frame_seed` を作る（2^53 − 1 以下に落とす）。
pub fn frame_seed_from_entropy(raw: u64) -> u64 {
    raw & FRAME_SEED_MAX
}

// ---------------------------------------------------------------------------
// ① 無作為の枠
// ---------------------------------------------------------------------------

/// 無作為の枠。★ 候補の列は `frame_seed` と `anchor_ms` だけで決まる（本タスクの判断 5）。
#[derive(Debug, Clone)]
pub struct RandomFrame {
    rng: StdRng,
    config: ProbeConfig,
    next_candidate_ms: u64,
    last_fire_ms: Option<u64>,
    recent_fires: Vec<u64>,
}

impl RandomFrame {
    pub fn new(frame_seed: u64, config: ProbeConfig, anchor_ms: u64) -> Self {
        let mut rng = StdRng::seed_from_u64(frame_seed);
        let first = anchor_ms.saturating_add(ProbeScheduler::sample_interval_ms(&mut rng, &config));
        Self {
            rng,
            config,
            next_candidate_ms: first,
            last_fire_ms: None,
            recent_fires: Vec::new(),
        }
    }

    /// 次の候補の時刻。
    pub fn next_candidate_ms(&self) -> u64 {
        self.next_candidate_ms
    }

    /// 直前の無作為の発火の時刻。
    pub fn last_fire_ms(&self) -> Option<u64> {
        self.last_fire_ms
    }

    fn advance(&mut self) {
        let step = ProbeScheduler::sample_interval_ms(&mut self.rng, &self.config);
        self.next_candidate_ms = self.next_candidate_ms.saturating_add(step);
    }

    /// 候補 `c` の判定の理由（`None` なら発火）。
    fn judge(&mut self, c: u64, ctx: &JudgeCtx) -> Option<SuppressReason> {
        let cap_window = self.config.cap_window_ms;
        self.recent_fires
            .retain(|&t| c.saturating_sub(t) < cap_window);
        // ★ 離席は候補の時刻 `c` で判定する（`c` 以前の最後の押下から）。⚠️ 今の時刻で判定すると、
        //   スリープの後に溜まった候補が、戻った直後の押下で発火し、データの無い窓にラベルが付く
        //   （2026-11-06・code-reviewer HIGH）。warmup・gap・cap も `c` 基準なので基準がそろう。
        let idle = ctx
            .last_press_le_c_ms
            .map_or(u64::MAX, |p| c.saturating_sub(p));
        // ★ しおりは本人が作った区切りなので、他の理由より先に付ける（ADR-059）。
        if ctx.bookmarked {
            Some(SuppressReason::Bookmark)
        } else if idle >= self.config.away_idle_ms {
            Some(SuppressReason::Away)
        } else if c.saturating_sub(ctx.warmup_origin_ms) < self.config.min_session_elapsed_ms {
            Some(SuppressReason::Warmup)
        } else if self
            .last_fire_ms
            .is_some_and(|l| c.saturating_sub(l) < self.config.gap_min_ms)
        {
            Some(SuppressReason::Gap)
        } else if self.recent_fires.len() >= self.config.cap_count {
            Some(SuppressReason::Cap)
        } else if ctx.no_ask {
            Some(SuppressReason::NoAsk)
        } else if ctx.open_card == Some(OpenCard::Random) {
            Some(SuppressReason::CardOpen)
        } else {
            None
        }
    }

    fn record_fire(&mut self, c: u64) {
        self.last_fire_ms = Some(c);
        self.recent_fires.push(c);
    }
}

/// 判定に使う 1 tick の文脈。
struct JudgeCtx {
    /// 候補の時刻以前の最後の押下。
    last_press_le_c_ms: Option<u64>,
    warmup_origin_ms: u64,
    open_card: Option<OpenCard>,
    no_ask: bool,
    /// 候補の時刻にしおりを挟んでいたか。
    bookmarked: bool,
}

// ---------------------------------------------------------------------------
// ② 層化
// ---------------------------------------------------------------------------

/// 層化の引き金の検出と抑制。★ 無作為の枠は `&` でしか受け取らない（書き換えられない）。
#[derive(Debug, Clone, Default)]
pub struct StrataDetector {
    last_press_ms: Option<u64>,
    focus_since_last_press: bool,
    last_fire_ms: Option<u64>,
    recent_fires: Vec<u64>,
}

impl StrataDetector {
    /// 押下とフォーカスの遷移を時刻の順に流し、最初の引き金（時刻と層）を返す。
    fn detect(
        &mut self,
        config: &ArbiterConfig,
        presses: &[u64],
        focus: &[u64],
    ) -> Option<(u64, Stratum)> {
        let mut trigger = None;
        let (mut i, mut j) = (0, 0);
        while i < presses.len() || j < focus.len() {
            // 同じ時刻なら遷移を先に（遷移の直後の押下を「戻った」と読む）
            let take_focus = j < focus.len() && (i >= presses.len() || focus[j] <= presses[i]);
            if take_focus {
                if self.last_press_ms.is_some() {
                    self.focus_since_last_press = true;
                }
                j += 1;
                continue;
            }
            let p = presses[i];
            i += 1;
            if let Some(prev) = self.last_press_ms {
                let gap = p.saturating_sub(prev);
                let hit = if gap >= config.strat_low_op_min_gap_ms {
                    // ★ 両方に当たる時刻は `low_operation_end`（計画 §7 の 4）
                    Some(Stratum::LowOperationEnd)
                } else if gap >= config.strat_resume_min_gap_ms && self.focus_since_last_press {
                    Some(Stratum::Resumption)
                } else {
                    None
                };
                if trigger.is_none() {
                    trigger = hit.map(|s| (p, s));
                }
            }
            self.last_press_ms = Some(p);
            self.focus_since_last_press = false;
        }
        trigger
    }

    /// 層化の引き金 `t` の判定の理由（`None` なら発火）。
    #[allow(clippy::too_many_arguments)]
    fn judge(
        &mut self,
        config: &ArbiterConfig,
        frame: &RandomFrame,
        t: u64,
        warmup_origin_ms: u64,
        open_card: Option<OpenCard>,
        no_ask: bool,
        bookmarked: bool,
    ) -> Option<SuppressReason> {
        self.recent_fires
            .retain(|&f| t.saturating_sub(f) < config.strat_cap_window_ms);
        let last_any = self.last_fire_ms.max(frame.last_fire_ms());
        let next_random = frame.next_candidate_ms();
        if bookmarked {
            // ★ 無作為と同じく先頭（事前登録の判断 75・ADR-059）
            Some(SuppressReason::Bookmark)
        } else if t.saturating_sub(warmup_origin_ms) < config.random.min_session_elapsed_ms {
            Some(SuppressReason::Warmup)
        } else if last_any.is_some_and(|l| t.saturating_sub(l) < config.strat_guard_after_any_ms) {
            Some(SuppressReason::Gap)
        } else if self.recent_fires.len() >= config.strat_cap_count {
            Some(SuppressReason::Cap)
        } else if next_random >= t && next_random - t <= config.strat_yield_before_random_ms {
            Some(SuppressReason::Yielded)
        } else if no_ask {
            Some(SuppressReason::NoAsk)
        } else if open_card.is_some() {
            Some(SuppressReason::CardOpen)
        } else {
            None
        }
    }

    fn record_fire(&mut self, t: u64) {
        self.last_fire_ms = Some(t);
        self.recent_fires.push(t);
    }

    fn forget_last_press(&mut self) {
        self.last_press_ms = None;
        self.focus_since_last_press = false;
    }
}

// ---------------------------------------------------------------------------
// 申告を求めない区間（既定は無効）
// ---------------------------------------------------------------------------

/// 申告を求めない区画の判定（純関数・`frame_seed` と現地の日と区画で決まる）。
pub fn is_no_ask_block(
    config: &ArbiterConfig,
    frame_seed: u64,
    local_day: i64,
    local_minute: u32,
) -> bool {
    if !config.no_ask_enabled || config.no_ask_block_ms == 0 {
        return false;
    }
    let block = (u64::from(local_minute) * 60_000) / config.no_ask_block_ms;
    let day = (local_day as u64).wrapping_mul(0x9E37_79B9_7F4A_7C15);
    let mut r = SplitMix64(frame_seed ^ day ^ block.rotate_left(32));
    r.next_unit() < config.no_ask_fraction
}

// ---------------------------------------------------------------------------
// ③ 日の終わりの問い
// ---------------------------------------------------------------------------

/// 対象の日 1 つぶんの状態。★ 端末の中だけに置く（NDJSON にも提出物にも入れない）。
#[derive(Debug, Clone, Copy, Default, PartialEq, Eq, Serialize, Deserialize)]
pub struct DayRecord {
    /// 段 1 でその日に押下を観測したか。
    pub seen_keys: bool,
    /// その日のうちに尋ねたか。
    pub asked_same_day: bool,
    /// 翌日に拾い直しで尋ねたか。
    pub asked_pickup: bool,
    /// 答えたか。
    pub answered: bool,
    /// その日にしおりを挟んだか（挟んだ時刻の現地の日・ADR-060 D8・配る前の条件 17）。
    /// ★ 立っていれば、その日の問い（当日も拾い直しも）に「戻る時の感じ」を足す。
    /// ★ `serde(default)`: この欄の無い前の版の状態ファイルも読める（本人の `~/.gse/s1_day_state.json`）。
    #[serde(default)]
    pub bookmarked: bool,
}

/// 再起動をまたぐ日の問いの状態（`~/.gse/s1_day_state.json` の中身・読み書きは `s1_day_state.rs`）。
#[derive(Debug, Clone, Default, PartialEq, Eq, Serialize, Deserialize)]
pub struct DayState {
    pub days: BTreeMap<i64, DayRecord>,
}

impl DayState {
    fn prune(&mut self, today: i64) {
        self.days.retain(|&d, _| today - d < DAY_STATE_KEEP_DAYS);
    }
}

/// 日の終わりの問いの状態機械。★ 状態ファイルが壊れていたらこの走行では出さない（[`Self::disabled`]）。
#[derive(Debug, Clone)]
pub struct DayQuestion {
    state: Option<DayState>,
    last_local_day: Option<i64>,
    pickup_checked_day: Option<i64>,
    /// 拾い直しの契機があったが、カードが開いていて尋ねられなかった。
    pickup_pending: bool,
    pause_reserved_day: Option<i64>,
    last_press_ms: Option<u64>,
    /// 途切れの起点の下限（一時停止の再開・スリープからの復帰の時刻）。
    idle_origin_ms: Option<u64>,
    /// 出したまままだ閉じていない日の問いのカード（通し番号・対象の日）。伏せられている間も持つ。
    showing: Option<(u64, i64)>,
    /// 次に出すカードの通し番号。
    next_card_id: u64,
    /// 再開の tick にカードが開いていて、まだ尋ねていない（同じ日のうちだけ）。
    resume_pending: bool,
}

impl DayQuestion {
    pub fn new(state: DayState) -> Self {
        Self {
            state: Some(state),
            last_local_day: None,
            pickup_checked_day: None,
            pickup_pending: false,
            pause_reserved_day: None,
            last_press_ms: None,
            idle_origin_ms: None,
            showing: None,
            next_card_id: 1,
            resume_pending: false,
        }
    }

    /// 状態ファイルが壊れていた走行。日の問いを出さない。
    pub fn disabled() -> Self {
        Self {
            state: None,
            last_local_day: None,
            pickup_checked_day: None,
            pickup_pending: false,
            pause_reserved_day: None,
            last_press_ms: None,
            idle_origin_ms: None,
            showing: None,
            next_card_id: 1,
            resume_pending: false,
        }
    }

    /// 書き戻す状態（無効なら `None`）。
    pub fn state(&self) -> Option<&DayState> {
        self.state.as_ref()
    }

    fn record(&mut self, day: i64) -> Option<&mut DayRecord> {
        Some(self.state.as_mut()?.days.entry(day).or_default())
    }

    /// しおりを挟んだ（`day` は挟んだ時刻の現地の日）。状態ファイルが壊れた走行では何もしない。
    pub fn mark_bookmarked(&mut self, day: i64) {
        if let Some(r) = self.record(day) {
            r.bookmarked = true;
        }
    }

    /// その日にしおりを挟んだか（日の問いに「戻る時の感じ」を足すか）。
    pub fn bookmarked_on(&self, day: i64) -> bool {
        self.state
            .as_ref()
            .and_then(|s| s.days.get(&day))
            .is_some_and(|r| r.bookmarked)
    }

    fn tick(
        &mut self,
        config: &ArbiterConfig,
        input: &TickInput,
        open_card: Option<OpenCard>,
        next_random_ms: u64,
        out: &mut Vec<Action>,
    ) {
        if self.state.is_none() {
            return;
        }
        let today = input.local_day;
        // ★ 駆動役が「画面にカードは無い」と言っているのに覚えが残っていたら、覚えを捨てる
        //   （`on_closed` の呼び忘れで日の問いが日の切れ目まで止まり続けない・2 巡目 Claude MEDIUM）。
        //   伏せられている間は駆動役が `Random` を渡すので、ここには来ない。
        //   ★ 日の切れ目の処理より先に行う（取りこぼした覚えから `day_end` の行を二重に出さない・3 巡目 Claude MEDIUM）。
        //   一時停止の間は駆動役の画面の値を信じない（覚えを持ったまま再開を待つ）。
        if !input.paused && open_card.is_none() {
            self.showing = None;
        }
        // 日の切れ目: 出したまま閉じていない日の問いのカードを閉じ、予約と持ち越しを捨てる。
        // ★ カードは自分で覚えておく（`showing`）。無作為の問いに伏せられている間は駆動役が
        //   `open_card = Random` を渡すので、それを見ていると伏せたカードを閉じられない
        //   （2026-11-06 /cross-review の Codex P2）。
        if self.last_local_day.is_some_and(|d| d != today) {
            // ★ 覚えていなくても、駆動役が日の問いのカードを開いていると言えば閉じる（2 巡目 Claude MEDIUM）
            let closing = self
                .showing
                .take()
                .map(|(id, t)| (Some(id), t))
                .or(match open_card {
                    Some(OpenCard::Day { target_day }) => Some((None, target_day)),
                    _ => None,
                });
            if let Some((card_id, target_day)) = closing {
                out.push(Action::CloseDayQuestion {
                    card_id,
                    target_day,
                    closed_by: DayClosedBy::DayEnd,
                });
            }
            self.pause_reserved_day = None;
            self.resume_pending = false;
            // ★ 前の日の利用の持ち越しを次の日に持ち込まない（誰もいない切れ目に出さない・Claude MEDIUM）
            self.pickup_pending = false;
            if let Some(s) = self.state.as_mut() {
                s.prune(today);
            }
        }
        let day_changed_now = self.last_local_day.is_some_and(|d| d != today);
        self.last_local_day = Some(today);
        if input.paused {
            return;
        }
        // 切れ目で閉じたカードはこの tick では開いていないものとして扱う
        let mut open = if day_changed_now && matches!(open_card, Some(OpenCard::Day { .. })) {
            None
        } else {
            open_card
        };
        let pressed = !input.key_presses_ms.is_empty();
        if let Some(&last) = input.key_presses_ms.last() {
            self.last_press_ms = Some(last);
            if let Some(r) = self.record(today) {
                r.seen_keys = true;
            }
        }
        // ★ 途切れの起点を、一時停止の再開・スリープからの復帰で置き直す
        //   （止めていた時間・眠っていた時間を「押下の途切れ」に数えない・2026-11-06 code-reviewer MEDIUM）。
        if input.resumed || input.power_resumed {
            self.idle_origin_ms = Some(input.now_ms);
        }
        let in_window = config.in_eod_window(input.local_minute);

        // 翌日の拾い直し（切れ目の後の最初の利用）。
        // ★ 印は、尋ねたときか対象が無いと決まったときだけ立てる。カードが開いていれば次の tick に持ち越す
        //   （開いていたせいで黙って消さない・2026-11-06 code-reviewer MEDIUM）。
        if self.pickup_checked_day != Some(today)
            && (input.app_started || input.power_resumed || pressed || self.pickup_pending)
            && open.is_none()
        {
            self.pickup_checked_day = Some(today);
            self.pickup_pending = false;
            if let Some(target) = self.pickup_target(today) {
                if let Some(r) = self.record(target) {
                    r.asked_pickup = true;
                }
                let card_id = self.new_card(target);
                out.push(Action::ShowDayQuestion {
                    card_id,
                    target_day: target,
                    trigger: DayTrigger::Pickup,
                    delayed: true,
                    in_window,
                });
                open = Some(OpenCard::Day { target_day: target });
            }
        } else if self.pickup_checked_day != Some(today)
            && (input.app_started || input.power_resumed || pressed)
        {
            self.pickup_pending = true;
        }

        // 一時停止の後の再開。★ 再開の tick にカードが開いていれば、閉じた後の tick で尋ねる
        //   （同じ日のうち・時間帯の中だけ・2026-11-06 /cross-review の両者一致と 2 巡目 Claude LOW）。
        if (input.resumed || self.resume_pending) && self.pause_reserved_day == Some(today) {
            if !in_window {
                self.pause_reserved_day = None;
                self.resume_pending = false;
            } else if open.is_none() {
                self.pause_reserved_day = None;
                self.resume_pending = false;
                if let Some(trigger) = self.same_day_ask(today, DayTrigger::PauseResume, in_window)
                {
                    out.push(trigger);
                    open = Some(OpenCard::Day { target_day: today });
                }
            } else {
                self.resume_pending = true;
            }
        }

        // 夕方の途切れ（主）
        let idle_from = self.last_press_ms.max(self.idle_origin_ms);
        let idle = idle_from.map_or(0, |p| input.now_ms.saturating_sub(p));
        let random_near = next_random_ms >= input.now_ms
            && next_random_ms - input.now_ms <= config.eod_yield_before_random_ms;
        if open.is_none()
            && config.in_eod_window(input.local_minute)
            && self.last_press_ms.is_some()
            && idle >= config.eod_idle_ms
            && !random_near
        {
            if let Some(a) = self.same_day_ask(today, DayTrigger::EveningIdle, in_window) {
                out.push(a);
            }
        }
    }

    /// 拾い直しの対象（前日で、押下があり、答えておらず、拾い直しをまだ尋ねていない日）。
    fn pickup_target(&self, today: i64) -> Option<i64> {
        let state = self.state.as_ref()?;
        let (&day, rec) = state
            .days
            .range(..today)
            .rev()
            .find(|(_, r)| r.seen_keys && !r.answered && !r.asked_pickup)?;
        let _ = rec;
        (today - day <= PICKUP_MAX_TARGET_AGE_DAYS).then_some(day)
    }

    /// 当日の問いを出せるなら出す（押下を観測していて、当日まだ尋ねていない）。
    fn same_day_ask(&mut self, today: i64, trigger: DayTrigger, in_window: bool) -> Option<Action> {
        let r = self.record(today)?;
        if !r.seen_keys || r.asked_same_day || r.answered {
            return None;
        }
        r.asked_same_day = true;
        let card_id = self.new_card(today);
        Some(Action::ShowDayQuestion {
            card_id,
            target_day: today,
            trigger,
            delayed: false,
            in_window,
        })
    }

    /// 新しいカードの通し番号を振り、覚える。
    fn new_card(&mut self, target_day: i64) -> u64 {
        let id = self.next_card_id;
        self.next_card_id += 1;
        self.showing = Some((id, target_day));
        id
    }

    /// 一時停止を押した。時間帯の中なら、同じ日の再開の直後に尋ねる予約をする（止めるのは即座）。
    pub fn on_pause(&mut self, config: &ArbiterConfig, local_day: i64, local_minute: u32) {
        if self.state.is_some() && config.in_eod_window(local_minute) {
            self.pause_reserved_day = Some(local_day);
        }
    }

    /// トレイの終了。時間帯の中で当日まだ尋ねていなければ、尋ねる（「答えて終了／答えずに終了」）。
    pub fn on_quit(
        &mut self,
        config: &ArbiterConfig,
        local_day: i64,
        local_minute: u32,
        open_card: Option<OpenCard>,
    ) -> Option<Action> {
        if open_card.is_some() || !config.in_eod_window(local_minute) {
            return None;
        }
        // ★ 取りこぼした覚えには止められない（出すカードが覚えを上書きする）
        self.same_day_ask(local_day, DayTrigger::Quit, true)
    }

    /// カードが閉じた（答えた・閉じた・終了）。★ 回答は更新させない（一度答えた日は答えたまま）。
    ///
    /// ★ 通し番号で照合する。同じ対象の日のカードが日の切れ目の tick に閉じて出し直されることがあり、
    ///   日だけで照合すると新しいカードの覚えまで消える（2026-11-06 /cross-review 2 巡目 Claude HIGH）。
    pub fn on_closed(&mut self, card_id: u64, target_day: i64, answered: bool) {
        if self.showing.is_some_and(|(id, _)| id == card_id) {
            self.showing = None;
        }
        if answered {
            if let Some(r) = self.record(target_day) {
                r.answered = true;
            }
        }
    }
}

// ---------------------------------------------------------------------------
// 調停器
// ---------------------------------------------------------------------------

/// 今の現地の日と分（`now_ms` の時点）から、過去の時刻 `t_ms` の現地の日と暦の分を引く（純関数）。
///
/// ★ 日は 4:00 区切り（`eh3::DAY_CUTOFF_HOUR` と同じ）。時差の変わり目（夏時間）は考えない。
/// ⚠️ `local_day` と `local_minute` は同じ `now_ms` から求めたものを渡す（別々に時計を読むと分の境目で 1 分ずれる）。
pub fn local_at(local_day: i64, local_minute: u32, now_ms: u64, t_ms: u64) -> (i64, u32) {
    const CUTOFF_MIN: i64 = 4 * 60;
    const MIN_MS: i64 = 60_000;
    const DAY_MS: i64 = 1440 * MIN_MS;
    // ★ 分の中の秒はミリ秒で引く（分で切り捨ててから引くと境界の 1 分以内を取り違える・
    //   2026-11-06 /cross-review の両者一致）。時差は分の整数倍なので、分の中の位置は UTC と同じ。
    let within_minute = (now_ms % 60_000) as i64;
    let now_since_cutoff =
        (i64::from(local_minute) - CUTOFF_MIN).rem_euclid(1440) * MIN_MS + within_minute;
    let t_since_cutoff = now_since_cutoff - now_ms.saturating_sub(t_ms) as i64;
    let day = local_day + t_since_cutoff.div_euclid(DAY_MS);
    let minute = (t_since_cutoff.rem_euclid(DAY_MS) / MIN_MS + CUTOFF_MIN).rem_euclid(1440) as u32;
    (day, minute)
}

/// 段 1 の問いの調停器。
#[derive(Debug, Clone)]
pub struct Arbiter {
    config: ArbiterConfig,
    frame_seed: u64,
    /// 腕のくじの鍵の種。本番は `frame_seed` と同じ（[`Arbiter::with_arm_seed`] は再生だけが呼ぶ）。
    arm_seed: u64,
    anchor_ms: u64,
    frame: RandomFrame,
    strata: StrataDetector,
    day: DayQuestion,
    last_press_ms: Option<u64>,
    /// 前の tick までの最後のフォーカスの遷移（区切りか最中かの生の量だけに使う）。
    last_focus_ms: Option<u64>,
    resumed_at_ms: Option<u64>,
}

/// `before` から切り替え `toggles`（昇順）のうち時刻 `at` 以前のものを当てた、時刻 `at` のしおりの状態。
pub fn bookmarked_at(before: bool, toggles: &[(u64, bool)], at: u64) -> bool {
    toggles
        .iter()
        .take_while(|(t, _)| *t <= at)
        .last()
        .map_or(before, |&(_, on)| on)
}

impl Arbiter {
    /// `frame_seed` は [`FRAME_SEED_MAX`] 以下に落とす。`anchor_ms` は記録のファイルを開いた時刻。
    pub fn new(config: ArbiterConfig, frame_seed: u64, anchor_ms: u64, day: DayQuestion) -> Self {
        let frame_seed = frame_seed & FRAME_SEED_MAX;
        Self {
            config,
            frame_seed,
            arm_seed: frame_seed,
            anchor_ms,
            frame: RandomFrame::new(frame_seed, config.random, anchor_ms),
            strata: StrataDetector::default(),
            day,
            last_press_ms: None,
            last_focus_ms: None,
            resumed_at_ms: None,
        }
    }

    /// 腕のくじの鍵の種だけを差し替える（S1-K5 の無作為化検定の再生・`s1_replay`）。
    ///
    /// ★ 候補の時刻の乱数（[`RandomFrame`]）・申告を求めない区画・日の問いは `frame_seed` のまま。
    ///   本番は呼ばないので、記録も `ARBITER_VERSION` も変わらない。
    pub fn with_arm_seed(mut self, arm_seed: u64) -> Self {
        self.arm_seed = arm_seed;
        self
    }

    pub fn config(&self) -> &ArbiterConfig {
        &self.config
    }

    pub fn frame_seed(&self) -> u64 {
        self.frame_seed
    }

    pub fn anchor_ms(&self) -> u64 {
        self.anchor_ms
    }

    pub fn frame(&self) -> &RandomFrame {
        &self.frame
    }

    pub fn day_question(&self) -> &DayQuestion {
        &self.day
    }

    pub fn day_question_mut(&mut self) -> &mut DayQuestion {
        &mut self.day
    }

    /// 日の問いの状態機械を取り出す（枠を作り直すとき、新しい [`Arbiter::new`] に渡す）。
    ///
    /// ★ 出したまま閉じていないカードの覚えと通し番号を引き継ぐ。`DayQuestion::new` で作り直すと
    ///   通し番号が 1 に戻り、開いているカードの番号とぶつかる。判定の規則は変えない（版は据え置き）。
    pub fn into_day_question(self) -> DayQuestion {
        self.day
    }

    /// 連鎖を通った機会の腕を引く（腕を外した設定なら `None`）。★ `record_fire` の後に呼ぶ（ADR-060 D2）。
    ///
    /// 経過の量は、一時停止の再開・スリープからの復帰より前の時刻を見ない（観測していない時間を
    /// 「区切り」と読ませない・/cross-review の Claude MEDIUM）。見なければ `None`（枠の起点の前も同じ）。
    fn draw(
        &self,
        stratum: Stratum,
        ts: u64,
        input: &TickInput,
        prev_press: Option<u64>,
        prev_focus: Option<u64>,
    ) -> Option<ArmDraw> {
        if !self.config.arms_enabled {
            return None;
        }
        let floor = self.resumed_at_ms.unwrap_or(0).max(self.anchor_ms);
        let since = |in_tick: &[u64], prev: Option<u64>| {
            let kept: Vec<u64> = in_tick.iter().copied().filter(|&x| x >= floor).collect();
            since_before(ts, &kept, prev.filter(|&x| x >= floor))
        };
        Some(ArmDraw {
            arm: draw_arm(&self.config, self.arm_seed, stratum, ts),
            since_press_ms: since(input.key_presses_ms, prev_press),
            since_focus_ms: since(input.focus_transitions_ms, prev_focus),
        })
    }

    /// 1 秒に 1 回進める。順は ① 無作為 → ② 層化 → ③ 日の問い。
    pub fn tick(&mut self, input: &TickInput) -> Vec<Action> {
        let mut out = Vec::new();
        let now = input.now_ms;
        // ★ 一時停止の再開とスリープからの復帰の両方でウォームアップをやり直す
        //   （どちらも直前の分析窓に記録の無い時間が入る）。
        if input.resumed || input.power_resumed {
            self.resumed_at_ms = Some(now);
        }
        let warmup_origin = self
            .resumed_at_ms
            .unwrap_or(self.anchor_ms)
            .max(self.anchor_ms);
        let no_ask = is_no_ask_block(
            &self.config,
            self.frame_seed,
            input.local_day,
            input.local_minute,
        );
        let mut open = input.open_card;
        // 前の tick までの最後の押下と遷移（区切りか最中かの生の量に使う・この tick の終わりに進める）
        let prev_press = self.last_press_ms;
        let prev_focus = self.last_focus_ms;

        if input.paused {
            // ★ 一時停止の間の候補は判定しない（行を書けない）。入力も見ない。
            while self.frame.next_candidate_ms() <= now {
                self.frame.advance();
            }
            self.day.tick(
                &self.config,
                input,
                open,
                self.frame.next_candidate_ms(),
                &mut out,
            );
            return out;
        }
        // ★ 時計の飛び（判断 23）: 一時停止の間と同じく、行を書かずに枠を今まで進める
        if now.saturating_sub(self.frame.next_candidate_ms()) > CLOCK_JUMP_SKIP_MS {
            let from = self.frame.next_candidate_ms();
            let mut skipped: u64 = 0;
            while self.frame.next_candidate_ms() <= now {
                self.frame.advance();
                skipped += 1;
            }
            tracing::warn!(
                from_ms = from,
                now_ms = now,
                skipped,
                "stage 1 arbiter: the clock jumped forward; skipped the pending candidates without rows"
            );
        }
        // ① 無作為の枠（★ この tick の押下は、候補の時刻以前のものだけを判定に入れる）
        while self.frame.next_candidate_ms() <= now {
            let c = self.frame.next_candidate_ms();
            let in_tick = input
                .key_presses_ms
                .iter()
                .copied()
                .filter(|&p| p <= c)
                .max();
            let (day_c, minute_c) = local_at(input.local_day, input.local_minute, now, c);
            let ctx = JudgeCtx {
                last_press_le_c_ms: in_tick.max(self.last_press_ms),
                warmup_origin_ms: warmup_origin,
                open_card: open,
                // ★ 溜まった候補は、その候補の時刻の区画で引く
                no_ask: is_no_ask_block(&self.config, self.frame_seed, day_c, minute_c),
                bookmarked: bookmarked_at(input.bookmarked_before, input.bookmark_toggles_ms, c),
            };
            match self.frame.judge(c, &ctx) {
                Some(reason) => out.push(Action::Suppress {
                    stratum: Stratum::Random,
                    candidate_ts: c,
                    reason,
                }),
                None => {
                    // ★ 腕によらず空けと上限に数える（腕で次の機会の時刻が変わらない・ADR-060 D2）
                    self.frame.record_fire(c);
                    let arm = self.draw(Stratum::Random, c, input, prev_press, prev_focus);
                    // ★ カードを開くのは (a) 問う（と腕の無い版）だけ
                    let asks = arm.is_none_or(|d| d.arm == Arm::Ask);
                    if asks && open == Some(OpenCard::Strat) {
                        out.push(Action::SupersedeOpenStrat);
                    }
                    out.push(Action::FireProbe {
                        stratum: Stratum::Random,
                        scheduled_ts: c,
                        arm,
                    });
                    if asks {
                        open = Some(OpenCard::Random);
                    }
                }
            }
            self.frame.advance();
        }
        if let Some(&last) = input.key_presses_ms.last() {
            self.last_press_ms = Some(last);
        }
        if let Some(&last) = input.focus_transitions_ms.last() {
            self.last_focus_ms = Some(last);
        }

        // ② 層化（① の枠は読むだけ）。★ 一時停止の再開・スリープの復帰では、前の押下を忘れる
        //   （止めていた・眠っていた時間を「低操作」と読まない・2026-11-06 /cross-review の Claude MEDIUM）。
        //   ★ その tick では引き金を立てず、起点も持たない（次の押下を起点にする）。束には止める前の
        //   押下が混じりうるし、止める前の押下だけのこともある（Codex 2・3 巡目 P2）ので、
        //   束のどの押下も起点にしない。代償は、復帰の直後の 1 回の引き金の機会。
        let rebaseline = input.resumed || input.power_resumed;
        if rebaseline {
            self.strata.forget_last_press();
        }
        if self.config.strata_enabled && !rebaseline {
            if let Some((t, stratum)) = self.strata.detect(
                &self.config,
                input.key_presses_ms,
                input.focus_transitions_ms,
            ) {
                let bookmarked =
                    bookmarked_at(input.bookmarked_before, input.bookmark_toggles_ms, t);
                match self.strata.judge(
                    &self.config,
                    &self.frame,
                    t,
                    warmup_origin,
                    open,
                    no_ask,
                    bookmarked,
                ) {
                    Some(reason) => out.push(Action::Suppress {
                        stratum,
                        candidate_ts: t,
                        reason,
                    }),
                    None => {
                        // ★ 層化の機会にも腕を当て、無作為とは別の層として記録する（判断 33）
                        self.strata.record_fire(t);
                        let arm = self.draw(stratum, t, input, prev_press, prev_focus);
                        out.push(Action::FireProbe {
                            stratum,
                            scheduled_ts: t,
                            arm,
                        });
                        if arm.is_none_or(|d| d.arm == Arm::Ask) {
                            open = Some(OpenCard::Strat);
                        }
                    }
                }
            }
        }

        // ③ 日の終わりの問い（①② を読むだけ・しおりを見ない）
        self.day.tick(
            &self.config,
            input,
            open,
            self.frame.next_candidate_ms(),
            &mut out,
        );
        out
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const T0: u64 = 1_800_000_000_000;
    const SEC: u64 = 1_000;
    const MIN: u64 = 60 * SEC;
    /// JST の現地の日の番号の例（値そのものに意味は無い・日の切れ目の列を作るだけ）。
    const DAY0: i64 = 20_000;
    /// 模擬の始まりの現地の分（16:40）。
    const SIM_START_MINUTE: u64 = 1000;

    fn input<'a>(now: u64, presses: &'a [u64], focus: &'a [u64]) -> TickInput<'a> {
        TickInput {
            now_ms: now,
            key_presses_ms: presses,
            focus_transitions_ms: focus,
            paused: false,
            resumed: false,
            open_card: None,
            local_day: DAY0,
            local_minute: 600,
            app_started: false,
            power_resumed: false,
            bookmarked_before: false,
            bookmark_toggles_ms: &[],
        }
    }

    /// 決定的な打鍵の模様: 1 秒おきの押下のかたまりと、長さの違う途切れ、途切れの中の遷移。
    fn workload(horizon_ms: u64) -> (Vec<u64>, Vec<u64>) {
        let gaps = [
            10 * SEC,
            30 * SEC,
            100 * SEC,
            200 * SEC,
            20 * SEC,
            25 * MIN,
            5 * SEC,
        ];
        let mut presses = Vec::new();
        let mut focus = Vec::new();
        let mut t = T0 + 5 * SEC;
        let mut k = 0usize;
        while t < T0 + horizon_ms {
            for _ in 0..40 {
                presses.push(t);
                t += SEC;
            }
            let g = gaps[k % gaps.len()];
            if k.is_multiple_of(2) {
                focus.push(t + g / 2);
            }
            t += g;
            k += 1;
        }
        (presses, focus)
    }

    /// 1 秒ごとに回し、カードは出たら 20 秒で答えて閉じる駆動役の模擬。
    fn simulate(arb: &mut Arbiter, horizon_ms: u64, step_ms: u64) -> Vec<(u64, Action)> {
        simulate_with(arb, horizon_ms, step_ms, 20 * SEC)
    }

    /// `answer_after_ms` でカードを閉じる版（★ 長くすると、層化のカードと無作為の候補が重なる）。
    fn simulate_with(
        arb: &mut Arbiter,
        horizon_ms: u64,
        step_ms: u64,
        answer_after_ms: u64,
    ) -> Vec<(u64, Action)> {
        simulate_bookmarked(arb, horizon_ms, step_ms, answer_after_ms, &[])
    }

    /// しおりの切り替え `toggles`（昇順）を tick ごとに渡す版（ADR-059）。
    fn simulate_bookmarked(
        arb: &mut Arbiter,
        horizon_ms: u64,
        step_ms: u64,
        answer_after_ms: u64,
        toggles: &[(u64, bool)],
    ) -> Vec<(u64, Action)> {
        let (presses, focus) = workload(horizon_ms);
        let mut bi = 0;
        let mut state = false;
        let mut out = Vec::new();
        let mut open: Option<(OpenCard, u64)> = None;
        let mut day_card_id = 0u64;
        let (mut pi, mut fi) = (0, 0);
        let mut now = T0;
        while now < T0 + horizon_ms {
            now += step_ms;
            let ps = pi;
            while pi < presses.len() && presses[pi] <= now {
                pi += 1;
            }
            let fs = fi;
            while fi < focus.len() && focus[fi] <= now {
                fi += 1;
            }
            if open.is_some_and(|(_, at)| now.saturating_sub(at) >= answer_after_ms) {
                if let Some((OpenCard::Day { target_day }, _)) = open {
                    arb.day_question_mut()
                        .on_closed(day_card_id, target_day, true);
                }
                open = None;
            }
            let bs = bi;
            while bi < toggles.len() && toggles[bi].0 <= now {
                bi += 1;
            }
            let mut inp = input(now, &presses[ps..pi], &focus[fs..fi]);
            inp.bookmarked_before = state;
            inp.bookmark_toggles_ms = &toggles[bs..bi];
            state = bookmarked_at(state, &toggles[bs..bi], now);
            inp.open_card = open.map(|(c, _)| c);
            // ★ 現地の時刻を進める（16:40 に始め、時間帯に入り、日の切れ目もまたぐ）
            let m = SIM_START_MINUTE + (now - T0) / MIN;
            inp.local_minute = (m % 1440) as u32;
            inp.local_day = DAY0 + (m as i64 - 240).div_euclid(1440);
            for a in arb.tick(&inp) {
                match a {
                    // ★ カードを開くのは (a) 問う（と腕の無い版）だけ
                    Action::FireProbe { arm: Some(d), .. } if d.arm != Arm::Ask => {}
                    Action::FireProbe {
                        stratum: Stratum::Random,
                        ..
                    } => open = Some((OpenCard::Random, now)),
                    Action::FireProbe { .. } => open = Some((OpenCard::Strat, now)),
                    Action::ShowDayQuestion {
                        card_id,
                        target_day,
                        ..
                    } => {
                        day_card_id = card_id;
                        open = Some((OpenCard::Day { target_day }, now))
                    }
                    Action::CloseDayQuestion { .. } => open = None,
                    _ => {}
                }
                out.push((now, a));
            }
        }
        out
    }

    fn random_only(actions: &[(u64, Action)]) -> Vec<Action> {
        actions
            .iter()
            .map(|(_, a)| *a)
            .filter(|a| {
                matches!(
                    a,
                    Action::FireProbe {
                        stratum: Stratum::Random,
                        ..
                    } | Action::Suppress {
                        stratum: Stratum::Random,
                        ..
                    }
                )
            })
            .collect()
    }

    fn candidates(actions: &[(u64, Action)]) -> Vec<u64> {
        random_only(actions)
            .iter()
            .map(|a| match a {
                Action::FireProbe { scheduled_ts, .. } => *scheduled_ts,
                Action::Suppress { candidate_ts, .. } => *candidate_ts,
                _ => unreachable!(),
            })
            .collect()
    }

    fn new_arb(seed: u64, config: ArbiterConfig) -> Arbiter {
        Arbiter::new(config, seed, T0, DayQuestion::new(DayState::default()))
    }

    // --- ① 無作為の枠 ------------------------------------------------------

    /// 候補の列は seed と起点だけで決まり、ポーリングの間隔に左右されない。
    #[test]
    fn random_candidates_depend_only_on_seed_and_anchor() {
        for seed in [1u64, 42, 9_007_199_254_740_991] {
            let a = simulate(
                &mut new_arb(seed, ArbiterConfig::default()),
                4 * 3_600_000,
                SEC,
            );
            let b = simulate(
                &mut new_arb(seed, ArbiterConfig::default()),
                4 * 3_600_000,
                3 * SEC,
            );
            assert_eq!(candidates(&a), candidates(&b), "seed={seed}");
            assert!(candidates(&a).len() > 8);
        }
        let x = candidates(&simulate(
            &mut new_arb(1, ArbiterConfig::default()),
            3_600_000,
            SEC,
        ));
        let y = candidates(&simulate(
            &mut new_arb(2, ArbiterConfig::default()),
            3_600_000,
            SEC,
        ));
        assert_ne!(x, y, "seed が違えば列が違う");
    }

    /// ⚠️★★★ 層化と日の問いを on/off しても、無作為の候補・発火・抑制の列は等しい（8 時間・複数の seed）。
    #[test]
    fn strata_never_change_random_candidates_or_fires() {
        // ★ カードを閉じるまでの時間を 2 通り: 20 秒（ふつう）と 8 分（層化のカードが無作為の候補と重なる）
        // ★ 腕のある版と無い版の両方で（腕のある版では (b)・(c) がカードを開かないので重なりは減る）
        for (seed, answer_after, base) in [
            (3u64, 20 * SEC, ArbiterConfig::default()),
            (17, 8 * MIN, ArbiterConfig::default().without_arms()),
            (2026, 8 * MIN, ArbiterConfig::default().without_arms()),
            (77_777, 20 * SEC, ArbiterConfig::default()),
            (17, 8 * MIN, ArbiterConfig::default()),
            (2026, 8 * MIN, ArbiterConfig::default()),
        ] {
            let with = simulate_with(&mut new_arb(seed, base), 8 * 3_600_000, SEC, answer_after);
            let cfg_off = ArbiterConfig {
                strata_enabled: false,
                ..base
            };
            let mut off = Arbiter::new(cfg_off, seed, T0, DayQuestion::disabled());
            let without = simulate_with(&mut off, 8 * 3_600_000, SEC, answer_after);
            assert_eq!(random_only(&with), random_only(&without), "seed={seed}");
            if answer_after > 20 * SEC && !base.arms_enabled {
                assert!(
                    with.iter().any(|(_, a)| *a == Action::SupersedeOpenStrat),
                    "seed={seed}: 層化のカードと無作為の候補が重なっていない（検査が空回りする）"
                );
            }
            // 日の問いが実際に動いていること（空回りでない・2026-11-06 code-reviewer MEDIUM）
            assert!(
                with.iter()
                    .any(|(_, a)| matches!(a, Action::ShowDayQuestion { .. })),
                "seed={seed}: 日の問いが 1 回も出ていない"
            );
            // 層化が実際に動いていること（空回りでない）
            assert!(
                with.iter().any(|(_, a)| matches!(
                    a,
                    Action::FireProbe {
                        stratum: Stratum::LowOperationEnd | Stratum::Resumption,
                        ..
                    }
                )),
                "seed={seed}: 層化が 1 回も出ていない"
            );
        }
    }

    /// 層化は枠を `&` でしか受け取らない（型で書けないことを、本文の署名で確かめる）。
    #[test]
    fn strata_read_frame_without_mutation() {
        let src = include_str!("probe_arbiter.rs");
        let body = src.split("#[cfg(test)]").next().unwrap();
        assert!(
            body.contains("frame: &RandomFrame,"),
            "層化の判定が枠を & で受け取っていない"
        );
        assert!(
            !body.contains("frame: &mut RandomFrame"),
            "枠を書き換える署名がある"
        );
    }

    /// 層化のカードが開いていても無作為は出し、層化のカードを差し替える。
    #[test]
    fn random_fires_over_open_strat_card_and_supersedes_it() {
        // 腕の無い版（すべて問う）。腕のある版は `only_ask_opens_a_card_and_supersedes`
        let mut arb = new_arb(5, ArbiterConfig::default().without_arms());
        let c = arb.frame().next_candidate_ms();
        let presses = [c - SEC];
        let mut inp = input(c, &presses, &[]);
        inp.open_card = Some(OpenCard::Strat);
        let acts = arb.tick(&inp);
        assert_eq!(
            acts[..2],
            [
                Action::SupersedeOpenStrat,
                Action::FireProbe {
                    stratum: Stratum::Random,
                    scheduled_ts: c,
                    arm: None,
                }
            ]
        );
    }

    /// 無作為の `card_open` は無作為のカードだけで立つ（層化・日の問いのカードでは立たない）。
    #[test]
    fn random_suppressed_card_open_only_by_random_card() {
        for (card, expect_open) in [
            (OpenCard::Random, true),
            (OpenCard::Strat, false),
            (OpenCard::Day { target_day: DAY0 }, false),
        ] {
            let mut arb = new_arb(5, ArbiterConfig::default());
            let c = arb.frame().next_candidate_ms();
            let presses = [c - SEC];
            let mut inp = input(c, &presses, &[]);
            inp.open_card = Some(card);
            let acts = arb.tick(&inp);
            let suppressed = acts.contains(&Action::Suppress {
                stratum: Stratum::Random,
                candidate_ts: c,
                reason: SuppressReason::CardOpen,
            });
            assert_eq!(suppressed, expect_open, "{card:?}");
        }
    }

    /// 一時停止の間の候補は判定しない（行が出ない）。
    #[test]
    fn paused_candidates_are_not_judged() {
        let mut arb = new_arb(9, ArbiterConfig::default());
        let mut fired_or_suppressed = 0;
        let mut now = T0;
        while now < T0 + 3 * 3_600_000 {
            now += SEC;
            let mut inp = input(now, &[], &[]);
            inp.paused = true;
            fired_or_suppressed += arb
                .tick(&inp)
                .iter()
                .filter(|a| matches!(a, Action::FireProbe { .. } | Action::Suppress { .. }))
                .count();
        }
        assert_eq!(fired_or_suppressed, 0);
        assert!(arb.frame().next_candidate_ms() > now, "枠は進んでいる");
    }

    /// 判断 23: 時計が大きく前へ飛んだ tick は、溜まった候補を行にせず枠を今まで進める。
    /// 週末のスリープ（2 日）の復帰はこれまでどおり候補ごとに行を書く。
    #[test]
    fn a_clock_jump_skips_pending_candidates_but_a_weekend_sleep_does_not() {
        let rows = |gap: u64| {
            let mut arb = new_arb(9, ArbiterConfig::default());
            let first = arb.frame().next_candidate_ms();
            let now = first + gap;
            let mut inp = input(now, &[], &[]);
            inp.power_resumed = true;
            let n = arb
                .tick(&inp)
                .iter()
                .filter(|a| matches!(a, Action::FireProbe { .. } | Action::Suppress { .. }))
                .count();
            assert!(
                arb.frame().next_candidate_ms() > now,
                "枠は今まで進んでいる"
            );
            n
        };
        assert!(
            rows(2 * 86_400_000) > 50,
            "週末のスリープの候補を行にしなかった"
        );
        assert_eq!(
            rows(CLOCK_JUMP_SKIP_MS + 1),
            0,
            "時計の飛びの候補を行にした"
        );
        // 境: ちょうどしきい値なら、これまでどおり行にする
        assert!(rows(CLOCK_JUMP_SKIP_MS) > 1_000);
    }

    /// 再開の直後はウォームアップをやり直す。
    #[test]
    fn warmup_restarts_after_resume() {
        let mut arb = new_arb(11, ArbiterConfig::default());
        // 枠の候補の 10 秒前に再開する
        let c = arb.frame().next_candidate_ms();
        let resume = c - 10 * SEC;
        let mut inp = input(resume, &[], &[]);
        inp.resumed = true;
        arb.tick(&inp);
        let presses = [c - SEC];
        let acts = arb.tick(&input(c, &presses, &[]));
        assert!(
            acts.contains(&Action::Suppress {
                stratum: Stratum::Random,
                candidate_ts: c,
                reason: SuppressReason::Warmup,
            }),
            "{acts:?}"
        );
    }

    /// 1 時間の最大の合計は設定から導いた値と一致し、模擬の中の半開の 1 時間もそれを超えない。
    #[test]
    fn hourly_max_total_matches_consent_constant() {
        assert_eq!(
            ArbiterConfig::default().hourly_max_total(),
            S1_MAX_PROBES_PER_HOUR
        );
        for seed in [1u64, 8, 99] {
            let acts = simulate(
                &mut new_arb(seed, ArbiterConfig::default()),
                8 * 3_600_000,
                SEC,
            );
            let fires: Vec<u64> = acts
                .iter()
                .filter_map(|(_, a)| match a {
                    Action::FireProbe { scheduled_ts, .. } => Some(*scheduled_ts),
                    _ => None,
                })
                .collect();
            for &start in &fires {
                let n = fires
                    .iter()
                    .filter(|&&f| f >= start && f < start + 3_600_000)
                    .count();
                assert!(n as u64 <= S1_MAX_PROBES_PER_HOUR, "seed={seed}: {n} 回");
            }
        }
    }

    /// 本文（検査を除く）に推定器の語が無い。
    #[test]
    fn arbiter_input_has_no_estimator_fields() {
        let src = include_str!("probe_arbiter.rs");
        let body = src.split("#[cfg(test)]").next().unwrap();
        for word in [
            concat!("p_", "stuck"),
            concat!("hm", "m"),
            concat!("eng", "ine"),
            concat!("p_", "flow"),
        ] {
            assert!(!body.to_lowercase().contains(word), "{word} が本文にある");
        }
        // 対照: 同じ探し方で本文の語は見つかる
        assert!(body.contains("key_presses_ms"));
    }

    /// ⚠️★★★ スリープの後に溜まった候補は、戻った直後の押下で発火しない（離席は候補の時刻で判定する）。
    #[test]
    fn stale_candidate_after_sleep_does_not_fire() {
        let mut arb = new_arb(13, ArbiterConfig::default());
        let c = arb.frame().next_candidate_ms();
        // 候補の 10 秒前まで打っていて、そのまま 2 時間眠った
        let before = [c - 10 * SEC];
        arb.tick(&input(c - 10 * SEC, &before, &[]));
        let now = c + 2 * 3_600_000;
        let back = [now - SEC];
        let mut inp = input(now, &back, &[]);
        inp.power_resumed = true;
        let acts = arb.tick(&inp);
        let fired: Vec<u64> = acts
            .iter()
            .filter_map(|a| match a {
                Action::FireProbe {
                    stratum: Stratum::Random,
                    scheduled_ts,
                    ..
                } => Some(*scheduled_ts),
                _ => None,
            })
            .collect();
        // ★ 候補 c の時点では 10 秒前に打っていたので離席ではない（c はウォームアップの判定に回る）。
        //   c より後の溜まった候補は、どれも離席として抑える。
        assert!(fired.is_empty(), "溜まった候補が発火した: {acts:?}");
        // c は離席ではない（10 秒前に打っていた）が、復帰でウォームアップをやり直すので出さない
        assert!(
            acts.contains(&Action::Suppress {
                stratum: Stratum::Random,
                candidate_ts: c,
                reason: SuppressReason::Warmup,
            }),
            "{acts:?}"
        );
        let away = acts
            .iter()
            .filter(|a| {
                matches!(
                    a,
                    Action::Suppress {
                        reason: SuppressReason::Away,
                        ..
                    }
                )
            })
            .count();
        assert!(away >= 3, "{acts:?}");
    }

    /// 過去の時刻の現地の日と分を、日の切れ目（4:00）をまたいで引ける。
    #[test]
    fn local_at_steps_back_across_the_cutoff() {
        // 今が DAY0 の 4:10 なら、20 分前は前の日の 3:50
        assert_eq!(local_at(DAY0, 250, T0, T0 - 20 * MIN), (DAY0 - 1, 230));
        assert_eq!(local_at(DAY0, 250, T0, T0 - 5 * MIN), (DAY0, 245));
        // 暦の 0 時をまたいでも日は 4:00 まで同じ
        assert_eq!(local_at(DAY0, 30, T0, T0 - 60 * MIN), (DAY0, 1410));
        assert_eq!(local_at(DAY0, 600, T0, T0), (DAY0, 600));
        // ★ 分の境界の 1 秒前後: 今が 4:00:00.500、1 秒前は前の日の 3:59
        assert_eq!(local_at(DAY0, 240, T0 + 500, T0 - 500), (DAY0 - 1, 239));
        assert_eq!(local_at(DAY0, 240, T0 + 500, T0 + 100), (DAY0, 240));
    }

    /// 復帰の tick の束に復帰の前の押下が混じっても、止めていた時間を低操作と読まない（Codex 2 巡目 P2）。
    #[test]
    fn strata_ignore_stale_press_mixed_into_resume_batch() {
        let mut arb = new_arb(43, ArbiterConfig::default());
        let p0 = T0 + 10 * MIN;
        arb.tick(&input(p0, &[p0], &[]));
        let back = p0 + 5 * MIN;
        // 束の頭に止める前の押下（p0 の直後）が残り、続いて戻った後の押下がある
        let batch = [p0 + SEC, back - 500, back];
        let mut inp = input(back, &batch, &[]);
        inp.power_resumed = true;
        let acts = arb.tick(&inp);
        assert!(
            !acts.iter().any(|a| matches!(
                a,
                Action::FireProbe {
                    stratum: Stratum::LowOperationEnd | Stratum::Resumption,
                    ..
                } | Action::Suppress {
                    stratum: Stratum::LowOperationEnd | Stratum::Resumption,
                    ..
                }
            )),
            "{acts:?}"
        );
        // 起点は持たない: 次の押下では引き金は立たない
        let acts = arb.tick(&input(back + 20 * SEC, &[back + 20 * SEC], &[]));
        assert!(
            !acts.iter().any(|a| matches!(
                a,
                Action::FireProbe {
                    stratum: Stratum::LowOperationEnd,
                    ..
                } | Action::Suppress {
                    stratum: Stratum::LowOperationEnd,
                    ..
                }
            )),
            "{acts:?}"
        );
    }

    /// 復帰の束が止める前の押下だけでも、その押下を起点にしない（Codex 3 巡目 P2）。
    #[test]
    fn strata_resume_batch_with_only_stale_press() {
        let mut arb = new_arb(44, ArbiterConfig::default());
        let p0 = T0 + 10 * MIN;
        arb.tick(&input(p0, &[p0], &[]));
        let back = p0 + 5 * MIN;
        let stale = [p0 + SEC];
        let mut inp = input(back, &stale, &[]);
        inp.power_resumed = true;
        arb.tick(&inp);
        let p1 = back + 40 * SEC;
        let acts = arb.tick(&input(p1, &[p1], &[]));
        assert!(
            !acts.iter().any(|a| matches!(
                a,
                Action::FireProbe {
                    stratum: Stratum::LowOperationEnd | Stratum::Resumption,
                    ..
                } | Action::Suppress {
                    stratum: Stratum::LowOperationEnd | Stratum::Resumption,
                    ..
                }
            )),
            "{acts:?}"
        );
    }

    /// 一時停止とスリープの時間を、層化の「低操作」と読まない。
    #[test]
    fn strata_ignore_gap_spanning_pause_or_sleep() {
        for resume_kind in ["pause", "sleep"] {
            let mut arb = new_arb(41, ArbiterConfig::default());
            let p0 = T0 + 10 * MIN;
            arb.tick(&input(p0, &[p0], &[]));
            let back = p0 + 5 * MIN;
            let mut inp = input(back, &[], &[]);
            if resume_kind == "pause" {
                inp.resumed = true;
            } else {
                inp.power_resumed = true;
            }
            arb.tick(&inp);
            let p1 = back + 40 * SEC;
            let acts = arb.tick(&input(p1, &[p1], &[]));
            assert!(
                !acts.iter().any(|a| matches!(
                    a,
                    Action::FireProbe {
                        stratum: Stratum::LowOperationEnd | Stratum::Resumption,
                        ..
                    } | Action::Suppress {
                        stratum: Stratum::LowOperationEnd | Stratum::Resumption,
                        ..
                    }
                )),
                "{resume_kind}: 止めていた時間を低操作と読んだ: {acts:?}"
            );
        }
        // 対照: 再開が無ければ同じ空きで層化の引き金が立つ
        let mut arb = new_arb(41, ArbiterConfig::default());
        let p0 = T0 + 10 * MIN;
        arb.tick(&input(p0, &[p0], &[]));
        let p1 = p0 + 5 * MIN + 40 * SEC;
        let acts = arb.tick(&input(p1, &[p1], &[]));
        assert!(
            acts.iter().any(|a| matches!(
                a,
                Action::FireProbe {
                    stratum: Stratum::LowOperationEnd,
                    ..
                } | Action::Suppress {
                    stratum: Stratum::LowOperationEnd,
                    ..
                }
            )),
            "{acts:?}"
        );
    }

    #[test]
    fn frame_seed_is_limited_to_53_bits() {
        assert_eq!(frame_seed_from_entropy(u64::MAX), FRAME_SEED_MAX);
        let arb = Arbiter::new(
            ArbiterConfig::default(),
            u64::MAX,
            T0,
            DayQuestion::disabled(),
        );
        assert_eq!(arb.frame_seed(), FRAME_SEED_MAX);
    }

    // --- ② 層化 --------------------------------------------------------------

    /// 層化の判定だけを見るための、無作為の候補が遠い時刻を探す。
    fn arb_with_far_random(seed: u64) -> (Arbiter, u64) {
        let mut arb = new_arb(seed, ArbiterConfig::default());
        // ウォームアップに当たらないよう、起点から 10 分より後の候補まで枠を進める
        while arb.frame().next_candidate_ms() < T0 + 10 * MIN {
            arb.frame.advance();
        }
        let c = arb.frame().next_candidate_ms();
        (arb, c)
    }

    #[test]
    fn low_operation_end_fires_at_first_press_after_gap() {
        let mut det = StrataDetector::default();
        let cfg = ArbiterConfig::default();
        assert_eq!(
            det.detect(&cfg, &[T0], &[]),
            None,
            "最初の押下は引き金にならない"
        );
        let p = T0 + 95 * SEC;
        assert_eq!(
            det.detect(&cfg, &[p, p + SEC, p + 2 * SEC], &[]),
            Some((p, Stratum::LowOperationEnd))
        );
        assert_eq!(det.detect(&cfg, &[p + 3 * SEC], &[]), None);
    }

    #[test]
    fn resumption_requires_non_own_focus_in_gap() {
        let cfg = ArbiterConfig::default();
        let mut det = StrataDetector::default();
        det.detect(&cfg, &[T0], &[]);
        assert_eq!(
            det.detect(&cfg, &[T0 + 20 * SEC], &[]),
            None,
            "遷移が無ければ出さない"
        );
        let mut det = StrataDetector::default();
        det.detect(&cfg, &[T0], &[]);
        assert_eq!(
            det.detect(&cfg, &[T0 + 20 * SEC], &[T0 + 8 * SEC]),
            Some((T0 + 20 * SEC, Stratum::Resumption))
        );
        let mut det = StrataDetector::default();
        det.detect(&cfg, &[T0], &[]);
        assert_eq!(
            det.detect(&cfg, &[T0 + 10 * SEC], &[T0 + 5 * SEC]),
            None,
            "空きが短ければ出さない"
        );
    }

    #[test]
    fn both_conditions_label_low_operation_end() {
        let cfg = ArbiterConfig::default();
        let mut det = StrataDetector::default();
        det.detect(&cfg, &[T0], &[]);
        assert_eq!(
            det.detect(&cfg, &[T0 + 100 * SEC], &[T0 + 50 * SEC]),
            Some((T0 + 100 * SEC, Stratum::LowOperationEnd))
        );
    }

    /// 層化の判定の一式: 譲る・前の発火の後・層化だけの上限。
    #[test]
    fn strat_yields_before_random_candidate() {
        let (mut arb, c) = arb_with_far_random(21);
        let cfg = *arb.config();
        let t = c - 60 * SEC;
        let r = arb
            .strata
            .judge(&cfg, &arb.frame, t, T0, None, false, false);
        assert_eq!(r, Some(SuppressReason::Yielded));
        // 対照: 候補が譲る幅より遠ければ出す
        let t = c - 5 * MIN;
        assert_eq!(
            arb.strata
                .judge(&cfg, &arb.frame, t, T0, None, false, false),
            None
        );
    }

    #[test]
    fn strat_guard_after_any_probe() {
        let (mut arb, c) = arb_with_far_random(22);
        let cfg = *arb.config();
        // 無作為が c で出たことにする
        arb.frame.record_fire(c);
        arb.frame.advance();
        let t = c + 3 * MIN;
        assert_eq!(
            arb.strata
                .judge(&cfg, &arb.frame, t, T0, None, false, false),
            Some(SuppressReason::Gap)
        );
    }

    #[test]
    fn strat_cap_counts_only_strata() {
        let cfg = ArbiterConfig {
            strat_guard_after_any_ms: 0,
            strat_yield_before_random_ms: 0,
            ..ArbiterConfig::default()
        };
        let mut arb = Arbiter::new(cfg, 23, T0, DayQuestion::disabled());
        // 無作為の発火が何度あっても層化の上限には数えない
        for k in 0..5 {
            arb.frame.record_fire(T0 + MIN + k * SEC);
        }
        let t = T0 + 2 * MIN;
        assert_eq!(
            arb.strata
                .judge(&cfg, &arb.frame, t, T0, None, false, false),
            None
        );
        arb.strata.record_fire(t);
        assert_eq!(
            arb.strata
                .judge(&cfg, &arb.frame, t + MIN, T0, None, false, false),
            Some(SuppressReason::Cap)
        );
    }

    // --- 申告を求めない区間 --------------------------------------------------

    #[test]
    fn no_ask_disabled_by_default_emits_no_suppression() {
        let acts = simulate(
            &mut new_arb(31, ArbiterConfig::default()),
            8 * 3_600_000,
            SEC,
        );
        assert!(!acts.iter().any(|(_, a)| matches!(
            a,
            Action::Suppress {
                reason: SuppressReason::NoAsk,
                ..
            }
        )));
    }

    #[test]
    fn no_ask_keeps_candidate_list_identical() {
        let on = ArbiterConfig {
            no_ask_enabled: true,
            no_ask_fraction: 0.5,
            ..ArbiterConfig::default()
        };
        let a = simulate(
            &mut new_arb(32, ArbiterConfig::default()),
            8 * 3_600_000,
            SEC,
        );
        // local_minute は模擬の中で一定なので、区画が問わない側に当たる seed を探す
        let seed = (0..200u64)
            .find(|&s| is_no_ask_block(&on, s & FRAME_SEED_MAX, DAY0, 600))
            .expect("問わない区画に当たる seed がある");
        let a2 = simulate(
            &mut new_arb(seed, ArbiterConfig::default()),
            8 * 3_600_000,
            SEC,
        );
        let b2 = simulate(&mut new_arb(seed, on), 8 * 3_600_000, SEC);
        assert_eq!(
            candidates(&a2),
            candidates(&b2),
            "候補の列は有効と無効で同じ"
        );
        assert!(b2.iter().any(|(_, x)| matches!(
            x,
            Action::Suppress {
                reason: SuppressReason::NoAsk,
                ..
            }
        )));
        let _ = a;
    }

    // --- しおり（ADR-059） ----------------------------------------------------

    /// 30 分おきに 10 分のしおり（8 時間）。
    fn bookmark_toggles(horizon_ms: u64) -> Vec<(u64, bool)> {
        let mut v = Vec::new();
        let mut t = T0 + 20 * MIN;
        while t + 10 * MIN < T0 + horizon_ms {
            v.push((t, true));
            v.push((t + 10 * MIN, false));
            t += 30 * MIN;
        }
        v
    }

    fn inside(toggles: &[(u64, bool)], at: u64) -> bool {
        bookmarked_at(false, toggles, at)
    }

    /// ★ しおりがあっても無作為の候補の列は変わらず、しおりの間の候補は必ず `bookmark`、
    ///   外の候補は理由も発火もしおり無しと同じ（判断 22: 候補の列を動かさない）。
    #[test]
    fn bookmark_keeps_random_candidates_and_suppresses_inside() {
        for seed in [5u64, 321, 90_001] {
            let horizon = 8 * 3_600_000;
            let toggles = bookmark_toggles(horizon);
            let plain = simulate(&mut new_arb(seed, ArbiterConfig::default()), horizon, SEC);
            let marked = simulate_bookmarked(
                &mut new_arb(seed, ArbiterConfig::default()),
                horizon,
                SEC,
                20 * SEC,
                &toggles,
            );
            assert_eq!(candidates(&plain), candidates(&marked), "seed={seed}");
            let mut hit = 0;
            for a in random_only(&marked) {
                match a {
                    Action::Suppress {
                        candidate_ts,
                        reason,
                        ..
                    } if inside(&toggles, candidate_ts) => {
                        assert_eq!(reason, SuppressReason::Bookmark);
                        hit += 1;
                    }
                    Action::FireProbe { scheduled_ts, .. } => {
                        assert!(!inside(&toggles, scheduled_ts), "しおりの間に出した");
                    }
                    Action::Suppress { reason, .. } => {
                        assert_ne!(reason, SuppressReason::Bookmark, "外で bookmark");
                    }
                    _ => {}
                }
            }
            assert!(hit > 0, "seed={seed}: しおりの間の候補が無い");
        }
    }

    /// 層化の引き金もしおりの間は `bookmark` で記録し、出さない（事前登録の判断 75）。
    #[test]
    fn bookmark_suppresses_strata_inside() {
        let horizon = 8 * 3_600_000;
        let toggles = bookmark_toggles(horizon);
        let marked = simulate_bookmarked(
            &mut new_arb(8, ArbiterConfig::default()),
            horizon,
            SEC,
            20 * SEC,
            &toggles,
        );
        let mut hit = 0;
        for (_, a) in &marked {
            match *a {
                Action::FireProbe {
                    stratum,
                    scheduled_ts,
                    ..
                } if stratum != Stratum::Random => {
                    assert!(!inside(&toggles, scheduled_ts), "しおりの間に層化を出した");
                }
                Action::Suppress {
                    stratum,
                    candidate_ts,
                    reason,
                } if stratum != Stratum::Random && inside(&toggles, candidate_ts) => {
                    assert_eq!(reason, SuppressReason::Bookmark);
                    hit += 1;
                }
                _ => {}
            }
        }
        assert!(hit > 0, "しおりの間の層化の引き金が無い");
    }

    /// スリープの後に溜まった候補は、tick の時刻ではなく候補の時刻のしおりの状態で分かれる。
    #[test]
    fn bookmark_is_judged_at_the_candidate_time_after_sleep() {
        let mut arb = new_arb(13, ArbiterConfig::default());
        let c1 = arb.frame().next_candidate_ms();
        // 候補 c1 の後・次の候補の前で挟み、何時間も後の 1 tick でまとめて届く
        let on_at = c1 + 1;
        let now = c1 + 6 * 3_600_000;
        let presses = [c1 - SEC];
        let toggles = [(on_at, true)];
        let mut inp = input(now, &presses, &[]);
        inp.bookmark_toggles_ms = &toggles;
        let acts = arb.tick(&inp);
        let mut saw_before = false;
        let mut after = 0;
        for a in acts {
            match a {
                Action::FireProbe {
                    stratum: Stratum::Random,
                    scheduled_ts,
                    ..
                } => {
                    assert_eq!(scheduled_ts, c1, "挟んだ後の候補を出した");
                    saw_before = true;
                }
                Action::Suppress {
                    stratum: Stratum::Random,
                    candidate_ts,
                    reason,
                } => {
                    if candidate_ts == c1 {
                        assert_ne!(reason, SuppressReason::Bookmark, "挟む前の候補");
                        saw_before = true;
                    } else {
                        assert!(candidate_ts > on_at);
                        assert_eq!(reason, SuppressReason::Bookmark);
                        after += 1;
                    }
                }
                _ => {}
            }
        }
        assert!(saw_before && after > 0);
    }

    /// 戻した後の候補は、しおりの理由を引きずらない。
    #[test]
    fn bookmark_state_ends_at_return() {
        assert!(!bookmarked_at(true, &[(10, false)], 10));
        assert!(bookmarked_at(true, &[(10, false)], 9));
        assert!(bookmarked_at(false, &[(5, true), (10, false)], 7));
        assert!(!bookmarked_at(false, &[(5, true), (10, false)], 11));
        assert!(!bookmarked_at(false, &[], 11));
    }

    #[test]
    fn no_ask_blocks_are_deterministic_from_seed() {
        let on = ArbiterConfig {
            no_ask_enabled: true,
            ..ArbiterConfig::default()
        };
        let pattern = |seed| {
            (0..1440u32)
                .step_by(60)
                .map(|m| is_no_ask_block(&on, seed, DAY0, m))
                .collect::<Vec<_>>()
        };
        assert_eq!(pattern(7), pattern(7));
        let hits: usize = (0..50u64)
            .map(|s| pattern(s).iter().filter(|&&b| b).count())
            .sum();
        let rate = hits as f64 / (50.0 * 24.0);
        assert!(
            (0.1..0.3).contains(&rate),
            "割合 {rate} が設定 0.2 から大きく外れる"
        );
        // 同じ区画の中では変わらない
        assert_eq!(
            is_no_ask_block(&on, 7, DAY0, 61),
            is_no_ask_block(&on, 7, DAY0, 119)
        );
    }

    // --- ③ 日の終わりの問い ------------------------------------------------

    /// 日の問いだけを動かすための入力（無作為の候補は遠い）。
    fn day_input<'a>(now: u64, day: i64, minute: u32, presses: &'a [u64]) -> TickInput<'a> {
        TickInput {
            local_day: day,
            local_minute: minute,
            ..input(now, presses, &[])
        }
    }

    fn shows(acts: &[Action]) -> Vec<(i64, DayTrigger, bool)> {
        acts.iter()
            .filter_map(|a| match a {
                Action::ShowDayQuestion {
                    target_day,
                    trigger,
                    delayed,
                    ..
                } => Some((*target_day, *trigger, *delayed)),
                _ => None,
            })
            .collect()
    }

    fn cfg() -> ArbiterConfig {
        ArbiterConfig::default()
    }

    /// 出したままのカードを閉じる（駆動役の模擬）。
    fn close_current(dq: &mut DayQuestion, answered: bool) {
        if let Some((id, target)) = dq.showing {
            dq.on_closed(id, target, answered);
        }
    }

    /// 時間帯の中で途切れが閾値に達したら 1 回だけ出す。
    #[test]
    fn eod_fires_once_in_window_after_idle() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            far,
            &mut out,
        );
        assert!(shows(&out).is_empty());
        dq.tick(
            &cfg(),
            &day_input(T0 + 19 * MIN, DAY0, 1119, &[]),
            None,
            far,
            &mut out,
        );
        assert!(shows(&out).is_empty(), "閾値の前は出さない");
        dq.tick(
            &cfg(),
            &day_input(T0 + 20 * MIN, DAY0, 1120, &[]),
            None,
            far,
            &mut out,
        );
        assert_eq!(shows(&out), vec![(DAY0, DayTrigger::EveningIdle, false)]);
        out.clear();
        close_current(&mut dq, false);
        dq.tick(
            &cfg(),
            &day_input(T0 + 21 * MIN, DAY0, 1121, &[T0 + 21 * MIN]),
            None,
            far,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 45 * MIN, DAY0, 1145, &[]),
            None,
            far,
            &mut out,
        );
        assert!(shows(&out).is_empty(), "当日は 2 回目を出さない");
    }

    #[test]
    fn eod_not_outside_window() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 600, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 30 * MIN, DAY0, 630, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 60 * MIN, DAY0, 1380, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        assert!(shows(&out).is_empty());
    }

    #[test]
    fn eod_waits_for_random() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        let now = T0 + 20 * MIN;
        dq.tick(
            &cfg(),
            &day_input(now, DAY0, 1120, &[]),
            None,
            now + MIN,
            &mut out,
        );
        assert!(shows(&out).is_empty(), "次の無作為の候補が近ければ待つ");
        dq.tick(
            &cfg(),
            &day_input(now + 5 * MIN, DAY0, 1125, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        assert_eq!(shows(&out).len(), 1);
    }

    /// 翌日の最初の利用で前日を 1 回だけ尋ね、遅れた回答の印を付ける。
    #[test]
    fn pickup_asks_yesterday_once_with_delayed() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 700, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        let next = T0 + 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(next, DAY0 + 1, 500, &[next]),
            None,
            u64::MAX,
            &mut out,
        );
        assert_eq!(shows(&out), vec![(DAY0, DayTrigger::Pickup, true)]);
        out.clear();
        // 同じ日に再起動しても、もう尋ねない（状態ファイルの印）
        let state = dq.state().unwrap().clone();
        let mut dq2 = DayQuestion::new(state);
        let mut inp = day_input(next + MIN, DAY0 + 1, 501, &[]);
        inp.app_started = true;
        dq2.tick(&cfg(), &inp, None, u64::MAX, &mut out);
        assert!(shows(&out).is_empty());
    }

    /// カードが開いていて拾い直しを尋ねられなかった日は、閉じた後に尋ねる（黙って消さない）。
    #[test]
    fn pickup_deferred_while_card_open() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 700, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        let next = T0 + 24 * 3_600_000;
        let open = Some(OpenCard::Random);
        dq.tick(
            &cfg(),
            &day_input(next, DAY0 + 1, 500, &[next]),
            open,
            u64::MAX,
            &mut out,
        );
        assert!(shows(&out).is_empty(), "開いている間は尋ねない");
        dq.tick(
            &cfg(),
            &day_input(next + 30 * SEC, DAY0 + 1, 500, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        assert_eq!(shows(&out), vec![(DAY0, DayTrigger::Pickup, true)]);
    }

    /// 一時停止とスリープの時間は、日の問いの「押下の途切れ」に数えない。
    #[test]
    fn eod_idle_excludes_pause_and_sleep() {
        for resume_kind in ["pause", "sleep"] {
            let mut dq = DayQuestion::new(DayState::default());
            let mut out = Vec::new();
            // 16:59 に打っていて、時間帯の外で止め（予約なし）、18:00 に戻る
            dq.tick(
                &cfg(),
                &day_input(T0, DAY0, 1019, &[T0]),
                None,
                u64::MAX,
                &mut out,
            );
            let back = T0 + 61 * MIN;
            let mut inp = day_input(back, DAY0, 1080, &[]);
            if resume_kind == "pause" {
                inp.resumed = true;
            } else {
                inp.power_resumed = true;
            }
            dq.tick(&cfg(), &inp, None, u64::MAX, &mut out);
            assert!(shows(&out).is_empty(), "{resume_kind}: 戻った瞬間に出た");
            let later = back + 20 * MIN;
            dq.tick(
                &cfg(),
                &day_input(later, DAY0, 1100, &[]),
                None,
                u64::MAX,
                &mut out,
            );
            assert_eq!(
                shows(&out),
                vec![(DAY0, DayTrigger::EveningIdle, false)],
                "{resume_kind}: 戻ってから途切れが閾値に達したら出す"
            );
        }
    }

    /// ⚠️ 無作為の問いに伏せられた日の問いのカードも、日の切れ目で閉じる（Codex P2）。
    #[test]
    fn hidden_day_card_closes_at_day_end() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1300, &[T0]),
            None,
            far,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 20 * MIN, DAY0, 1320, &[]),
            None,
            far,
            &mut out,
        );
        assert_eq!(shows(&out).len(), 1);
        out.clear();
        // 無作為が出て、駆動役は日の問いを伏せたまま open_card = Random を渡す
        let open = Some(OpenCard::Random);
        dq.tick(
            &cfg(),
            &day_input(T0 + 21 * MIN, DAY0, 1321, &[]),
            open,
            far,
            &mut out,
        );
        assert!(out.is_empty(), "伏せている間にもう 1 枚出さない");
        let next = T0 + 8 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(next, DAY0 + 1, 300, &[]),
            open,
            far,
            &mut out,
        );
        assert_eq!(
            out,
            vec![Action::CloseDayQuestion {
                card_id: Some(1),
                target_day: DAY0,
                closed_by: DayClosedBy::DayEnd
            }]
        );
    }

    /// 再開の tick にカードが開いていても、閉じた後の tick で尋ねる（両者一致）。
    #[test]
    fn resume_with_card_open_asks_after_close() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            far,
            &mut out,
        );
        dq.on_pause(&cfg(), DAY0, 1101);
        let mut r = day_input(T0 + 5 * MIN, DAY0, 1105, &[]);
        r.resumed = true;
        dq.tick(&cfg(), &r, Some(OpenCard::Random), far, &mut out);
        assert!(shows(&out).is_empty(), "開いている間は尋ねない");
        dq.tick(
            &cfg(),
            &day_input(T0 + 6 * MIN, DAY0, 1106, &[]),
            None,
            far,
            &mut out,
        );
        assert_eq!(shows(&out), vec![(DAY0, DayTrigger::PauseResume, false)]);
    }

    /// 拾い直しの持ち越しを次の日の切れ目に持ち込まない（誰もいない切れ目に出さない・Claude MEDIUM）。
    #[test]
    fn pickup_pending_not_carried_across_day() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 700, &[T0]),
            None,
            far,
            &mut out,
        );
        let d1 = T0 + 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(d1, DAY0 + 1, 500, &[d1]),
            Some(OpenCard::Random),
            far,
            &mut out,
        );
        assert!(shows(&out).is_empty());
        // カードが夜を越し、次の日の切れ目の tick（押下なし）
        let d2 = d1 + 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(d2, DAY0 + 2, 240, &[]),
            None,
            far,
            &mut out,
        );
        assert!(
            shows(&out).is_empty(),
            "押下も起動も無い切れ目に出した: {out:?}"
        );
        // 次の利用で、前の日（DAY0 + 1）を尋ねる
        dq.tick(
            &cfg(),
            &day_input(d2 + MIN, DAY0 + 2, 241, &[d2 + MIN]),
            None,
            far,
            &mut out,
        );
        assert_eq!(shows(&out), vec![(DAY0 + 1, DayTrigger::Pickup, true)]);
    }

    #[test]
    fn pickup_skips_target_older_than_one_day() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 700, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        let later = T0 + 2 * 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(later, DAY0 + 2, 500, &[later]),
            None,
            u64::MAX,
            &mut out,
        );
        assert!(shows(&out).is_empty(), "2 日前は尋ねない");
    }

    #[test]
    fn no_more_than_two_asks_per_target_day() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            far,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 20 * MIN, DAY0, 1120, &[]),
            None,
            far,
            &mut out,
        );
        close_current(&mut dq, false);
        assert_eq!(
            dq.on_quit(&cfg(), DAY0, 1130, None),
            None,
            "当日はもう尋ねない"
        );
        let next = T0 + 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(next, DAY0 + 1, 500, &[next]),
            None,
            far,
            &mut out,
        );
        close_current(&mut dq, false);
        let n2 = next + 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(n2, DAY0 + 2, 500, &[n2]),
            None,
            far,
            &mut out,
        );
        let for_day0 = shows(&out).iter().filter(|(d, _, _)| *d == DAY0).count();
        assert_eq!(for_day0, 2);
    }

    /// 切れ目まで開いていたカードは `day_end` で閉じ、拾い直しの対象になる。
    #[test]
    fn day_end_closes_open_card_then_pickup() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1300, &[T0]),
            None,
            far,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 20 * MIN, DAY0, 1320, &[]),
            None,
            far,
            &mut out,
        );
        assert_eq!(shows(&out).len(), 1);
        out.clear();
        let open = Some(OpenCard::Day { target_day: DAY0 });
        let next = T0 + 8 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(next, DAY0 + 1, 300, &[next]),
            open,
            far,
            &mut out,
        );
        assert_eq!(
            out[0],
            Action::CloseDayQuestion {
                card_id: Some(1),
                target_day: DAY0,
                closed_by: DayClosedBy::DayEnd
            }
        );
        assert_eq!(shows(&out), vec![(DAY0, DayTrigger::Pickup, true)]);
        // ⚠️★★★ 駆動役が閉じた前のカード（番号 1）について on_closed を呼んでも、同じ日の
        //   出し直しのカード（番号 2）の覚えは残る（2 巡目 Claude HIGH）。
        dq.on_closed(1, DAY0, false);
        assert_eq!(dq.showing, Some((2, DAY0)));
        // その出し直しのカードが無作為に伏せられたまま次の切れ目を迎えても閉じる
        let mut out = Vec::new();
        let next2 = next + 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(next2, DAY0 + 2, 300, &[]),
            Some(OpenCard::Random),
            far,
            &mut out,
        );
        assert_eq!(
            out[0],
            Action::CloseDayQuestion {
                card_id: Some(2),
                target_day: DAY0,
                closed_by: DayClosedBy::DayEnd
            }
        );
    }

    /// 駆動役が「カードは無い」と言えば、閉じる通知を取りこぼした覚えを捨てて日の問いを止めない。
    #[test]
    fn stale_showing_is_dropped_when_driver_reports_no_card() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 700, &[T0]),
            None,
            far,
            &mut out,
        );
        // 前の日のカードを出したが、閉じる通知が来なかった
        let next = T0 + 24 * 3_600_000;
        dq.tick(
            &cfg(),
            &day_input(next, DAY0 + 1, 500, &[next]),
            None,
            far,
            &mut out,
        );
        assert_eq!(shows(&out).len(), 1);
        assert!(dq.showing.is_some());
        // 駆動役は「カードは無い」と言う → 覚えを捨てる（★ この行が捨てる処理を縛る）
        dq.tick(
            &cfg(),
            &day_input(next + SEC, DAY0 + 1, 500, &[]),
            None,
            far,
            &mut out,
        );
        assert!(dq.showing.is_none(), "覚えが残っている");
        // 次の日の切れ目で、取りこぼした覚えから閉じる指示を出さない
        let mut out_cut = Vec::new();
        let mut dq_cut = dq.clone();
        dq_cut.tick(
            &cfg(),
            &day_input(next + 24 * 3_600_000, DAY0 + 2, 300, &[]),
            None,
            far,
            &mut out_cut,
        );
        assert!(
            !out_cut
                .iter()
                .any(|a| matches!(a, Action::CloseDayQuestion { .. })),
            "{out_cut:?}"
        );
        // 夕方、当日の問いを出せる
        dq.tick(
            &cfg(),
            &day_input(
                next + 10 * 3_600_000,
                DAY0 + 1,
                1100,
                &[next + 10 * 3_600_000],
            ),
            None,
            far,
            &mut out,
        );
        let later = next + 10 * 3_600_000 + 20 * MIN;
        dq.tick(
            &cfg(),
            &day_input(later, DAY0 + 1, 1120, &[]),
            None,
            far,
            &mut out,
        );
        assert_eq!(
            shows(&out).last(),
            Some(&(DAY0 + 1, DayTrigger::EveningIdle, false))
        );
        // 対照: 伏せられている間（Random）は覚えを捨てない
        let mut dq2 = DayQuestion::new(DayState::default());
        let mut out2 = Vec::new();
        dq2.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            far,
            &mut out2,
        );
        dq2.tick(
            &cfg(),
            &day_input(T0 + 20 * MIN, DAY0, 1120, &[]),
            None,
            far,
            &mut out2,
        );
        dq2.tick(
            &cfg(),
            &day_input(T0 + 21 * MIN, DAY0, 1121, &[]),
            Some(OpenCard::Random),
            far,
            &mut out2,
        );
        assert!(dq2.showing.is_some());
    }

    /// 終了の補助も、駆動役が「カードは無い」と言えば取りこぼした覚えに止められない。
    #[test]
    fn on_quit_drops_stale_showing() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        // 前の日の覚えが取りこぼされて残っている
        dq.showing = Some((99, DAY0 - 1));
        assert!(
            dq.on_quit(&cfg(), DAY0, 1130, Some(OpenCard::Random))
                .is_none(),
            "開いていれば尋ねない"
        );
        let a = dq.on_quit(&cfg(), DAY0, 1130, None);
        assert!(
            matches!(
                a,
                Some(Action::ShowDayQuestion {
                    trigger: DayTrigger::Quit,
                    ..
                })
            ),
            "{a:?}"
        );
    }

    /// 再開の持ち越しは時間帯の中だけ（時間帯を出たら捨てる）。
    #[test]
    fn resume_pending_dropped_outside_window() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1370, &[T0]),
            None,
            far,
            &mut out,
        );
        dq.on_pause(&cfg(), DAY0, 1371);
        let mut r = day_input(T0 + 5 * MIN, DAY0, 1375, &[]);
        r.resumed = true;
        dq.tick(&cfg(), &r, Some(OpenCard::Random), far, &mut out);
        // カードが閉じたのは 23:10（時間帯の外）
        dq.tick(
            &cfg(),
            &day_input(T0 + 15 * MIN, DAY0, 1390, &[]),
            None,
            far,
            &mut out,
        );
        assert!(shows(&out).is_empty(), "時間帯の外で尋ねた: {out:?}");
    }

    /// 時間帯の中の一時停止は、同じ日の再開の直後に尋ねる。日をまたいだら尋ねない。
    #[test]
    fn pause_in_window_defers_to_resume_same_day() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        let far = u64::MAX;
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            far,
            &mut out,
        );
        dq.on_pause(&cfg(), DAY0, 1101);
        let mut p = day_input(T0 + MIN, DAY0, 1101, &[]);
        p.paused = true;
        dq.tick(&cfg(), &p, None, far, &mut out);
        assert!(shows(&out).is_empty(), "止めるのは即座・その間は出さない");
        let mut r = day_input(T0 + 5 * MIN, DAY0, 1105, &[]);
        r.resumed = true;
        dq.tick(&cfg(), &r, None, far, &mut out);
        assert_eq!(shows(&out), vec![(DAY0, DayTrigger::PauseResume, false)]);

        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1370, &[T0]),
            None,
            far,
            &mut out,
        );
        dq.on_pause(&cfg(), DAY0, 1371);
        let next = T0 + 8 * 3_600_000;
        let mut r = day_input(next, DAY0 + 1, 300, &[]);
        r.resumed = true;
        dq.tick(&cfg(), &r, None, far, &mut out);
        assert!(
            !shows(&out)
                .iter()
                .any(|(_, t, _)| *t == DayTrigger::PauseResume),
            "日をまたいだ再開では尋ねない"
        );
    }

    #[test]
    fn day_state_broken_disables_eod_this_run() {
        let mut dq = DayQuestion::disabled();
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 30 * MIN, DAY0, 1130, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        assert!(out.is_empty());
        assert_eq!(dq.on_quit(&cfg(), DAY0, 1130, None), None);
        assert!(dq.state().is_none());
    }

    /// 状態は serde で往復でき、再起動の後も「当日は尋ねた」を覚えている。古い日は刈られる。
    #[test]
    fn day_state_survives_restart() {
        let mut dq = DayQuestion::new(DayState::default());
        let mut out = Vec::new();
        dq.tick(
            &cfg(),
            &day_input(T0, DAY0, 1100, &[T0]),
            None,
            u64::MAX,
            &mut out,
        );
        dq.tick(
            &cfg(),
            &day_input(T0 + 20 * MIN, DAY0, 1120, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        let json = serde_json::to_string(dq.state().unwrap()).unwrap();
        let back: DayState = serde_json::from_str(&json).unwrap();
        assert_eq!(&back, dq.state().unwrap());
        let mut dq2 = DayQuestion::new(back);
        assert_eq!(
            dq2.on_quit(&cfg(), DAY0, 1125, None),
            None,
            "再起動の後も当日は尋ねない"
        );

        let mut old = DayState::default();
        old.days.insert(DAY0 - 30, DayRecord::default());
        let mut dq3 = DayQuestion::new(old);
        dq3.tick(
            &cfg(),
            &day_input(T0, DAY0, 600, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        dq3.tick(
            &cfg(),
            &day_input(T0 + 1, DAY0 + 1, 600, &[]),
            None,
            u64::MAX,
            &mut out,
        );
        assert!(!dq3.state().unwrap().days.contains_key(&(DAY0 - 30)));
    }

    /// 日の切れ目の列は現地の日の番号で決まる（JST と UTC で同じ時刻でも日が違えば別の日として扱う）。
    /// ★ 時差の変換そのもの（`eh3::local_day`）は駆動役の検査に置く（本タスクの判断 4）。
    #[test]
    fn day_boundaries_follow_local_day_not_wall_time() {
        // 同じ UTC の時刻でも、JST では翌日・UTC では当日になるような 2 つの列
        let at = T0;
        for (today, tomorrow) in [(DAY0, DAY0 + 1), (DAY0 + 5, DAY0 + 6)] {
            let mut dq = DayQuestion::new(DayState::default());
            let mut out = Vec::new();
            dq.tick(
                &cfg(),
                &day_input(at, today, 700, &[at]),
                None,
                u64::MAX,
                &mut out,
            );
            dq.tick(
                &cfg(),
                &day_input(at + SEC, tomorrow, 701, &[at + SEC]),
                None,
                u64::MAX,
                &mut out,
            );
            assert_eq!(shows(&out), vec![(today, DayTrigger::Pickup, true)]);
        }
    }

    #[test]
    fn enum_strings_round_trip() {
        for r in SuppressReason::ALL {
            assert_eq!(SuppressReason::parse(r.as_str()), Some(r));
        }
        for t in DayTrigger::ALL {
            assert_eq!(DayTrigger::parse(t.as_str()), Some(t));
        }
        for c in DayClosedBy::ALL {
            assert_eq!(DayClosedBy::parse(c.as_str()), Some(c));
        }
        assert_eq!(SuppressReason::parse("thin"), None);
    }

    // --- 3 つの腕（ADR-060 D2） ------------------------------------------

    /// くじは種・層・機会の時刻だけで決まり、1/3 ずつに近い。
    #[test]
    fn arm_draw_is_deterministic_and_about_one_third_each() {
        let cfg = ArbiterConfig::default();
        let n = 30_000u64;
        let mut counts = [0usize; 3];
        for i in 0..n {
            let ts = T0 + i * 7_919;
            let a = draw_arm(&cfg, 42, Stratum::Random, ts);
            assert_eq!(a, draw_arm(&cfg, 42, Stratum::Random, ts));
            counts[Arm::ALL.iter().position(|&x| x == a).unwrap()] += 1;
        }
        for c in counts {
            let p = c as f64 / n as f64;
            assert!((p - 1.0 / 3.0).abs() < 0.015, "{counts:?}");
        }
        // 種と層で変わる（同じ時刻でも列が別）
        let col = |seed: u64, st: Stratum| -> Vec<Arm> {
            (0..64)
                .map(|i| draw_arm(&cfg, seed, st, T0 + i * MIN))
                .collect()
        };
        assert_ne!(col(1, Stratum::Random), col(2, Stratum::Random));
        assert_ne!(col(1, Stratum::Random), col(1, Stratum::Resumption));
        // 確率を変えれば比率も変わる（設定を読んでいる）
        let only_none = ArbiterConfig {
            arm_p_ask: 0.0,
            arm_p_invite: 0.0,
            arm_p_none: 1.0,
            ..cfg
        };
        assert!((0..100).all(|i| draw_arm(&only_none, 9, Stratum::Random, T0 + i) == Arm::None));
    }

    /// ★ どの腕も空けと上限に数える: 開いているカードを同じに渡せば、腕のある版と無い版で
    /// 候補・発火・抑制の理由の列が等しい（腕で次の機会の時刻が変わらない）。
    #[test]
    fn every_arm_counts_toward_gap_and_cap() {
        for seed in [3u64, 11, 77] {
            let (presses, focus) = workload(6 * 3_600_000);
            let run = |cfg: ArbiterConfig| {
                let mut arb = new_arb(seed, cfg);
                let (mut pi, mut fi) = (0, 0);
                let mut out = Vec::new();
                let mut now = T0;
                while now < T0 + 6 * 3_600_000 {
                    now += SEC;
                    let ps = pi;
                    while pi < presses.len() && presses[pi] <= now {
                        pi += 1;
                    }
                    let fs = fi;
                    while fi < focus.len() && focus[fi] <= now {
                        fi += 1;
                    }
                    for a in arb.tick(&input(now, &presses[ps..pi], &focus[fs..fi])) {
                        out.push(match a {
                            Action::FireProbe {
                                stratum,
                                scheduled_ts,
                                arm,
                            } => (stratum, scheduled_ts, None, arm.map(|d| d.arm)),
                            Action::Suppress {
                                stratum,
                                candidate_ts,
                                reason,
                            } => (stratum, candidate_ts, Some(reason), None),
                            _ => continue,
                        });
                    }
                }
                out
            };
            let with = run(ArbiterConfig::default());
            let without = run(ArbiterConfig::default().without_arms());
            let strip = |v: &[(Stratum, u64, Option<SuppressReason>, Option<Arm>)]| {
                v.iter().map(|x| (x.0, x.1, x.2)).collect::<Vec<_>>()
            };
            assert_eq!(strip(&with), strip(&without), "seed={seed}");
            // 腕のある版は発火のすべてに腕があり、3 つの腕がどれも出る。無い版には腕が無い
            let fires: Vec<Arm> = with
                .iter()
                .filter(|x| x.2.is_none())
                .map(|x| x.3.expect("発火に腕が無い"))
                .collect();
            assert!(fires.len() >= 12, "seed={seed}: {}", fires.len());
            for arm in Arm::ALL {
                assert!(fires.contains(&arm), "seed={seed}: {arm:?} が出ない");
            }
            assert!(without.iter().all(|x| x.3.is_none()));
            // 層化にも腕が当たる（判断 33）
            assert!(
                with.iter()
                    .any(|x| x.0 != Stratum::Random && x.2.is_none() && x.3.is_some()),
                "seed={seed}: 層化の発火が無い"
            );
        }
    }

    /// 最初の候補の腕が `want` になる種を探す（候補の前に 1 秒の押下を置く）。
    fn seed_with_first_arm(want: Arm) -> (u64, u64) {
        (1u64..500)
            .find_map(|seed| {
                let arb = new_arb(seed, ArbiterConfig::default());
                let c = arb.frame().next_candidate_ms();
                (c > T0 + 2 * MIN && draw_arm(arb.config(), seed, Stratum::Random, c) == want)
                    .then_some((seed, c))
            })
            .expect("種が見つからない")
    }

    /// (a) 問う だけがカードを開いて層化のカードを差し替える。(b)・(c) は開いているカードを変えない。
    #[test]
    fn only_ask_opens_a_card_and_supersedes() {
        for want in Arm::ALL {
            let (seed, c) = seed_with_first_arm(want);
            let mut arb = new_arb(seed, ArbiterConfig::default());
            let presses = [c - 3 * SEC];
            let focus = [c - 10 * SEC];
            let mut inp = input(c, &presses, &focus);
            inp.open_card = Some(OpenCard::Strat);
            let acts = arb.tick(&inp);
            let fire = acts
                .iter()
                .find_map(|a| match a {
                    Action::FireProbe { arm, .. } => Some(arm.expect("腕")),
                    _ => None,
                })
                .expect("発火");
            assert_eq!(fire.arm, want);
            // 区切りか最中かの生の量（候補より前の最後の押下・遷移から）
            assert_eq!(fire.since_press_ms, Some(3 * SEC));
            assert_eq!(fire.since_focus_ms, Some(10 * SEC));
            assert_eq!(
                acts.contains(&Action::SupersedeOpenStrat),
                want == Arm::Ask,
                "{want:?}: {acts:?}"
            );
        }
    }

    /// 経過の量は候補より厳密に前の時刻だけを見て、頭打ちで止まる。無ければ `None`。
    #[test]
    fn since_values_look_strictly_before_and_are_capped() {
        assert_eq!(since_before(100, &[100, 40], Some(10)), Some(60));
        assert_eq!(since_before(100, &[100], Some(10)), Some(90));
        assert_eq!(since_before(100, &[100], None), None);
        assert_eq!(since_before(100, &[], Some(100)), None);
        let t = T0 + 3_600_000;
        assert_eq!(since_before(t, &[], Some(T0)), Some(SINCE_CAP_MS));
    }

    /// 経過の量は、一時停止の再開・スリープからの復帰より前の押下・遷移を見ない（/cross-review の Claude MEDIUM）。
    #[test]
    fn since_values_do_not_reach_across_a_resume() {
        let (seed, c) = seed_with_first_arm(Arm::None);
        let mut arb = new_arb(seed, ArbiterConfig::default());
        // 候補のずっと前に押下と遷移があり、候補の 40 秒前に再開した
        let early = [T0 + SEC];
        arb.tick(&input(T0 + 2 * SEC, &early, &early));
        let mut inp = input(c - 40 * SEC, &[], &[]);
        inp.resumed = true;
        arb.tick(&inp);
        let presses = [c - 5 * SEC];
        let acts = arb.tick(&input(c, &presses, &[]));
        let draw = acts
            .iter()
            .find_map(|a| match a {
                Action::FireProbe { arm, .. } => *arm,
                _ => None,
            })
            .expect("発火");
        assert_eq!(draw.since_press_ms, Some(5 * SEC));
        assert_eq!(draw.since_focus_ms, None, "再開の前の遷移を見た");
    }

    /// ★ くじは推定器の欄を読まない（本文の検査が同じファイルにくじがあることを前提にしている）。
    #[test]
    fn arm_draw_lives_in_this_file() {
        let src = include_str!("probe_arbiter.rs");
        let body = src.split("#[cfg(test)]").next().unwrap();
        assert!(body.contains("pub fn draw_arm("));
    }

    /// 機会ごとの (層, 時刻, 抑止の理由, 腕) の列（発火と抑止だけ）。
    fn decisions(
        actions: &[(u64, Action)],
    ) -> Vec<(Stratum, u64, Option<SuppressReason>, Option<Arm>)> {
        actions
            .iter()
            .filter_map(|(_, a)| match *a {
                Action::FireProbe {
                    stratum,
                    scheduled_ts,
                    arm,
                } => Some((stratum, scheduled_ts, None, arm.map(|d| d.arm))),
                Action::Suppress {
                    stratum,
                    candidate_ts,
                    reason,
                } => Some((stratum, candidate_ts, Some(reason), None)),
                _ => None,
            })
            .collect()
    }

    /// 腕の鍵だけを差し替える口（S1-K5 の無作為化検定・本タスクの道具 1）:
    /// 候補の時刻・抑止の列は同じで、腕の列だけが変わる。同じ値を渡せば今と同じ。
    #[test]
    fn arm_seed_changes_only_the_arms() {
        for seed in [3u64, 11, 77] {
            let horizon = 8 * 3_600_000;
            let base = decisions(&simulate(
                &mut new_arb(seed, ArbiterConfig::default()),
                horizon,
                SEC,
            ));
            let same = decisions(&simulate(
                &mut new_arb(seed, ArbiterConfig::default()).with_arm_seed(seed),
                horizon,
                SEC,
            ));
            assert_eq!(base, same, "seed={seed}: 同じ鍵で変わった");
            let other = decisions(&simulate(
                &mut new_arb(seed, ArbiterConfig::default()).with_arm_seed(seed ^ 0xDEAD_BEEF),
                horizon,
                SEC,
            ));
            let strip = |v: &[(Stratum, u64, Option<SuppressReason>, Option<Arm>)]| {
                v.iter().map(|x| (x.0, x.1, x.2)).collect::<Vec<_>>()
            };
            assert_eq!(
                strip(&base),
                strip(&other),
                "seed={seed}: 候補か抑止が動いた"
            );
            let arms = |v: &[(Stratum, u64, Option<SuppressReason>, Option<Arm>)]| {
                v.iter().filter_map(|x| x.3).collect::<Vec<_>>()
            };
            assert!(arms(&base).len() >= 12, "seed={seed}");
            assert_ne!(arms(&base), arms(&other), "seed={seed}: 腕が変わらない");
        }
        // 鍵は枠の種（候補の時刻）を変えない
        let a = new_arb(5, ArbiterConfig::default());
        let b = new_arb(5, ArbiterConfig::default()).with_arm_seed(99);
        assert_eq!(a.frame().next_candidate_ms(), b.frame().next_candidate_ms());
        assert_eq!(b.frame_seed(), 5);
    }

    /// 腕の無い版の行（`s1-arbiter-1`）を読むための設定は、腕の欄だけを外す。
    #[test]
    fn without_arms_only_turns_off_arms() {
        let a = ArbiterConfig::default();
        let b = a.without_arms();
        assert!(a.arms_enabled && !b.arms_enabled);
        assert_eq!(
            format!(
                "{:?}",
                ArbiterConfig {
                    arms_enabled: true,
                    ..b
                }
            ),
            format!("{a:?}")
        );
        assert!(
            a.invite_window_ms < a.random.gap_min_ms,
            "誘いの窓は空けより短く"
        );
    }
}
