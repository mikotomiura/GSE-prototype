//! 段 1 の駆動役の純粋な部分（カードの状態と、調停器の `Action` から出来事 `Effect` への写し）。
//!
//! ★ Tauri・logger・OS API・IO を持たない。`lib.rs` の駆動スレッドとコマンドが、
//!   ここが返す [`Effect`] を行（`LogEntry`）と画面（emit）と状態ファイルに変える。
//!   行の組み立てを `lib.rs` に残すのは、`capabilities` の送出元の検査と O1 の配布の門
//!   （`scripts/check-o1-release-readiness.sh`）が `lib.rs` を見るため（本タスクの decisions 判断 4）。
//!
//! 設計の一次は `.steering/20261107-gse-m5-s1-driver-ui/design.md`（v2 を土台にしたハイブリッド）。
//!
//! ## カードの真実は backend が持つ
//!
//! 画面に出すカードは [`S1Driver::visible_card`] で決まり、調停器に渡す `open_card` は
//! [`S1Driver::open_card_for_arbiter`] で決まる。2 つは同じ状態（プローブのカード・日の問いのカード）から
//! 導くので、無作為の問いが出たとき日の問いを伏せ、無作為が閉じたら出し直す（引き継ぎ §2 の 8）は、
//! 別の経路を書かずに成り立つ。画面は伏せていることを知らない。
//!
//! ## 時刻を 2 秒遅らせる（[`S1_TICK_LAG_MS`]）
//!
//! 押下とフォーカスの遷移は別のスレッドから遅れて届く。壁時計のまま判定すると、候補の直前の押下が
//! まだ届いていない tick ができ、記録の `key` 行から同じ調停器を回す再生（3 本目の `gse-replay --probes`）と
//! 結果が割れる。調停器には壁時計から 2 秒引いた時刻を渡し、その時刻までの入力だけを渡す。

use serde::Serialize;

use crate::analysis::probe_arbiter::{
    bookmarked_at, Action, Arbiter, ArbiterConfig, Arm, ArmDraw, DayClosedBy, DayQuestion,
    DayState, DayTrigger, OpenCard, Stratum, SuppressReason, TickInput,
};

/// 調停器に渡す時刻の遅れ（壁時計 − この値）。★ その時刻までの押下が届き切ってから判定する。
pub const S1_TICK_LAG_MS: u64 = 2_000;

/// 問いのカード（無作為・層化）を答えられないまま開いておく長さ。超えたら `expired` の行を書いて下ろす
/// （★ 事前登録 S1-A4 の遅れの上限 10 分とそろえる・`.steering/20261209-s1-open-card-expiry-and-config-gate/`
/// 判断 1）。⚠️ 期限が無いと、気づかれないカードが次の無作為の問いを `card_open` で何時間も止める
/// （2026-11-29 に約 22 時間・`.steering/20261117-stage1-self-run1/decisions.md` 判断 8）。
pub const S1_PROBE_CARD_EXPIRE_MS: u64 = 600_000;

/// トレイの終了の補助で、日の問いの答えを待つ長さ（計画の判断 10）。
pub const EOD_QUIT_WAIT_MS: u64 = 60_000;

/// tick の壁時計の間隔がこれ以上空いたら、スリープからの復帰とみなす（電源の通知の予備・肖像と同じ値）。
pub const GAP_AS_POWER_RESUME_MS: u64 = 30_000;

/// 待ち行列に溜める入力の上限（駆動スレッドが止まっていても膨らみ続けないように）。
const MAX_PENDING: usize = 4096;

/// 現地の日（4:00 区切り）と暦の分を、同じ瞬間から求める（`TickInput::local_day`・`local_minute`）。
///
/// ★ `analysis::probe_arbiter::local_at` の前提（同じ `now_ms` から求めた日と分）を、ここで 1 か所に閉じる。
pub fn local_clock(now_ms: u64, utc_offset_secs: i32) -> (i64, u32) {
    (
        crate::eh3::local_day(now_ms, utc_offset_secs),
        crate::eh3::local_minute_of_day(now_ms, utc_offset_secs),
    )
}

/// 開いているプローブのカード（1 枚まで）。
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct ProbeCard {
    pub probe_id: String,
    pub stratum: Stratum,
    pub scheduled_ts: u64,
    pub window_start_ms: u64,
    pub window_end_ms: u64,
    /// 研究者の画面の確かめ用に出したカード（`debug_show_probe`）。★ 行に `"debug":true` を付ける（3 本目の判断 3）。
    pub debug: bool,
    /// カードを出した時刻（壁時計）。★ 回答の遅れ（`latency_ms`）の起点（ADR-057 D4）。
    pub shown_ts: u64,
}

/// 開いている日の問いのカード（1 枚まで）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct DayCard {
    pub card_id: u64,
    pub target_day: i64,
    pub trigger: DayTrigger,
    pub delayed: bool,
    pub in_window: bool,
    /// 最初に出した時刻（壁時計）。
    pub shown_ts: u64,
    /// トレイの終了の補助で出したか（ボタンが「答えて終了／答えずに終了」になる）。
    pub quit_flow: bool,
    /// 研究者の画面の確かめ用に出したカード（調停器の覚えの外）。★ 閉じても日の問いの状態を変えない。
    pub debug: bool,
    /// 対象の日にしおりを挟んでいて、「戻る時の感じ」を 2 つ目に尋ねるか（ADR-060 D8・配る前の条件 17）。
    pub ask_return: bool,
}

/// 誘い（腕 b）を開いた・閉じた契機（`probe_invite.by`）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum InviteBy {
    /// くじで (b) が出て開いた（開く行だけ）。
    Arm,
    /// 誘いの窓の時間が来た。
    Window,
    /// 本人がしおりを挟んだ。
    Bookmark,
    /// 一時停止を押した。
    Pause,
    /// 終了の直前。
    Quit,
    /// 同意を取り消した（★ 行は同意の門で落ちる。画面の信号だけ閉じる）。
    Revoke,
    /// 開いている間に次の機会の (a)・(b) が来た（層化の誘いの窓の中の無作為の機会）。
    Replaced,
    /// 開こうとした時に既にしおりを挟んでいた（開いた時刻にすぐ閉じる・長さ 0）。
    AlreadyBookmarked,
}

impl InviteBy {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Arm => "arm",
            Self::Window => "window",
            Self::Bookmark => "bookmark",
            Self::Pause => "pause",
            Self::Quit => "quit",
            Self::Revoke => "revoke",
            Self::Replaced => "replaced",
            Self::AlreadyBookmarked => "already_bookmarked",
        }
    }

    pub const ALL: [Self; 8] = [
        Self::Arm,
        Self::Window,
        Self::Bookmark,
        Self::Pause,
        Self::Quit,
        Self::Revoke,
        Self::Replaced,
        Self::AlreadyBookmarked,
    ];
}

/// 開いている誘い（腕 b・ADR-060 D2）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct InviteOpen {
    /// 機会の時刻（`probe_arm.scheduled_ts` と結ぶ）。
    pub scheduled_ts: u64,
    /// 開いた壁時計。
    pub opened_ms: u64,
    /// 閉じる壁時計（開いた時刻 + 誘いの窓）。
    pub until_ms: u64,
}

/// `probe_arm` 行の中身（`lib.rs` が `logger::ProbeArmRow` に写す）。
#[derive(Debug, Clone, PartialEq)]
pub struct ArmRowData {
    pub t: u64,
    pub scheduled_ts: u64,
    pub stratum: Stratum,
    pub draw: ArmDraw,
    pub p_ask: f64,
    pub p_invite: f64,
    pub p_none: f64,
    /// (a) 問う のときのカードの `probe_id`（他の腕は `None`）。
    pub probe_id: Option<String>,
}

/// 画面の確かめ用のカードの番号の帯（★ 2^53 未満にする: 画面の JavaScript の数で丸められないように。
/// 調停器の通し番号は 1 から数えるので重ならない）。
const DEBUG_CARD_ID_BASE: u64 = 1 << 52;

/// 画面に送るカードの状態（全体）。★ `stratum`・対象の日・契機は本人に見せない。
#[derive(Debug, Clone, PartialEq, Eq, Serialize)]
#[serde(tag = "kind", rename_all = "snake_case")]
pub enum S1CardView {
    None,
    Probe {
        probe_id: String,
        window_start_ms: u64,
        window_end_ms: u64,
    },
    Day {
        card_id: u64,
        /// 翌日の拾い直し（文を「昨日の作業に」にする）。
        delayed: bool,
        quit_flow: bool,
        /// 2 つ目の問い（戻る時の感じ）を出すか。
        ask_return: bool,
    },
    /// 鏡の本人の課題（ADR-060 D6）。★ 条件・正誤・今の面の側は送らない（`mirror-task-state` も同じ）。
    Mirror {
        session: u64,
    },
}

/// 日の問いのカードが閉じた後に、鏡の課題を出すか（`.steering/20261202-stage1-mirror/` 判断 9）。
///
/// 本人が答えた・閉じたときだけ。終了の補助の流れ・研究者の確かめ用のカード・日の切れ目まで開いていたときは出さない。
pub fn mirror_due_after_day_close(card: &DayCard, closed_by: DayClosedBy) -> bool {
    !card.quit_flow
        && !card.debug
        && matches!(closed_by, DayClosedBy::Answer | DayClosedBy::Dismiss)
}

/// `day_question` 行の中身（`lib.rs` が `logger::DayQuestionRow` に写す）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct DayRowData {
    pub t: u64,
    pub shown_ts: u64,
    pub in_eod_window: bool,
    pub target_day: i64,
    pub trigger: DayTrigger,
    pub delayed: bool,
    pub answered: bool,
    pub closed_by: DayClosedBy,
    pub motivation: Option<u8>,
    /// 2 つ目の問い（戻る時の感じ）を出したか。
    pub return_asked: bool,
    /// 戻る時の感じ（1..5）。出して答えたときだけ。★ 2 つ目だけ答えないときは `answered` かつ `None`。
    pub return_feel: Option<u8>,
    pub latency_ms: Option<u64>,
    pub duration_ms: Option<u64>,
    /// 研究者の画面の確かめ用のカードの行（★ 行に `"debug":true` を付ける・3 本目の判断 3）。
    pub debug: bool,
}

/// 問いのカードを答えのないまま閉じた理由（`realtime_label.skip_reason` の、駆動役だけが書く値）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Unanswered {
    /// 層化のカードを無作為に差し替えた（`superseded`）。
    Superseded,
    /// 期限（[`S1_PROBE_CARD_EXPIRE_MS`]）を過ぎた（`expired`）。
    Expired,
    /// 終了か一時停止で下ろした（`ended`）。★ 同意の取り消しでは書かない（ADR-057 D3）。
    Ended,
}

/// 駆動役が起こす出来事。`lib.rs` が実行する。
#[derive(Debug, Clone)]
pub enum Effect {
    /// `probe_frame` 行（★ `t = anchor_ms`・本タスクの判断 1）。
    Frame {
        anchor_ms: u64,
        frame_seed: u64,
        config: ArbiterConfig,
    },
    /// `probe_suppressed` 行。
    Suppressed {
        t: u64,
        candidate_ts: u64,
        stratum: Stratum,
        reason: SuppressReason,
    },
    /// `probe_arm` 行（腕のくじ・ADR-060 D2）。
    Arm(ArmRowData),
    /// `probe_invite` 行（誘いを開いた・閉じた）。
    Invite {
        t: u64,
        on: bool,
        scheduled_ts: u64,
        by: InviteBy,
    },
    /// 誘いの開閉が変わった（`s1_invite_state` を emit する・タブへの信号の口）。
    InviteChanged,
    /// `probe_assignment` 行。
    Assigned {
        probe_id: String,
        scheduled_ts: u64,
        session_elapsed_ms: u64,
        stratum: Stratum,
        /// 研究者の画面の確かめ用のカード（3 本目の判断 3）。
        debug: bool,
    },
    /// 問いのカードを答えのないまま閉じた（`realtime_label`・`activity_label` を `by` の理由で 2 行）。
    Unanswered {
        t: u64,
        card: ProbeCard,
        by: Unanswered,
    },
    /// `day_question` 行。
    DayRow(DayRowData),
    /// 画面のカードが変わった（`s1_card_state` を emit する）。
    CardChanged,
    /// 日の問いの状態ファイルを書く。
    SaveDayState(DayState),
}

