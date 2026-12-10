//! 手跡（段 1 の後期・ADR-051）の駆動役の純粋な部分（`s1_driver.rs` の作法）。
//!
//! Tauri・logger・OS API を持たない。IO は `HandmarkFs`（1a）越し。`lib.rs` の駆動スレッド（250 ms）と
//! コマンド・トレイが、ここが返す [`Effect`] を行・窓・トレイに変える。
//!
//! 設計の一次は `.steering/20261108-handmark-stage1-late-pr1/design-1b.md` §1。
//!
//! ## 時刻
//!
//! 打鍵の時刻（`InputEvent` の `timestamp`）と `now` は同じ時計（UTC の ms）。状態は「`now − 500 ms`」までしか
//! 進めない（判断 7-3）。届いた打鍵は時刻の順に溜め、進めるときに入れる。500 ms 以内の遅れなら、記録の打鍵から
//! `analysis::handmark::state::replay_live` で再現した状態と `to_bits` で一致する。

use crate::analysis::handmark::assignment::Assigned;
use crate::analysis::handmark::day::PointerInput;
use crate::analysis::handmark::gate::{CloseReason, Decision, RECHECK_MS};
use crate::analysis::handmark::mirror::replay::MirrorStage;
use crate::analysis::handmark::mirror::symbol::MirrorParams;
use crate::analysis::handmark::state::{Stage, StageState, LIVE_LAG_MS};
use crate::analysis::handmark::stopped::{stopped_view, StopGate, StoppedCfg, StoppedFrame};
use crate::handmark_store::{
    rewrite_or_remove, scrub_state_file, turn_input_off, turn_input_on, turn_off, turn_on,
    Evaluation, HandmarkFs,
};
use crate::logger::HandmarkDayRow;
use crate::redaction::{handmark_subtractions, HandmarkSnap, HandmarkSubs};

/// 行を書く間隔（その日の累計の写し）。
pub const ROW_MS: u64 = 300_000;
/// 刻みの間隔がこれを超えたら時計の飛びとみなす（1 日）。
pub const CLOCK_JUMP_MS: u64 = 86_400_000;
/// 刻みの間がこれを超えたら、その間は出ていた時間に足さない(スリープ)。
pub const SLEEP_GAP_MS: u64 = 2_000;
/// 溜める打鍵の上限（駆動スレッドが止まっていても膨らまないように）。
const MAX_PENDING: usize = 8192;

/// 手跡の描き方（ADR-060 D6）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum StageMode {
    /// 今までの連続の手跡（`state.rs`・250 ms ごとに出す・カーソルとクリックも描く）。前の版の記録の描き直しとテストに残す。
    Continuous,
    /// 鏡（`mirror/`）: 窓ごとに b ビットの記号だけで描き、状態は窓につき 1 回出す。カーソルとクリックの経路は閉じる（判断 1）。
    Mirror(MirrorParams),
}

impl StageMode {
    /// 窓（TS）が、届いた状態へ寄せる時間。鏡では「前に受け取った目標から」この時間で寄せる（proof.md の仮定 A2）。
    /// 連続の手跡は `None`（今までどおり 250 ms・表示中の値から）。
    /// 鏡は次の状態が届く前に寄せ終わるよう、窓の長さから駆動の刻み（250 ms）を引く。
    pub fn span_ms(self) -> Option<u64> {
        match self {
            Self::Continuous => None,
            Self::Mirror(p) => Some(p.window.ms().saturating_sub(250).max(250)),
        }
    }

    /// カーソルとクリックを描いてよいか。
    pub fn pointer_allowed(self) -> bool {
        matches!(self, Self::Continuous)
    }

    /// 記録の `meta`（session_start）に足す描き方の断片（判断 19・机上の道具が走行ごとの描き方を知るため）。
    /// 値は型と定数だけから作る（外の文字列が JSON を壊す経路は無い）。
    pub fn meta_fragment(self) -> String {
        match self {
            Self::Continuous => r#","handmark_stage":"continuous""#.to_string(),
            Self::Mirror(p) => format!(
                r#","handmark_stage":"mirror","handmark_bits":{},"handmark_window_ms":{}"#,
                p.bits.get(),
                p.window.ms()
            ),
        }
    }
}

/// 本番の手跡の描き方（判断 5: 鏡・b=2・窓 2 秒）。`lib.rs` が駆動役を作るときと、窓へ寄せの時間を配るときに使う。
pub const LIVE_MODE: StageMode = StageMode::Mirror(MirrorParams::ALWAYS_ON);

/// 駆動役が持つ段。
#[derive(Debug, Clone)]
enum LiveStage {
    Continuous(Box<Stage>),
    Mirror(MirrorStage),
}

impl LiveStage {
    fn state(&self) -> StageState {
        match self {
            Self::Continuous(s) => s.state(),
            Self::Mirror(s) => s.state(),
        }
    }

    fn press(&mut self, t: u64) {
        match self {
            Self::Continuous(s) => s.press(t),
            Self::Mirror(s) => s.press(t),
        }
    }
}

/// トレイの項目。手跡の語と状態の名前は被験者に見せない（文言は「やめる」／「描く」）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum TrayItem {
    Hidden,
    /// 出ているので「やめる」。
    Stop,
    /// 今日は切ってあるので「描く」。
    Restore,
}

impl TrayItem {
    /// メニューの文言（`Hidden` は出さない）。
    pub fn label(self) -> Option<&'static str> {
        match self {
            TrayItem::Hidden => None,
            TrayItem::Stop => Some("やめる"),
            TrayItem::Restore => Some("描く"),
        }
    }
}

/// トレイの「ほかの窓をどける」の項目（窓を出している間だけ出す・handmark-reveal-count 判断 4）。
/// 文言は同意文書の語にそろえ、手跡の語と状態の名前を出さない。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum RevealItem {
    Hidden,
    /// どけていないので「ほかの窓をどける」。
    Reveal,
    /// どけているので「窓を戻す」。
    Return,
}

impl RevealItem {
    /// メニューの文言（`Hidden` は出さない）。
    pub fn label(self) -> Option<&'static str> {
        match self {
            RevealItem::Hidden => None,
            RevealItem::Reveal => Some("ほかの窓をどける"),
            RevealItem::Return => Some("窓を戻す"),
        }
    }
}

/// 窓の層が知らせる窓の様子(窓を作れない・出せないときは `Failed`)。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum WindowStatus {
    /// まだ分からない(出す依頼の直後)。
    Pending,
    /// 窓が出た。
    Shown,
    /// 窓を作れなかった・出せなかった。
    Failed,
}

/// 駆動役の出来事。
#[derive(Debug, Clone, PartialEq)]
pub enum Effect {
    OpenWindow {
        layout_seed: u32,
    },
    CloseWindow,
    State(StageState),
    /// 止まりの層（ADR-056）。研究者用の設定が入っているときだけ、`State` の直後に出す。
    Stopped(StoppedFrame),
    Row(HandmarkDayRow),
    TrayItem(TrayItem),
    /// ほかのアプリの窓をどける（`true`）・戻す（`false`）。どける側は、押した時に見えていたものだけを覚え、
    /// 戻す側はそれだけを戻す（覚えた一覧は OS の層のメモリにだけ置き、記録しない）。
    Reveal(bool),
    /// トレイの「ほかの窓をどける」／「窓を戻す」の項目。
    RevealItem(RevealItem),
    /// ポインタのスレッドへの入れ切り（窓を出している・カーソルが入っている・クリックが入っている）。
    /// 窓を開く・閉じる・入れ切りが変わる・日が変わる・門が閉じるたびに、その時点の値で 1 回出す。
    /// `open` は窓を出していること（全体の「やめる」で閉じれば false。入力ごとの状態は保つ）。
    PointerGate {
        open: bool,
        cursor: bool,
        click: bool,
    },
    /// しおり（ADR-059）: `Some` は挟んだ時点の 1 枚で止めて淡くする・`None` は戻す（1 枚を見せてから今へ移る）。
    /// ★ 止めた 1 枚は挟んだ時点の状態だけで決まり、離れていた長さに依らない。ファイルに書かない。
    Hold(Option<StageState>),
    /// 記録の一時停止の止め（ADR-061 D2）: `true` は背景と帯を今の 1 枚のまま描き変えない（濃さは変えない）・
    /// `false` は解く。窓を出している間の一時停止の入り・出と、一時停止中に窓を開いたときに 1 回ずつ出す。
    /// 窓を閉じたときは出さない（窓は閉じる知らせで止めを解く）。ファイルに書かない。
    Freeze(bool),
}

/// 出来事の行き先。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Destination {
    /// 記録（NDJSON）。
    Log,
    Window,
    Tray,
}

impl Effect {
    /// ★ 記録へ向かうのは `Row` だけ（網羅の match なので、足すと必ずここで決めることになる）。
    pub fn destination(&self) -> Destination {
        match self {
            Effect::Row(_) => Destination::Log,
            Effect::OpenWindow { .. }
            | Effect::CloseWindow
            | Effect::State(_)
            | Effect::Hold(_)
            | Effect::Freeze(_)
            | Effect::Stopped(_)
            | Effect::PointerGate { .. }
            | Effect::Reveal(_) => Destination::Window,
            Effect::TrayItem(_) | Effect::RevealItem(_) => Destination::Tray,
        }
    }
}

/// トレイの「カーソル」「クリック」の押下の照合（AppHandle を要らない純関数）。
///
/// `shown_checked` は押された項目の、メニューに出ていた印（入っていれば true）。`driver_items` は駆動役の
/// 今の状態（`input_items()`）。窓を出していない（`None`）・表示が古い（駆動役の今の状態が出ていた印と違う）
/// ときは `None`（何もしない）。そうでなければ `Some(on)`（`on` は入れる側 = 出ていた印の反対）。
pub fn decide_tray_input(
    shown_checked: bool,
    driver_items: Option<(bool, bool)>,
    input: PointerInput,
) -> Option<bool> {
    let (cursor_on, click_on) = driver_items?;
    let now_on = match input {
        PointerInput::Cursor => cursor_on,
        PointerInput::Click => click_on,
    };
    (now_on == shown_checked).then_some(!shown_checked)
}

/// 今日の評価から、トレイの項目を決める（出す日でない日に止める・戻すは意味を持たない）。
pub fn tray_item(ev: &Evaluation) -> TrayItem {
    match ev.decision {
        Decision::Open { .. } => TrayItem::Stop,
        Decision::Closed {
            reason: CloseReason::OffToday,
            assigned: Some(Assigned::LateFirst | Assigned::On),
        } => TrayItem::Restore,
        _ => TrayItem::Hidden,
    }
}

/// 駆動役。
pub struct HandmarkDriver {
    ev: Evaluation,
    s1_mode: bool,
    mode: StageMode,
    stage: Option<LiveStage>,
    /// 鏡: まだ窓へ送っていない、確定した窓の状態（最初の状態を含む・確定の順）。
    unsent: Vec<StageState>,
    /// 今の `Stage` の起点（これより前の打鍵は入れない・再生と同じ）。
    stage_t0: u64,
    pending: Vec<u64>,
    /// 今の `Stage` の描画の種（止まりの層の自律の動きにも使う・日の種）。
    stage_seed: u64,
    /// 止まりの層の設定（研究者用・`None` なら切ったままで `Effect::Stopped` を出さない）。
    stopped: Option<StoppedCfg>,
    /// 止まりの層の門（打鍵と一時停止の時刻だけ・設定に依らず保つ）。
    stop_gate: StopGate,
    /// 一時停止の始まり・終わりの時刻（打鍵と同じく `now − 500 ms` まで進めるときに入れる）。
    pending_pauses: Vec<(u64, bool)>,
    window_open: bool,
    /// 窓の層が「出た」と知らせた(それまでは出ていた時間を積まない)。
    window_confirmed: bool,
    /// 帯の窓の層が最後に知らせた「帯が見えている」(窓を閉じる・開くたびに偽へ戻す)。
    strip_visible: bool,
    last_recheck_ms: u64,
    last_row_ms: u64,
    last_tick_ms: u64,
    last_tray: TrayItem,
    /// 最後に出した `(open, cursor, click)`（閉じた初期の値から始める。変わらなければ出さない）。
    last_gate: (bool, bool, bool),
    /// いまほかの窓をどけている（`Effect::Reveal(true)` を出し、まだ戻していない）。
    revealed: bool,
    last_reveal_item: RevealItem,
    /// 記録の一時停止中（本タスクの判断 2）。量を足さず、時刻の要素を状態に残さない。
    paused: Option<PauseMark>,
    /// しおりを挟んでいる（ADR-059）。★ メモリにだけ置く。
    bookmarked: bool,
    /// まだ窓へ送っていない、挟んだ時刻（次の tick で、その時刻の 1 枚を送る）。★ 挟んだときに送らないのは、
    /// チャネルにまだ残っている打鍵を入れてから、挟んだ時刻 − 500 ms の 1 枚を作るため（記録から描き直した 1 枚と
    /// 一致させる・code-reviewer）。
    hold_pending: Option<u64>,
    /// 窓へ止めを送ってあり、まだ戻しを送っていない（★ 送った状態と挟んだ状態の差だけを送る・/cross-review の Codex）。
    hold_sent: bool,
}

/// 一時停止を始めた時刻と、そのときの日と切っていた状態（再開のときに違いを 1 件ずつ足すため）。
#[derive(Debug, Clone, Copy)]
struct PauseMark {
    from: u64,
    day: Option<i64>,
    off: bool,
    cursor_off: bool,
    click_off: bool,
    /// 一時停止中に起点を取り直した（窓を開いた・スリープ明け・日の変わり目・削除）。起点の時刻は記録に入れず、
    /// 再開のときに窓が開いていれば再開の時刻で取り直す。
    stage_restarted: bool,
}

impl HandmarkDriver {
    /// 起動。門を評価し、行を出し、開いていれば窓を開く。
    pub fn new(fs: &dyn HandmarkFs, s1_mode: bool, now: u64, today: i64) -> (Self, Vec<Effect>) {
        Self::new_with_mode(fs, s1_mode, now, today, StageMode::Continuous)
    }

    /// 描き方を選んで起動する（本番は [`LIVE_MODE`]）。
    pub fn new_with_mode(
        fs: &dyn HandmarkFs,
        s1_mode: bool,
        now: u64,
        today: i64,
        mode: StageMode,
    ) -> (Self, Vec<Effect>) {
        let ev = Evaluation::run(fs, s1_mode, today, None);
        let mut d = Self {
            ev,
            s1_mode,
            mode,
            stage: None,
            unsent: Vec::new(),
            stage_t0: now,
            pending: Vec::new(),
            stage_seed: 0,
            stopped: None,
            stop_gate: StopGate::new(now, false),
            pending_pauses: Vec::new(),
            window_open: false,
            window_confirmed: false,
            strip_visible: false,
            last_recheck_ms: now,
            last_row_ms: now,
            last_tick_ms: now,
            last_tray: TrayItem::Hidden,
            last_gate: (false, true, true),
            revealed: false,
            last_reveal_item: RevealItem::Hidden,
            paused: None,
            bookmarked: false,
            hold_pending: None,
            hold_sent: false,
        };
        let mut fx = Vec::new();
        d.push_row(now, &mut fx);
        if d.ev.is_open() {
            d.open_window(now, &mut fx);
        }
        d.sync_tray(&mut fx);
        d.sync_gate(false, &mut fx);
        (d, fx)
    }

    pub fn is_window_open(&self) -> bool {
        self.window_open
    }

    pub fn today(&self) -> i64 {
        self.ev.today
    }

    pub fn evaluation(&self) -> &Evaluation {
        &self.ev
    }

