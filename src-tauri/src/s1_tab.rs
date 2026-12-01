//! 段 1 の右の縁のしおりのタブ（ADR-060 D4）の純粋な部分。
//!
//! タブはしおり（ADR-059）の入口で、誘い（腕 b）の間はゆっくり少し伸びる。
//! ここは Tauri も OS API も持たない。`lib.rs` が入力（段 1・同意・一時停止・挟んでいるか・誘いが開いているか）を
//! 集めて [`view`] で形を決め、窓の層（macOS は `s1_tab_window.rs`）と React（`S1Tab.tsx`）へ配る。
//!
//! ## 約束
//!
//! - タブへ送るのは 3 つの真偽値（出すか・挟んでいるか・伸びているか）だけ。量・時刻・腕を送らない
//!   （ADR-026 PC-8・PC-10・ADR-025 D1）。
//! - 一時停止の間は出さない（記録できない操作を作らない・判断 3）。挟んだ状態は保つ。
//! - 誘いが開いていて出していれば、タブは空でない（ADR-026 PC-12・M11 の 3）。
//! - 提示の記録（[`Presence`]・`s1_tab` 行）は、窓が伸びた大きさに実際になってから書く（判断 2）。
//!   推定の入力にもラベルにも使わない。

use serde::Serialize;

/// タブの窓の label（両 OS で同じ）。`capabilities/s1-tab.json` と `src/main.tsx` の分岐と一致させる。
pub const WINDOW_LABEL: &str = "s1-tab";
/// 形（[`TabView`]）をタブの窓へ配るイベント名。`src/components/S1Tab.tsx` と一致させる。
pub const STATE_EVENT: &str = "s1-tab-state";

/// タブの形を決める入力。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Default)]
pub struct TabInput {
    /// 段 1・問いへの同意あり・一時停止していない（＝しおりを押せる）。
    pub shown: bool,
    /// しおりを挟んでいる。
    pub bookmarked: bool,
    /// 誘い（腕 b）が開いている。
    pub invite_open: bool,
}

/// タブの形（窓と React へ送る値）。★ 3 つの真偽値だけ（M11 の 1 が直列化の形を縛る）。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Default, Serialize)]
pub struct TabView {
    /// タブを出す。
    pub visible: bool,
    /// 挟んでいる（垂れた形と色）。
    pub bookmarked: bool,
    /// 誘いで伸びている。
    pub extended: bool,
}

/// 入力からタブの形を決める。
///
/// 挟んでいる間は垂れた形を優先する（誘いは開く時に挟んでいれば `already_bookmarked` で閉じ、
/// 窓の中で挟めば `bookmark` で閉じるので、両方が真なのは 1 tick 未満の間だけ）。
pub fn view(input: TabInput) -> TabView {
    let visible = input.shown;
    TabView {
        visible,
        bookmarked: visible && input.bookmarked,
        extended: visible && input.invite_open && !input.bookmarked,
    }
}

/// 押されたタブの形から、しおりの押下の項目を決める（窓が描いていた形が今の状態と違えば部品が捨てる）。
pub fn press_item(drawn_bookmarked: bool) -> crate::shiori::TrayItem {
    if drawn_bookmarked {
        crate::shiori::TrayItem::Return
    } else {
        crate::shiori::TrayItem::Insert
    }
}

/// 見張りの 1 刻みで「見えていた」と数える長さの上限（ms）。見張りが止まった間を見えていたと数えない。
pub const SAMPLE_CAP_MS: u64 = 1_000;

/// `shown_ms` の上限（ms・7 日）。壊れた値で削除の区間を epoch まで広げないための頭打ち（削除の区間の
/// 計算も同じ値を使う）。誘いは仮 3 分で閉じるが、閉じる判定は駆動スレッドの刻みなので、誘いが開いたまま
/// 眠ると目覚めるまで伸びが続く。★ 上限を眠りより短くすると、伸びた行を消す削除で戻りの行だけが残る
/// （security-checker LOW）ので、ふつうの眠りより十分長くする。
pub const SHOWN_CAP_MS: u64 = 7 * 24 * 60 * 60 * 1_000;

/// `s1_tab` 行の中身。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct TabRow {
    pub t: u64,
    /// 伸びた（`true`）・戻った（`false`）。
    pub on: bool,
    /// その時に見えていたか（`on: true` は伸びた後の最初の見張りの読み・`on: false` は最後の読み）。
    pub seen: bool,
    /// 伸びていた長さ（`on: true` は 0）。
    pub shown_ms: u64,
    /// 伸びていた間に見えていた長さ（`on: true` は 0）。
    pub seen_ms: u64,
}

