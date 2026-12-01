//! しおり（段 1 の後期・ADR-059）の純粋な部分。
//!
//! 本人がトレイから一手で挟み、一手で戻す区切り。★ 記録は止めない（一時停止とは別）。
//! 記録するのは挟んだ・戻した時刻だけで、推定の入力にもラベルにも使わない（コンセプトの判断 19 の 2）。
//!
//! Tauri・logger・OS API を持たない。`lib.rs` がトレイの押下をここへ渡し、返る [`Effect`] を
//! 行・段 1 の駆動役・手跡の駆動役・トレイへ配る（`s1_driver.rs`・`handmark_driver.rs` の作法）。
//!
//! ## 約束
//!
//! - 挟めるのは、使える日（段 1 の後期）で、記録を一時停止していない間だけ。
//! - 挟んでいれば、使える日でなくなっても「戻る」は出す（戻れないしおりを作らない）。
//! - 一時停止の間は項目を出さず、押しても何もしない（記録できない操作を作らない）。挟んだ状態は保つ。
//! - 起動したときは挟んでいない。挟んだまま終了するときは、戻す行（`by: quit`）を書く。
//! - 状態はメモリにだけ置く（ファイルに書かない）。

/// 行の `by`（誰が戻したか）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ShioriBy {
    /// 本人がトレイで押した。
    Person,
    /// 本人が右の縁のタブで押した（ADR-060 D4・判断 1）。
    Tab,
    /// 挟んだまま終了した。
    Quit,
}

impl ShioriBy {
    pub fn as_str(self) -> &'static str {
        match self {
            ShioriBy::Person => "person",
            ShioriBy::Tab => "tab",
            ShioriBy::Quit => "quit",
        }
    }
}

/// トレイの項目。★ 手跡の語と状態の名前を出さない（判断 3）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum TrayItem {
    Hidden,
    /// 挟んでいないので「しおりを挟む」。
    Insert,
    /// 挟んでいるので「しおりから戻る」。
    Return,
}

impl TrayItem {
    pub const ALL: [TrayItem; 3] = [TrayItem::Hidden, TrayItem::Insert, TrayItem::Return];

    /// メニューの文言（`Hidden` は出さない）。
    pub fn label(self) -> Option<&'static str> {
        match self {
            TrayItem::Hidden => None,
            TrayItem::Insert => Some("しおりを挟む"),
            TrayItem::Return => Some("しおりから戻る"),
        }
    }

    pub fn code(self) -> u8 {
        match self {
            TrayItem::Hidden => 0,
            TrayItem::Insert => 1,
            TrayItem::Return => 2,
        }
    }

    pub fn from_code(c: u8) -> Self {
        match c {
            1 => TrayItem::Insert,
            2 => TrayItem::Return,
            _ => TrayItem::Hidden,
        }
    }
}

/// しおりの出来事。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Effect {
    /// `shiori` の行（記録）。
    Row { t: u64, on: bool, by: ShioriBy },
    /// 段 1 の駆動役へ（`S1Driver::push_bookmark`・行と同じ時刻）。
    Arbiter { t: u64, on: bool },
    /// 手跡の駆動役へ（挟んだ時点の 1 枚を保つ・戻す）。★ `t` は行と同じ時刻（描き直しと一致させる）。
    Handmark { t: u64, on: bool },
    /// トレイの項目。
    TrayItem(TrayItem),
    /// トレイのアイコンの印（挟んでいる間だけ）。
    Icon { marked: bool },
}

/// しおりの状態。
#[derive(Debug)]
pub struct Shiori {
    /// 挟んだ時刻（挟んでいなければ `None`）。
    since: Option<u64>,
    available: bool,
    paused: bool,
    last_tray: TrayItem,
    /// 終了した（★ `End` の後ろに行を積まないよう、その後の押下を受けない）。
    closed: bool,
}

impl Default for Shiori {
    fn default() -> Self {
        Self::new()
    }
}

impl Shiori {
    /// 起動（挟んでいない・使えない・一時停止していない・項目は出さない）。
    pub const fn new() -> Self {
        Self {
            since: None,
            available: false,
            paused: false,
            last_tray: TrayItem::Hidden,
            closed: false,
        }
    }

    pub fn is_bookmarked(&self) -> bool {
        self.since.is_some()
    }

    /// いまトレイに出すべき項目。
    pub fn tray(&self) -> TrayItem {
        if self.paused {
            TrayItem::Hidden
        } else if self.since.is_some() {
            TrayItem::Return
        } else if self.available {
            TrayItem::Insert
        } else {
            TrayItem::Hidden
        }
    }

    fn sync_tray(&mut self, fx: &mut Vec<Effect>) {
        let t = self.tray();
        if t != self.last_tray {
            self.last_tray = t;
            fx.push(Effect::TrayItem(t));
        }
    }