/// 1 tick の外からの事実（`lib.rs` の駆動スレッドが Atomic と時計から集める）。
#[derive(Debug, Clone, Copy)]
pub struct TickEnv {
    pub wall_ms: u64,
    pub utc_offset_secs: i32,
    pub paused: bool,
    /// `recording::pause_epoch()`（1 秒の中の止めて再開を取りこぼさない）。
    pub pause_epoch: u64,
    /// 電源の復帰の通知の世代。
    pub power_gen: u64,
}

/// 段 1 の駆動役の状態。
#[derive(Debug)]
pub struct S1Driver {
    arbiter: Option<Arbiter>,
    /// 調停器が無い間（同意の前・取り消しの後）の日の問いの状態機械。
    parked_day: Option<DayQuestion>,
    /// 最後に枠を作った世代（`S1_FRAME_GEN`）。
    frame_gen: Option<u64>,
    probe: Option<ProbeCard>,
    day: Option<DayCard>,
    /// 開いている鏡の課題（通し番号）。★ 課題の中身は `lib.rs` が持つ（ここはカードの順だけ）。
    mirror: Option<u64>,
    /// 開いている誘い（腕 b）。
    invite: Option<InviteOpen>,
    presses: Vec<u64>,
    focus: Vec<u64>,
    /// まだ調停器に渡していないしおりの切り替え（時刻・挟んだなら true・ADR-059）。
    bookmark: Vec<(u64, bool)>,
    /// 調停器に渡し終えた切り替えまでのしおりの状態（★ 枠を作り直しても消さない）。
    bookmarked: bool,
    /// この走行で最初の tick を調停器に知らせたか。
    started: bool,
    last_paused: bool,
    last_pause_epoch: u64,
    last_power_gen: u64,
    last_wall_ms: Option<u64>,
    /// 止める側のコマンドが先に伏せを済ませた（tick で二重に `on_pause` を呼ばない）。
    pause_handled: bool,
    /// 最後に保存した日の問いの状態。
    saved: Option<DayState>,
}

impl S1Driver {
    /// `day` は状態ファイルから作った日の問い（壊れていれば `DayQuestion::disabled()`）。
    pub fn new(day: DayQuestion, env: &TickEnv) -> Self {
        let saved = day.state().cloned();
        Self {
            arbiter: None,
            parked_day: Some(day),
            frame_gen: None,
            probe: None,
            day: None,
            mirror: None,
            invite: None,
            presses: Vec::new(),
            focus: Vec::new(),
            bookmark: Vec::new(),
            bookmarked: false,
            started: false,
            last_paused: env.paused,
            last_pause_epoch: env.pause_epoch,
            last_power_gen: env.power_gen,
            last_wall_ms: None,
            pause_handled: env.paused,
            saved,
        }
    }

    /// 調停器があるか（枠を作った後で、取り消していない）。
    pub fn is_active(&self) -> bool {
        self.arbiter.is_some()
    }

    /// 最後に枠を作った世代。
    pub fn frame_gen(&self) -> Option<u64> {
        self.frame_gen
    }

    fn day_question_mut(&mut self) -> Option<&mut DayQuestion> {
        match self.arbiter.as_mut() {
            Some(a) => Some(a.day_question_mut()),
            None => self.parked_day.as_mut(),
        }
    }

    fn day_question(&self) -> Option<&DayQuestion> {
        match self.arbiter.as_ref() {
            Some(a) => Some(a.day_question()),
            None => self.parked_day.as_ref(),
        }
    }

    /// 枠を作る（作り直す）。日の問いの状態は引き継ぐ（`Arbiter::into_day_question`）。
    pub fn start_frame(
        &mut self,
        gen: u64,
        anchor_ms: u64,
        frame_seed: u64,
        config: ArbiterConfig,
    ) -> Vec<Effect> {
        let day = match self.arbiter.take() {
            Some(a) => a.into_day_question(),
            None => self.parked_day.take().unwrap_or_else(DayQuestion::disabled),
        };
        let arbiter = Arbiter::new(config, frame_seed, anchor_ms, day);
        let effect = Effect::Frame {
            anchor_ms,
            frame_seed: arbiter.frame_seed(),
            config,
        };
        self.arbiter = Some(arbiter);
        self.frame_gen = Some(gen);
        // ★ 新しい枠の起点より前の入力は渡さない（起点の前の押下で候補を判定しない）
        self.presses.retain(|&t| t >= anchor_ms);
        self.focus.retain(|&t| t >= anchor_ms);
        vec![effect]
    }

    /// 押下（特徴量に流れるキーの押下・一時停止の外）を受ける。
    pub fn push_press(&mut self, t_ms: u64) {
        if self.presses.len() < MAX_PENDING {
            self.presses.push(t_ms);
        }
    }

    /// しおりの切り替え（`shiori` の行と同じ時刻）を受ける。★ 状態を決めるので上限で捨てない
    /// （人の操作なので数は小さい）。
    pub fn push_bookmark(&mut self, t_ms: u64, on: bool) {
        self.bookmark.push((t_ms, on));
    }

    /// 自分の窓へ移る・戻る遷移を除いたフォーカスの遷移を受ける。
    pub fn push_focus(&mut self, t_ms: u64) {
        if self.focus.len() < MAX_PENDING {
            self.focus.push(t_ms);
        }
    }

    /// いま開いている誘い（腕 b）。
    pub fn invite(&self) -> Option<InviteOpen> {
        self.invite
    }

    /// 止める・終えるときに誘いを閉じる。★ まだ調停器に渡していない `wall` までの挟みと窓の終わりを先に見る
    /// （挟んでから 2 秒以内に止めても「挟んだ」を落とさない・/cross-review 2 巡目の Claude LOW）。
    fn close_invite_for_stop(&mut self, wall: u64, by: InviteBy) -> Vec<Effect> {
        let mut pending: Vec<(u64, bool)> = self
            .bookmark
            .iter()
            .copied()
            .filter(|&(t, _)| t <= wall)
            .collect();
        pending.sort_by_key(|&(t, _)| t);
        let now = wall.saturating_sub(S1_TICK_LAG_MS);
        let mut out = self.invite_tick(&pending, now);
        out.extend(self.close_invite(now, by));
        out
    }

    /// 開いている誘いを閉じる（行と信号）。開いていなければ何もしない。
    fn close_invite(&mut self, t: u64, by: InviteBy) -> Vec<Effect> {
        match self.invite.take() {
            Some(inv) => vec![
                Effect::Invite {
                    t: t.max(inv.opened_ms),
                    on: false,
                    scheduled_ts: inv.scheduled_ts,
                    by,
                },
                Effect::InviteChanged,
            ],
            None => Vec::new(),
        }
    }

    /// 開いている誘いを、窓の中で挟んだ（挟んだ時刻で）・窓の時間が来た（窓の終わりの時刻で）ときに閉じる。
    ///
    /// ★ 時刻はすべて調停器の時計（壁時計 − [`S1_TICK_LAG_MS`]）で比べる。しおりの切り替えもこの時計で
    ///   取り出すので、`now` が窓の終わりを越えた tick では窓の中の切り替えはすべて届いている。
    ///   窓の外（開く前・終わった後）の切り替えでは閉じない（/cross-review の両者一致）。
    fn invite_tick(&mut self, toggles: &[(u64, bool)], now: u64) -> Vec<Effect> {
        let Some(inv) = self.invite else {
            return Vec::new();
        };
        if let Some(&(t, _)) = toggles
            .iter()
            .find(|&&(t, on)| on && t >= inv.opened_ms && t <= inv.until_ms)
        {
            return self.close_invite(t, InviteBy::Bookmark);
        }
        if now >= inv.until_ms {
            return self.close_invite(inv.until_ms, InviteBy::Window);
        }
        Vec::new()
    }

    /// 調停器に渡す、いま開いているカード。★ プローブが出ていれば日の問いを伏せていても `Random`/`Strat`。
    pub fn open_card_for_arbiter(&self) -> Option<OpenCard> {
        match (&self.probe, &self.day) {
            (Some(p), _) => Some(if p.stratum == Stratum::Random {
                OpenCard::Random
            } else {
                OpenCard::Strat
            }),
            (None, Some(d)) => Some(OpenCard::Day {
                target_day: d.target_day,
            }),
            (None, None) => None,
        }
    }

    /// 画面に出すカード。★ 一時停止の間は何も出さない。プローブがあれば日の問いは伏せる。
    pub fn visible_card(&self, paused: bool) -> S1CardView {
        if paused {
            return S1CardView::None;
        }
        match (&self.probe, &self.day) {
            (Some(p), _) => S1CardView::Probe {
                probe_id: p.probe_id.clone(),
                window_start_ms: p.window_start_ms,
                window_end_ms: p.window_end_ms,
            },
            (None, Some(d)) => S1CardView::Day {
                card_id: d.card_id,
                delayed: d.delayed,
                quit_flow: d.quit_flow,
                ask_return: d.ask_return,
            },
            (None, None) => match self.mirror {
                Some(session) => S1CardView::Mirror { session },
                None => S1CardView::None,
            },
        }
    }

    /// 鏡の課題のカードを開く（★ 同意の後だけ・既に開いていれば何もしない）。
    pub fn open_mirror(&mut self, session: u64) -> Vec<Effect> {
        if self.mirror.is_some() || !self.is_active() {
            return Vec::new();
        }
        self.mirror = Some(session);
        vec![Effect::CardChanged]
    }

    /// 開いている鏡の課題の通し番号（伏せられていても返す）。
    pub fn mirror_session(&self) -> Option<u64> {
        self.mirror
    }

    /// 鏡の課題のカードを閉じる（その通し番号のときだけ）。
    pub fn close_mirror(&mut self, session: u64) -> Vec<Effect> {
        if self.mirror == Some(session) {
            self.mirror = None;
            vec![Effect::CardChanged]
        } else {
            Vec::new()
        }
    }

    /// 1 秒に 1 回。`new_probe_id` は entropy から `probe_id` を作る（候補の乱数とは別・1 本目の判断 5）。
    pub fn tick(&mut self, env: &TickEnv, new_probe_id: &mut dyn FnMut() -> String) -> Vec<Effect> {
        let mut out = Vec::new();
        let wall = env.wall_ms;
        let now = wall.saturating_sub(S1_TICK_LAG_MS);
        let epoch_changed = env.pause_epoch != self.last_pause_epoch;
        // ★ 止まった縁: 止める側のコマンドが先に済ませていなければ、ここで伏せる（予備）
        if env.paused && (!self.last_paused || epoch_changed) && !self.pause_handled {
            out.extend(self.on_pause_requested(wall, env.utc_offset_secs));
        }
        let resumed = !env.paused && (self.last_paused || epoch_changed);
        if !env.paused {
            self.pause_handled = false;
        }
        let gap = self
            .last_wall_ms
            .is_some_and(|t| wall.saturating_sub(t) >= GAP_AS_POWER_RESUME_MS || wall < t);
        let power_resumed = env.power_gen != self.last_power_gen || gap;
        self.last_paused = env.paused;
        self.last_pause_epoch = env.pause_epoch;
        self.last_power_gen = env.power_gen;
        self.last_wall_ms = Some(wall);
        if resumed {
            // ★ 再開で日の問いが見えるようになる（画面は伏せていたので知らせる）
            out.push(Effect::CardChanged);
        }

        // しおりの切り替えは、一時停止の間も調停器が無い間も状態だけは進める（★ 枠の作り直しで消さない）
        let mut toggles: Vec<(u64, bool)> = Vec::new();
        split_due_pairs(&mut self.bookmark, now, &mut toggles);
        let bookmarked_before = self.bookmarked;
        self.bookmarked = bookmarked_at(bookmarked_before, &toggles, now);
        // その日にしおりを挟んだ印（挟んだ時刻の現地の日・日の問いの 2 つ目・配る前の条件 17）
        //   調停器が退いている間（取り消しの後の parked_day）も印を落とさない（/cross-review）
        if let Some(q) = self.day_question_mut() {
            for &(t, on) in &toggles {
                if on {
                    let (day, _) = local_clock(t, env.utc_offset_secs);
                    q.mark_bookmarked(day);
                }
            }
        }
        if self.arbiter.is_none() {
            out.extend(self.invite_tick(&toggles, now));
            self.presses.clear();
            self.focus.clear();
            out.extend(self.save_if_changed());
            return out;
        }

        // この tick に渡す入力（`now` 以下・昇順）。一時停止の間は渡さない。
        let mut presses: Vec<u64> = Vec::new();
        let mut focus: Vec<u64> = Vec::new();
        if env.paused {
            self.presses.clear();
            self.focus.clear();
        } else {
            split_due(&mut self.presses, now, &mut presses);
            split_due(&mut self.focus, now, &mut focus);
        }
        let (local_day, local_minute) = local_clock(now, env.utc_offset_secs);
        let input = TickInput {
            now_ms: now,
            key_presses_ms: &presses,
            focus_transitions_ms: &focus,
            paused: env.paused,
            resumed,
            open_card: self.open_card_for_arbiter(),
            local_day,
            local_minute,
            app_started: !self.started,
            power_resumed,
            bookmarked_before,
            bookmark_toggles_ms: &toggles,
        };
        self.started = true;
        let actions = match self.arbiter.as_mut() {
            Some(a) => a.tick(&input),
            None => Vec::new(),
        };
        // ★ 前の誘いの閉じ（窓の中の挟み・窓の終わり）を、次の機会の置き換えより先に確定する
        //   （同じ tick で重なったとき `replaced` に奪わせない・/cross-review 2 巡目の両者一致）
        out.extend(self.invite_tick(&toggles, now));
        out.extend(self.apply(&actions, wall, new_probe_id));
        // ★ 誘いを閉じるのは腕を写した後（この tick で開いた誘いも見る・/cross-review の両者一致）
        out.extend(self.invite_tick(&toggles, now));
        // ★ 期限は調停器に渡した後で見る（この tick の判定ではカードは開いていた）。再生は答えの行の時刻まで
        //   カードが開いていたとみなす（`s1_replay::open_card_at` の `wall <= to`）ので、ここで下ろせば
        //   記録と再生が同じ tick で割れない。
        out.extend(self.expire_probe(wall));
        out.extend(self.save_if_changed());
        out
    }