/// 提示の記録（ADR-026 PC-12・判断 2）。伸びを 1 回ずつ数える。
#[derive(Debug, Default)]
pub struct Presence {
    /// 伸びた行を書いた時刻（書いていなければ `None`）。
    on_at: Option<u64>,
    /// 最後の見張りの時刻と、その時に見えていたか。
    last: Option<(u64, bool)>,
    seen_ms: u64,
}

impl Presence {
    pub const fn new() -> Self {
        Self {
            on_at: None,
            last: None,
            seen_ms: 0,
        }
    }

    /// 見張りの 1 刻み。`extended_applied` は窓が伸びた大きさになっているか（形の値ではなく窓の実際）。
    /// 伸びた後の最初の刻みで `on: true` の行を返す。伸びていない刻みは何もしない（戻りは [`Presence::end`]）。
    pub fn sample(&mut self, now: u64, extended_applied: bool, seen: bool) -> Option<TabRow> {
        if !extended_applied {
            return None;
        }
        match self.on_at {
            None => {
                self.on_at = Some(now);
                self.last = Some((now, seen));
                self.seen_ms = 0;
                Some(TabRow {
                    t: now,
                    on: true,
                    seen,
                    shown_ms: 0,
                    seen_ms: 0,
                })
            }
            Some(_) => {
                if let Some((t0, was_seen)) = self.last {
                    if was_seen {
                        self.seen_ms += now.saturating_sub(t0).min(SAMPLE_CAP_MS);
                    }
                }
                self.last = Some((now, seen));
                None
            }
        }
    }

    /// 伸びが終わった（形が伸びでなくなった・隠した・一時停止・終了）。伸びた行を書いていれば `on: false` の行を返す。
    pub fn end(&mut self, now: u64) -> Option<TabRow> {
        let on_at = self.on_at.take()?;
        let (seen, tail) = match self.last.take() {
            Some((t0, true)) => (true, now.saturating_sub(t0).min(SAMPLE_CAP_MS)),
            Some((_, false)) | None => (false, 0),
        };
        let shown_ms = now.saturating_sub(on_at).min(SHOWN_CAP_MS);
        let seen_ms = (std::mem::take(&mut self.seen_ms) + tail).min(shown_ms);
        Some(TabRow {
            t: now,
            on: false,
            seen,
            shown_ms,
            seen_ms,
        })
    }

    /// 伸びた行を書いて、まだ戻りの行を書いていないか。
    pub fn is_on(&self) -> bool {
        self.on_at.is_some()
    }
}

/// 窓の大きさ（点）。形ごとの仮の値（design.md の表・研究者に画面で見てもらって決める）。
pub mod geometry {
    use super::TabView;

    /// 出ている幅（普段・伸びた・挟んだ）。
    pub const WIDTH_REST: f64 = 10.0;
    pub const WIDTH_EXTENDED: f64 = 22.0;
    pub const WIDTH_BOOKMARKED: f64 = 12.0;
    /// 高さ（普段と伸びたは同じ・挟んだは下へ垂れる）。
    pub const HEIGHT_REST: f64 = 44.0;
    pub const HEIGHT_BOOKMARKED: f64 = 76.0;
    /// 伸びる・戻る・形を切り替えるのにかける時間（ms・仮）。
    pub const EXTEND_MS: u64 = 1_600;
    pub const RETRACT_MS: u64 = 1_000;
    pub const SWITCH_MS: u64 = 250;

    /// 形の窓の大きさ（幅・高さ）。出さない形は `None`。
    pub fn size(v: TabView) -> Option<(f64, f64)> {
        if !v.visible {
            None
        } else if v.bookmarked {
            Some((WIDTH_BOOKMARKED, HEIGHT_BOOKMARKED))
        } else if v.extended {
            Some((WIDTH_EXTENDED, HEIGHT_REST))
        } else {
            Some((WIDTH_REST, HEIGHT_REST))
        }
    }

    /// 前の形から次の形へ動かすのにかける時間。
    pub fn duration_ms(from: TabView, to: TabView) -> u64 {
        if to.extended && !from.extended {
            EXTEND_MS
        } else if from.extended && !to.extended && !to.bookmarked {
            RETRACT_MS
        } else {
            SWITCH_MS
        }
    }

    /// ease-in-out（0..=1 → 0..=1）。
    pub fn ease(p: f64) -> f64 {
        let p = p.clamp(0.0, 1.0);
        p * p * (3.0 - 2.0 * p)
    }

    /// 右の縁に寄せた窓の左上（AppKit の座標・左下が原点）。`right`・`mid_y` は使える領域の右端と縦の中ほど。
    /// 上端を形によらずそろえる（垂れるのは下へ）。
    pub fn origin(right: f64, mid_y: f64, w: f64, h: f64) -> (f64, f64) {
        let top = mid_y + HEIGHT_REST / 2.0;
        (right - w, top - h)
    }