    /// 使える日か（段 1 の後期）と、記録を一時停止しているかを合わせる（駆動スレッドが毎刻み呼ぶ）。
    /// ★ 状態を変えるのは項目だけ（挟んだ状態は変えない・行も書かない）。
    pub fn set_context(&mut self, available: bool, paused: bool) -> Vec<Effect> {
        self.available = available;
        self.paused = paused;
        let mut fx = Vec::new();
        self.sync_tray(&mut fx);
        fx
    }

    /// 押下（トレイかタブ）。`shown` は押した時に出ていた項目（今の状態と違えば何もしない＝表示が古い）。
    /// `by` は入口（トレイは `Person`・タブは `Tab`）。`Quit` は受けない。
    pub fn press(&mut self, shown: TrayItem, t: u64, by: ShioriBy) -> Vec<Effect> {
        let mut fx = Vec::new();
        if self.closed || self.paused || by == ShioriBy::Quit || shown != self.tray() {
            return fx;
        }
        match shown {
            TrayItem::Hidden => return fx,
            TrayItem::Insert => {
                self.since = Some(t);
                self.toggled(t, true, by, &mut fx);
            }
            TrayItem::Return => {
                self.since = None;
                self.toggled(t, false, by, &mut fx);
            }
        }
        self.sync_tray(&mut fx);
        fx
    }

    fn toggled(&self, t: u64, on: bool, by: ShioriBy, fx: &mut Vec<Effect>) {
        fx.push(Effect::Row { t, on, by });
        fx.push(Effect::Arbiter { t, on });
        fx.push(Effect::Handmark { t, on });
        fx.push(Effect::Icon { marked: on });
    }

    /// 使える日か（最後に [`Shiori::set_context`] で知らされた値）。
    pub fn is_available(&self) -> bool {
        self.available
    }