    /// 開いている問いのカードが期限を過ぎていれば下ろし、`expired` の行を出す。
    /// 研究者の画面の確かめ用のカードも同じ（行に `debug` の印が付く。開いている間は本物の問いを塞ぐため）。
    fn expire_probe(&mut self, wall: u64) -> Vec<Effect> {
        let due = self
            .probe
            .as_ref()
            .is_some_and(|p| wall.saturating_sub(p.shown_ts) >= S1_PROBE_CARD_EXPIRE_MS);
        // ⚠️ 判定してから取り出す（先に `take()` すると期限の前のカードも消える）
        if !due {
            return Vec::new();
        }
        match self.probe.take() {
            Some(card) => vec![
                Effect::Unanswered {
                    t: wall,
                    card,
                    by: Unanswered::Expired,
                },
                Effect::CardChanged,
            ],
            None => Vec::new(),
        }
    }

    /// 開いている問いのカードを `ended` で下ろす（終了・一時停止）。
    fn end_probe(&mut self, wall: u64) -> Vec<Effect> {
        match self.probe.take() {
            Some(card) => vec![
                Effect::Unanswered {
                    t: wall.max(card.shown_ts),
                    card,
                    by: Unanswered::Ended,
                },
                Effect::CardChanged,
            ],
            None => Vec::new(),
        }
    }

    /// 調停器の `Action` を出来事に写す（★ 順は `SupersedeOpenStrat` → `FireProbe`）。
    pub(crate) fn apply(
        &mut self,
        actions: &[Action],
        wall: u64,
        new_probe_id: &mut dyn FnMut() -> String,
    ) -> Vec<Effect> {
        let mut out = Vec::new();
        let anchor = self.arbiter.as_ref().map_or(0, Arbiter::anchor_ms);
        let config = self.arbiter.as_ref().map(|a| *a.config());
        // 誘いの開閉は調停器の時計で（しおりの切り替えと同じ基準）
        let now = wall.saturating_sub(S1_TICK_LAG_MS);
        for action in actions {
            match *action {
                Action::Suppress {
                    stratum,
                    candidate_ts,
                    reason,
                } => out.push(Effect::Suppressed {
                    t: wall.max(candidate_ts),
                    candidate_ts,
                    stratum,
                    reason,
                }),
                Action::SupersedeOpenStrat => {
                    if self
                        .probe
                        .as_ref()
                        .is_some_and(|p| p.stratum != Stratum::Random)
                    {
                        if let Some(card) = self.probe.take() {
                            // ★ 手応えのカードは 1 回押せば閉じるので、途中まで答えたカードは無い（ADR-058）
                            out.push(Effect::Unanswered {
                                t: wall,
                                card,
                                by: Unanswered::Superseded,
                            });
                            out.push(Effect::CardChanged);
                        }
                    }
                }
                Action::FireProbe {
                    stratum,
                    scheduled_ts,
                    arm,
                } => {
                    let arm_row = |probe_id: Option<String>| {
                        let c = config.unwrap_or_default();
                        arm.map(|draw| {
                            Effect::Arm(ArmRowData {
                                t: wall.max(scheduled_ts),
                                scheduled_ts,
                                stratum,
                                draw,
                                p_ask: c.arm_p_ask,
                                p_invite: c.arm_p_invite,
                                p_none: c.arm_p_none,
                                probe_id,
                            })
                        })
                    };
                    match arm.map(|d| d.arm) {
                        Some(Arm::None) => {
                            out.extend(arm_row(None));
                            continue;
                        }
                        Some(Arm::Invite) => {
                            out.extend(arm_row(None));
                            let opened = now.max(scheduled_ts);
                            out.extend(self.close_invite(opened, InviteBy::Replaced));
                            let window = config.map_or(0, |c| c.invite_window_ms);
                            self.invite = Some(InviteOpen {
                                scheduled_ts,
                                opened_ms: opened,
                                until_ms: opened.saturating_add(window),
                            });
                            out.push(Effect::Invite {
                                t: opened,
                                on: true,
                                scheduled_ts,
                                by: InviteBy::Arm,
                            });
                            out.push(Effect::InviteChanged);
                            // ★ 候補の後・開く前に挟んでいた（調停器の時計で今挟んでいる）なら、開いた時刻ですぐ閉じる。
                            //   挟む前の誘いを「誘いの中で挟んだ」と数えない（/cross-review の両者一致）
                            if self.bookmarked {
                                out.extend(self.close_invite(opened, InviteBy::AlreadyBookmarked));
                            }
                            continue;
                        }
                        Some(Arm::Ask) => {
                            // ★ 層化の誘いの窓の中に無作為の (a) が来うる（層化は無作為に 120 秒しか譲らない）。
                            //   誘いとカードを同時に出さない（/cross-review の Claude HIGH）
                            out.extend(
                                self.close_invite(now.max(scheduled_ts), InviteBy::Replaced),
                            );
                        }
                        None => {}
                    }
                    let probe_id = new_probe_id();
                    out.extend(arm_row(Some(probe_id.clone())));
                    let (window_start_ms, window_end_ms) =
                        crate::analysis::probe_scheduler::random_probe_window(scheduled_ts);
                    out.push(Effect::Assigned {
                        probe_id: probe_id.clone(),
                        scheduled_ts,
                        session_elapsed_ms: scheduled_ts.saturating_sub(anchor),
                        stratum,
                        debug: false,
                    });
                    self.probe = Some(ProbeCard {
                        probe_id,
                        stratum,
                        scheduled_ts,
                        window_start_ms,
                        window_end_ms,
                        debug: false,
                        shown_ts: wall,
                    });
                    out.push(Effect::CardChanged);
                }
                Action::ShowDayQuestion {
                    card_id,
                    target_day,
                    trigger,
                    delayed,
                    in_window,
                } => {
                    let ask_return = self
                        .arbiter
                        .as_ref()
                        .is_some_and(|a| a.day_question().bookmarked_on(target_day));
                    self.day = Some(DayCard {
                        card_id,
                        target_day,
                        trigger,
                        delayed,
                        in_window,
                        shown_ts: wall,
                        quit_flow: false,
                        debug: false,
                        ask_return,
                    });
                    out.push(Effect::CardChanged);
                }
                Action::CloseDayQuestion {
                    card_id,
                    target_day: _,
                    closed_by,
                } => {
                    // ★ 持っていない `card_id` は無視する。調停器は覚えを捨て済みなので `on_closed` は呼ばない。
                    let matches = match (card_id, self.day) {
                        (Some(id), Some(d)) => d.card_id == id,
                        (None, Some(_)) => true,
                        (_, None) => false,
                    };
                    // ⚠️ 照合してから取り出す（先に `take()` すると、持っていない番号でもカードが消える）
                    if let Some(d) = self.day.filter(|_| matches) {
                        self.day = None;
                        out.push(Effect::DayRow(DayRowData {
                            t: wall.max(d.shown_ts),
                            shown_ts: d.shown_ts,
                            in_eod_window: d.in_window,
                            target_day: d.target_day,
                            trigger: d.trigger,
                            delayed: d.delayed,
                            answered: false,
                            closed_by,
                            motivation: None,
                            return_asked: d.ask_return,
                            return_feel: None,
                            latency_ms: None,
                            duration_ms: None,
                            debug: d.debug,
                        }));
                        out.push(Effect::CardChanged);
                    }
                }
            }
        }
        out
    }

    /// いまのプローブのカードが `probe_id` のものなら、その控えを返す（コマンドが行を書く前に照らす）。
    pub fn probe_card(&self, probe_id: &str) -> Option<&ProbeCard> {
        self.probe.as_ref().filter(|p| p.probe_id == probe_id)
    }

    /// いま開いているプローブのカード（キーのハンドラが、いまの問いを知るため）。
    pub fn open_probe(&self) -> Option<&ProbeCard> {
        self.probe.as_ref()
    }

    /// 行を書けたプローブのカードを閉じる。
    pub fn close_probe(&mut self, probe_id: &str) -> Vec<Effect> {
        if self.probe_card(probe_id).is_some() {
            self.probe = None;
            vec![Effect::CardChanged]
        } else {
            Vec::new()
        }
    }

    /// いまの日の問いのカード。
    pub fn day_card(&self) -> Option<DayCard> {
        self.day
    }

    /// 日の問いのカードを閉じたときの行を作る（★ 状態は変えない。行を書けたら [`Self::commit_day_close`]）。
    // 答えの 2 つ（動機づけ・戻る時の感じ）と時間の 2 つを、呼び手（コマンド・再生・テスト）の形のまま受ける。
    #[allow(clippy::too_many_arguments)]
    pub fn day_row_for_close(
        &self,
        card_id: u64,
        wall: u64,
        motivation: Option<u8>,
        return_feel: Option<u8>,
        closed_by: DayClosedBy,
        latency_ms: Option<u64>,
        duration_ms: Option<u64>,
    ) -> Option<DayRowData> {
        let d = self.day.filter(|d| d.card_id == card_id)?;
        let motivation = motivation.filter(|m| (1..=5).contains(m));
        let answered = closed_by == DayClosedBy::Answer && motivation.is_some();
        // ★ 2 つ目は出したときだけ・1 つ目に答えたときだけ数を残す（2 つ目だけの答えは作らない）
        let return_feel = return_feel.filter(|v| d.ask_return && answered && (1..=5).contains(v));
        Some(DayRowData {
            t: wall.max(d.shown_ts),
            shown_ts: d.shown_ts,
            in_eod_window: d.in_window,
            target_day: d.target_day,
            trigger: d.trigger,
            delayed: d.delayed,
            answered,
            closed_by,
            motivation: if answered { motivation } else { None },
            return_asked: d.ask_return,
            return_feel,
            latency_ms,
            duration_ms,
            debug: d.debug,
        })
    }

    /// 日の問いのカードを閉じる（回答・閉じる・終了・待ちの切れ）。★ `on_closed` を呼ぶのはここだけ。
    pub fn commit_day_close(&mut self, card_id: u64, answered: bool) -> Vec<Effect> {
        let Some(d) = self.day.filter(|d| d.card_id == card_id) else {
            return Vec::new();
        };
        self.day = None;
        if !d.debug {
            if let Some(q) = self.day_question_mut() {
                q.on_closed(d.card_id, d.target_day, answered);
            }
        }
        let mut out = vec![Effect::CardChanged];
        out.extend(self.save_if_changed());
        out
    }

    /// 一時停止を押した（★ `set_paused` の前に呼ぶ）。開いているプローブのカードは `ended` の行を出して下ろし
    /// （本人の `dismissed` と混ぜない・予備の経路で止めた後に呼ばれたときは `lib.rs` が行を落とす）、
    /// 日の問いは伏せたまま持つ。
    pub fn on_pause_requested(&mut self, wall: u64, utc_offset_secs: i32) -> Vec<Effect> {
        self.pause_handled = true;
        // ★ 誘いは止める前に閉じる（止めた後は行を書けない）
        let mut out = self.close_invite_for_stop(wall, InviteBy::Pause);
        // ★ 開いていた問いのカードは `ended` の行を書いて下ろす（止める前なので書ける・本人の `dismissed` と分ける）
        out.extend(self.end_probe(wall));
        // ★ tick と同じく遅らせた時刻で日と分を引く（4:00 の境目の 2 秒で日がずれないように）
        let (day, minute) = local_clock(wall.saturating_sub(S1_TICK_LAG_MS), utc_offset_secs);
        if let Some(a) = self.arbiter.as_mut() {
            let config = *a.config();
            a.day_question_mut().on_pause(&config, day, minute);
        }
        out.push(Effect::CardChanged);
        out
    }