    /// 今日が段 1 の後期か（割付の表の今日が `LateFirst`・`On`・`Off`）。しおりを使える日（ADR-059）。
    /// ★ 手跡を「やめる」で切った日も後期に入る。表が読めない日は入らない。
    pub fn in_late_period(&self) -> bool {
        match self.ev.decision {
            Decision::Open { .. } => true,
            Decision::Closed {
                assigned: Some(a), ..
            } => matches!(a, Assigned::LateFirst | Assigned::On | Assigned::Off),
            _ => false,
        }
    }

    pub fn tray(&self) -> TrayItem {
        self.last_tray
    }

    /// 止まりの層の設定（研究者用）。起動の直後に 1 回入れる。門は設定に依らず保っているので、入れた次の刻みから出る。
    pub fn set_stopped(&mut self, cfg: Option<StoppedCfg>) {
        self.stopped = cfg;
    }

    /// 止まりの層が入っているか（`lib.rs` が、一時停止の時刻をコマンドの経路の値に揃えるかを決める）。
    pub fn stopped_on(&self) -> bool {
        self.stopped.is_some()
    }

    /// 一時停止の出来事を、窓が出ているときだけ溜める（窓を開くときは `new_stage` が今の状態から門を作る）。
    fn queue_pause(&mut self, now: u64, paused: bool) {
        if self.window_open && self.pending_pauses.len() < MAX_PENDING {
            self.pending_pauses.push((now, paused));
        }
    }

    /// 打鍵の時刻を溜めるだけ（窓が出ていないときは捨てる）。
    pub fn on_press(&mut self, t: u64) {
        if self.window_open && self.pending.len() < MAX_PENDING {
            self.pending.push(t);
        }
    }

    fn push_row(&self, now: u64, fx: &mut Vec<Effect>) {
        if let Some(r) = self.ev.row(now) {
            fx.push(Effect::Row(r));
        }
    }

    fn sync_tray(&mut self, fx: &mut Vec<Effect>) {
        let t = tray_item(&self.ev);
        if t != self.last_tray {
            self.last_tray = t;
            fx.push(Effect::TrayItem(t));
        }
        self.sync_reveal_item(fx);
    }

    /// 「ほかの窓をどける」の項目の今の状態（窓を出している間だけ出す）。
    pub fn reveal_item(&self) -> RevealItem {
        match (self.window_open, self.revealed) {
            (false, _) => RevealItem::Hidden,
            (true, false) => RevealItem::Reveal,
            (true, true) => RevealItem::Return,
        }
    }

    fn sync_reveal_item(&mut self, fx: &mut Vec<Effect>) {
        let item = self.reveal_item();
        if item != self.last_reveal_item {
            self.last_reveal_item = item;
            fx.push(Effect::RevealItem(item));
        }
    }

    /// どけていれば戻す（窓を閉じる・日が変わる・終了するとき・判断 4）。戻しは数えない。
    fn return_revealed(&mut self, fx: &mut Vec<Effect>) {
        if self.revealed {
            self.revealed = false;
            fx.push(Effect::Reveal(false));
        }
    }

    /// トレイの「ほかの窓をどける」／「窓を戻す」。`shown` は押された項目の、メニューに出ていた側。
    /// 駆動役の今の項目と違う（表示が古い）・窓を出していないときは何もしない。
    ///
    /// どけるときは、記録の一時停止中でなければ日の累計の回数を 1 足して状態ファイルへ保存する。行は書かない
    /// （行の `t` に押した時刻が出るため・回数は次の 5 分ごとの行に載る・判断 2）。戻すときは数えない。
    pub fn toggle_reveal(
        &mut self,
        fs: &dyn HandmarkFs,
        shown: RevealItem,
        now: u64,
    ) -> Vec<Effect> {
        let mut fx = Vec::new();
        if shown == RevealItem::Hidden || shown != self.reveal_item() {
            return fx;
        }
        match shown {
            RevealItem::Reveal => {
                // 先に数えて保存し、書けたときだけどける。書けなければ閉じる側に倒れ、どけない
                // （どけた直後に戻すと、Windows の非同期の最小化が戻しの後に走り、窓が最小化されたまま
                // 残るため・/cross-review の Codex の指摘）
                if self.paused.is_none() {
                    self.ev.add_reveal();
                    self.save_or_clean_up(fs, now, &mut fx);
                    if !self.window_open {
                        return fx;
                    }
                }
                self.revealed = true;
                fx.push(Effect::Reveal(true));
                self.sync_reveal_item(&mut fx);
            }
            RevealItem::Return => {
                self.return_revealed(&mut fx);
                self.sync_reveal_item(&mut fx);
            }
            RevealItem::Hidden => {}
        }
        fx
    }

    /// ポインタの入れ切りを出す。値が変わったとき（`force` なら変わらなくても）1 回。
    fn sync_gate(&mut self, force: bool, fx: &mut Vec<Effect>) {
        let (cursor, click) = self.ev.inputs_on();
        // 鏡ではポインタの門を開けない（判断 1・描画の全経路を記号に縛る）。
        let g = if self.mode.pointer_allowed() {
            (self.window_open, cursor, click)
        } else {
            (false, cursor, click)
        };
        if force || g != self.last_gate {
            self.last_gate = g;
            fx.push(Effect::PointerGate {
                open: g.0,
                cursor: g.1,
                click: g.2,
            });
        }
    }

    /// 窓を出している間だけ `Some((カーソルが入っているか, クリックが入っているか))`（トレイの項目用）。
    pub fn input_items(&self) -> Option<(bool, bool)> {
        if !self.mode.pointer_allowed() {
            return None;
        }
        self.window_open.then(|| self.ev.inputs_on())
    }

    /// トレイの「カーソル」「クリック」。`on` が入れる側。窓を出していないときは何もしない。
    /// 切るのは書けなくても切る・入れるのは書けなければ切ったまま（`turn_input_on` の作法）。
    pub fn set_input(
        &mut self,
        fs: &dyn HandmarkFs,
        input: PointerInput,
        on: bool,
        now: u64,
    ) -> Vec<Effect> {
        let mut fx = Vec::new();
        if !self.window_open || !self.mode.pointer_allowed() {
            return fx;
        }
        let applied = if on {
            turn_input_on(fs, &mut self.ev, input, now).is_ok()
        } else {
            // 状態ファイルに書けず印を書けたとき（`MarkOnly`）は、その日は手跡全体を出さない側に倒れて
            // 門が閉じる。窓をここで閉じる（再起動を待たない）。
            turn_input_off(fs, &mut self.ev, input, now);
            self.reconcile(now, &mut fx);
            true
        };
        if applied {
            self.hide_pause_times(fs, now, &mut fx);
            self.push_row(now, &mut fx);
            self.sync_gate(false, &mut fx);
        }
        fx
    }

    /// 記録の一時停止の始まり・終わり（`set_recording_paused` と駆動の刻みの両方から呼ぶ・同じ値なら何もしない）。
    ///
    /// 一時停止中は出ていた量を足さず（`tick`）、切った／戻した・入力ごとの入れ切り・起点の時刻を状態に残さない
    /// （書くたびに一時停止の始まりからの要素を消す）。再開のとき、切っていた状態が始まりと違えば、再開の時刻で
    /// 1 件ずつ足す。一時停止中に起点を取ったなら、窓が開いていれば再開の時刻で取り直す。再開の時刻は
    /// `recording_pause` の行で記録に出るので、新しく分かることはない。
    pub fn on_paused(&mut self, fs: &dyn HandmarkFs, paused: bool, now: u64) -> Vec<Effect> {
        let mut fx = Vec::new();
        match (paused, self.paused) {
            (true, None) => {
                let r = self.ev.record.as_ref();
                self.paused = Some(PauseMark {
                    from: now,
                    day: r.map(|r| r.day),
                    off: r.is_some_and(|r| r.off),
                    cursor_off: r.is_some_and(|r| r.cursor_off),
                    click_off: r.is_some_and(|r| r.click_off),
                    stage_restarted: false,
                });
                self.queue_pause(now, true);
                if self.window_open {
                    fx.push(Effect::Freeze(true));
                }
            }
            (false, Some(m)) => {
                self.paused = None;
                // 再開で起点を取り直すなら、`new_stage` がこの出来事ごと畳む（門は一時停止の外から始まる）。
                self.queue_pause(now, false);
                self.end_pause(fs, m, now, &mut fx);
                // 止めを解くのは再開の片づけの後（片づけで窓を開き直したときも、開いた窓の止めを解く）
                if self.window_open {
                    fx.push(Effect::Freeze(false));
                }
            }
            _ => {}
        }
        fx
    }

    /// 一時停止中なら、走行中の累計から一時停止の始まりからの時刻の要素を消す。消したら真。
    fn drop_pause_times(&mut self, now: u64) -> bool {
        let Some(m) = self.paused else { return false };
        self.ev
            .record
            .as_mut()
            .is_some_and(|r| r.scrub_range(m.from, now))
    }

    /// 一時停止中に状態ファイルへ書いた後: 時刻の要素を消して書き直す。書けなければ書いたものを始末する。
    fn hide_pause_times(&mut self, fs: &dyn HandmarkFs, now: u64, fx: &mut Vec<Effect>) {
        if self.drop_pause_times(now) {
            self.save_or_clean_up(fs, now, fx);
        }
    }

    /// 保存する。書けなければ閉じて、状態ファイルを時刻の無い形に書き直すか消す（区間の削除の失敗と同じ始末）。
    fn save_or_clean_up(&mut self, fs: &dyn HandmarkFs, now: u64, fx: &mut Vec<Effect>) {
        if self.ev.record.is_none() || self.ev.save(fs).is_ok() {
            return;
        }
        let snapshot = self.ev.record.clone();
        self.ev.note_save_failed();
        self.reconcile(now, fx);
        if let Some(r) = snapshot {
            let _ = rewrite_or_remove(fs, &r);
        }
    }

    /// 一時停止の終わり（再開・一時停止のままの終了）。
    fn end_pause(&mut self, fs: &dyn HandmarkFs, m: PauseMark, now: u64, fx: &mut Vec<Effect>) {
        let window_open = self.window_open;
        let Some(r) = self.ev.record.as_mut() else {
            return;
        };
        // 一時停止の間に日が変わっていたら、新しい日の記録は切っていない状態から始まっている
        let base = if m.day == Some(r.day) {
            (m.off, m.cursor_off, m.click_off)
        } else {
            (false, false, false)
        };
        let restart_stage = window_open && m.stage_restarted;
        let mut dirty = r.scrub_range(m.from, now);
        if r.off != base.0 {
            let off = r.off;
            r.set_off(now, off);
            dirty = true;
        }
        if r.cursor_off != base.1 {
            let on = !r.cursor_off;
            r.set_input(now, PointerInput::Cursor, on);
            dirty = true;
        }
        if r.click_off != base.2 {
            let on = !r.click_off;
            r.set_input(now, PointerInput::Click, on);
            dirty = true;
        }
        if restart_stage {
            self.new_stage(now);
            dirty = true;
        }
        if dirty {
            self.save_or_clean_up(fs, now, fx);
        }
        self.sync_gate(false, fx);
    }

    fn new_stage(&mut self, now: u64) {
        let seed = self.ev.draw_seed().unwrap_or(0);
        self.stage = Some(match self.mode {
            StageMode::Continuous => LiveStage::Continuous(Box::new(Stage::new(seed, now))),
            StageMode::Mirror(p) => LiveStage::Mirror(MirrorStage::new(seed, p, now)),
        });
        self.unsent.clear();
        if let Some(LiveStage::Mirror(m)) = self.stage.as_ref() {
            self.unsent.push(m.state());
        }
        self.stage_t0 = now;
        self.stage_seed = seed;
        self.pending.clear();
        // 止まりの層の門も起点から。起点までの一時停止の出来事は今の状態に畳む（再生の `paused_at` と同じ）。
        self.stop_gate = StopGate::new(now, self.paused.is_some());
        self.pending_pauses.clear();
        // 記録の一時停止中は起点の時刻を記録に入れない（判断 2・判断 7）。再開のときに取り直す。
        match self.paused.as_mut() {
            Some(m) => m.stage_restarted = true,
            None => self.ev.note_stage_start(now),
        }
    }

    fn open_window(&mut self, now: u64, fx: &mut Vec<Effect>) {
        self.new_stage(now);
        self.window_open = true;
        self.window_confirmed = false;
        self.strip_visible = false;
        self.last_tick_ms = now;
        let layout_seed = self.stage.as_ref().map_or(0, |s| s.state().layout_seed);
        fx.push(Effect::OpenWindow { layout_seed });
        // 一時停止中に開いた窓は、開いた時点の 1 枚で止める（ADR-061 D2）。窓は閉じた後に状態を持たないので、
        // 止めの間に最初に届いた状態を置いて描く（窓の側・/cross-review の C1）。ここで状態は送らない
        // （鏡は確定の順に 1 回ずつ送る・`new_stage` が初めの状態を積んである）。
        if self.paused.is_some() {
            fx.push(Effect::Freeze(true));
        }
        self.push_hold_if_bookmarked(fx);
        self.reset_hold_on_open();
    }

    /// 挟んだまま窓を開いた・日が替わって開き直したときは、その時点の 1 枚で止める（開いた窓は止める前の 1 枚を持たない）。
    /// ★ 起点を取り直すだけ（時計の飛び・区間の削除の後）では送らない: 窓は止めた 1 枚を持ち続ける。
    fn push_hold_if_bookmarked(&self, fx: &mut Vec<Effect>) {
        if self.bookmarked {
            if let Some(stage) = self.stage.as_ref() {
                fx.push(Effect::Hold(Some(stage.state())));
            }
        }
    }

    /// 窓が開いた時点で、送った状態を挟んだ状態に合わせる（開いた時点の止めを送った・送らなかった）。
    fn reset_hold_on_open(&mut self) {
        self.hold_sent = self.bookmarked && self.stage.is_some();
        self.hold_pending = None;
    }

    /// 溜めた打鍵のうち `now − 500 ms` 以下を入れ、状態をそこまで進める（tick と挟んだときの両方）。
    fn advance_stage(&mut self, now: u64) {
        let target = now.saturating_sub(LIVE_LAG_MS);
        if let Some(stage) = self.stage.as_mut() {
            let mut due: Vec<u64> = Vec::new();
            self.pending.retain(|&p| {
                if p <= target {
                    due.push(p);
                    false
                } else {
                    true
                }
            });
            due.sort_unstable();
            for p in due {
                if p >= self.stage_t0 {
                    stage.press(p);
                    self.stop_gate.on_press(p);
                }
            }
            // 一時停止の出来事は時刻の順に（門は打鍵との順に依らない・`stopped.rs`）
            let mut due_pauses: Vec<(u64, bool)> = Vec::new();
            self.pending_pauses.retain(|&e| {
                if e.0 <= target {
                    due_pauses.push(e);
                    false
                } else {
                    true
                }
            });
            due_pauses.sort_by_key(|e| e.0);
            for (pt, paused) in due_pauses {
                // 起点と同じ時刻の出来事も入れる（門は同じ値に冪等・再生の `paused_at` は `<= t0` を畳む）
                if pt >= self.stage_t0 {
                    self.stop_gate.on_pause(pt, paused);
                }
            }
            match stage {
                LiveStage::Continuous(s) => s.advance_to(target),
                LiveStage::Mirror(m) => m.advance_with(target, |st| self.unsent.push(st)),
            }
        }
    }