    /// 終了。挟んでいれば戻す行を書く（一時停止の間は行を書けないので書かない）。
    /// `paused` は終了の時点の一時停止（★ 刻みで知らされた値は最大 250 ms 古いので、呼び出し側が今の値を渡す）。
    pub fn on_quit(&mut self, t: u64, paused: bool) -> Vec<Effect> {
        let mut fx = Vec::new();
        self.closed = true;
        if self.since.take().is_some() && !paused {
            fx.push(Effect::Row {
                t,
                on: false,
                by: ShioriBy::Quit,
            });
        }
        fx
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn rows(fx: &[Effect]) -> Vec<(u64, bool, ShioriBy)> {
        fx.iter()
            .filter_map(|e| match *e {
                Effect::Row { t, on, by } => Some((t, on, by)),
                _ => None,
            })
            .collect()
    }

    fn ready() -> Shiori {
        let mut s = Shiori::new();
        s.set_context(true, false);
        s
    }

    #[test]
    fn starts_unbookmarked_and_hidden() {
        let s = Shiori::new();
        assert!(!s.is_bookmarked());
        assert_eq!(s.tray(), TrayItem::Hidden);
    }

    #[test]
    fn insert_then_return_writes_two_rows_and_tells_everyone() {
        let mut s = ready();
        assert_eq!(s.tray(), TrayItem::Insert);
        let fx = s.press(TrayItem::Insert, 100, ShioriBy::Person);
        assert_eq!(rows(&fx), vec![(100, true, ShioriBy::Person)]);
        assert!(fx.contains(&Effect::Arbiter { t: 100, on: true }));
        assert!(fx.contains(&Effect::Handmark { t: 100, on: true }));
        assert!(fx.contains(&Effect::Icon { marked: true }));
        assert!(fx.contains(&Effect::TrayItem(TrayItem::Return)));
        assert!(s.is_bookmarked());
        let fx = s.press(TrayItem::Return, 900, ShioriBy::Person);
        assert_eq!(rows(&fx), vec![(900, false, ShioriBy::Person)]);
        assert!(fx.contains(&Effect::Arbiter { t: 900, on: false }));
        assert!(fx.contains(&Effect::Handmark { t: 900, on: false }));
        assert!(fx.contains(&Effect::Icon { marked: false }));
        assert!(fx.contains(&Effect::TrayItem(TrayItem::Insert)));
        assert!(!s.is_bookmarked());
    }

    /// ★ 表示が古い押下（二重押し・別の項目）は何もしない。
    #[test]
    fn stale_or_double_press_does_nothing() {
        let mut s = ready();
        assert!(s.press(TrayItem::Return, 10, ShioriBy::Person).is_empty());
        assert!(!s.press(TrayItem::Insert, 20, ShioriBy::Person).is_empty());
        assert!(
            s.press(TrayItem::Insert, 21, ShioriBy::Person).is_empty(),
            "二重押し"
        );
        assert!(s.press(TrayItem::Hidden, 22, ShioriBy::Person).is_empty());
        assert!(s.is_bookmarked());
    }

    /// ★ 一時停止の間は項目を出さず、押しても行を書かない。挟んだ状態は保ち、再開で「戻る」が出る。
    #[test]
    fn pause_hides_the_item_and_keeps_the_state() {
        let mut s = ready();
        s.press(TrayItem::Insert, 10, ShioriBy::Person);
        let fx = s.set_context(true, true);
        assert_eq!(fx, vec![Effect::TrayItem(TrayItem::Hidden)]);
        assert!(s.press(TrayItem::Return, 20, ShioriBy::Person).is_empty());
        assert!(s.press(TrayItem::Hidden, 20, ShioriBy::Person).is_empty());
        assert!(s.is_bookmarked());
        let fx = s.set_context(true, false);
        assert_eq!(fx, vec![Effect::TrayItem(TrayItem::Return)]);
        // 挟んでいない間の一時停止でも挟めない
        let mut s = ready();
        s.set_context(true, true);
        assert!(s.press(TrayItem::Insert, 30, ShioriBy::Person).is_empty());
        assert!(!s.is_bookmarked());
    }

    /// 使える日でなければ挟めない。挟んでいれば、使える日でなくなっても戻れる。
    #[test]
    fn unavailable_days_cannot_insert_but_can_return() {
        let mut s = Shiori::new();
        s.set_context(false, false);
        assert_eq!(s.tray(), TrayItem::Hidden);
        assert!(s.press(TrayItem::Insert, 1, ShioriBy::Person).is_empty());
        let mut s = ready();
        s.press(TrayItem::Insert, 5, ShioriBy::Person);
        assert!(s.set_context(false, false).is_empty(), "戻るのまま");
        assert_eq!(s.tray(), TrayItem::Return);
        assert_eq!(
            rows(&s.press(TrayItem::Return, 9, ShioriBy::Person)),
            vec![(9, false, ShioriBy::Person)]
        );
        assert_eq!(s.tray(), TrayItem::Hidden);
    }

    #[test]
    fn quit_while_bookmarked_writes_a_return_row() {
        let mut s = ready();
        s.press(TrayItem::Insert, 10, ShioriBy::Person);
        assert_eq!(
            rows(&s.on_quit(50, false)),
            vec![(50, false, ShioriBy::Quit)]
        );
        assert!(!s.is_bookmarked());
        assert!(s.on_quit(60, false).is_empty(), "挟んでいなければ書かない");
        // ★ 終了した後の押下は受けない（`End` の後ろに行を積まない）
        assert!(s.press(TrayItem::Insert, 61, ShioriBy::Person).is_empty());
        let mut s = ready();
        assert!(s.on_quit(62, false).is_empty());
        assert!(s.press(TrayItem::Insert, 63, ShioriBy::Person).is_empty());
        // 一時停止の間の終了は行を書けない
        let mut s = ready();
        s.press(TrayItem::Insert, 10, ShioriBy::Person);
        assert!(s.on_quit(70, true).is_empty());
    }

    /// ★ 行が運ぶのは時刻と向きと `by` だけ（判断 19 の 2・判断 6）。
    #[test]
    fn rows_carry_only_time_direction_and_by() {
        let mut s = ready();
        let fx = s.press(TrayItem::Insert, 123, ShioriBy::Person);
        for e in fx {
            if let Effect::Row { t, on, by } = e {
                assert_eq!((t, on, by), (123, true, ShioriBy::Person));
            }
        }
    }

    #[test]
    fn tray_codes_round_trip_and_labels_are_plain() {
        for t in TrayItem::ALL {
            assert_eq!(TrayItem::from_code(t.code()), t);
        }
        assert_eq!(TrayItem::Insert.label(), Some("しおりを挟む"));
        assert_eq!(TrayItem::Return.label(), Some("しおりから戻る"));
        assert_eq!(TrayItem::Hidden.label(), None);
        assert_eq!(ShioriBy::Person.as_str(), "person");
        assert_eq!(ShioriBy::Tab.as_str(), "tab");
        assert_eq!(ShioriBy::Quit.as_str(), "quit");
    }

    /// ★ タブの押下は `by: tab` の行を書き、トレイと同じ状態を動かす（判断 1）。`Quit` は押下として受けない。
    #[test]
    fn tab_press_writes_by_tab_and_shares_state_with_the_tray() {
        let mut s = ready();
        assert_eq!(
            rows(&s.press(TrayItem::Insert, 10, ShioriBy::Tab)),
            vec![(10, true, ShioriBy::Tab)]
        );
        // トレイで戻せる（同じ状態）
        assert_eq!(
            rows(&s.press(TrayItem::Return, 20, ShioriBy::Person)),
            vec![(20, false, ShioriBy::Person)]
        );
        // 古い表示のタブの押下は何もしない
        assert!(s.press(TrayItem::Return, 30, ShioriBy::Tab).is_empty());
        assert!(s.press(TrayItem::Insert, 31, ShioriBy::Quit).is_empty());
        assert!(!s.is_bookmarked());
    }
}