    /// トレイの終了。尋ねるなら日の問いのカードを終了の形で出して `true`。
    pub fn on_quit(
        &mut self,
        wall: u64,
        utc_offset_secs: i32,
        paused: bool,
    ) -> (bool, Vec<Effect>) {
        if paused {
            return (false, Vec::new());
        }
        let open = self.open_card_for_arbiter();
        let (day, minute) = local_clock(wall.saturating_sub(S1_TICK_LAG_MS), utc_offset_secs);
        let Some(a) = self.arbiter.as_mut() else {
            return (false, Vec::new());
        };
        let config = *a.config();
        match a.day_question_mut().on_quit(&config, day, minute, open) {
            Some(Action::ShowDayQuestion {
                card_id,
                target_day,
                trigger,
                delayed,
                in_window,
            }) => {
                let ask_return = a.day_question().bookmarked_on(target_day);
                self.day = Some(DayCard {
                    card_id,
                    target_day,
                    trigger,
                    delayed,
                    in_window,
                    shown_ts: wall,
                    quit_flow: true,
                    debug: false,
                    ask_return,
                });
                let mut out = vec![Effect::CardChanged];
                out.extend(self.save_if_changed());
                (true, out)
            }
            _ => (false, Vec::new()),
        }
    }

    /// 終了の直前（`End` の前）。開いている日の問いを `closed_by = quit` で書き、プローブは `ended` で書いて下ろす。
    pub fn finish_before_end(&mut self, wall: u64) -> Vec<Effect> {
        let mut out = self.close_invite_for_stop(wall, InviteBy::Quit);
        out.extend(self.end_probe(wall));
        self.mirror = None;
        if let Some(d) = self.day {
            if let Some(row) =
                self.day_row_for_close(d.card_id, wall, None, None, DayClosedBy::Quit, None, None)
            {
                out.push(Effect::DayRow(row));
            }
            out.extend(self.commit_day_close(d.card_id, false));
        }
        out.extend(self.save_if_changed());
        out
    }

    /// 同意の取り消し（本タスクの判断 2）。カードは行を書かずに下ろし、調停器を捨てる（以後の行は 0）。
    /// ★ 途中まで答えたカードも書かない（取り消しの後に `activity_label` を出さない・ADR-057 D3）。
    pub fn revoke(&mut self) -> Vec<Effect> {
        // ★ 行は同意の門で落ちる。画面の信号だけ閉じる
        let invite = self.close_invite(0, InviteBy::Revoke);
        self.probe = None;
        self.mirror = None;
        if let Some(d) = self.day.take() {
            if let Some(q) = self.day_question_mut() {
                q.on_closed(d.card_id, d.target_day, false);
            }
        }
        if let Some(a) = self.arbiter.take() {
            self.parked_day = Some(a.into_day_question());
        }
        self.frame_gen = None;
        self.presses.clear();
        self.focus.clear();
        let mut out = invite;
        out.push(Effect::CardChanged);
        out.extend(self.save_if_changed());
        out
    }

    /// 研究者の画面の確かめ用（debug ビルドの門の下からだけ呼ぶ）: プローブのカードを出す。
    pub fn debug_show_probe(
        &mut self,
        wall: u64,
        stratum: Stratum,
        probe_id: String,
    ) -> Vec<Effect> {
        // ★ 同意の後（枠がある）だけ。同意の前に行を書かない。
        if self.probe.is_some() || !self.is_active() {
            return Vec::new();
        }
        let mut out = self.apply(
            &[Action::FireProbe {
                stratum,
                scheduled_ts: wall,
                arm: None,
            }],
            wall,
            &mut || probe_id.clone(),
        );
        // ★ 調停器の `Action` は `analysis/` の型なので印を持たせず、写した後で立てる（3 本目の判断 3）
        if let Some(card) = self.probe.as_mut() {
            card.debug = true;
        }
        for e in out.iter_mut() {
            if let Effect::Assigned { debug, .. } = e {
                *debug = true;
            }
        }
        out
    }

    /// 研究者の画面の確かめ用: 日の問いのカードを出す（調停器の覚えの外の通し番号）。
    pub fn debug_show_day(
        &mut self,
        wall: u64,
        utc_offset_secs: i32,
        delayed: bool,
    ) -> Vec<Effect> {
        if self.day.is_some() || !self.is_active() {
            return Vec::new();
        }
        let (day, _) = local_clock(wall, utc_offset_secs);
        let target_day = if delayed { day - 1 } else { day };
        // ★ 確かめ用でも、対象の日に挟んでいれば 2 つ目を出す（画面の確かめで 2 問の形を見られるように）
        let ask_return = self
            .arbiter
            .as_ref()
            .is_some_and(|a| a.day_question().bookmarked_on(target_day));
        self.day = Some(DayCard {
            card_id: DEBUG_CARD_ID_BASE + wall % 1_000_000,
            target_day,
            trigger: if delayed {
                DayTrigger::Pickup
            } else {
                DayTrigger::EveningIdle
            },
            delayed,
            in_window: false,
            shown_ts: wall,
            quit_flow: false,
            debug: true,
            ask_return,
        });
        vec![Effect::CardChanged]
    }

    /// 枠の行を送れなかった（次の tick で枠を作り直す）。
    pub fn forget_frame(&mut self) {
        self.frame_gen = None;
    }

    /// 状態ファイルを書けなかった（次の tick で書き直す）。
    pub fn mark_unsaved(&mut self) {
        self.saved = None;
    }

    fn save_if_changed(&mut self) -> Vec<Effect> {
        let now_state = self.day_question().and_then(DayQuestion::state).cloned();
        match now_state {
            Some(s) if self.saved.as_ref() != Some(&s) => {
                self.saved = Some(s.clone());
                vec![Effect::SaveDayState(s)]
            }
            _ => Vec::new(),
        }
    }
}

/// [`split_due`] のしおりの切り替え版（時刻の昇順・同じ時刻は届いた順）。
pub(crate) fn split_due_pairs(
    pending: &mut Vec<(u64, bool)>,
    now: u64,
    out: &mut Vec<(u64, bool)>,
) {
    pending.sort_by_key(|&(t, _)| t);
    let k = pending.partition_point(|&(t, _)| t <= now);
    out.extend(pending.drain(..k));
}