    /// しおりを挟んだ（`on`）・戻した（ADR-059）。`t` は `shiori` の行と同じ時刻。
    /// ★ 窓へは次の tick で送る（[`HoldReq`]）。窓を出していなければ何も見せない（off の日は印だけ）。
    pub fn set_bookmark(&mut self, on: bool, t: u64) {
        if on == self.bookmarked {
            return;
        }
        self.bookmarked = on;
        self.hold_pending = on.then_some(t);
    }

    /// 送った状態と挟んだ状態の差を送る（tick の中で、溜めた打鍵を受けた後・状態を今へ進める前）。
    /// 挟んですぐ戻したら何も送らない。戻す→挟む→戻すが 1 刻みに入っても、最後の状態に合わせる。
    fn flush_hold(&mut self, fx: &mut Vec<Effect>) {
        let pending = self.hold_pending.take();
        if !self.window_open {
            return;
        }
        match (self.bookmarked, pending) {
            (true, Some(t)) => {
                // 鏡では進めない: 止めの 1 枚は最後に確定した窓の状態（窓の途中の状態を出さない・proof.md §2）。
                if !matches!(self.mode, StageMode::Mirror(_)) {
                    self.advance_stage(t);
                }
                self.push_hold_if_bookmarked(fx);
                self.hold_sent = true;
            }
            (false, _) if self.hold_sent => {
                fx.push(Effect::Hold(None));
                self.hold_sent = false;
            }
            _ => {}
        }
    }

    fn close_window(&mut self, fx: &mut Vec<Effect>) {
        // 窓を閉じる前に、どけた窓を戻す（やめる・門が閉じる・窓の失敗・保存の失敗のどれでも）
        self.return_revealed(fx);
        self.window_open = false;
        self.hold_sent = false;
        self.hold_pending = None;
        self.window_confirmed = false;
        self.strip_visible = false;
        self.stage = None;
        self.unsent.clear();
        self.pending.clear();
        self.pending_pauses.clear();
        fx.push(Effect::CloseWindow);
    }

    /// 門の結果に窓を合わせる。
    fn reconcile(&mut self, now: u64, fx: &mut Vec<Effect>) {
        let open = self.ev.is_open();
        if self.window_open && !open {
            self.close_window(fx);
        } else if !self.window_open && open {
            self.open_window(now, fx);
        }
        self.sync_tray(fx);
    }

    fn recheck(&mut self, fs: &dyn HandmarkFs, now: u64, today: i64, fx: &mut Vec<Effect>) {
        let prior = self.ev.record.clone();
        self.ev = Evaluation::run(fs, self.s1_mode, today, prior);
        self.last_recheck_ms = now;
        self.reconcile(now, fx);
    }

    /// 250 ms ごとに呼ぶ。
    pub fn tick(&mut self, fs: &dyn HandmarkFs, now: u64, today: i64) -> Vec<Effect> {
        let mut fx = Vec::new();
        let jumped = now < self.last_tick_ms || now - self.last_tick_ms > CLOCK_JUMP_MS;
        let day_changed = today != self.ev.today;
        let prev_tick = self.last_tick_ms;
        self.last_tick_ms = now;

        if day_changed {
            // 日が変わったら、どけた窓を戻す（新しい日の回数は 0 から・判断 4）
            self.return_revealed(&mut fx);
            // 前の日の最後の行 → 門を検め直す → 新しい日の最初の行
            self.push_row(now, &mut fx);
            let was_open = self.window_open;
            self.recheck(fs, now, today, &mut fx);
            if was_open && self.window_open {
                // 描画の種は日で変わる。取り直して新しい日の起点を残す。
                self.new_stage(now);
                let layout_seed = self.stage.as_ref().map_or(0, |s| s.state().layout_seed);
                fx.push(Effect::OpenWindow { layout_seed });
                self.push_hold_if_bookmarked(&mut fx);
                self.reset_hold_on_open();
            }
            self.push_row(now, &mut fx);
            self.last_row_ms = now;
        } else if jumped && self.window_open {
            // 時計の飛び（スリープからの復帰もここ）: 起点を取り直す。溜めた打鍵は捨てる。
            self.new_stage(now);
        }
        let recheck_due =
            now.saturating_sub(self.last_recheck_ms) >= RECHECK_MS || now < self.last_recheck_ms;
        if !day_changed && recheck_due {
            self.recheck(fs, now, today, &mut fx);
        }

        self.flush_hold(&mut fx);
        if self.window_open {
            self.advance_stage(now);
            match self.stage.as_ref() {
                Some(LiveStage::Continuous(stage)) => {
                    fx.push(Effect::State(stage.state()));
                    // 止まりの層（ADR-056・研究者用の設定のときだけ）は連続の描き方にだけ重ねる。鏡の出力は窓ごとの
                    // b ビットの記号だけに縛る（ADR-060 D6・止まりの状態を足すと上限の証明の前提が崩れる）。
                    if let Some(cfg) = self.stopped.as_ref() {
                        fx.push(Effect::Stopped(stopped_view(
                            stage.idle_since(),
                            stage.grid_t(),
                            self.stop_gate.is_open(),
                            self.stage_seed,
                            cfg,
                        )));
                    }
                }
                // 鏡: 確定した窓の状態だけを、確定の順に 1 回ずつ（出る時刻は窓の境と時計だけで決まる）。
                Some(LiveStage::Mirror(_)) => {
                    fx.extend(self.unsent.drain(..).map(Effect::State));
                }
                None => {}
            }
            // 窓が出たと分かってから、かつ 1 刻みの間が 2 秒以内のときだけ(スリープの間は足さない)
            let gap = now.saturating_sub(prev_tick);
            // 記録の一時停止中は足さない(判断 2: 一時停止中の在席とロックの量を再開の後の行に残さない)
            if self.window_confirmed
                && !jumped
                && !day_changed
                && gap <= SLEEP_GAP_MS
                && self.paused.is_none()
            {
                self.ev.add_shown(gap);
                if self.strip_visible {
                    self.ev.add_visible(gap);
                }
            }
        }

        // 一時停止の止めは刻みごとに送り直す（窓の読み直し・閉じの知らせで窓の側の止めが消えても、次の刻みで
        // 戻す・/cross-review の C4）。窓の側は同じ値を受けても何もしない。
        if self.window_open && self.paused.is_some() {
            fx.push(Effect::Freeze(true));
        }

        if now.saturating_sub(self.last_row_ms) >= ROW_MS || now < self.last_row_ms {
            self.last_row_ms = now;
            self.drop_pause_times(now);
            if self.ev.record.is_some() && self.ev.save(fs).is_err() {
                self.ev.note_save_failed();
                self.reconcile(now, &mut fx);
            }
            self.push_row(now, &mut fx);
        }
        self.sync_gate(day_changed, &mut fx);
        fx
    }

    /// トレイの「やめる」。
    pub fn turn_off(&mut self, fs: &dyn HandmarkFs, now: u64) -> Vec<Effect> {
        let mut fx = Vec::new();
        turn_off(fs, &mut self.ev, now);
        self.hide_pause_times(fs, now, &mut fx);
        self.reconcile(now, &mut fx);
        self.push_row(now, &mut fx);
        self.sync_gate(false, &mut fx);
        fx
    }

    /// トレイの「描く」。戻せなければ出さないまま。
    pub fn turn_on(&mut self, fs: &dyn HandmarkFs, now: u64) -> Vec<Effect> {
        let mut fx = Vec::new();
        if turn_on(fs, &mut self.ev, now).is_ok() {
            self.hide_pause_times(fs, now, &mut fx);
            self.reconcile(now, &mut fx);
            self.push_row(now, &mut fx);
            self.sync_gate(false, &mut fx);
        }
        fx
    }

    /// 窓の層の様子を受け取る(次の tick より前に呼ぶ)。`Failed` なら `window_unavailable` で閉じる。
    pub fn on_window_status(&mut self, status: WindowStatus, now: u64) -> Vec<Effect> {
        let mut fx = Vec::new();
        match status {
            WindowStatus::Pending => {}
            WindowStatus::Shown => {
                if self.window_open && !self.window_confirmed {
                    self.window_confirmed = true;
                    // 計測の起点を置き直す(出たと分かる前の時間を入れない)
                    self.last_tick_ms = now;
                }
            }
            WindowStatus::Failed => {
                if self.window_open {
                    self.ev.set_window_unavailable(true);
                    self.reconcile(now, &mut fx);
                    self.push_row(now, &mut fx);
                    self.sync_gate(false, &mut fx);
                }
            }
        }
        fx
    }

    /// 帯の窓の層が知らせた「帯が見えている」を持つ(次の tick より前に呼ぶ。値を持つだけ)。
    /// 窓を閉じる・開くと偽に戻るので、帯の層が改めて知らせるまで足さない。
    pub fn on_strip_visible(&mut self, visible: bool) {
        self.strip_visible = visible;
    }

    /// 区間の削除: 状態ファイルと走行中の累計から区間内の時刻を消す。書き直せなければ状態ファイルを消す。
    /// 消せなかったら `false`(呼び出し側が削除の結果に失敗を載せる)。後で `Stage` を取り直す。
    ///
    /// 累計からも区間の中の量を引く（判断 13）。引く量は `snaps`（ファイルの行）と走行中の累計から求め、
    /// ファイルの行に当てるために返す。
    pub fn on_redact(
        &mut self,
        fs: &dyn HandmarkFs,
        from_ms: u64,
        to_ms: u64,
        snaps: &[HandmarkSnap],
        subtract: bool,
        now: u64,
    ) -> (Vec<Effect>, bool, HandmarkSubs) {
        let mut fx = Vec::new();
        // ローテートが成り立たなかった削除では、書き込み待ちの行がありうる走行中の累計の日は引かない
        // (時刻だけ消す・判断 8・判断 10)。ほかの日は閉じたファイルの行だけで決まるので引く。
        let live = self.ev.live_snap(now);
        let mut subs = handmark_subtractions(snaps, live, from_ms, to_ms);
        if !subtract {
            if let Some(l) = live {
                subs.remove(&l.day);
            }
        }
        let ok = if self.ev.record.is_some() {
            if self.ev.scrub_state(fs, from_ms, to_ms, &subs).is_ok() {
                true
            } else {
                // 書けない: 始末は `scrub_state_file` と共通（`rewrite_or_remove`・入力ごとの切りも保つ）。
                let snapshot = self.ev.record.clone();
                self.ev.note_save_failed();
                self.reconcile(now, &mut fx);
                snapshot.is_some_and(|r| rewrite_or_remove(fs, &r).is_ok())
            }
        } else {
            // 状態ファイルが壊れていて累計が無い: ファイルを直接直す(壊れていれば消す)。
            // 走行中の累計が無いので、引く量は状態ファイルが読めればその累計も入れて求め直したものを使う。
            let (r, file_subs) = scrub_state_file(fs, from_ms, to_ms, snaps, subtract, now);
            return self.finish_redact(fx, r.is_ok(), file_subs, now);
        };
        self.finish_redact(fx, ok, subs, now)
    }

    fn finish_redact(
        &mut self,
        mut fx: Vec<Effect>,
        ok: bool,
        subs: HandmarkSubs,
        now: u64,
    ) -> (Vec<Effect>, bool, HandmarkSubs) {
        if self.window_open {
            // 区間の後の起点を取り直す(消した起点を再生が必要としないように)
            self.new_stage(now);
        }
        // 引いた後の累計の行をすぐ書く。区間より後の行が無く走行中の累計を next に使ったとき、次の行の前に
        // 同じ区間を消し直すと、その間に増えた量まで引いてしまうため。この行は区間の前の行と同じ累計を持ち、
        // 消し直しでは区間の後の最初の行(next)になるので、引く量が 0 になる(判断 9)。キューが詰まって
        // 落ちたときは守れない(残る穴)。
        self.push_row(now, &mut fx);
        self.sync_gate(false, &mut fx);
        (fx, ok, subs)
    }

    /// 終了: 保存して最後の行。
    pub fn on_quit(&mut self, fs: &dyn HandmarkFs, now: u64) -> Vec<Effect> {
        let mut fx = Vec::new();
        // どけた窓を戻してから終わる（判断 4）
        self.return_revealed(&mut fx);
        // 一時停止のまま終わる: 再開と同じに時刻を片づけてから保存する(次の起動の行に一時停止中の時刻を残さない)
        if let Some(m) = self.paused.take() {
            self.end_pause(fs, m, now, &mut fx);
        }
        if self.ev.record.is_some() && self.ev.save(fs).is_err() {
            self.ev.note_save_failed();
        }
        self.push_row(now, &mut fx);
        fx
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::analysis::handmark::state::{replay_live, SplitMix64};
    use crate::handmark_store::testfs::{with_table, MemFs};

    const ON_DAY: i64 = 20_411;
    const OFF_DAY: i64 = 20_412;
    const NEXT_ON_DAY: i64 = 20_414;
    const T0: u64 = 1_800_000_000_000;

    fn has(fx: &[Effect], f: impl Fn(&Effect) -> bool) -> bool {
        fx.iter().any(f)
    }
    fn opened(fx: &[Effect]) -> bool {
        has(fx, |e| matches!(e, Effect::OpenWindow { .. }))
    }
    fn closed(fx: &[Effect]) -> bool {
        has(fx, |e| matches!(e, Effect::CloseWindow))
    }
    fn row_reason(fx: &[Effect]) -> Option<Option<&'static str>> {
        fx.iter().find_map(|e| match e {
            Effect::Row(r) => Some(r.reason),
            _ => None,
        })
    }

    #[test]
    fn decide_tray_input_matches_the_shown_mark_with_the_drivers_state() {
        use PointerInput::{Click, Cursor};
        // 窓を出していない → 何もしない。
        assert_eq!(decide_tray_input(true, None, Cursor), None);
        // 出ていた印が駆動役の状態と同じなら、反対を入れる側として返す。
        assert_eq!(
            decide_tray_input(true, Some((true, false)), Cursor),
            Some(false)
        );
        assert_eq!(
            decide_tray_input(false, Some((true, false)), Click),
            Some(true)
        );
        // 違う（表示が古い）→ 何もしない。
        assert_eq!(decide_tray_input(false, Some((true, false)), Cursor), None);
        assert_eq!(decide_tray_input(true, Some((true, false)), Click), None);
    }

    #[test]
    fn start_opens_the_window_and_writes_a_row_on_an_open_day() {
        let fs = with_table();
        let (d, fx) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(d.is_window_open());
        assert!(opened(&fx));
        assert_eq!(row_reason(&fx), Some(None));
        assert!(has(&fx, |e| *e == Effect::TrayItem(TrayItem::Stop)));
    }

    #[test]
    fn start_stays_closed_and_says_why() {
        let fs = MemFs::default();
        let (d, fx) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(!d.is_window_open());
        assert!(!opened(&fx));
        assert_eq!(row_reason(&fx), Some(Some("table_missing")));
        assert_eq!(d.tray(), TrayItem::Hidden);
        // 出さない日にトレイの項目を出さない
        let fs = with_table();
        let (d, fx) = HandmarkDriver::new(&fs, true, T0, OFF_DAY);
        assert!(!opened(&fx) && d.tray() == TrayItem::Hidden);
        assert_eq!(row_reason(&fx), Some(Some("assigned_off")));
        // 段 1 でなければ行も窓も無い
        let (_, fx) = HandmarkDriver::new(&fs, false, T0, ON_DAY);
        assert!(fx.is_empty());
    }