    /// 右の縁に寄せた窓の矩形（Windows の座標・左上が原点・物理ピクセル）。`work_*` は主画面の作業領域
    /// （物理ピクセル）、`scale` は論理→物理の倍率、`w`・`h` は論理の点。返すのは `(x, y, 幅, 高さ)`。
    /// 上端を形によらずそろえる（垂れるのは下へ）。右端は作業領域の右端に接する。
    pub fn frame_px(
        work_right: i32,
        work_top: i32,
        work_bottom: i32,
        scale: f64,
        w: f64,
        h: f64,
    ) -> (i32, i32, i32, i32) {
        let px = |v: f64| ((v * scale).round() as i32).max(1);
        let (cw, ch) = (px(w), px(h));
        let mid = work_top + (work_bottom - work_top) / 2;
        let top = mid - px(HEIGHT_REST) / 2;
        (work_right - cw, top, cw, ch)
    }
}

// ADR-026 M11 の検査（タブに文字・量を出さない・共有状態を読まない・誘いの間空でない）。両 OS で走る。
#[cfg(test)]
#[path = "s1_tab_guard.rs"]
mod guard;

#[cfg(test)]
mod tests {
    use super::*;

    fn input(shown: bool, bookmarked: bool, invite_open: bool) -> TabInput {
        TabInput {
            shown,
            bookmarked,
            invite_open,
        }
    }

    #[test]
    fn the_tab_shows_only_when_shown_and_extends_only_for_an_open_invite() {
        assert_eq!(view(input(false, false, true)), TabView::default());
        assert_eq!(view(input(false, true, false)), TabView::default());
        assert_eq!(
            view(input(true, false, false)),
            TabView {
                visible: true,
                bookmarked: false,
                extended: false
            }
        );
        assert_eq!(
            view(input(true, false, true)),
            TabView {
                visible: true,
                bookmarked: false,
                extended: true
            }
        );
        // 挟んでいる間は垂れた形を優先する
        assert_eq!(
            view(input(true, true, true)),
            TabView {
                visible: true,
                bookmarked: true,
                extended: false
            }
        );
    }

    /// ★ M11 の 3（ADR-026 PC-12）: 誘いが開いていて出していれば、タブは空でなく、普段より大きい。
    #[test]
    fn an_open_invite_never_leaves_the_tab_empty() {
        for bookmarked in [false, true] {
            let v = view(input(true, bookmarked, true));
            assert!(v.visible);
            let (w, h) = geometry::size(v).expect("出している形は大きさを持つ");
            assert!(w > 0.0 && h > 0.0);
        }
        let rest = geometry::size(view(input(true, false, false))).unwrap();
        let ext = geometry::size(view(input(true, false, true))).unwrap();
        assert!(ext.0 > rest.0, "伸びた形は普段より出ている");
        assert_eq!(ext.1, rest.1);
        assert!(geometry::size(TabView::default()).is_none());
    }

    /// ★ M11 の 1: タブへ送る値は 3 つの真偽値だけ（量・時刻・腕を送らない）。
    #[test]
    fn the_view_serializes_to_three_booleans_only() {
        let v = serde_json::to_value(view(input(true, false, true))).unwrap();
        let obj = v.as_object().unwrap();
        let keys: Vec<&str> = obj.keys().map(String::as_str).collect();
        assert_eq!(keys.len(), 3);
        for k in ["visible", "bookmarked", "extended"] {
            assert!(obj.get(k).is_some_and(serde_json::Value::is_boolean), "{k}");
        }
    }

    #[test]
    fn press_item_follows_the_drawn_shape() {
        use crate::shiori::TrayItem;
        assert_eq!(press_item(false), TrayItem::Insert);
        assert_eq!(press_item(true), TrayItem::Return);
    }

    #[test]
    fn presence_writes_on_at_the_first_applied_sample_and_off_at_the_end() {
        let mut p = Presence::new();
        // 伸びる前の刻みは何もしない
        assert_eq!(p.sample(100, false, true), None);
        assert_eq!(p.end(150), None, "伸びていなければ戻りの行も無い");
        let on = p.sample(1_000, true, true).expect("on");
        assert_eq!(
            on,
            TabRow {
                t: 1_000,
                on: true,
                seen: true,
                shown_ms: 0,
                seen_ms: 0
            }
        );
        assert!(p.is_on());
        assert_eq!(p.sample(1_250, true, true), None);
        assert_eq!(p.sample(1_500, true, false), None); // 1_250→1_500 は見えていた
        assert_eq!(p.sample(1_750, true, true), None); // 1_500→1_750 は見えていない
        let off = p.end(1_900).expect("off");
        assert_eq!(
            off,
            TabRow {
                t: 1_900,
                on: false,
                seen: true,
                shown_ms: 900,
                // 1_000→1_250・1_250→1_500・1_750→1_900
                seen_ms: 250 + 250 + 150
            }
        );
        assert!(!p.is_on());
        assert_eq!(p.end(2_000), None);
        // 次の伸びはまた数え直す
        assert!(p
            .sample(3_000, true, false)
            .is_some_and(|r| r.on && !r.seen));
        let off = p.end(3_500).unwrap();
        assert_eq!((off.shown_ms, off.seen_ms, off.seen), (500, 0, false));
    }