/// `pending` のうち `now` 以下を `out` へ昇順で移す（残りは次の tick）。
fn split_due(pending: &mut Vec<u64>, now: u64, out: &mut Vec<u64>) {
    pending.sort_unstable();
    let k = pending.partition_point(|&t| t <= now);
    out.extend(pending.drain(..k));
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::analysis::probe_arbiter::DayRecord;

    const JST: i32 = 9 * 3600;
    /// 2026-11-06 18:59:00 UTC（JST 2026-11-07 03:59）。
    const T_1859Z: u64 = 1_793_991_540_000;
    const DAY_2026_11_06: i64 = 20_763;

    fn env(wall_ms: u64) -> TickEnv {
        TickEnv {
            wall_ms,
            utc_offset_secs: JST,
            paused: false,
            pause_epoch: 0,
            power_gen: 0,
        }
    }

    fn driver_with_frame(anchor: u64) -> S1Driver {
        let mut d = S1Driver::new(DayQuestion::new(DayState::default()), &env(anchor));
        d.start_frame(0, anchor, 7, ArbiterConfig::default());
        d
    }

    fn ids() -> impl FnMut() -> String {
        let mut n = 0u32;
        move || {
            n += 1;
            format!("ID{n:014}")
        }
    }

    // ---- 現地の日と分（引き継ぎ §2 の 4: JST と UTC の両方） ----

    #[test]
    fn local_clock_jst_crosses_the_4am_cutoff() {
        // JST 03:59 はまだ前の日（11-06）・04:01 で 11-07
        assert_eq!(local_clock(T_1859Z, JST), (DAY_2026_11_06, 3 * 60 + 59));
        assert_eq!(
            local_clock(T_1859Z + 120_000, JST),
            (DAY_2026_11_06 + 1, 4 * 60 + 1)
        );
    }

    #[test]
    fn local_clock_utc_at_the_same_instant() {
        // 同じ瞬間でも UTC では 18:59・同じ日の夕方（JST とは暦の分が違う）
        assert_eq!(local_clock(T_1859Z, 0), (DAY_2026_11_06, 18 * 60 + 59));
        assert_eq!(
            local_clock(T_1859Z + 120_000, 0),
            (DAY_2026_11_06, 19 * 60 + 1)
        );
        // UTC の 04:00 の前後で日が変わる
        let utc_0359 = T_1859Z + (9 * 3600) * 1000; // 2026-11-07 03:59 UTC
        assert_eq!(local_clock(utc_0359, 0), (DAY_2026_11_06, 3 * 60 + 59));
        assert_eq!(
            local_clock(utc_0359 + 120_000, 0),
            (DAY_2026_11_06 + 1, 4 * 60 + 1)
        );
    }

    // ---- 3 つの腕（ADR-060 D2） ----

    /// 6 時間ぶん回し、腕の行・割り当て・誘いの開閉の出来事を集める（カードは出たらすぐ閉じる）。
    fn run_arms(
        d: &mut S1Driver,
        hours: u64,
        on_tick: &mut dyn FnMut(&mut S1Driver, u64),
    ) -> Vec<Effect> {
        let anchor = 1_000_000;
        let mut wall = anchor;
        let mut all = Vec::new();
        while wall < anchor + hours * 3_600_000 {
            wall += 1_000;
            d.push_press(wall - 1_500);
            on_tick(d, wall);
            let fx = d.tick(&env(wall), &mut ids());
            for e in &fx {
                if let Effect::Assigned { probe_id, .. } = e {
                    d.close_probe(probe_id);
                }
            }
            all.extend(fx);
        }
        all
    }

    /// 腕の行は機会ごとに 1 行。(a) 問う だけが割り当てとカードを出し、同じ `probe_id` で結ぶ。
    /// (b) 誘う は誘いを開き、窓の時間で閉じる。
    #[test]
    fn arms_write_rows_and_only_ask_opens_a_card() {
        let mut d = driver_with_frame(1_000_000);
        let fx = run_arms(&mut d, 8, &mut |_, _| {});
        let arms: Vec<&ArmRowData> = fx
            .iter()
            .filter_map(|e| match e {
                Effect::Arm(r) => Some(r),
                _ => None,
            })
            .collect();
        let assigned: Vec<(String, u64)> = fx
            .iter()
            .filter_map(|e| match e {
                Effect::Assigned {
                    probe_id,
                    scheduled_ts,
                    ..
                } => Some((probe_id.clone(), *scheduled_ts)),
                _ => None,
            })
            .collect();
        for arm in Arm::ALL {
            assert!(arms.iter().any(|r| r.draw.arm == arm), "{arm:?} が出ない");
        }
        let asks: Vec<(String, u64)> = arms
            .iter()
            .filter(|r| r.draw.arm == Arm::Ask)
            .map(|r| {
                (
                    r.probe_id.clone().expect("問うに probe_id が無い"),
                    r.scheduled_ts,
                )
            })
            .collect();
        assert_eq!(asks, assigned);
        assert!(arms
            .iter()
            .filter(|r| r.draw.arm != Arm::Ask)
            .all(|r| r.probe_id.is_none()));
        assert!(arms
            .iter()
            .all(|r| (r.p_ask + r.p_invite + r.p_none - 1.0).abs() < 1e-12));
        // 誘いは (b) の数だけ開き、どれも窓の時間で閉じる（開いた時刻 + 3 分）
        let invites: Vec<(u64, bool, u64, InviteBy)> = fx
            .iter()
            .filter_map(|e| match *e {
                Effect::Invite {
                    t,
                    on,
                    scheduled_ts,
                    by,
                } => Some((t, on, scheduled_ts, by)),
                _ => None,
            })
            .collect();
        let n_invite = arms.iter().filter(|r| r.draw.arm == Arm::Invite).count();
        assert_eq!(invites.iter().filter(|x| x.1).count(), n_invite);
        for pair in invites.chunks(2) {
            let [(t_on, true, s_on, InviteBy::Arm), (t_off, false, s_off, InviteBy::Window)] = pair
            else {
                panic!("開閉の対が崩れた: {pair:?}");
            };
            assert_eq!(s_on, s_off);
            assert_eq!(
                t_off - t_on,
                crate::analysis::probe_arbiter::INVITE_WINDOW_MS
            );
        }
        assert!(d.invite().is_none() || invites.len() % 2 == 1);
    }

    /// 誘いは、挟んだら挟んだ時刻で・一時停止を押したら・終了の直前に閉じる。取り消しでも信号を閉じる。
    #[test]
    fn invite_closes_on_bookmark_pause_quit_and_revoke() {
        for by in [
            InviteBy::Bookmark,
            InviteBy::Pause,
            InviteBy::Quit,
            InviteBy::Revoke,
        ] {
            let mut d = driver_with_frame(1_000_000);
            let mut closed: Vec<(u64, InviteBy)> = Vec::new();
            let mut opened_at: Option<u64> = None;
            let fx = run_arms(&mut d, 8, &mut |d, wall| {
                if opened_at.is_some() || d.invite().is_none() {
                    return;
                }
                opened_at = Some(wall);
                let extra = match by {
                    InviteBy::Bookmark => {
                        d.push_bookmark(wall + 10_000, true);
                        Vec::new()
                    }
                    InviteBy::Pause => d.on_pause_requested(wall + 10_000, JST),
                    InviteBy::Quit => d.finish_before_end(wall + 10_000),
                    _ => d.revoke(),
                };
                for e in extra {
                    if let Effect::Invite {
                        t, on: false, by, ..
                    } = e
                    {
                        closed.push((t, by));
                    }
                }
            });
            for e in &fx {
                if let Effect::Invite {
                    t, on: false, by, ..
                } = *e
                {
                    closed.push((t, by));
                }
            }
            let at = opened_at.expect("誘いが開かなかった");
            let hit: Vec<u64> = closed.iter().filter(|c| c.1 == by).map(|c| c.0).collect();
            assert_eq!(hit.len(), 1, "{by:?}: {closed:?}");
            if by == InviteBy::Revoke {
                assert!(!d.is_active());
            } else {
                // しおりは挟んだ時刻、一時停止・終了は調停器の時計（壁時計 − 2 秒）
                let want = if by == InviteBy::Bookmark {
                    at + 10_000
                } else {
                    at + 10_000 - S1_TICK_LAG_MS
                };
                assert_eq!(hit[0], want, "{by:?}");
                // その誘いは窓の時間では閉じない（二重に閉じない）
                assert!(
                    !closed
                        .iter()
                        .any(|c| c.1 == InviteBy::Window && c.0 > at && c.0 <= at + 200_000),
                    "{by:?}: {closed:?}"
                );
            }
        }
    }

    /// 腕のくじの結果を手で作る（境目の検査用）。
    fn fire(scheduled_ts: u64, arm: Arm) -> Action {
        Action::FireProbe {
            stratum: Stratum::Random,
            scheduled_ts,
            arm: Some(ArmDraw {
                arm,
                since_press_ms: None,
                since_focus_ms: None,
            }),
        }
    }

    fn invite_rows(fx: &[Effect]) -> Vec<(u64, bool, InviteBy)> {
        fx.iter()
            .filter_map(|e| match *e {
                Effect::Invite { t, on, by, .. } => Some((t, on, by)),
                _ => None,
            })
            .collect()
    }

    /// 境目（/cross-review の両者一致）: 開く前に挟んだしおりでは「窓の中で挟んだ」にしない。
    /// 開いた時に挟んでいれば長さ 0 で閉じる。窓の後に挟んだしおりは窓の閉じを奪わない。
    #[test]
    fn invite_boundaries_follow_the_arbiter_clock() {
        let anchor = 1_000_000;
        let wall = anchor + 600_000;
        let now = wall - S1_TICK_LAG_MS;
        // (i) 挟んだ状態で開く → すぐ閉じる
        let mut d = driver_with_frame(anchor);
        d.bookmarked = true;
        let fx = d.apply(&[fire(now - 500, Arm::Invite)], wall, &mut ids());
        assert_eq!(
            invite_rows(&fx),
            vec![
                (now, true, InviteBy::Arm),
                (now, false, InviteBy::AlreadyBookmarked)
            ]
        );
        assert!(d.invite().is_none());
        // (ii) 開く前の切り替えは窓の外（同じ tick に届いても閉じない）
        let mut d = driver_with_frame(anchor);
        d.apply(&[fire(now - 500, Arm::Invite)], wall, &mut ids());
        let inv = d.invite().expect("開いた");
        assert_eq!(
            (inv.opened_ms, inv.until_ms - inv.opened_ms),
            (now, 180_000)
        );
        assert!(d.invite_tick(&[(now - 1, true)], now).is_empty());
        // 窓の後の切り替えは窓の閉じを奪わない（スリープで tick が遅れた）
        let late = inv.until_ms + 30_000;
        assert_eq!(
            invite_rows(&d.invite_tick(&[(late - 1_000, true)], late)),
            vec![(inv.until_ms, false, InviteBy::Window)]
        );
        // (iii) 窓の終わりちょうどに挟んだのは窓の中
        let mut d = driver_with_frame(anchor);
        d.apply(&[fire(now - 500, Arm::Invite)], wall, &mut ids());
        let until = d.invite().unwrap().until_ms;
        assert_eq!(
            invite_rows(&d.invite_tick(&[(until, true)], until + 2_000)),
            vec![(until, false, InviteBy::Bookmark)]
        );
    }

    /// 誘いの窓の中に (a) 問う が来たら、誘いを閉じてからカードを出す（同時に出さない・Claude HIGH）。
    #[test]
    fn ask_inside_an_invite_window_replaces_it() {
        let anchor = 1_000_000;
        let wall = anchor + 600_000;
        let mut d = driver_with_frame(anchor);
        d.apply(&[fire(wall - 3_000, Arm::Invite)], wall, &mut ids());
        let wall2 = wall + 150_000;
        let fx = d.apply(&[fire(wall2 - 3_000, Arm::Ask)], wall2, &mut ids());
        assert_eq!(
            invite_rows(&fx),
            vec![(wall2 - S1_TICK_LAG_MS, false, InviteBy::Replaced)]
        );
        assert!(d.invite().is_none());
        assert!(d.probe.is_some());
        // (c) 何もしない は誘いを閉じない
        let mut d = driver_with_frame(anchor);
        d.apply(&[fire(wall - 3_000, Arm::Invite)], wall, &mut ids());
        let fx = d.apply(&[fire(wall2 - 3_000, Arm::None)], wall2, &mut ids());
        assert!(invite_rows(&fx).is_empty());
        assert!(d.invite().is_some());
    }

    /// 最初の無作為の候補の腕が `want` になる種と、その候補の時刻（枠の起点 `anchor`）。
    fn seed_with_first_arm(anchor: u64, want: Arm) -> (u64, u64) {
        let cfg = ArbiterConfig::default();
        (1u64..2_000)
            .find_map(|seed| {
                let a = Arbiter::new(cfg, seed, anchor, DayQuestion::disabled());
                let c = a.frame().next_candidate_ms();
                (c > anchor + 120_000
                    && crate::analysis::probe_arbiter::draw_arm(&cfg, seed, Stratum::Random, c)
                        == want)
                    .then_some((seed, c))
            })
            .expect("種が見つからない")
    }

    /// 境目（/cross-review 2 巡目の両者一致）: 前の誘いの窓の中で挟み、同じ tick で次の機会の (a)・(b) が
    /// 来ても、前の誘いは `bookmark` で閉じる（`replaced` に奪わせない）。窓の終わりの tick でも `window`。
    #[test]
    fn earlier_closes_win_over_replacement_in_the_same_tick() {
        let anchor = 1_000_000;
        for (want, case) in [
            (Arm::Ask, "bookmark"),
            (Arm::Invite, "bookmark"),
            (Arm::Ask, "window"),
            (Arm::Invite, "window"),
        ] {
            let (seed, c) = seed_with_first_arm(anchor, want);
            let mut d = S1Driver::new(DayQuestion::new(DayState::default()), &env(anchor));
            d.start_frame(0, anchor, seed, ArbiterConfig::default());
            // 前の誘い（手で開く）: 挟む場合は窓が候補を覆い、窓の場合は候補の 500 ms 後に終わる
            let window = crate::analysis::probe_arbiter::INVITE_WINDOW_MS;
            let opened = if case == "window" {
                c + 500 - window
            } else {
                c - 60_000
            };
            let mut wall = anchor;
            let mut opened_done = false;
            let mut rows = Vec::new();
            // 候補が判定される tick の手前まで回す（押下は 1 秒おき）
            while wall + 1_000 < c + S1_TICK_LAG_MS {
                wall += 1_000;
                d.push_press(wall - 1_500);
                if !opened_done && wall - S1_TICK_LAG_MS >= opened {
                    d.apply(
                        &[fire(opened, Arm::Invite)],
                        opened + S1_TICK_LAG_MS,
                        &mut ids(),
                    );
                    opened_done = true;
                }
                rows.extend(invite_rows(&d.tick(&env(wall), &mut ids())));
            }
            assert!(
                d.invite().is_some(),
                "{want:?} {case}: 前の誘いが開いていない"
            );
            let until = d.invite().unwrap().until_ms;
            if case == "bookmark" {
                d.push_bookmark(c + 300, true);
            }
            // 候補 c と挟み（c+300）・窓の終わり（c+500）を同じ tick で渡す
            let fx = d.tick(&env(c + S1_TICK_LAG_MS + 700), &mut ids());
            let got = invite_rows(&fx);
            let first_close = got.iter().find(|r| !r.1).copied().expect("閉じていない");
            if case == "bookmark" {
                assert_eq!(
                    first_close,
                    (c + 300, false, InviteBy::Bookmark),
                    "{want:?}: {got:?}"
                );
            } else {
                assert_eq!(
                    first_close,
                    (until, false, InviteBy::Window),
                    "{want:?}: {got:?}"
                );
            }
            assert!(
                !got.iter().any(|r| r.2 == InviteBy::Replaced),
                "{want:?} {case}: {got:?}"
            );
        }
    }

    /// 挟んでから 2 秒以内に止めた・終えたときも、誘いは `bookmark` で閉じる（/cross-review 2 巡目の Claude LOW）。
    #[test]
    fn stop_right_after_a_bookmark_keeps_the_bookmark_close() {
        let anchor = 1_000_000;
        let wall = anchor + 600_000;
        for stop in [InviteBy::Pause, InviteBy::Quit] {
            let mut d = driver_with_frame(anchor);
            d.apply(&[fire(wall - 3_000, Arm::Invite)], wall, &mut ids());
            let w2 = wall + 30_000;
            d.push_bookmark(w2 - 1_000, true);
            let fx = if stop == InviteBy::Pause {
                d.on_pause_requested(w2, JST)
            } else {
                d.finish_before_end(w2)
            };
            assert_eq!(
                invite_rows(&fx),
                vec![(w2 - 1_000, false, InviteBy::Bookmark)],
                "{stop:?}"
            );
        }
    }

    // ---- しおり（ADR-059） ----

    /// 戻る時の感じ（条件 17）: 挟んだ時刻の現地の日（4:00 区切り）に印が立つ。戻しだけでは立たない。
    #[test]
    fn bookmark_marks_the_local_day_of_the_insertion() {
        let anchor = T_1859Z - 120_000;
        let mut d = driver_with_frame(anchor);
        // JST 03:59（前の日に数える）に挟み、04:00 を過ぎてから戻す
        d.push_bookmark(T_1859Z, true);
        d.push_bookmark(T_1859Z + 90_000, false);
        let mut wall = anchor;
        while wall < T_1859Z + 200_000 {
            wall += 1_000;
            d.tick(&env(wall), &mut ids());
        }
        let q = d.day_question().expect("day question");
        assert!(q.bookmarked_on(DAY_2026_11_06), "挟んだ時刻の日");
        assert!(!q.bookmarked_on(DAY_2026_11_06 + 1), "戻した日には立てない");
        // 状態ファイルにも残す（再起動・翌日の拾い直しで使う）
        assert!(q
            .state()
            .and_then(|s| s.days.get(&DAY_2026_11_06))
            .is_some_and(|r| r.bookmarked));
    }

    /// 調停器が退いている間（取り消しの後）に挟んでも、その日の印を落とさない（/cross-review の Claude）。
    #[test]
    fn bookmark_is_marked_while_the_arbiter_is_parked() {
        let anchor = T_1859Z - 120_000;
        let mut d = driver_with_frame(anchor);
        d.revoke();
        d.push_bookmark(T_1859Z, true);
        let mut wall = anchor;
        while wall < T_1859Z + 5_000 {
            wall += 1_000;
            d.tick(&env(wall), &mut ids());
        }
        assert!(d
            .day_question()
            .expect("parked")
            .bookmarked_on(DAY_2026_11_06));
    }

    /// 戻る時の感じ（条件 17）: 対象の日に挟んでいれば 2 つ目を出し、答えを行に残す。挟んでいなければ出さない。
    #[test]
    fn day_card_asks_return_only_for_a_bookmarked_target_day() {
        let mut d = driver_with_frame(1_000_000);
        d.day_question_mut().expect("q").mark_bookmarked(5);
        show_day(&mut d, 2_000_000, 1);
        assert!(d.day_card().is_some_and(|c| c.ask_return));
        assert!(matches!(
            d.visible_card(false),
            S1CardView::Day {
                ask_return: true,
                ..
            }
        ));
        let r = d
            .day_row_for_close(
                1,
                2_050_000,
                Some(4),
                Some(2),
                DayClosedBy::Answer,
                None,
                None,
            )
            .unwrap();
        assert!(r.return_asked && r.return_feel == Some(2));
        // 2 つ目だけ答えない
        let r = d
            .day_row_for_close(1, 2_050_000, Some(4), None, DayClosedBy::Answer, None, None)
            .unwrap();
        assert!(r.answered && r.return_asked && r.return_feel.is_none());
        // 範囲外・閉じたときは残さない
        let r = d
            .day_row_for_close(
                1,
                2_050_000,
                Some(4),
                Some(6),
                DayClosedBy::Answer,
                None,
                None,
            )
            .unwrap();
        assert!(r.return_feel.is_none());
        let r = d
            .day_row_for_close(
                1,
                2_050_000,
                None,
                Some(3),
                DayClosedBy::Dismiss,
                None,
                None,
            )
            .unwrap();
        assert!(r.return_asked && r.return_feel.is_none());
        d.commit_day_close(1, true);

        // 挟んでいない日: 出さない・送られても残さない
        show_day_for(&mut d, 3_000_000, 2, 6);
        assert!(d.day_card().is_some_and(|c| !c.ask_return));
        let r = d
            .day_row_for_close(
                2,
                3_050_000,
                Some(4),
                Some(3),
                DayClosedBy::Answer,
                None,
                None,
            )
            .unwrap();
        assert!(!r.return_asked && r.return_feel.is_none());
    }

    /// 拾い直し（前の日について翌日に尋ねる）でも、対象の日に挟んでいれば出す（判断 2）。
    #[test]
    fn pickup_card_asks_return_for_the_previous_bookmarked_day() {
        let mut d = driver_with_frame(1_000_000);
        d.day_question_mut().expect("q").mark_bookmarked(4);
        d.apply(
            &[Action::ShowDayQuestion {
                card_id: 7,
                target_day: 4,
                trigger: DayTrigger::Pickup,
                delayed: true,
                in_window: false,
            }],
            2_000_000,
            &mut ids(),
        );
        assert!(d.day_card().is_some_and(|c| c.ask_return && c.delayed));
    }

    /// しおりの間の無作為の候補は `bookmark` で記録され、枠を作り直しても挟んだ状態が続く。
    #[test]
    fn bookmark_suppresses_and_survives_a_new_frame() {
        let anchor = 1_000_000;
        let mut d = driver_with_frame(anchor);
        d.push_bookmark(anchor + 1, true);
        let mut wall = anchor;
        let mut reasons = Vec::new();
        let mut restarted = false;
        while wall < anchor + 6 * 3_600_000 {
            wall += 1_000;
            if !restarted && wall > anchor + 3_600_000 {
                // ★ 枠を作り直す（同意の取り直しなど）: 状態は駆動役が持つので消えない
                d.start_frame(1, wall - S1_TICK_LAG_MS, 9, ArbiterConfig::default());
                restarted = true;
            }
            d.push_press(wall - 1_500);
            for e in d.tick(&env(wall), &mut ids()) {
                match e {
                    Effect::Suppressed { reason, .. } => reasons.push(reason),
                    Effect::Assigned { .. } => panic!("しおりの間に問いを出した"),
                    _ => {}
                }
            }
        }
        assert!(restarted);
        assert!(!reasons.is_empty());
        assert!(reasons.iter().all(|r| *r == SuppressReason::Bookmark));
    }

    /// 戻した後は、しおりの理由で抑えない。
    #[test]
    fn bookmark_return_lets_probes_through_again() {
        let anchor = 1_000_000;
        let mut d = driver_with_frame(anchor);
        d.push_bookmark(anchor + 1, true);
        d.push_bookmark(anchor + 2, false);
        let mut wall = anchor;
        let mut assigned = 0;
        while wall < anchor + 6 * 3_600_000 {
            wall += 1_000;
            d.push_press(wall - 1_500);
            for e in d.tick(&env(wall), &mut ids()) {
                match e {
                    Effect::Suppressed { reason, .. } => {
                        assert_ne!(reason, SuppressReason::Bookmark)
                    }
                    Effect::Assigned { .. } => {
                        assigned += 1;
                        // 答えて閉じる
                        let id = d.probe.as_ref().map(|p| p.probe_id.clone()).unwrap();
                        d.close_probe(&id);
                    }
                    _ => {}
                }
            }
        }
        assert!(assigned > 0);
    }

    // ---- 伏せと出し直し（引き継ぎ §2 の 8） ----

    fn show_day(d: &mut S1Driver, wall: u64, card_id: u64) {
        show_day_for(d, wall, card_id, 5);
    }

    fn show_day_for(d: &mut S1Driver, wall: u64, card_id: u64, target_day: i64) {
        d.apply(
            &[Action::ShowDayQuestion {
                card_id,
                target_day,
                trigger: DayTrigger::EveningIdle,
                delayed: false,
                in_window: true,
            }],
            wall,
            &mut ids(),
        );
    }

    #[test]
    fn random_probe_hides_day_card_and_it_returns_after_answer() {
        let mut d = driver_with_frame(1_000_000);
        show_day(&mut d, 2_000_000, 3);
        assert!(matches!(
            d.visible_card(false),
            S1CardView::Day { card_id: 3, .. }
        ));
        assert_eq!(
            d.open_card_for_arbiter(),
            Some(OpenCard::Day { target_day: 5 })
        );

        let fx = d.apply(
            &[Action::FireProbe {
                stratum: Stratum::Random,
                scheduled_ts: 2_100_000,
                arm: None,
            }],
            2_100_500,
            &mut ids(),
        );
        assert!(fx.iter().any(|e| matches!(e, Effect::Assigned { .. })));
        // 伏せている間: 画面はプローブ、調停器には Random
        let S1CardView::Probe { probe_id, .. } = d.visible_card(false) else {
            panic!("probe should be visible");
        };
        assert_eq!(d.open_card_for_arbiter(), Some(OpenCard::Random));
        // 答えてプローブを閉じる → 日の問いが同じ番号で戻る。`on_closed` は呼ばれていない
        d.close_probe(&probe_id);
        assert!(matches!(
            d.visible_card(false),
            S1CardView::Day { card_id: 3, .. }
        ));
        assert_eq!(d.day_card().map(|c| c.card_id), Some(3));
    }

    /// 鏡の課題のカードは最も低い順（プローブ > 日の問い > 課題）。伏せられても通し番号は変わらない。
    #[test]
    fn mirror_card_is_shown_below_probe_and_day_and_returns() {
        let mut d = driver_with_frame(1_000_000);
        assert_eq!(d.open_mirror(7).len(), 1);
        assert!(d.open_mirror(8).is_empty(), "1 枚まで");
        assert_eq!(d.visible_card(false), S1CardView::Mirror { session: 7 });
        assert_eq!(
            d.visible_card(true),
            S1CardView::None,
            "一時停止では出さない"
        );
        assert_eq!(d.open_card_for_arbiter(), None, "調停器には知らせない");
        d.apply(
            &[Action::FireProbe {
                stratum: Stratum::Random,
                scheduled_ts: 2_100_000,
                arm: None,
            }],
            2_100_500,
            &mut ids(),
        );
        let S1CardView::Probe { probe_id, .. } = d.visible_card(false) else {
            panic!("probe should hide the task");
        };
        d.close_probe(&probe_id);
        assert_eq!(d.visible_card(false), S1CardView::Mirror { session: 7 });
        assert!(d.close_mirror(8).is_empty(), "別の番号では閉じない");
        assert_eq!(d.close_mirror(7).len(), 1);
        assert_eq!(d.visible_card(false), S1CardView::None);
        // 同意の前（枠が無い）には開かない
        let mut fresh = S1Driver::new(DayQuestion::new(DayState::default()), &env(1_000_000));
        assert!(fresh.open_mirror(1).is_empty());
    }

    /// 判断 9: 本人が答えた・閉じたときだけ。終了の補助・確かめ用・日の切れ目では出さない。
    #[test]
    fn mirror_is_due_only_after_a_person_closes_a_real_day_card() {
        let card = DayCard {
            card_id: 1,
            target_day: 5,
            trigger: DayTrigger::EveningIdle,
            delayed: false,
            in_window: true,
            shown_ts: 1,
            quit_flow: false,
            debug: false,
            ask_return: false,
        };
        assert!(mirror_due_after_day_close(&card, DayClosedBy::Answer));
        assert!(mirror_due_after_day_close(&card, DayClosedBy::Dismiss));
        assert!(!mirror_due_after_day_close(&card, DayClosedBy::DayEnd));
        assert!(!mirror_due_after_day_close(&card, DayClosedBy::Quit));
        let quit = DayCard {
            quit_flow: true,
            ..card
        };
        assert!(!mirror_due_after_day_close(&quit, DayClosedBy::Answer));
        let debug = DayCard {
            debug: true,
            ..card
        };
        assert!(!mirror_due_after_day_close(&debug, DayClosedBy::Answer));
    }

    #[test]
    fn day_close_calls_on_closed_once_and_records_answer() {
        let mut d = driver_with_frame(1_000_000);
        show_day(&mut d, 2_000_000, 1);
        let row = d
            .day_row_for_close(
                1,
                2_050_000,
                Some(4),
                None,
                DayClosedBy::Answer,
                Some(900),
                Some(1500),
            )
            .expect("row");
        assert!(row.answered);
        assert_eq!(row.motivation, Some(4));
        assert_eq!(row.shown_ts, 2_000_000);
        assert!(row.in_eod_window);
        d.commit_day_close(1, true);
        assert!(d.day_card().is_none());
        // ★ 答えた日として状態に残る（on_closed が回答を受けた）
        let st = d.day_question().and_then(DayQuestion::state).unwrap();
        assert!(st.days.get(&5).is_some_and(|r| r.answered));
        // 2 度目は何もしない（番号が無い）
        assert!(d.commit_day_close(1, true).is_empty());
    }

    #[test]
    fn day_row_rejects_out_of_range_and_unanswered_motivation() {
        let mut d = driver_with_frame(1_000_000);
        show_day(&mut d, 2_000_000, 1);
        let r = d
            .day_row_for_close(1, 2_050_000, Some(9), None, DayClosedBy::Answer, None, None)
            .unwrap();
        assert!(!r.answered && r.motivation.is_none());
        let r = d
            .day_row_for_close(
                1,
                2_050_000,
                Some(3),
                None,
                DayClosedBy::Dismiss,
                None,
                None,
            )
            .unwrap();
        assert!(
            !r.answered && r.motivation.is_none(),
            "閉じたなら回答は書かない"
        );
        assert!(d
            .day_row_for_close(2, 2_050_000, Some(3), None, DayClosedBy::Answer, None, None)
            .is_none());
    }

    #[test]
    fn close_day_question_ignores_unknown_card_id_and_writes_day_end() {
        let mut d = driver_with_frame(1_000_000);
        show_day(&mut d, 2_000_000, 4);
        let fx = d.apply(
            &[Action::CloseDayQuestion {
                card_id: Some(99),
                target_day: 5,
                closed_by: DayClosedBy::DayEnd,
            }],
            3_000_000,
            &mut ids(),
        );
        assert!(fx.is_empty(), "持っていない番号は無視");
        assert!(d.day_card().is_some());
        let fx = d.apply(
            &[Action::CloseDayQuestion {
                card_id: Some(4),
                target_day: 5,
                closed_by: DayClosedBy::DayEnd,
            }],
            3_000_000,
            &mut ids(),
        );
        let row = fx
            .iter()
            .find_map(|e| match e {
                Effect::DayRow(r) => Some(*r),
                _ => None,
            })
            .expect("day_end row");
        assert_eq!(row.closed_by, DayClosedBy::DayEnd);
        assert!(!row.answered);
        assert!(d.day_card().is_none());
        // `card_id: None`（駆動役だけが持っていた）でも閉じる
        show_day(&mut d, 3_100_000, 6);
        let fx = d.apply(
            &[Action::CloseDayQuestion {
                card_id: None,
                target_day: 5,
                closed_by: DayClosedBy::DayEnd,
            }],
            4_000_000,
            &mut ids(),
        );
        assert!(fx.iter().any(|e| matches!(e, Effect::DayRow(_))));
    }

    // ---- 差し替え ----

    #[test]
    fn supersede_then_fire_keeps_old_strat_id_and_opens_random() {
        let mut d = driver_with_frame(1_000_000);
        d.apply(
            &[Action::FireProbe {
                stratum: Stratum::LowOperationEnd,
                scheduled_ts: 2_000_000,
                arm: None,
            }],
            2_000_000,
            &mut ids(),
        );
        let old = d.probe.clone().unwrap();
        let mut gen = ids();
        let _ = gen();
        let fx = d.apply(
            &[
                Action::SupersedeOpenStrat,
                Action::FireProbe {
                    stratum: Stratum::Random,
                    scheduled_ts: 2_200_000,
                    arm: None,
                },
            ],
            2_200_100,
            &mut gen,
        );
        let sup = fx
            .iter()
            .find_map(|e| match e {
                Effect::Unanswered {
                    card,
                    by: Unanswered::Superseded,
                    ..
                } => Some(card.clone()),
                _ => None,
            })
            .expect("superseded");
        assert_eq!(sup.probe_id, old.probe_id);
        assert_eq!(d.probe.as_ref().map(|p| p.stratum), Some(Stratum::Random));
        assert_ne!(d.probe.as_ref().unwrap().probe_id, old.probe_id);
    }

    #[test]
    fn supersede_never_touches_a_random_card() {
        let mut d = driver_with_frame(1_000_000);
        d.apply(
            &[Action::FireProbe {
                stratum: Stratum::Random,
                scheduled_ts: 2_000_000,
                arm: None,
            }],
            2_000_000,
            &mut ids(),
        );
        let fx = d.apply(&[Action::SupersedeOpenStrat], 2_000_500, &mut ids());
        assert!(fx.is_empty());
        assert!(d.probe.is_some());
    }

    #[test]
    fn assigned_elapsed_is_from_anchor_and_window_is_random_probe_window() {
        let mut d = driver_with_frame(1_000_000);
        let fx = d.apply(
            &[Action::FireProbe {
                stratum: Stratum::Resumption,
                scheduled_ts: 1_500_000,
                arm: None,
            }],
            1_500_000,
            &mut ids(),
        );
        assert!(fx.iter().any(|e| matches!(
            e,
            Effect::Assigned {
                probe_id,
                scheduled_ts: 1_500_000,
                session_elapsed_ms: 500_000,
                stratum: Stratum::Resumption,
                debug: false,
            } if probe_id == "ID00000000000001"
        )));
        let p = d.probe.clone().unwrap();
        assert_eq!(
            (p.window_start_ms, p.window_end_ms),
            (1_500_000 - 31_000, 1_500_000 - 1_000)
        );
    }

    // ---- 一時停止・終了・取り消し ----

    #[test]
    fn pause_ends_probe_and_hides_everything() {
        let mut d = driver_with_frame(1_000_000);
        show_day(&mut d, 2_000_000, 1);
        d.apply(
            &[Action::FireProbe {
                stratum: Stratum::Random,
                scheduled_ts: 2_100_000,
                arm: None,
            }],
            2_100_000,
            &mut ids(),
        );
        let fx = d.on_pause_requested(2_200_000, JST);
        // ★ 開いていた問いのカードは `ended` の 1 行だけ（2026-12-09 から。日の問いの行は書かない）
        assert!(
            fx.iter()
                .all(|e| matches!(e, Effect::CardChanged | Effect::Unanswered { .. })),
            "{fx:?}"
        );
        assert_eq!(unanswered(&fx), vec![(2_200_000, Unanswered::Ended)]);
        assert!(d.probe.is_none());
        assert_eq!(d.visible_card(true), S1CardView::None);
        // 日の問いは持ったまま（再開で戻る）
        assert!(matches!(d.visible_card(false), S1CardView::Day { .. }));
    }

    #[test]
    fn short_pause_inside_one_second_is_seen_as_resume() {
        let mut d = driver_with_frame(1_000_000);
        let mut e = env(2_000_000);
        d.tick(&e, &mut ids());
        // 止めてすぐ再開（epoch が 2 進み、今は再開）
        e.wall_ms += 1000;
        e.pause_epoch = 2;
        let fx = d.tick(&e, &mut ids());
        assert!(fx.iter().any(|x| matches!(x, Effect::CardChanged)));
        assert!(!d.pause_handled);
    }

    #[test]
    fn finish_before_end_writes_quit_row_and_drops_probe() {
        let mut d = driver_with_frame(1_000_000);
        show_day(&mut d, 2_000_000, 2);
        d.apply(
            &[Action::FireProbe {
                stratum: Stratum::Random,
                scheduled_ts: 2_100_000,
                arm: None,
            }],
            2_100_000,
            &mut ids(),
        );
        let fx = d.finish_before_end(2_300_000);
        let rows: Vec<_> = fx
            .iter()
            .filter_map(|e| match e {
                Effect::DayRow(r) => Some(*r),
                _ => None,
            })
            .collect();
        assert_eq!(rows.len(), 1);
        assert_eq!(rows[0].closed_by, DayClosedBy::Quit);
        assert!(!rows[0].answered);
        // ★ 開いていた問いのカードは `ended` で 1 行（2026-12-09・行なしで下ろさない）
        assert_eq!(unanswered(&fx), vec![(2_300_000, Unanswered::Ended)]);
        assert!(d.probe.is_none() && d.day.is_none());
    }

    #[test]
    fn revoke_writes_no_rows_and_stops_the_arbiter() {
        let mut d = driver_with_frame(1_000_000);
        show_day(&mut d, 2_000_000, 1);
        d.apply(
            &[Action::FireProbe {
                stratum: Stratum::Random,
                scheduled_ts: 2_100_000,
                arm: None,
            }],
            2_100_000,
            &mut ids(),
        );
        let fx = d.revoke();
        assert!(fx
            .iter()
            .all(|e| matches!(e, Effect::CardChanged | Effect::SaveDayState(_))));
        assert!(!d.is_active());
        assert_eq!(d.visible_card(false), S1CardView::None);
        // 取り消しの後は tick しても行が出ない
        let fx = d.tick(&env(9_000_000), &mut ids());
        assert!(fx
            .iter()
            .all(|e| matches!(e, Effect::CardChanged | Effect::SaveDayState(_))));
    }

    // ---- 枠の作り直しと入力 ----

    #[test]
    fn restart_frame_keeps_day_card_numbering() {
        // JST 2026-11-07 18:00 の壁時計（日の問いの時間帯の中）
        let wall = T_1859Z + 14 * 3600 * 1000 + 60_000;
        let (d1, minute) = local_clock(wall, JST);
        assert_eq!(minute, 18 * 60);
        let next_day_wall = wall + 24 * 3600 * 1000;
        let d2 = local_clock(next_day_wall, JST).0;
        let seen = DayRecord {
            seen_keys: true,
            ..DayRecord::default()
        };
        let mut state = DayState::default();
        state.days.insert(d1, seen);
        state.days.insert(d2, seen);
        let mut d = S1Driver::new(DayQuestion::new(state.clone()), &env(1_000_000));
        d.start_frame(0, 1_000_000, 7, ArbiterConfig::default());
        let (asked, _) = d.on_quit(wall, JST, false);
        assert!(asked);
        let first = d.day_card().unwrap().card_id;
        d.commit_day_close(first, false);
        d.start_frame(1, 5_000_000, 8, ArbiterConfig::default());
        assert_eq!(d.frame_gen(), Some(1));
        // 次の日の終了の補助では、番号が続き番号になる（1 に戻らない）
        let (asked, _) = d.on_quit(next_day_wall, JST, false);
        assert!(asked);
        assert_eq!(d.day_card().unwrap().card_id, first + 1);
        // 陰性の対照: 新しい DayQuestion から作り直すと番号は 1 に戻る（into_day_question が要る理由）
        let mut fresh = S1Driver::new(DayQuestion::new(state), &env(1_000_000));
        fresh.start_frame(0, 1_000_000, 7, ArbiterConfig::default());
        let (asked, _) = fresh.on_quit(next_day_wall, JST, false);
        assert!(asked);
        assert_eq!(fresh.day_card().unwrap().card_id, 1);
    }

    #[test]
    fn split_due_keeps_future_inputs_for_next_tick() {
        let mut pending = vec![30, 10, 50, 20];
        let mut out = Vec::new();
        split_due(&mut pending, 25, &mut out);
        assert_eq!(out, vec![10, 20]);
        assert_eq!(pending, vec![30, 50]);
    }

    #[test]
    fn tick_passes_lagged_time_and_only_due_presses() {
        let mut d = driver_with_frame(1_000_000);
        let wall = 1_100_000;
        d.push_press(wall - 1_000); // まだ遅れの中（次の tick）
        d.push_press(wall - 3_000); // 渡る
        d.tick(&env(wall), &mut ids());
        assert_eq!(d.presses, vec![wall - 1_000]);
    }

    #[test]
    fn no_rows_before_a_frame_exists() {
        let mut d = S1Driver::new(DayQuestion::new(DayState::default()), &env(0));
        d.push_press(10);
        let fx = d.tick(&env(5_000_000), &mut ids());
        assert!(fx.iter().all(|e| matches!(e, Effect::SaveDayState(_))));
        assert_eq!(d.visible_card(false), S1CardView::None);
        assert!(d.presses.is_empty());
    }

    #[test]
    fn debug_day_card_id_fits_js_number_and_leaves_state_alone() {
        let mut d = driver_with_frame(1_000_000);
        d.debug_show_day(T_1859Z, JST, false);
        let id = d.day_card().unwrap().card_id;
        // ★ 画面の JavaScript の数で丸められない（2^53 未満）
        assert!(id < (1u64 << 53));
        let before = d.day_question().and_then(DayQuestion::state).cloned();
        let row = d
            .day_row_for_close(
                id,
                T_1859Z + 5_000,
                Some(4),
                None,
                DayClosedBy::Answer,
                None,
                None,
            )
            .unwrap();
        assert!(row.answered);
        d.commit_day_close(id, true);
        assert!(d.day_card().is_none());
        // ★ 確かめ用のカードは日の問いの状態（その日に答えたか）を変えない
        assert_eq!(
            d.day_question().and_then(DayQuestion::state).cloned(),
            before
        );
        // 同意の前（枠が無い）は確かめ用のカードも出さない
        let mut idle = S1Driver::new(DayQuestion::new(DayState::default()), &env(0));
        assert!(idle.debug_show_day(T_1859Z, JST, false).is_empty());
        assert!(idle
            .debug_show_probe(T_1859Z, Stratum::Random, "ID00000000000009".into())
            .is_empty());
    }

    /// M5 の 3 本目の判断 3: 確かめ用のカードの行だけに印が立ち、本物のカードには立たない。
    #[test]
    fn debug_cards_mark_their_rows_and_real_cards_do_not() {
        let mut d = driver_with_frame(1_000_000);
        let fx = d.debug_show_probe(T_1859Z, Stratum::Random, "ID00000000000009".into());
        assert!(fx
            .iter()
            .any(|e| matches!(e, Effect::Assigned { debug: true, .. })));
        assert!(!fx
            .iter()
            .any(|e| matches!(e, Effect::Assigned { debug: false, .. })));
        assert!(d.probe_card("ID00000000000009").unwrap().debug);
        d.close_probe("ID00000000000009");

        d.debug_show_day(T_1859Z, JST, false);
        let id = d.day_card().unwrap().card_id;
        let row = d
            .day_row_for_close(
                id,
                T_1859Z + 5_000,
                None,
                None,
                DayClosedBy::Dismiss,
                None,
                None,
            )
            .unwrap();
        assert!(row.debug);

        // 本物のカード（調停器の発火）は印を持たない
        let mut real = driver_with_frame(1_000_000);
        let fx = real.apply(
            &[Action::FireProbe {
                stratum: Stratum::Random,
                scheduled_ts: 1_500_000,
                arm: None,
            }],
            1_500_000,
            &mut ids(),
        );
        assert!(fx
            .iter()
            .any(|e| matches!(e, Effect::Assigned { debug: false, .. })));
        assert!(!real.probe.as_ref().unwrap().debug);
    }

    #[test]
    fn failed_frame_and_save_are_retried_next_tick() {
        let mut d = driver_with_frame(1_000_000);
        assert_eq!(d.frame_gen(), Some(0));
        d.forget_frame();
        assert_eq!(d.frame_gen(), None, "枠を作り直させる");
        // 状態を変えてから保存の失敗を知らせると、次の tick でもう一度 SaveDayState が出る
        d.push_press(2_000_000);
        let fx = d.tick(&env(2_010_000), &mut ids());
        assert!(fx.iter().any(|e| matches!(e, Effect::SaveDayState(_))));
        let fx = d.tick(&env(2_011_000), &mut ids());
        assert!(
            !fx.iter().any(|e| matches!(e, Effect::SaveDayState(_))),
            "変わらなければ出ない"
        );
        d.mark_unsaved();
        let fx = d.tick(&env(2_012_000), &mut ids());
        assert!(
            fx.iter().any(|e| matches!(e, Effect::SaveDayState(_))),
            "失敗の後は書き直す"
        );
    }

    #[test]
    fn view_hides_internal_fields() {
        let mut d = driver_with_frame(1_000_000);
        d.apply(
            &[Action::FireProbe {
                stratum: Stratum::LowOperationEnd,
                scheduled_ts: 2_000_000,
                arm: None,
            }],
            2_000_000,
            &mut ids(),
        );
        let json = serde_json::to_string(&d.visible_card(false)).unwrap();
        assert!(json.contains("\"kind\":\"probe\""));
        assert!(!json.contains("stratum") && !json.contains("low_operation"));
    }

    // ---- 答え方（ADR-058: 手応えを 1 回押せば閉じる。途中まで答えたカードは無い） ----

    fn fire_card(d: &mut S1Driver, stratum: Stratum, wall: u64) -> String {
        d.apply(
            &[Action::FireProbe {
                stratum,
                scheduled_ts: wall,
                arm: None,
            }],
            wall,
            &mut ids(),
        );
        d.open_probe().expect("card").probe_id.clone()
    }

    /// 開いているカードを差し替え・一時停止・終了で下ろしても、答えの行（progress_label）を書く出来事は出ない
    /// （答えはコマンドが書いて閉じる。差し替えは superseded、一時停止・終了は ended）。
    #[test]
    fn closing_an_open_card_never_writes_an_answer() {
        let only_card_or_superseded = |fx: &[Effect]| {
            fx.iter()
                .all(|e| matches!(e, Effect::CardChanged | Effect::Unanswered { .. }))
        };
        let mut d = driver_with_frame(1_000_000);
        fire_card(&mut d, Stratum::Random, 2_000_000);
        let fx = d.on_pause_requested(2_005_000, JST);
        assert!(only_card_or_superseded(&fx), "{fx:?}");
        assert!(d.open_probe().is_none());

        let mut d = driver_with_frame(1_000_000);
        fire_card(&mut d, Stratum::Random, 2_000_000);
        d.finish_before_end(2_005_000);
        assert!(d.open_probe().is_none());

        let mut d = driver_with_frame(1_000_000);
        fire_card(&mut d, Stratum::LowOperationEnd, 2_000_000);
        let fx = d.apply(&[Action::SupersedeOpenStrat], 2_005_000, &mut ids());
        assert_eq!(unanswered(&fx), vec![(2_005_000, Unanswered::Superseded)]);
        assert!(only_card_or_superseded(&fx), "{fx:?}");
    }

    /// カードを出した時刻を持つ（`latency_ms` の起点・ADR-057 D4 を引き継ぐ）。
    #[test]
    fn the_card_keeps_the_time_it_was_shown() {
        let mut d = driver_with_frame(1_000_000);
        let id = fire_card(&mut d, Stratum::Random, 2_000_000);
        assert_eq!(d.open_probe().unwrap().shown_ts, 2_000_000);
        assert!(!d.close_probe(&id).is_empty());
        assert!(d.close_probe(&id).is_empty(), "二度目は何もしない");
    }

    /// 画面に送るのはカードの id と窓だけ（問いの段・層・答えは送らない）。
    #[test]
    fn probe_view_carries_only_the_id_and_window() {
        let mut d = driver_with_frame(1_000_000);
        fire_card(&mut d, Stratum::Random, 2_000_000);
        let v = serde_json::to_value(d.visible_card(false)).unwrap();
        let mut keys: Vec<_> = v.as_object().unwrap().keys().cloned().collect();
        keys.sort();
        assert_eq!(
            keys,
            ["kind", "probe_id", "window_end_ms", "window_start_ms"],
            "{v}"
        );
    }

    // ---- 期限と終わりの行（2026-12-09・`.steering/20261209-s1-open-card-expiry-and-config-gate/`） ----

    /// 答えのないまま閉じた出来事（時刻・理由）の列。
    fn unanswered(fx: &[Effect]) -> Vec<(u64, Unanswered)> {
        fx.iter()
            .filter_map(|e| match e {
                Effect::Unanswered { t, by, .. } => Some((*t, *by)),
                _ => None,
            })
            .collect()
    }

    /// 1 秒ごとに tick して (壁時計, 出来事) を集める。
    fn run_ticks(d: &mut S1Driver, from: u64, to: u64) -> Vec<(u64, Effect)> {
        let mut out = Vec::new();
        let mut ids = ids();
        let mut wall = from;
        while wall <= to {
            for e in d.tick(&env(wall), &mut ids) {
                out.push((wall, e));
            }
            wall += 1_000;
        }
        out
    }

    /// 期限の前は開いたまま、期限の tick で `expired` を 1 行出して下ろす（無作為・層化とも）。
    #[test]
    fn an_unanswered_card_expires_once_at_the_limit() {
        for stratum in [Stratum::Random, Stratum::LowOperationEnd] {
            let mut d = driver_with_frame(1_000_000);
            let shown = 2_000_000;
            fire_card(&mut d, stratum, shown);
            let limit = shown + S1_PROBE_CARD_EXPIRE_MS;
            let fx: Vec<Effect> = (shown + 1_000..limit)
                .step_by(1_000)
                .flat_map(|w| d.tick(&env(w), &mut ids()))
                .collect();
            assert!(
                unanswered(&fx).is_empty(),
                "{stratum:?}: 期限の前に下ろした"
            );
            assert!(d.open_probe().is_some());
            let fx = d.tick(&env(limit), &mut ids());
            assert_eq!(
                unanswered(&fx),
                vec![(limit, Unanswered::Expired)],
                "{stratum:?}"
            );
            assert!(fx.iter().any(|e| matches!(e, Effect::CardChanged)));
            assert!(d.open_probe().is_none());
            assert_eq!(d.visible_card(false), S1CardView::None);
            let fx = d.tick(&env(limit + 1_000), &mut ids());
            assert!(unanswered(&fx).is_empty(), "2 度目は出ない");
        }
    }

    /// 期限で下ろした後は、次の無作為の候補が `card_open` で抑えられずに出る。
    /// ★ 期限の守りを外すと（カードが開いたまま）、同じ候補が `card_open` で抑えられて赤になる。
    #[test]
    fn after_expiry_the_next_random_candidate_fires() {
        let anchor = 1_800_000_000_000;
        let mut d = driver_with_frame(anchor);
        // 打鍵を絶やさない（離席にしない）
        let horizon = anchor + 6 * 3_600_000;
        let mut t = anchor + 1_000;
        while t < horizon {
            d.push_press(t);
            t += 20_000;
        }
        let fx = run_ticks(&mut d, anchor + 1_000, horizon);
        let fires: Vec<u64> = fx
            .iter()
            .filter_map(|(w, e)| matches!(e, Effect::Assigned { .. }).then_some(*w))
            .collect();
        let expired: Vec<u64> = fx
            .iter()
            .filter_map(|(w, e)| {
                matches!(
                    e,
                    Effect::Unanswered {
                        by: Unanswered::Expired,
                        ..
                    }
                )
                .then_some(*w)
            })
            .collect();
        let card_open = fx
            .iter()
            .filter(|(_, e)| {
                matches!(
                    e,
                    Effect::Suppressed {
                        reason: SuppressReason::CardOpen,
                        stratum: Stratum::Random,
                        ..
                    }
                )
            })
            .count();
        assert!(fires.len() >= 2, "問いが 2 回以上出る: {fires:?}");
        // 答えないので、出たカードはどれも期限で下ろされる（最後の 1 枚は期限の前に終わりうる）
        assert!(expired.len() + 1 >= fires.len(), "{fires:?} {expired:?}");
        for (k, &w) in expired.iter().enumerate() {
            assert_eq!(w, fires[k] + S1_PROBE_CARD_EXPIRE_MS, "k={k}");
        }
        // 無作為の `card_open` は、カードが開いていた 10 分の中の候補だけ（期限の後の候補は抑えない）
        let open_spans: Vec<(u64, u64)> = fires
            .iter()
            .map(|&f| (f, f + S1_PROBE_CARD_EXPIRE_MS))
            .collect();
        for (w, e) in &fx {
            if let Effect::Suppressed {
                reason: SuppressReason::CardOpen,
                stratum: Stratum::Random,
                ..
            } = e
            {
                assert!(
                    open_spans.iter().any(|&(a, b)| *w > a && *w <= b),
                    "期限の後の候補を card_open で抑えた: {w}"
                );
            }
        }
        // 6 時間で、期限が無ければ 1 枚目のまま全部が card_open になる
        assert!(card_open < 20, "card_open {card_open}");
    }

    /// 一時停止で開いていた問いのカードは `ended` を 1 行出して下ろす（止める前の時刻）。
    #[test]
    fn pause_writes_one_ended_row_for_an_open_card() {
        let mut d = driver_with_frame(1_000_000);
        fire_card(&mut d, Stratum::Random, 2_000_000);
        let fx = d.on_pause_requested(2_005_000, JST);
        assert_eq!(unanswered(&fx), vec![(2_005_000, Unanswered::Ended)]);
        assert!(d.open_probe().is_none());
        // 開いていなければ行は出ない
        let fx = d.on_pause_requested(2_006_000, JST);
        assert!(unanswered(&fx).is_empty());
        let mut d = driver_with_frame(1_000_000);
        let fx = d.finish_before_end(2_300_000);
        assert!(unanswered(&fx).is_empty());
    }

    /// 同意の取り消しでは、開いていたカードにも行を書かない（ADR-057 D3）。
    #[test]
    fn revoke_writes_no_unanswered_row() {
        let mut d = driver_with_frame(1_000_000);
        fire_card(&mut d, Stratum::Random, 2_000_000);
        let fx = d.revoke();
        assert!(unanswered(&fx).is_empty());
        let fx = run_ticks(
            &mut d,
            2_001_000,
            2_000_000 + S1_PROBE_CARD_EXPIRE_MS + 5_000,
        );
        assert!(fx
            .iter()
            .all(|(_, e)| !matches!(e, Effect::Unanswered { .. })));
    }

    /// 差し替えで閉じた層化のカードは、後で期限・終わりの行を出さない（1 枚に 1 行）。
    #[test]
    fn a_superseded_card_gets_no_second_row() {
        let mut d = driver_with_frame(1_000_000);
        fire_card(&mut d, Stratum::LowOperationEnd, 2_000_000);
        let fx = d.apply(
            &[
                Action::SupersedeOpenStrat,
                Action::FireProbe {
                    stratum: Stratum::Random,
                    scheduled_ts: 2_100_000,
                    arm: None,
                },
            ],
            2_100_000,
            &mut ids(),
        );
        assert_eq!(unanswered(&fx), vec![(2_100_000, Unanswered::Superseded)]);
        // 層化のカードの期限（2_000_000 + 10 分）では何も出ず、無作為のカードの期限で 1 行
        let fx = run_ticks(&mut d, 2_101_000, 2_100_000 + S1_PROBE_CARD_EXPIRE_MS);
        let rows: Vec<(u64, Unanswered)> = fx
            .iter()
            .filter_map(|(_, e)| match e {
                Effect::Unanswered { t, by, .. } => Some((*t, *by)),
                _ => None,
            })
            .collect();
        assert_eq!(
            rows,
            vec![(2_100_000 + S1_PROBE_CARD_EXPIRE_MS, Unanswered::Expired)]
        );
    }
}