    #[test]
    fn deleting_the_table_closes_the_window_at_the_next_recheck() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        *fs.table.borrow_mut() = None;
        let mut now = T0;
        let mut closed_at = None;
        while now < T0 + 70_000 {
            now += 250;
            let fx = d.tick(&fs, now, ON_DAY);
            if closed(&fx) {
                closed_at = Some(now - T0);
                break;
            }
        }
        assert_eq!(closed_at, Some(60_000));
        assert!(!d.is_window_open());
    }

    #[test]
    fn turn_off_closes_and_the_next_open_day_opens_again() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let fx = d.turn_off(&fs, T0 + 1_000);
        assert!(closed(&fx));
        assert!(has(&fx, |e| *e == Effect::TrayItem(TrayItem::Restore)));
        assert_eq!(row_reason(&fx), Some(Some("off_today")));
        // 同じ日のうちは何度でも戻せる
        let fx = d.turn_on(&fs, T0 + 2_000);
        assert!(opened(&fx));
        assert!(has(&fx, |e| *e == Effect::TrayItem(TrayItem::Stop)));
        let _ = d.turn_off(&fs, T0 + 3_000);
        assert!(!d.is_window_open());
        // 翌日(割付が出す日の 20414)の tick で出る
        let day = 86_400_000;
        let fx = d.tick(&fs, T0 + day * 3, NEXT_ON_DAY);
        assert!(opened(&fx), "{fx:?}");
        // 出さない日の tick は閉じる・トレイは隠す
        let fx = d.tick(&fs, T0 + day * 4, NEXT_ON_DAY + 1);
        assert!(closed(&fx), "{fx:?}");
        assert!(!d.is_window_open());
        assert_eq!(d.tray(), TrayItem::Hidden);
        assert!(has(&fx, |e| *e == Effect::TrayItem(TrayItem::Hidden)));
        // 日が変わったので、前の日の最後の行の次に新しい日の最初の行が来る
        let last_reason = fx.iter().rev().find_map(|e| match e {
            Effect::Row(r) => Some(r.reason),
            _ => None,
        });
        assert_eq!(last_reason, Some(Some("after_table")));
    }

    #[test]
    fn day_change_writes_the_last_row_then_the_first_row() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let fx = d.tick(&fs, T0 + 250, ON_DAY + 3);
        let rows: Vec<&HandmarkDayRow> = fx
            .iter()
            .filter_map(|e| match e {
                Effect::Row(r) => Some(r),
                _ => None,
            })
            .collect();
        assert_eq!(rows.len(), 2);
        assert_eq!((rows[0].day, rows[1].day), (ON_DAY, ON_DAY + 3));
        // 窓は出たまま(新しい日の種で取り直す)
        assert!(d.is_window_open() && opened(&fx));
        assert!(!closed(&fx));
    }

    #[test]
    fn a_clock_jump_takes_a_new_origin_and_forgets_pending_presses() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        d.on_press(T0 + 100);
        let _ = d.tick(&fs, T0 + 250, ON_DAY);
        let n0 = d.evaluation().record.as_ref().unwrap().stage_starts.len();
        // 後ろへ戻る
        d.on_press(T0 + 10_000);
        let _ = d.tick(&fs, T0 - 5_000, ON_DAY);
        let n1 = d.evaluation().record.as_ref().unwrap().stage_starts.len();
        assert_eq!(n1, n0 + 1);
        // 溜めていた打鍵は捨てた: 速さは 0 のまま
        let fx = d.tick(&fs, T0 - 4_750, ON_DAY);
        let st = fx.iter().find_map(|e| match e {
            Effect::State(s) => Some(*s),
            _ => None,
        });
        assert_eq!(st.unwrap().speed, 0.0);
        // 1 日を超えて前へ飛ぶ(スリープからの復帰)
        let _ = d.tick(&fs, T0 - 4_750 + 2 * 3_600_000 * 24 / 2 + 1, ON_DAY);
        let n2 = d.evaluation().record.as_ref().unwrap().stage_starts.len();
        assert_eq!(n2, n1 + 1);
        // 飛んだ間は表示の量に足さない
        assert!(d.evaluation().record.as_ref().unwrap().shown_ms < 10_000);
    }

    #[test]
    fn a_failed_periodic_save_closes_the_window() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let mut now = T0;
        // 5 分の直前まで進める(60 秒ごとの検め直しは書けるうちに通す)
        while now + 250 < T0 + ROW_MS {
            now += 250;
            let _ = d.tick(&fs, now, ON_DAY);
        }
        fs.fail_state_write.set(true);
        // 5 分の保存と検め直しが重なる刻みで閉じる
        let mut got_close = false;
        for _ in 0..400 {
            now += 250;
            let fx = d.tick(&fs, now, ON_DAY);
            if closed(&fx) {
                got_close = true;
                break;
            }
        }
        assert!(got_close);
        assert_eq!(
            d.evaluation().row(now).unwrap().reason,
            Some("state_unwritable")
        );
    }

    #[test]
    fn shown_time_accumulates_and_survives_in_the_five_minute_row() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        let mut now = T0;
        let mut last_row = None;
        while now < T0 + ROW_MS + 1_000 {
            now += 250;
            for e in d.tick(&fs, now, ON_DAY) {
                if let Effect::Row(r) = e {
                    last_row = Some(r);
                }
            }
        }
        let r = last_row.expect("5 分の行");
        assert!(r.shown_ms >= ROW_MS - 500, "{}", r.shown_ms);
        assert_eq!(r.stage_starts, vec![T0]);
    }

    #[test]
    fn redact_scrubs_the_running_record_and_the_state_file() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.turn_off(&fs, T0 + 1_000);
        let _ = d.turn_on(&fs, T0 + 2_000);
        let (_, ok, _) = d.on_redact(&fs, T0, T0 + 5_000, &[], true, T0 + 6_000);
        assert!(ok);
        let rec = d.evaluation().record.as_ref().unwrap();
        assert!(rec.toggles.is_empty());
        assert!(rec.stage_starts.iter().all(|t| *t > T0 + 5_000));
        let (d2, fx) = HandmarkDriver::new(&fs, true, T0 + 7_000, ON_DAY);
        let row = fx.iter().find_map(|e| match e {
            Effect::Row(r) => Some(r.clone()),
            _ => None,
        });
        assert!(row.unwrap().toggles.is_empty());
        let _ = d2;
    }

    #[test]
    fn quit_saves_and_writes_the_last_row() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.tick(&fs, T0 + 250, ON_DAY);
        let fx = d.on_quit(&fs, T0 + 1_000);
        assert_eq!(fx.len(), 1);
        assert!(matches!(fx[0], Effect::Row(_)));
    }

    /// ライブの tick の列(500 ms 以内に遅れて届く打鍵を含む)と、記録の打鍵からの再生が to_bits で一致する。
    #[test]
    fn live_ticks_match_the_replay_with_late_presses_in_200_cases() {
        for case in 0..200u64 {
            let fs = with_table();
            let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
            let seed = d.evaluation().draw_seed().unwrap();
            let mut r = SplitMix64::new(case + 1);
            // 打鍵(時刻 p・届く時刻 a)
            let mut presses: Vec<(u64, u64)> = Vec::new();
            let mut t = T0 + r.below(300);
            for _ in 0..r.below(150) {
                let span = if r.below(5) == 0 { 4_000 } else { 250 };
                t += 1 + r.below(span);
                presses.push((t, t + r.below(501)));
            }
            // tick の時刻(250 ms ごとにずれを付ける)
            let end = presses.last().map_or(T0, |p| p.0) + 3_000;
            let mut ticks = Vec::new();
            let mut now = T0;
            while now < end {
                now += 250 + r.below(60);
                ticks.push(now);
            }
            // 到着と tick を時刻の順に流す(同時刻は到着が先)
            let mut events: Vec<(u64, u8, usize)> = presses
                .iter()
                .enumerate()
                .map(|(i, p)| (p.1, 0u8, i))
                .chain(ticks.iter().enumerate().map(|(i, t)| (*t, 1u8, i)))
                .collect();
            events.sort();
            let mut last_state = None;
            let mut last_tick = T0;
            for (_, kind, i) in events {
                if kind == 0 {
                    d.on_press(presses[i].0);
                } else {
                    last_tick = ticks[i];
                    for e in d.tick(&fs, ticks[i], ON_DAY) {
                        if let Effect::State(s) = e {
                            // 各刻みの状態を、その刻みまでの記録の打鍵からの再生と比べる
                            let times: Vec<u64> = presses.iter().map(|p| p.0).collect();
                            let want = replay_live(&times, seed, T0, ticks[i]);
                            assert_eq!(s.bits(), want.bits(), "case {case} tick {}", ticks[i] - T0);
                            last_state = Some(s);
                        }
                    }
                }
            }
            let times: Vec<u64> = presses.iter().map(|p| p.0).collect();
            let want = replay_live(&times, seed, T0, last_tick);
            assert_eq!(last_state.unwrap().bits(), want.bits(), "case {case}");
        }
    }

    // ---- しおり(ADR-059) ----

    fn holds(fx: &[Effect]) -> Vec<Option<StageState>> {
        fx.iter()
            .filter_map(|e| match e {
                Effect::Hold(h) => Some(*h),
                _ => None,
            })
            .collect()
    }

    /// ★ 挟んだ時点の 1 枚は、記録の打鍵からの再生（挟んだ時刻 − 500 ms）と一致する（漏れの検査で描き直せる）。
    /// 戻すまで次の 1 枚は出ず、戻すときは何も運ばない（離れていた長さで変わらない・判断 6）。
    #[test]
    fn bookmark_holds_the_replayable_state_until_return() {
        for gap in [1_000u64, 60_000, 3_600_000] {
            let fs = with_table();
            let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
            let seed = d.evaluation().draw_seed().unwrap();
            let mut times = Vec::new();
            let mut next_press = T0 + 170;
            for i in 1..80u64 {
                let now = T0 + i * 250;
                // 打鍵は時刻の順に、その時刻を過ぎた刻みの前に届く（遅れなし）
                while next_press <= now && next_press < T0 + 80 * 250 {
                    d.on_press(next_press);
                    times.push(next_press);
                    next_press += 170;
                }
                let _ = d.tick(&fs, now, ON_DAY);
            }
            let t = T0 + 80 * 250 + 120;
            d.set_bookmark(true, t);
            // ★ 挟んだ後・次の tick の前に届いた打鍵（挟んだ時刻 − 500 ms より前に押した）も 1 枚に入る
            let late = t - 600;
            d.on_press(late);
            times.push(late);
            // 次の tick が、行と同じ時刻 t の 1 枚を送る（tick の時刻で読み直さない）
            let fx = d.tick(&fs, t + 130, ON_DAY);
            let h = holds(&fx);
            assert_eq!(h.len(), 1);
            let want = replay_live(&times, seed, T0, t);
            assert_eq!(h[0].unwrap().bits(), want.bits(), "gap {gap}");
            // 離れている間は Hold を出さない
            let mut during = Vec::new();
            let mut now = t + 130;
            while now < t + gap {
                now += 250;
                during.extend(d.tick(&fs, now, ON_DAY));
            }
            assert!(holds(&during).is_empty(), "挟んでいる間に 1 枚が変わった");
            // 戻す: 次の tick で何も運ばない Hold(None)
            d.set_bookmark(false, now);
            assert_eq!(holds(&d.tick(&fs, now + 250, ON_DAY)), vec![None]);
            // 二重の押下は何もしない
            d.set_bookmark(false, now + 300);
            assert!(holds(&d.tick(&fs, now + 500, ON_DAY)).is_empty());
        }
    }

    /// 挟んですぐ（tick の前に）戻したら、止めも戻しも送らない。挟んでも tick ごとの状態の列は変わらない。
    #[test]
    fn bookmark_does_not_change_the_live_states_and_a_quick_return_sends_nothing() {
        let fs = with_table();
        let (mut a, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let (mut b, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let states = |fx: &[Effect]| -> Vec<[u64; 5]> {
            fx.iter()
                .filter_map(|e| match e {
                    Effect::State(s) => Some(s.bits()),
                    _ => None,
                })
                .collect()
        };
        let mut sa = Vec::new();
        let mut sb = Vec::new();
        let mut hb = Vec::new();
        for i in 1..200u64 {
            let now = T0 + i * 250;
            for x in [&mut a, &mut b] {
                x.on_press(now - 100);
            }
            if i == 50 {
                b.set_bookmark(true, now - 10);
            }
            if i == 120 {
                b.set_bookmark(false, now - 10);
            }
            if i == 150 {
                b.set_bookmark(true, now - 20);
                b.set_bookmark(false, now - 10);
            }
            sa.extend(states(&a.tick(&fs, now, ON_DAY)));
            let fx = b.tick(&fs, now, ON_DAY);
            sb.extend(states(&fx));
            hb.extend(holds(&fx));
        }
        assert_eq!(sa, sb, "挟んだことで tick の状態が変わった");
        assert_eq!(hb.len(), 2, "止めと戻しの 1 組だけ: {hb:?}");
        assert!(hb[0].is_some() && hb[1].is_none());
    }

    /// ★ 止めを送った後、戻す→挟む→戻すが 1 刻みに入っても、窓は戻る（止まったまま残らない・Codex）。
    /// 戻す→挟むが 1 刻みに入れば、新しい時刻の 1 枚で止め直す。
    #[test]
    fn rapid_toggles_within_a_tick_end_in_the_last_state() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        d.set_bookmark(true, T0 + 1_000);
        assert_eq!(holds(&d.tick(&fs, T0 + 1_250, ON_DAY)).len(), 1);
        d.set_bookmark(false, T0 + 1_300);
        d.set_bookmark(true, T0 + 1_310);
        d.set_bookmark(false, T0 + 1_320);
        assert_eq!(holds(&d.tick(&fs, T0 + 1_500, ON_DAY)), vec![None]);
        d.set_bookmark(true, T0 + 2_000);
        assert_eq!(holds(&d.tick(&fs, T0 + 2_250, ON_DAY)).len(), 1);
        d.set_bookmark(false, T0 + 2_300);
        d.set_bookmark(true, T0 + 2_310);
        let h = holds(&d.tick(&fs, T0 + 2_500, ON_DAY));
        assert_eq!(h.len(), 1);
        assert!(h[0].is_some(), "止め直す");
        // 閉じれば送った状態も消える（開き直しの止めは開いた時点で送る）
        let _ = d.turn_off(&fs, T0 + 3_000);
        d.set_bookmark(false, T0 + 3_100);
        assert!(holds(&d.tick(&fs, T0 + 3_250, ON_DAY)).is_empty());
    }

    /// 窓を出していない日（off の日・切った日）は何も見せない。挟んだまま窓が開いたら、その時点の 1 枚で止める。
    #[test]
    fn bookmark_on_a_closed_day_shows_nothing_and_a_reopened_window_starts_held() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.turn_off(&fs, T0 + 1_000);
        assert!(d.in_late_period(), "切った日も後期");
        d.set_bookmark(true, T0 + 2_000);
        assert!(
            holds(&d.tick(&fs, T0 + 2_250, ON_DAY)).is_empty(),
            "窓が無い日は送らない"
        );
        let fx = d.turn_on(&fs, T0 + 3_000);
        assert!(opened(&fx));
        assert_eq!(holds(&fx).len(), 1);
        assert!(holds(&fx)[0].is_some());
        d.set_bookmark(false, T0 + 4_000);
        assert_eq!(holds(&d.tick(&fs, T0 + 4_250, ON_DAY)), vec![None]);
    }

    fn stopped_cfg() -> StoppedCfg {
        StoppedCfg {
            form: crate::analysis::handmark::stopped::StoppedForm::Motes,
            rise_ms: 2_000,
            window_s: 10,
            strength: 0.5,
        }
    }

    /// 止まりの層のライブの刻み（遅れて届く打鍵と、記録の一時停止を挟む）が、記録の打鍵と一時停止の行からの
    /// 再生（`replay_stopped_live`）と to_bits で一致する。一時停止の間の打鍵は届かない（`lib.rs` の門）。
    #[test]
    fn live_stopped_frames_match_the_replay_with_pauses_in_200_cases() {
        use crate::analysis::handmark::stopped::replay_stopped_live;
        let cfg = stopped_cfg();
        let mut saw_v = (false, false);
        for case in 0..200u64 {
            let fs = with_table();
            let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
            d.set_stopped(Some(cfg));
            let seed = d.evaluation().draw_seed().unwrap();
            let mut r = SplitMix64::new(case + 4_001);
            // 一時停止の区間（始まり・終わり）
            let mut pauses: Vec<(u64, bool)> = Vec::new();
            let mut t = T0;
            for _ in 0..r.below(4) {
                t += 1 + r.below(60_000);
                pauses.push((t, true));
                t += 1 + r.below(40_000);
                pauses.push((t, false));
            }
            let paused_at = |x: u64| {
                pauses
                    .iter()
                    .take_while(|(pt, _)| *pt <= x)
                    .last()
                    .is_some_and(|(_, p)| *p)
            };
            // 打鍵（時刻 p・届く時刻 a）。届いた時に一時停止中なら捨てる（記録にも残らない）。
            let mut presses: Vec<(u64, u64)> = Vec::new();
            let mut t = T0 + r.below(300);
            for _ in 0..r.below(150) {
                let span = match r.below(6) {
                    0 => 40_000,
                    1 => 4_000,
                    _ => 250,
                };
                t += 1 + r.below(span);
                let a = t + r.below(501);
                if !paused_at(t) && !paused_at(a) {
                    presses.push((t, a));
                }
            }
            let end = presses
                .last()
                .map_or(T0, |p| p.0)
                .max(pauses.last().map_or(T0, |p| p.0))
                + 60_000;
            let mut ticks = Vec::new();
            let mut now = T0;
            while now < end {
                now += 250 + r.below(60);
                ticks.push(now);
            }
            // 到着・一時停止・tick を時刻の順に（同時刻は 到着 → 一時停止 → tick）
            let mut events: Vec<(u64, u8, usize)> = presses
                .iter()
                .enumerate()
                .map(|(i, p)| (p.1, 0u8, i))
                .chain(pauses.iter().enumerate().map(|(i, p)| (p.0, 1u8, i)))
                .chain(ticks.iter().enumerate().map(|(i, t)| (*t, 2u8, i)))
                .collect();
            events.sort();
            let times: Vec<u64> = presses.iter().map(|p| p.0).collect();
            for (_, kind, i) in events {
                match kind {
                    0 => d.on_press(presses[i].0),
                    1 => {
                        let _ = d.on_paused(&fs, pauses[i].1, pauses[i].0);
                    }
                    _ => {
                        let mut got = None;
                        for e in d.tick(&fs, ticks[i], ON_DAY) {
                            if let Effect::Stopped(f) = e {
                                got = Some(f);
                            }
                        }
                        let f = got.expect("設定が入っていれば毎刻み出る");
                        let want = replay_stopped_live(&times, &pauses, seed, T0, ticks[i], &cfg);
                        assert_eq!(f.bits(), want.bits(), "case {case} tick {}", ticks[i] - T0);
                        if f.v == 1.0 {
                            saw_v.0 = true;
                        }
                        if f.v > 0.0 && f.v < 1.0 {
                            saw_v.1 = true;
                        }
                    }
                }
            }
        }
        // 陽性対照: 止まりが見えた刻みと、立ち上がりの途中の刻みが両方あった（比べが空回りしていない）
        assert_eq!(saw_v, (true, true));
    }

    /// 日付の切り替え・時計の飛びでは、起点と日の種を取り直す。止まりの層も、新しい起点からの再生と一致する
    /// （打鍵が来るまでは返さない）。
    #[test]
    fn stopped_frames_restart_on_a_new_day_and_after_a_clock_jump() {
        use crate::analysis::handmark::stopped::replay_stopped_live;
        let cfg = stopped_cfg();
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        d.set_stopped(Some(cfg));
        let last = |fx: Vec<Effect>| {
            fx.into_iter()
                .filter_map(|e| match e {
                    Effect::Stopped(f) => Some(f),
                    _ => None,
                })
                .next_back()
        };
        // 打って止まる → 見える
        for k in 0..40u64 {
            d.on_press(T0 + 1_000 + k * 150);
        }
        let mut now = T0;
        while now < T0 + 120_000 {
            now += 250;
            let _ = d.tick(&fs, now, ON_DAY);
        }
        assert_eq!(last(d.tick(&fs, now + 250, ON_DAY)).unwrap().v, 1.0);
        // 時計の飛び（1 日を超えて前へ）: 起点を取り直し、打鍵が来るまで 0
        let jump = now + 250 + 2 * 86_400_000;
        let f = last(d.tick(&fs, jump, ON_DAY)).unwrap();
        assert_eq!(f.v, 0.0);
        let seed = d.evaluation().draw_seed().unwrap();
        let want = replay_stopped_live(&[], &[], seed, jump, jump, &cfg);
        assert_eq!(f.bits(), want.bits());
        // 次の出す日に変わる: 新しい日の種で、新しい起点から
        let day_t = jump + 1_000;
        let f = last(d.tick(&fs, day_t, NEXT_ON_DAY)).unwrap();
        assert_eq!(f.v, 0.0);
        let seed2 = d.evaluation().draw_seed().unwrap();
        assert_ne!(seed, seed2);
        let want = replay_stopped_live(&[], &[], seed2, day_t, day_t, &cfg);
        assert_eq!(f.bits(), want.bits());
    }

    /// 1 刻み進め、出た止まりの層を、駆動役のいまの起点と種からの再生と to_bits で比べる。
    fn tick_and_check(
        d: &mut HandmarkDriver,
        fs: &MemFs,
        now: u64,
        today: i64,
        presses: &[u64],
        pauses: &[(u64, bool)],
        cfg: &StoppedCfg,
    ) -> StoppedFrame {
        let fx = d.tick(fs, now, today);
        let f = fx
            .iter()
            .filter_map(|e| match e {
                Effect::Stopped(f) => Some(*f),
                _ => None,
            })
            .next_back()
            .expect("窓が出ていて設定が入っていれば毎刻み出る");
        let want = crate::analysis::handmark::stopped::replay_stopped_live(
            presses,
            pauses,
            d.stage_seed,
            d.stage_t0,
            now,
            cfg,
        );
        assert_eq!(f.bits(), want.bits(), "t {} t0 {}", now - T0, d.stage_t0);
        f
    }

    /// 起点の取り直しが一時停止と重なる経路（一時停止中の時計の飛び・一時停止中の日の変わり目・窓を閉じている
    /// 間に始まった一時停止・起点と同じ ms の一時停止）でも、刻みごとに再生と一致し、取り直しの後は最初の打鍵まで
    /// 返さない。取り直しの後に打って止まれば v が 1 に戻る（陽性対照）。
    #[test]
    fn stopped_frames_match_the_replay_across_restarts_while_paused() {
        let cfg = stopped_cfg();
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        d.set_stopped(Some(cfg));
        let mut presses: Vec<u64> = Vec::new();
        let mut pauses: Vec<(u64, bool)> = Vec::new();
        let mut now = T0;
        let mut today = ON_DAY;
        // 打って止まり、`secs` 秒ぶん刻む。（見えた最大の v, 最後の刻みの v）を返す。出来事は 500 ms 遅れて
        // 入る（ライブの規則）ので、止めた直後の数刻みは前の v のまま。「0 のまま」は最後の刻みで見る。
        macro_rules! run {
            ($type_first:expr, $secs:expr) => {{
                if $type_first {
                    for k in 0..40u64 {
                        let p = now + 100 + k * 150;
                        if d.is_window_open() && d.paused.is_none() {
                            d.on_press(p);
                            presses.push(p);
                        }
                    }
                }
                let (mut max_v, mut last_v) = (0.0f64, 0.0f64);
                let end = now + $secs * 1_000;
                while now < end {
                    now += 250;
                    let f = tick_and_check(&mut d, &fs, now, today, &presses, &pauses, &cfg);
                    max_v = max_v.max(f.v);
                    last_v = f.v;
                }
                (max_v, last_v)
            }};
        }
        macro_rules! pause {
            ($p:expr) => {{
                let _ = d.on_paused(&fs, $p, now);
                pauses.push((now, $p));
            }};
        }
        assert_eq!(run!(true, 60).0, 1.0);
        // 1) 一時停止中の時計の飛び → 再開 → 打つまで 0 → 打てば 1
        pause!(true);
        assert_eq!(run!(false, 10).1, 0.0);
        now += 2 * 86_400_000;
        assert_eq!(run!(false, 10).1, 0.0);
        pause!(false);
        assert_eq!(run!(false, 30).1, 0.0);
        assert_eq!(run!(true, 60).0, 1.0);
        // 2) 一時停止中の日の変わり目
        pause!(true);
        assert_eq!(run!(false, 5).1, 0.0);
        today = NEXT_ON_DAY;
        assert_eq!(run!(false, 10).1, 0.0);
        assert!(d.is_window_open());
        pause!(false);
        assert_eq!(run!(false, 30).1, 0.0);
        assert_eq!(run!(true, 60).0, 1.0);
        // 3) 窓を閉じている間に始まった一時停止（戻したときは一時停止中から始まる）
        let _ = d.turn_off(&fs, now);
        assert!(!d.is_window_open());
        pause!(true);
        now += 1_000;
        let _ = d.turn_on(&fs, now);
        assert!(d.is_window_open());
        assert_eq!(run!(true, 30).1, 0.0);
        pause!(false);
        assert_eq!(run!(false, 30).1, 0.0);
        assert_eq!(run!(true, 60).0, 1.0);
        // 4) 起点と同じ ms の一時停止（戻した直後に同じ時刻で止める）
        let _ = d.turn_off(&fs, now);
        let _ = d.turn_on(&fs, now);
        assert_eq!(d.stage_t0, now);
        pause!(true);
        // 一時停止の判定をすり抜けた打鍵が 1 つ届いても（時刻は一時停止の後）、門は閉じたまま。
        // 起点と同じ時刻の一時停止を落とすと、ライブだけが開く（変異で赤になることを確かめた）。
        d.on_press(now + 50);
        presses.push(now + 50);
        assert_eq!(run!(false, 30).1, 0.0);
        pause!(false);
        assert_eq!(run!(true, 60).0, 1.0);
    }

    /// 設定が無ければ（参加者の配布物の既定）止まりの層を出さず、今の状態の列も変わらない。
    #[test]
    fn without_the_config_no_stopped_frames_are_emitted() {
        let fs = with_table();
        let (mut a, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let fs_b = with_table();
        let (mut b, _) = HandmarkDriver::new(&fs_b, true, T0, ON_DAY);
        b.set_stopped(Some(stopped_cfg()));
        for i in 1..800u64 {
            if i % 7 != 0 && i < 300 {
                a.on_press(T0 + i * 130);
                b.on_press(T0 + i * 130);
            }
            if i == 500 {
                let _ = a.on_paused(&fs, true, T0 + i * 250);
                let _ = b.on_paused(&fs_b, true, T0 + i * 250);
            }
            let fa = a.tick(&fs, T0 + i * 250, ON_DAY);
            let fb = b.tick(&fs_b, T0 + i * 250, ON_DAY);
            assert!(!fa.iter().any(|e| matches!(e, Effect::Stopped(_))));
            let states = |fx: &[Effect]| -> Vec<[u64; 5]> {
                fx.iter()
                    .filter_map(|e| match e {
                        Effect::State(s) => Some(s.bits()),
                        _ => None,
                    })
                    .collect()
            };
            assert_eq!(states(&fa), states(&fb), "tick {i}");
            assert_eq!(
                fb.iter()
                    .filter(|e| matches!(e, Effect::Stopped(_)))
                    .count(),
                1,
                "tick {i}"
            );
        }
    }

    /// 記録に向かう出来事は `Row`(= `handmark_day`)だけ。
    #[test]
    fn only_rows_go_to_the_log() {
        let fs = with_table();
        let (mut d, mut all) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        for i in 1..400u64 {
            d.on_press(T0 + i * 120);
            all.extend(d.tick(&fs, T0 + i * 250, ON_DAY));
        }
        all.extend(d.turn_off(&fs, T0 + 100_000));
        all.extend(d.turn_on(&fs, T0 + 101_000));
        all.extend(d.set_input(&fs, PointerInput::Cursor, false, T0 + 101_200));
        all.extend(d.set_input(&fs, PointerInput::Click, false, T0 + 101_300));
        all.extend(d.set_input(&fs, PointerInput::Cursor, true, T0 + 101_400));
        all.extend(d.on_redact(&fs, T0, T0 + 10, &[], true, T0 + 101_500).0);
        all.extend(d.on_quit(&fs, T0 + 102_000));
        assert!(all
            .iter()
            .any(|e| matches!(e, Effect::PointerGate { .. })
                && e.destination() == Destination::Window));
        assert!(all.iter().any(|e| e.destination() == Destination::Window));
        for e in &all {
            if e.destination() == Destination::Log {
                assert!(matches!(e, Effect::Row(_)));
            }
        }
        assert!(all.iter().filter(|e| matches!(e, Effect::Row(_))).count() >= 4);
    }

    fn gates(fx: &[Effect]) -> Vec<(bool, bool, bool)> {
        fx.iter()
            .filter_map(|e| match e {
                Effect::PointerGate {
                    open,
                    cursor,
                    click,
                } => Some((*open, *cursor, *click)),
                _ => None,
            })
            .collect()
    }

    #[test]
    fn an_input_toggle_emits_the_pointer_gate_once_with_the_current_values() {
        let fs = with_table();
        let (mut d, fx) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        // 窓を開いた起動で 1 回（開いている・両方入っている）
        assert_eq!(gates(&fx), vec![(true, true, true)]);
        assert_eq!(d.input_items(), Some((true, true)));
        let fx = d.set_input(&fs, PointerInput::Cursor, false, T0 + 1_000);
        assert_eq!(gates(&fx), vec![(true, false, true)]);
        assert_eq!(d.input_items(), Some((false, true)));
        // 行にも入る（記録へ向かうのは Row だけ）
        let row = fx.iter().find_map(|e| match e {
            Effect::Row(r) => Some(r.clone()),
            _ => None,
        });
        assert_eq!(
            row.unwrap().input_toggles,
            vec![(T0 + 1_000, "cursor", false)]
        );
        let fx = d.set_input(&fs, PointerInput::Click, false, T0 + 2_000);
        assert_eq!(gates(&fx), vec![(true, false, false)]);
        let fx = d.set_input(&fs, PointerInput::Cursor, true, T0 + 3_000);
        assert_eq!(gates(&fx), vec![(true, true, false)]);
        // 通常の tick では出ない（変わっていない）
        assert!(gates(&d.tick(&fs, T0 + 3_250, ON_DAY)).is_empty());
    }

    #[test]
    fn a_failed_write_cuts_an_input_but_cannot_turn_it_on() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        fs.fail_state_write.set(true);
        // 印も書けない（書けるときは全体を出さない側に倒れる・下の別のテスト）
        fs.fail_mark_write.set(true);
        let fx = d.set_input(&fs, PointerInput::Click, false, T0 + 1_000);
        assert_eq!(gates(&fx), vec![(true, true, false)], "書けなくても切る");
        // 入れるのは書けなければ切ったまま（出来事も出さない）
        let fx = d.set_input(&fs, PointerInput::Click, true, T0 + 2_000);
        assert!(fx.is_empty());
        assert_eq!(d.input_items(), Some((true, false)));
    }

    #[test]
    fn a_failed_input_cut_with_a_mark_closes_the_window_and_stays_closed_after_a_restart() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        fs.fail_state_write.set(true);
        let fx = d.set_input(&fs, PointerInput::Click, false, T0 + 1_000);
        assert!(closed(&fx), "全体を出さない側に倒れて窓を閉じる");
        assert_eq!(gates(&fx), vec![(false, true, false)]);
        assert_eq!(d.input_items(), None);
        assert!(fs.marks.borrow().contains(&ON_DAY));
        // 起動し直してもその日は出ない。
        fs.fail_state_write.set(false);
        let (d2, fx2) = HandmarkDriver::new(&fs, true, T0 + 5_000, ON_DAY);
        assert!(!d2.is_window_open() && !opened(&fx2));
    }

    #[test]
    fn a_failed_redact_rewrite_keeps_an_input_cut_through_the_driver() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.set_input(&fs, PointerInput::Cursor, false, T0 + 500);
        // 区間の削除で、書き直し（全体）だけ失敗する
        fs.fail_state_writes_left.set(1);
        let (_, ok, _) = d.on_redact(&fs, T0, T0 + 10_000, &[], true, T0 + 20_000);
        assert!(ok);
        let (d2, _) = HandmarkDriver::new(&fs, true, T0 + 60_000, ON_DAY);
        assert_eq!(
            d2.input_items(),
            Some((false, true)),
            "カーソルは切れたまま"
        );
    }

    #[test]
    fn stopping_closes_the_gate_but_keeps_the_inputs_and_drawing_restores_it() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.set_input(&fs, PointerInput::Cursor, false, T0 + 500);
        let fx = d.turn_off(&fs, T0 + 1_000);
        assert_eq!(
            gates(&fx),
            vec![(false, false, true)],
            "open=false・入力ごとの状態は保つ"
        );
        assert_eq!(d.input_items(), None, "窓が無い間はトレイの項目を出さない");
        // 窓が無い間の入れ切りは何もしない
        assert!(d
            .set_input(&fs, PointerInput::Click, false, T0 + 1_500)
            .is_empty());
        let fx = d.turn_on(&fs, T0 + 2_000);
        assert_eq!(gates(&fx), vec![(true, false, true)]);
        assert_eq!(d.input_items(), Some((false, true)));
    }

    #[test]
    fn a_new_day_puts_both_inputs_back_and_emits_the_gate_once() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.set_input(&fs, PointerInput::Cursor, false, T0 + 500);
        let _ = d.set_input(&fs, PointerInput::Click, false, T0 + 600);
        let fx = d.tick(&fs, T0 + 1_000, ON_DAY + 3);
        assert_eq!(gates(&fx), vec![(true, true, true)]);
        assert_eq!(d.input_items(), Some((true, true)));
        // 変わらないままの日替わりでも、日が変わるたびに 1 回出す
        let fx = d.tick(&fs, T0 + 1_000 + 86_400_000, ON_DAY + 6);
        assert_eq!(gates(&fx).len(), 1, "{fx:?}");
        // 出さない日に変われば閉じた値が出る
        let fx = d.tick(&fs, T0 + 2_000 + 2 * 86_400_000, ON_DAY + 7);
        assert!(gates(&fx).last().is_some_and(|g| !g.0), "{fx:?}");
    }

    #[test]
    fn closing_the_gate_by_a_failure_or_an_unwritable_state_emits_the_gate() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let fx = d.on_window_status(WindowStatus::Failed, T0 + 100);
        assert_eq!(gates(&fx), vec![(false, true, true)]);
        // 起動から閉じている日は、起動で何も出さない（閉じた初期の値のまま）
        let fs2 = MemFs::default();
        let (_, fx) = HandmarkDriver::new(&fs2, true, T0, ON_DAY);
        assert!(gates(&fx).is_empty());
        let (_, fx) = HandmarkDriver::new(&fs, false, T0, ON_DAY);
        assert!(fx.is_empty());
    }

    #[test]
    fn tray_labels_are_plain_and_hidden_when_not_applicable() {
        assert_eq!(TrayItem::Hidden.label(), None);
        assert_eq!(TrayItem::Stop.label(), Some("やめる"));
        assert_eq!(TrayItem::Restore.label(), Some("描く"));
    }

    #[test]
    fn a_window_failure_closes_with_its_reason_and_adds_no_shown_time() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        // 窓の層が失敗を知らせる前の刻みでも、出たと分かるまでは積まない
        for i in 1..=8u64 {
            let _ = d.tick(&fs, T0 + i * 250, ON_DAY);
        }
        let fx = d.on_window_status(WindowStatus::Failed, T0 + 2_250);
        assert!(closed(&fx));
        assert_eq!(row_reason(&fx), Some(Some("window_unavailable")));
        assert!(!d.is_window_open());
        assert_eq!(d.tray(), TrayItem::Hidden);
        let rec = d.evaluation().record.as_ref().unwrap();
        assert_eq!(rec.shown_ms, 0);
        assert_eq!(rec.first_shown_day, None);
        // 次の tick でも積まない
        let _ = d.tick(&fs, T0 + 2_500, ON_DAY);
        assert_eq!(d.evaluation().record.as_ref().unwrap().shown_ms, 0);
        // 60 秒の検め直しでもう一度試す(窓の層が出せれば戻る)
        let mut now = T0 + 2_500;
        let mut reopened = false;
        while now < T0 + 70_000 {
            now += 250;
            if opened(&d.tick(&fs, now, ON_DAY)) {
                reopened = true;
                break;
            }
        }
        assert!(reopened);
        let _ = d.on_window_status(WindowStatus::Shown, now);
        let _ = d.tick(&fs, now + 250, ON_DAY);
        assert!(d.evaluation().record.as_ref().unwrap().shown_ms > 0);
        assert!(d
            .evaluation()
            .record
            .as_ref()
            .unwrap()
            .first_shown_day
            .is_some());
    }

    #[test]
    fn an_hour_of_sleep_is_not_added_to_the_shown_time() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        let _ = d.tick(&fs, T0 + 250, ON_DAY);
        let before = d.evaluation().record.as_ref().unwrap().shown_ms;
        let _ = d.tick(&fs, T0 + 250 + 3_600_000, ON_DAY);
        let after = d.evaluation().record.as_ref().unwrap().shown_ms;
        assert_eq!(before, after, "1 時間の空白を足していない");
        // 2 秒ちょうどまでは足す
        let _ = d.tick(&fs, T0 + 250 + 3_600_000 + 2_000, ON_DAY);
        assert_eq!(
            d.evaluation().record.as_ref().unwrap().shown_ms,
            after + 2_000
        );
    }

    #[test]
    fn redact_failures_remove_the_state_file_and_report_false() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.turn_off(&fs, T0 + 100);
        fs.fail_state_write.set(true);
        let (fx, ok, _) = d.on_redact(&fs, T0, T0 + 1_000, &[], true, T0 + 2_000);
        assert!(ok, "書けなくても消せたので成功");
        assert!(closed(&fx) || !d.is_window_open());
        assert_eq!(fs.read_state(), crate::handmark_store::ReadResult::Missing);
        // 消すこともできない
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        fs.fail_state_write.set(true);
        fs.fail_state_remove.set(true);
        assert!(!d.on_redact(&fs, T0, T0 + 1_000, &[], true, T0 + 2_000).1);
        // 状態ファイルが壊れていて累計が無い起動でも、直接消す
        let fs = with_table();
        *fs.state.borrow_mut() = Some(b"{broken".to_vec());
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(d.evaluation().record.is_none());
        assert!(d.on_redact(&fs, T0, T0 + 1_000, &[], true, T0 + 2_000).1);
        assert_eq!(fs.read_state(), crate::handmark_store::ReadResult::Missing);
    }

    #[test]
    fn redact_takes_the_origin_again_while_the_window_is_open() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_redact(&fs, T0, T0 + 500, &[], true, T0 + 1_000);
        let starts = &d.evaluation().record.as_ref().unwrap().stage_starts;
        assert_eq!(starts, &vec![T0 + 1_000]);
    }

    /// 500 ms ちょうどの境界: 届いた打鍵が `now − 500 ≥ p` になる刻みで初めて状態に入る。
    #[test]
    fn the_500ms_boundary_is_exact() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let seed = d.evaluation().draw_seed().unwrap();
        let p = T0 + 1_000;
        let times = [p];
        d.on_press(p);
        for now in [T0 + 1_499, T0 + 1_500, T0 + 1_750, T0 + 2_000, T0 + 2_250] {
            let fx = d.tick(&fs, now, ON_DAY);
            let st = fx.iter().find_map(|e| match e {
                Effect::State(s) => Some(*s),
                _ => None,
            });
            let want = replay_live(&times, seed, T0, now);
            assert_eq!(st.unwrap().bits(), want.bits(), "now {}", now - T0);
        }
        // 1499 では入らず(速さ 0)、1500 の刻みで入る
        let (mut d2, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        d2.on_press(p);
        let st = |fx: &[Effect]| {
            fx.iter()
                .find_map(|e| match e {
                    Effect::State(s) => Some(*s),
                    _ => None,
                })
                .unwrap()
        };
        let a = st(&d2.tick(&fs, T0 + 1_499, ON_DAY));
        let b = st(&d2.tick(&fs, T0 + 1_750, ON_DAY));
        assert_eq!(a.speed, 0.0);
        assert!(b.speed > 0.0);
    }

    /// Pending の刻み → 遅れて Shown → 次の刻みで、Shown より前の時間が `shown_ms` に入らない。
    #[test]
    fn time_before_the_window_was_confirmed_is_not_counted() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        for i in 1..=6u64 {
            let _ = d.tick(&fs, T0 + i * 250, ON_DAY);
        }
        assert_eq!(d.evaluation().record.as_ref().unwrap().shown_ms, 0);
        let _ = d.on_window_status(WindowStatus::Shown, T0 + 1_600);
        let _ = d.tick(&fs, T0 + 1_750, ON_DAY);
        assert_eq!(d.evaluation().record.as_ref().unwrap().shown_ms, 150);
    }

    fn vis(d: &HandmarkDriver) -> (u64, u64) {
        let r = d.evaluation().record.as_ref().unwrap();
        (r.shown_ms, r.visible_ms)
    }

    /// 帯が見えない間は足さない。見えていれば `shown_ms` と同じだけ足す。
    #[test]
    fn visible_time_follows_the_strip_and_never_exceeds_shown() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        let _ = d.tick(&fs, T0 + 250, ON_DAY);
        let _ = d.tick(&fs, T0 + 500, ON_DAY);
        assert_eq!(vis(&d), (500, 0), "帯が見えない間は足さない");
        d.on_strip_visible(true);
        let _ = d.tick(&fs, T0 + 750, ON_DAY);
        let _ = d.tick(&fs, T0 + 1_000, ON_DAY);
        assert_eq!(vis(&d), (1_000, 500), "見えていれば shown と同じだけ");
        d.on_strip_visible(false);
        let _ = d.tick(&fs, T0 + 1_250, ON_DAY);
        assert_eq!(vis(&d), (1_250, 500));
        assert!(vis(&d).1 <= vis(&d).0);
    }

    /// 窓が出たと分かる前・時計の飛び・2 秒超の間・日の変わり目は足さない。
    #[test]
    fn visible_time_is_not_added_where_shown_is_not() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        d.on_strip_visible(true);
        // 窓が出たと分かる前
        let _ = d.tick(&fs, T0 + 250, ON_DAY);
        assert_eq!(vis(&d), (0, 0));
        let _ = d.on_window_status(WindowStatus::Shown, T0 + 250);
        let _ = d.tick(&fs, T0 + 500, ON_DAY);
        assert_eq!(vis(&d), (250, 250));
        // 1 時間の空白(時計の飛び)
        let _ = d.tick(&fs, T0 + 500 + 3_600_000, ON_DAY);
        assert_eq!(vis(&d), (250, 250));
        // 2 秒ちょうどまでは足す・2 秒を超える間は足さない(飛びの後の最初の刻みは起点の取り直し)
        let base = T0 + 500 + 3_600_000;
        let _ = d.tick(&fs, base + 2_000, ON_DAY);
        assert_eq!(vis(&d), (2_250, 2_250));
        let _ = d.tick(&fs, base + 2_000 + 2_001, ON_DAY);
        assert_eq!(vis(&d), (2_250, 2_250), "2 秒を超える間は足さない");
        // 日の変わり目の刻みは足さず、新しい日は 0 から
        let _ = d.tick(&fs, base + 2_000 + 2_251, ON_DAY + 3);
        assert_eq!(vis(&d), (0, 0));
        assert!(vis(&d).1 <= vis(&d).0);
    }

    /// 閉じて開き直したら、帯の層が改めて知らせるまで足さない。
    #[test]
    fn visible_time_waits_for_a_fresh_report_after_reopening() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        d.on_strip_visible(true);
        let _ = d.tick(&fs, T0 + 250, ON_DAY);
        assert_eq!(vis(&d), (250, 250));
        let _ = d.turn_off(&fs, T0 + 300);
        assert!(!d.is_window_open());
        let fx = d.turn_on(&fs, T0 + 400);
        assert!(opened(&fx));
        let _ = d.on_window_status(WindowStatus::Shown, T0 + 450);
        let _ = d.tick(&fs, T0 + 700, ON_DAY);
        assert_eq!(vis(&d), (500, 250), "知らせが来るまで足さない");
        d.on_strip_visible(true);
        let _ = d.tick(&fs, T0 + 950, ON_DAY);
        assert_eq!(vis(&d), (750, 500));
    }

    /// 行の `visible_ms` は累計があれば `Some`、五分の行にも載る。区間の削除では、区間の中の量が累計から
    /// 引かれる（判断 13 で「消えない」から改めた・本タスクの判断 3）。
    #[test]
    fn visible_time_reaches_the_row_and_survives_a_redact() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        d.on_strip_visible(true);
        let _ = d.tick(&fs, T0 + 250, ON_DAY);
        assert_eq!(d.evaluation().row(T0 + 250).unwrap().visible_ms, Some(250));
        let (_, ok, _) = d.on_redact(&fs, T0, T0 + 10_000, &[], true, T0 + 300);
        assert!(ok);
        // 区間の前の行が無いので、走行中の累計(区間の中の 250ms)がそのまま引かれる
        assert_eq!(vis(&d), (0, 0), "区間の中の量が累計に残った");
        let mut now = T0 + 250;
        let mut last_row = None;
        while now < T0 + ROW_MS + 1_000 {
            now += 250;
            for e in d.tick(&fs, now, ON_DAY) {
                if let Effect::Row(r) = e {
                    last_row = Some(r);
                }
            }
        }
        let r = last_row.expect("5 分の行");
        // 最初の刻みから帯が見えていたので、五分の行の時点では shown と同じ(行を出した後の刻みは含まない)
        assert_eq!(r.visible_ms, Some(r.shown_ms));
    }

    /// 切っていて、状態ファイルも印も書けない: 状態ファイルを消さず失敗を返し、再起動で切ったまま。
    #[test]
    fn redact_keeps_the_off_state_when_nothing_can_be_written() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.turn_off(&fs, T0 + 100);
        fs.fail_state_write.set(true);
        fs.fail_mark_write.set(true);
        let (_, ok, _) = d.on_redact(&fs, T0, T0 + 1_000, &[], true, T0 + 2_000);
        assert!(!ok);
        fs.fail_state_write.set(false);
        fs.fail_mark_write.set(false);
        assert_ne!(fs.read_state(), crate::handmark_store::ReadResult::Missing);
        let (d2, fx) = HandmarkDriver::new(&fs, true, T0 + 3_000, ON_DAY);
        assert!(!d2.is_window_open());
        assert_eq!(row_reason(&fx), Some(Some("off_today")));
    }

    // ---- 記録の一時停止（判断 2）と、削除で累計から引く（判断 1）----

    fn saved(fs: &MemFs) -> crate::analysis::handmark::day::DayRecord {
        match crate::handmark_store::parse_state(&fs.read_state()) {
            crate::handmark_store::DayLoad::Loaded(r) => r,
            _ => panic!("状態ファイルが読めない"),
        }
    }

    /// 窓を出して `until` まで 250ms ごとに進める。
    fn run(d: &mut HandmarkDriver, fs: &MemFs, from: u64, until: u64) -> u64 {
        let mut now = from;
        while now < until {
            now += 250;
            let _ = d.tick(fs, now, ON_DAY);
        }
        now
    }

    #[test]
    fn shown_time_is_not_added_while_recording_is_paused() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        d.on_strip_visible(true);
        let now = run(&mut d, &fs, T0, T0 + 10_000);
        let before = vis(&d);
        let _ = d.on_paused(&fs, true, now);
        let now = run(&mut d, &fs, now, now + 60_000);
        assert_eq!(vis(&d), before, "一時停止中に足された");
        let _ = d.on_paused(&fs, false, now);
        let _ = run(&mut d, &fs, now, now + 10_000);
        let after = vis(&d);
        assert!(
            after.0 >= before.0 + 9_000 && after.1 >= before.1 + 9_000,
            "{after:?}"
        );
        // 対照: 一時停止しなければ 1 分ぶん足される
        let fs2 = with_table();
        let (mut d2, _) = HandmarkDriver::new(&fs2, true, T0, ON_DAY);
        let _ = d2.on_window_status(WindowStatus::Shown, T0);
        let _ = run(&mut d2, &fs2, T0, T0 + 70_000);
        assert!(vis(&d2).0 >= 69_000);
    }

    #[test]
    fn toggles_made_while_paused_leave_no_time_and_the_change_is_dated_at_resume() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let p = T0 + 1_000;
        let _ = d.on_paused(&fs, true, p);
        let _ = d.turn_off(&fs, p + 1_000);
        let _ = d.set_input(&fs, PointerInput::Cursor, false, p + 1_500);
        let _ = d.turn_on(&fs, p + 2_000);
        let _ = d.set_input(&fs, PointerInput::Cursor, false, p + 2_500);
        let _ = d.turn_off(&fs, p + 3_000);
        // 一時停止中の状態ファイルに、始まりの後の時刻が無い
        let mid = saved(&fs);
        assert!(mid.off);
        assert!(mid.toggles.iter().all(|t| t.t < p), "{:?}", mid.toggles);
        assert!(mid.input_toggles.iter().all(|t| t.t < p));
        assert!(mid.stage_starts.iter().all(|t| *t < p));
        // 再開: 違いだけが再開の時刻で 1 件ずつ
        let r = p + 10_000;
        let _ = d.on_paused(&fs, false, r);
        let rec = saved(&fs);
        assert_eq!(
            rec.toggles.iter().map(|t| (t.t, t.on)).collect::<Vec<_>>(),
            vec![(r, false)]
        );
        assert_eq!(rec.input_toggles.len(), 1);
        assert_eq!(
            (rec.input_toggles[0].t, rec.input_toggles[0].on),
            (r, false)
        );
        assert!(rec.cursor_off);
        assert!(
            rec.stage_starts.iter().all(|t| *t < p || *t >= r),
            "{:?}",
            rec.stage_starts
        );
        let row = d.evaluation().row(r + 1).unwrap();
        assert!(row.toggles.iter().all(|t| t.0 < p || t.0 >= r));
    }

    #[test]
    fn toggling_back_while_paused_leaves_nothing() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let p = T0 + 1_000;
        let _ = d.on_paused(&fs, true, p);
        let _ = d.turn_off(&fs, p + 1_000);
        let _ = d.turn_on(&fs, p + 2_000);
        let _ = d.on_paused(&fs, false, p + 3_000);
        let rec = saved(&fs);
        assert!(rec.toggles.is_empty(), "{:?}", rec.toggles);
        assert!(!rec.off);
        // 窓を開け直した起点は再開の時刻で取り直す(一時停止中の時刻は残らない)
        assert!(
            rec.stage_starts.iter().all(|t| *t < p || *t >= p + 3_000),
            "{:?}",
            rec.stage_starts
        );
        assert!(rec.stage_starts.contains(&(p + 3_000)));
    }

    #[test]
    fn quitting_while_paused_leaves_no_pause_time_for_the_next_start() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let p = T0 + 1_000;
        let _ = d.on_paused(&fs, true, p);
        let _ = d.turn_off(&fs, p + 1_000);
        let q = p + 5_000;
        let _ = d.on_quit(&fs, q);
        let rec = saved(&fs);
        assert_eq!(
            rec.toggles.iter().map(|t| (t.t, t.on)).collect::<Vec<_>>(),
            vec![(q, false)]
        );
        // 次の起動の最初の行にも一時停止中の時刻が無い
        let (_, fx) = HandmarkDriver::new(&fs, true, q + 1_000, ON_DAY);
        let row = fx.iter().find_map(|e| match e {
            Effect::Row(r) => Some(r.clone()),
            _ => None,
        });
        assert!(row.unwrap().toggles.iter().all(|t| t.0 < p || t.0 >= q));
    }

    #[test]
    fn the_same_pause_value_twice_changes_nothing() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_paused(&fs, true, T0 + 1_000);
        let _ = d.turn_off(&fs, T0 + 1_500);
        // 刻みの経路が遅れて同じ値を渡しても、始まりの時刻は動かない
        let _ = d.on_paused(&fs, true, T0 + 2_000);
        assert!(d
            .evaluation()
            .record
            .as_ref()
            .unwrap()
            .toggles
            .iter()
            .all(|t| t.t < T0 + 1_000));
        let _ = d.on_paused(&fs, false, T0 + 3_000);
        let _ = d.on_paused(&fs, false, T0 + 4_000);
        let rec = saved(&fs);
        assert_eq!(
            rec.toggles.iter().map(|t| t.t).collect::<Vec<_>>(),
            vec![T0 + 3_000]
        );
    }

    #[test]
    fn redact_subtracts_the_deleted_interval_from_the_running_total() {
        use crate::redaction::HandmarkSnap;
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        d.on_strip_visible(true);
        let now = run(&mut d, &fs, T0, T0 + 40_000);
        let (s, v) = vis(&d);
        // ファイルの行: 区間の前の行(累計 10 秒)と区間の中の行(20 秒)。区間の後の行は無い
        let snaps = [
            HandmarkSnap {
                day: ON_DAY,
                t: T0 + 10_000,
                shown_ms: 10_000,
                visible_ms: 9_000,
                reveals: 0,
                skipped: false,
            },
            HandmarkSnap {
                day: ON_DAY,
                t: T0 + 20_000,
                shown_ms: 20_000,
                visible_ms: 19_000,
                reveals: 0,
                skipped: false,
            },
        ];
        let (fx, ok, subs) = d.on_redact(&fs, T0 + 15_000, T0 + 25_000, &snaps, true, now);
        assert!(ok);
        // 引いた後の累計の行をすぐ書く(消し直しで、その後に増えた量まで引かないため・Codex P3)
        let row = fx.iter().find_map(|e| match e {
            Effect::Row(r) => Some(r.clone()),
            _ => None,
        });
        let row = row.expect("削除の直後の行");
        assert_eq!((row.shown_ms, row.visible_ms), (10_000, Some(9_000)));
        // 引く量 = 走行中の累計 − 区間の前の行
        assert_eq!(subs[&ON_DAY].shown_ms, s - 10_000);
        assert_eq!(subs[&ON_DAY].visible_ms, v - 9_000);
        assert_eq!(vis(&d), (10_000, 9_000));
        let rec = saved(&fs);
        assert_eq!((rec.shown_ms, rec.visible_ms), (10_000, 9_000));
    }

    fn freezes(fx: &[Effect]) -> Vec<bool> {
        fx.iter()
            .filter_map(|e| match e {
                Effect::Freeze(on) => Some(*on),
                _ => None,
            })
            .collect()
    }

    /// 一時停止の止め（ADR-061 D2）: 窓を出している間の入り・出で 1 回ずつ出し、同じ値の 2 回目・刻みでは出さない。
    /// 行き先は窓だけ（記録に向かわない）。
    #[test]
    fn freeze_follows_the_pause_while_the_window_is_open() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(d.is_window_open());
        let fx = d.on_paused(&fs, true, T0 + 1_000);
        assert_eq!(freezes(&fx), vec![true]);
        assert!(fx
            .iter()
            .filter(|e| matches!(e, Effect::Freeze(_)))
            .all(|e| e.destination() == Destination::Window));
        assert!(freezes(&d.on_paused(&fs, true, T0 + 1_500)).is_empty());
        // 刻みは一時停止の間、止めを送り直す（解く向きは送らない）
        let mut now = T0 + 1_000;
        while now < T0 + 20_000 {
            now += 250;
            assert_eq!(
                freezes(&d.tick(&fs, now, ON_DAY)),
                vec![true],
                "刻みで送り直していない"
            );
        }
        assert_eq!(freezes(&d.on_paused(&fs, false, now + 250)), vec![false]);
        assert!(freezes(&d.on_paused(&fs, false, now + 500)).is_empty());
        // 再開の後の刻みは止めを出さない
        let mut now = now + 500;
        while now < T0 + 40_000 {
            now += 250;
            assert!(
                freezes(&d.tick(&fs, now, ON_DAY)).is_empty(),
                "再開の後に止めを出した"
            );
        }
    }

    /// 窓を出していない間の一時停止では止めを出さず、一時停止中に窓を開いたら開いた後に止めを出し、再開で解く。
    #[test]
    fn a_window_opened_while_paused_is_frozen_and_resume_unfreezes_it() {
        // 連続の描き方と、本番の鏡（2 秒の窓が確定したときだけ状態を出す）の両方で
        for mode in [StageMode::Continuous, LIVE_MODE] {
            let fs = with_table();
            let (mut d, _) = HandmarkDriver::new_with_mode(&fs, true, T0, ON_DAY, mode);
            let _ = d.turn_off(&fs, T0 + 500);
            assert!(!d.is_window_open());
            let p = T0 + 1_000;
            assert!(freezes(&d.on_paused(&fs, true, p)).is_empty());
            let fx = d.turn_on(&fs, p + 1_000);
            assert!(d.is_window_open());
            let open_at = fx
                .iter()
                .position(|e| matches!(e, Effect::OpenWindow { .. }));
            let freeze_at = fx.iter().position(|e| matches!(e, Effect::Freeze(true)));
            assert!(
                matches!((open_at, freeze_at), (Some(o), Some(f)) if o < f),
                "開いた後に止めていない: {fx:?}"
            );
            // 止めの間も、窓が描く 1 枚になる状態は刻みで届く（窓は止めの間に最初に届いた状態を置いて描く）
            let mut got_state = false;
            let mut now = p + 1_000;
            while now < p + 4_000 {
                now += 250;
                got_state |= d
                    .tick(&fs, now, ON_DAY)
                    .iter()
                    .any(|e| matches!(e, Effect::State(_)));
            }
            assert!(got_state, "一時停止中に開いた窓へ状態が届かない");
            assert_eq!(freezes(&fx), vec![true]);
            assert_eq!(freezes(&d.on_paused(&fs, false, p + 5_000)), vec![false]);
        }
        // 対照: 一時停止していなければ開いても止めない
        let fs2 = with_table();
        let (mut d2, _) = HandmarkDriver::new(&fs2, true, T0, ON_DAY);
        let _ = d2.turn_off(&fs2, T0 + 500);
        let fx2 = d2.turn_on(&fs2, T0 + 2_000);
        assert!(opened(&fx2));
        assert!(freezes(&fx2).is_empty());
    }

    /// 一時停止中に窓を開いた起点は、検め直し(60 秒)や 5 分の保存で状態ファイルに書かれず、5 分を超えて
    /// 再開しても、再開の時刻で取り直す(レビューの H2・M1・本タスクの判断 7)。
    #[test]
    fn a_stage_started_while_paused_is_never_saved_and_is_retaken_at_resume() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.turn_off(&fs, T0 + 500);
        let p = T0 + 1_000;
        let _ = d.on_paused(&fs, true, p);
        let _ = d.turn_on(&fs, p + 1_000);
        assert!(d.is_window_open());
        // 6 分ぶん刻む(検め直しと 5 分の保存を何度も通る)。途中の状態ファイルに一時停止中の時刻が無い
        let mut now = p + 1_000;
        while now < p + 6 * 60_000 {
            now += 250;
            let _ = d.tick(&fs, now, ON_DAY);
            if now.is_multiple_of(30_000) {
                let mid = saved(&fs);
                assert!(
                    mid.stage_starts.iter().all(|t| *t < p),
                    "{:?}",
                    mid.stage_starts
                );
                assert!(mid.toggles.iter().all(|t| t.t < p), "{:?}", mid.toggles);
            }
        }
        let r = now + 250;
        let _ = d.on_paused(&fs, false, r);
        let rec = saved(&fs);
        assert!(
            rec.stage_starts.contains(&r),
            "再開で取り直していない: {:?}",
            rec.stage_starts
        );
        assert!(rec.stage_starts.iter().all(|t| *t < p || *t >= r));
        assert_eq!(rec.toggles.last().map(|t| (t.t, t.on)), Some((r, true)));
    }

    /// ローテートが成り立たなかった削除(一時停止中など)では、量は引かず、区間の時刻だけ消す(判断 8)。
    #[test]
    fn a_redact_without_rotation_scrubs_times_but_subtracts_nothing() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_window_status(WindowStatus::Shown, T0);
        let _ = d.turn_off(&fs, T0 + 1_000);
        let _ = d.turn_on(&fs, T0 + 2_000);
        let _ = d.on_window_status(WindowStatus::Shown, T0 + 2_000);
        let now = run(&mut d, &fs, T0 + 2_000, T0 + 20_000);
        let before = vis(&d);
        assert!(before.0 > 0);
        let (_, ok, subs) = d.on_redact(&fs, T0, T0 + 5_000, &[], false, now);
        assert!(ok);
        assert!(subs.is_empty());
        assert_eq!(vis(&d), before, "量を引いた");
        assert!(saved(&fs).toggles.is_empty(), "区間の時刻が残った");
        // 対照: ローテートが成り立てば引く
        let (_, _, subs) = d.on_redact(&fs, T0, T0 + 5_000, &[], true, now);
        assert!(!subs.is_empty());
    }

    /// ローテートが成り立たなくても、走行中の累計と違う日(閉じたファイルの行だけで決まる日)は引く(判断 10)。
    #[test]
    fn a_redact_without_rotation_still_subtracts_other_days() {
        use crate::redaction::HandmarkSnap;
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let snap = |t, s| HandmarkSnap {
            day: ON_DAY - 1,
            t,
            shown_ms: s,
            visible_ms: s,
            reveals: 0,
            skipped: false,
        };
        let snaps = [snap(T0 - 50_000, 100), snap(T0 - 10_000, 300)];
        let (_, _, subs) = d.on_redact(&fs, T0 - 40_000, T0 - 20_000, &snaps, false, T0 + 1_000);
        assert_eq!(subs.get(&(ON_DAY - 1)).map(|s| s.shown_ms), Some(200));
        assert!(!subs.contains_key(&ON_DAY));
    }

    // ---- 鏡（ADR-060 D6・縦切り 1b） ----

    use crate::analysis::handmark::mirror::replay::replay_mirror_live;
    use crate::analysis::handmark::mirror::symbol::{Bits, WindowSpec};

    fn mirror_params(case: u64) -> MirrorParams {
        MirrorParams {
            bits: Bits::try_from((case % 5) as u8).unwrap(),
            window: if case.is_multiple_of(2) {
                WindowSpec::Two
            } else {
                WindowSpec::Half
            },
        }
    }

    /// 打鍵（時刻・届く時刻）と刻みの列を作る（`live_ticks_match_the_replay_with_late_presses_in_200_cases` と同じ形）。
    fn presses_and_ticks(r: &mut SplitMix64) -> (Vec<(u64, u64)>, Vec<u64>) {
        let mut presses: Vec<(u64, u64)> = Vec::new();
        let mut t = T0 + r.below(300);
        for _ in 0..r.below(150) {
            let span = if r.below(5) == 0 { 4_000 } else { 250 };
            t += 1 + r.below(span);
            presses.push((t, t + r.below(501)));
        }
        let end = presses.last().map_or(T0, |p| p.0) + 5_000;
        let mut ticks = Vec::new();
        let mut now = T0;
        while now < end {
            now += 250 + r.below(60);
            ticks.push(now);
        }
        (presses, ticks)
    }

    /// 到着と刻みを時刻の順に流し、刻みごとに出た出来事を返す（同時刻は到着が先）。
    fn run_mirror(
        d: &mut HandmarkDriver,
        fs: &dyn HandmarkFs,
        presses: &[(u64, u64)],
        ticks: &[u64],
    ) -> Vec<Vec<Effect>> {
        let mut events: Vec<(u64, u8, usize)> = presses
            .iter()
            .enumerate()
            .map(|(i, p)| (p.1, 0u8, i))
            .chain(ticks.iter().enumerate().map(|(i, t)| (*t, 1u8, i)))
            .collect();
        events.sort();
        let mut out = Vec::new();
        for (_, kind, i) in events {
            if kind == 0 {
                d.on_press(presses[i].0);
            } else {
                out.push(d.tick(fs, ticks[i], ON_DAY));
            }
        }
        out
    }

    fn states(fx: &[Effect]) -> Vec<StageState> {
        fx.iter()
            .filter_map(|e| match e {
                Effect::State(s) => Some(*s),
                _ => None,
            })
            .collect()
    }

    /// ★ 鏡のライブの状態の列は、記録の打鍵からの再生（`replay_mirror_live`）とビット単位で一致する。
    #[test]
    fn mirror_live_ticks_match_replay_mirror_live_with_late_presses_in_200_cases() {
        for case in 0..200u64 {
            let fs = with_table();
            let params = mirror_params(case);
            let (mut d, _) =
                HandmarkDriver::new_with_mode(&fs, true, T0, ON_DAY, StageMode::Mirror(params));
            let seed = d.evaluation().draw_seed().unwrap();
            let mut r = SplitMix64::new(case + 1);
            let (presses, ticks) = presses_and_ticks(&mut r);
            let got: Vec<StageState> = run_mirror(&mut d, &fs, &presses, &ticks)
                .iter()
                .flat_map(|fx| states(fx))
                .collect();
            let times: Vec<u64> = presses.iter().map(|p| p.0).collect();
            let want = replay_mirror_live(&times, seed, params, T0, *ticks.last().unwrap());
            let bits = |v: &[StageState]| v.iter().map(StageState::bits).collect::<Vec<_>>();
            assert_eq!(bits(&got), bits(&want), "case {case}");
        }
    }

    /// 鏡で状態が出る刻み（何回出るか）は、打鍵に依らない（更新の時刻が情報を運ばない・proof.md §2）。
    #[test]
    fn mirror_state_emission_ticks_do_not_depend_on_presses() {
        for case in 0..50u64 {
            let params = mirror_params(case);
            let mut r = SplitMix64::new(case + 500);
            let (presses, ticks) = presses_and_ticks(&mut r);
            let counts = |ps: &[(u64, u64)]| {
                let fs = with_table();
                let (mut d, _) =
                    HandmarkDriver::new_with_mode(&fs, true, T0, ON_DAY, StageMode::Mirror(params));
                run_mirror(&mut d, &fs, ps, &ticks)
                    .iter()
                    .map(|fx| states(fx).len())
                    .collect::<Vec<_>>()
            };
            assert_eq!(counts(&presses), counts(&[]), "case {case}");
        }
    }

    /// 鏡のしおりの止めの 1 枚は、最後に出した窓の状態（窓の途中の状態を出さない）。
    #[test]
    fn mirror_hold_uses_last_emitted_window_state() {
        for case in 0..40u64 {
            let fs = with_table();
            let params = mirror_params(case);
            let (mut d, _) =
                HandmarkDriver::new_with_mode(&fs, true, T0, ON_DAY, StageMode::Mirror(params));
            let mut r = SplitMix64::new(case + 900);
            let (presses, ticks) = presses_and_ticks(&mut r);
            let fxs = run_mirror(&mut d, &fs, &presses, &ticks);
            let last = fxs.iter().flat_map(|fx| states(fx)).last().unwrap();
            let t = *ticks.last().unwrap();
            // 最後の刻みから窓 1 つより先で挟み、その直後の刻みで止めを送る。挟んだ時刻まで進めると、
            // まだ出していない窓が確定して、止めの 1 枚が最後に出した状態と違ってしまう（phase が進む）。
            let tb = t + params.window.ms() + 600;
            d.on_press(tb - 10);
            d.set_bookmark(true, tb);
            let fx = d.tick(&fs, tb + 1, ON_DAY);
            assert_eq!(holds(&fx), vec![Some(last)], "case {case}");
        }
    }

    /// 鏡では、ポインタの門はいつも閉じ、トレイの「カーソル」「クリック」も出ない（判断 1）。
    #[test]
    fn mirror_pointer_gate_is_never_open() {
        let fs = with_table();
        let (mut d, mut all) = HandmarkDriver::new_with_mode(&fs, true, T0, ON_DAY, LIVE_MODE);
        assert!(d.is_window_open());
        assert_eq!(d.input_items(), None);
        for i in 1..20u64 {
            all.extend(d.tick(&fs, T0 + i * 250, ON_DAY));
        }
        for input in [PointerInput::Cursor, PointerInput::Click] {
            assert!(d.set_input(&fs, input, true, T0 + 6_000).is_empty());
            assert!(d.set_input(&fs, input, false, T0 + 6_100).is_empty());
        }
        all.extend(d.tick(&fs, T0 + 7_000, OFF_DAY));
        all.extend(d.tick(&fs, T0 + 7_250, ON_DAY));
        let gates: Vec<bool> = all
            .iter()
            .filter_map(|e| match e {
                Effect::PointerGate { open, .. } => Some(*open),
                _ => None,
            })
            .collect();
        assert!(!gates.is_empty());
        assert!(gates.iter().all(|o| !o), "{gates:?}");
        // 対照: 連続の手跡では開く。
        let (c, fx) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(c.input_items().is_some());
        assert!(fx
            .iter()
            .any(|e| matches!(e, Effect::PointerGate { open: true, .. })));
    }

    #[test]
    fn live_mode_is_the_always_on_mirror() {
        assert_eq!(LIVE_MODE, StageMode::Mirror(MirrorParams::ALWAYS_ON));
        assert_eq!(LIVE_MODE.span_ms(), Some(1_750));
        assert_eq!(StageMode::Continuous.span_ms(), None);
    }

    fn reveals(d: &HandmarkDriver) -> u64 {
        d.evaluation().record.as_ref().map_or(0, |r| r.reveal_count)
    }
    fn reveal_fx(fx: &[Effect]) -> Vec<bool> {
        fx.iter()
            .filter_map(|e| match e {
                Effect::Reveal(b) => Some(*b),
                _ => None,
            })
            .collect()
    }

    /// 「ほかの窓をどける」: 窓を出している間だけ項目が出て、どけると 1 回数え、戻すのは数えない。
    /// どけたときに行は書かない（押した時刻を行の t に出さない）。回数は次の 5 分の行に載る。
    #[test]
    fn reveal_counts_only_the_reveal_and_writes_no_row_at_the_press() {
        let fs = with_table();
        let (mut d, fx) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(has(&fx, |e| *e == Effect::RevealItem(RevealItem::Reveal)));
        assert_eq!(d.reveal_item(), RevealItem::Reveal);
        let fx = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        assert_eq!(reveal_fx(&fx), vec![true]);
        assert!(has(&fx, |e| *e == Effect::RevealItem(RevealItem::Return)));
        assert!(
            !has(&fx, |e| matches!(e, Effect::Row(_))),
            "押した時刻を行に出さない: {fx:?}"
        );
        assert_eq!(reveals(&d), 1);
        // 状態ファイルにも保存した
        let DayLoadCheck(n) = saved_reveals(&fs);
        assert_eq!(n, 1);
        // 古い文言の押下は捨てる(どけている間の「ほかの窓をどける」)
        assert!(d
            .toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_500)
            .is_empty());
        assert!(d
            .toggle_reveal(&fs, RevealItem::Hidden, T0 + 1_500)
            .is_empty());
        // 戻すのは数えない
        let fx = d.toggle_reveal(&fs, RevealItem::Return, T0 + 2_000);
        assert_eq!(reveal_fx(&fx), vec![false]);
        assert!(has(&fx, |e| *e == Effect::RevealItem(RevealItem::Reveal)));
        assert_eq!(reveals(&d), 1);
        let _ = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 3_000);
        let _ = d.toggle_reveal(&fs, RevealItem::Return, T0 + 4_000);
        assert_eq!(reveals(&d), 2);
        // 次の 5 分の行に回数が載る
        let mut rows = Vec::new();
        let mut now = T0 + 4_000;
        while now < T0 + ROW_MS + 5_000 {
            now += 250;
            rows.extend(d.tick(&fs, now, ON_DAY));
        }
        let counts: Vec<Option<u64>> = rows
            .iter()
            .filter_map(|e| match e {
                Effect::Row(r) => Some(r.reveal_count),
                _ => None,
            })
            .collect();
        assert_eq!(counts, vec![Some(2)]);
        // 記録に向かうのは Row だけ
        assert_eq!(
            Effect::Reveal(true).destination(),
            Destination::Window,
            "どける操作は記録に向かわない"
        );
        assert_eq!(
            Effect::RevealItem(RevealItem::Reveal).destination(),
            Destination::Tray
        );
    }

    struct DayLoadCheck(u64);
    fn saved_reveals(fs: &MemFs) -> DayLoadCheck {
        use crate::handmark_store::{parse_state, DayLoad};
        match parse_state(&fs.read_state()) {
            DayLoad::Loaded(r) => DayLoadCheck(r.reveal_count),
            _ => DayLoadCheck(u64::MAX),
        }
    }

    /// 窓を出していない日（出さない日・切った日）は項目が出ず、押しても何もしない。
    #[test]
    fn reveal_is_hidden_and_inert_when_the_window_is_not_shown() {
        let fs = with_table();
        let (mut d, fx) = HandmarkDriver::new(&fs, true, T0, OFF_DAY);
        assert!(!has(&fx, |e| matches!(e, Effect::RevealItem(_))));
        assert_eq!(d.reveal_item(), RevealItem::Hidden);
        assert!(d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1).is_empty());
        assert_eq!(reveals(&d), 0);
        // 出す日でも「やめる」の後は出さない
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let fx = d.turn_off(&fs, T0 + 1_000);
        assert!(has(&fx, |e| *e == Effect::RevealItem(RevealItem::Hidden)));
        assert!(d
            .toggle_reveal(&fs, RevealItem::Reveal, T0 + 2_000)
            .is_empty());
        assert_eq!(reveals(&d), 0);
    }

    /// 記録の一時停止中はどけても数えない（量を足さない・判断 2 の作法）。どける・戻す自体は効く。
    #[test]
    fn reveal_during_a_pause_is_not_counted() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.on_paused(&fs, true, T0 + 500);
        let fx = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        assert_eq!(reveal_fx(&fx), vec![true]);
        assert_eq!(reveals(&d), 0);
        let _ = d.toggle_reveal(&fs, RevealItem::Return, T0 + 1_500);
        let _ = d.on_paused(&fs, false, T0 + 2_000);
        let _ = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 3_000);
        assert_eq!(reveals(&d), 1, "再開の後は数える");
    }

    /// どけている間に「やめる」・日の変わり目・門が閉じる・窓の失敗・終了があれば、窓を戻す（判断 4）。
    /// 戻す出来事は窓を閉じる出来事より前に出る。
    #[test]
    fn revealed_windows_are_returned_on_stop_day_change_failure_and_quit() {
        let returned_before_close = |fx: &[Effect]| {
            let r = fx.iter().position(|e| *e == Effect::Reveal(false));
            let c = fx.iter().position(|e| matches!(e, Effect::CloseWindow));
            matches!((r, c), (Some(r), Some(c)) if r < c)
        };
        // やめる
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        let fx = d.turn_off(&fs, T0 + 2_000);
        assert!(returned_before_close(&fx), "{fx:?}");
        assert_eq!(d.reveal_item(), RevealItem::Hidden);
        // 日の変わり目（出す日が続いても戻し、新しい日は 0 から）
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        let day = 86_400_000;
        let fx = d.tick(&fs, T0 + day, OFF_DAY);
        assert_eq!(reveal_fx(&fx), vec![false], "{fx:?}");
        assert!(returned_before_close(&fx), "{fx:?}");
        assert_eq!(reveals(&d), 0);
        // 日の変わり目で出す日が続く（窓は閉じない）ときも戻し、項目は「ほかの窓をどける」に戻る
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        let fx = d.tick(&fs, T0 + day * 3, NEXT_ON_DAY);
        assert!(d.is_window_open(), "出す日が続く");
        assert!(!closed(&fx), "{fx:?}");
        assert_eq!(reveal_fx(&fx), vec![false], "{fx:?}");
        assert_eq!(d.reveal_item(), RevealItem::Reveal);
        assert!(has(&fx, |e| *e == Effect::RevealItem(RevealItem::Reveal)));
        assert_eq!(reveals(&d), 0, "新しい日は 0 から");
        // 窓の失敗で門が閉じる
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        let fx = d.on_window_status(WindowStatus::Failed, T0 + 2_000);
        assert!(returned_before_close(&fx), "{fx:?}");
        // 終了
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        let _ = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        let fx = d.on_quit(&fs, T0 + 2_000);
        assert_eq!(reveal_fx(&fx), vec![false]);
        // どけていなければ戻す出来事は出ない（対照）
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(reveal_fx(&d.turn_off(&fs, T0 + 1_000)).is_empty());
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert!(reveal_fx(&d.on_quit(&fs, T0 + 1_000)).is_empty());
    }

    /// 保存に失敗したら閉じる側に倒れ、どけない（どけてすぐ戻す組を出さない。Windows では非同期の最小化が
    /// 戻しの後に走って窓が残るため）。
    #[test]
    fn a_failed_save_at_reveal_closes_without_revealing() {
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        fs.fail_state_write.set(true);
        let fx = d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000);
        assert!(reveal_fx(&fx).is_empty(), "{fx:?}");
        assert!(closed(&fx));
        assert_eq!(d.reveal_item(), RevealItem::Hidden);
        // 対照: 書ければどける
        let fs = with_table();
        let (mut d, _) = HandmarkDriver::new(&fs, true, T0, ON_DAY);
        assert_eq!(
            reveal_fx(&d.toggle_reveal(&fs, RevealItem::Reveal, T0 + 1_000)),
            vec![true]
        );
    }
}