    /// ★ 眠りをまたいだ伸びでも、戻りの行の `shown_ms` は伸びた時刻まで届く（削除の区間が対で消える）。
    #[test]
    fn an_extension_across_a_long_sleep_reaches_back_to_its_start() {
        let mut p = Presence::new();
        let on = p.sample(1_000, true, true).unwrap();
        let two_hours = 2 * 60 * 60 * 1_000;
        let off = p.end(1_000 + two_hours).unwrap();
        assert_eq!(off.t - off.shown_ms, on.t);
        assert_eq!(off.seen_ms, SAMPLE_CAP_MS);
    }

    /// 見張りが止まった間（スリープなど）を見えていたと数えない。
    #[test]
    fn a_stalled_probe_does_not_count_as_seen() {
        let mut p = Presence::new();
        p.sample(0, true, true);
        p.sample(60_000, true, true);
        let off = p.end(60_100).unwrap();
        assert_eq!(off.seen_ms, SAMPLE_CAP_MS + 100);
        assert!(off.seen_ms <= off.shown_ms);
    }

    #[test]
    fn durations_and_origin() {
        let rest = view(input(true, false, false));
        let ext = view(input(true, false, true));
        let bm = view(input(true, true, false));
        assert_eq!(geometry::duration_ms(rest, ext), geometry::EXTEND_MS);
        assert_eq!(geometry::duration_ms(ext, rest), geometry::RETRACT_MS);
        assert_eq!(geometry::duration_ms(ext, bm), geometry::SWITCH_MS);
        assert_eq!(geometry::duration_ms(rest, bm), geometry::SWITCH_MS);
        // 上端をそろえる: 垂れた形は下へ伸びる
        let (x1, y1) = geometry::origin(1440.0, 450.0, 10.0, geometry::HEIGHT_REST);
        let (x2, y2) = geometry::origin(1440.0, 450.0, 12.0, geometry::HEIGHT_BOOKMARKED);
        assert_eq!(x1, 1430.0);
        assert_eq!(x2, 1428.0);
        assert_eq!(y1 + geometry::HEIGHT_REST, y2 + geometry::HEIGHT_BOOKMARKED);
        // Windows（左上が原点・物理ピクセル）: 右端に接し、上端をそろえ、倍率で大きさが変わる
        for scale in [1.0, 1.5, 2.0] {
            let rest = geometry::frame_px(1920, 0, 1032, scale, 10.0, geometry::HEIGHT_REST);
            let ext = geometry::frame_px(1920, 0, 1032, scale, 22.0, geometry::HEIGHT_REST);
            let bm = geometry::frame_px(
                1920,
                0,
                1032,
                scale,
                geometry::WIDTH_BOOKMARKED,
                geometry::HEIGHT_BOOKMARKED,
            );
            for (x, _, w, _) in [rest, ext, bm] {
                assert_eq!(x + w, 1920, "右端に接する");
            }
            assert_eq!(rest.1, ext.1);
            assert_eq!(rest.1, bm.1, "上端をそろえる（垂れるのは下へ）");
            assert!(bm.3 > rest.3);
            assert!(ext.2 > rest.2);
            assert_eq!(rest.2, (10.0 * scale).round() as i32);
            // 縦の中ほど（普段の高さの中心が作業領域の中心）
            assert!((rest.1 + rest.3 / 2 - 516).abs() <= 1);
        }
        // 作業領域が上にずれている（タスクバーが上）・負の座標（主画面の左上が原点でない構成）でも
        let r = geometry::frame_px(1500, 40, 1040, 1.25, 10.0, geometry::HEIGHT_REST);
        assert_eq!((r.0 + r.2, r.1 + r.3 / 2), (1500, 540));
        assert_eq!(
            geometry::frame_px(0, -1080, 0, 1.0, 10.0, 44.0),
            (-10, -562, 10, 44)
        );
        assert_eq!(geometry::ease(0.0), 0.0);
        assert_eq!(geometry::ease(1.0), 1.0);
        assert!((geometry::ease(0.5) - 0.5).abs() < 1e-9);
    }
}
