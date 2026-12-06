//! メニューバー / タスクトレイの常駐アイコン。
//!
//! # なぜ要るか（★ 2 つの問題が同じ穴だった）
//!
//! 1. ⚠️ **窓を閉じても終了できない。** `lib.rs` は実行時に `overlay` 窓を作るので、
//!    Tauri の「全部の窓が閉じたら終了する」に到達しない。`CloseRequested` を捌く箇所も
//!    無かった（grep 済み）。★ 2026-08-08 に **3 時間動き続けていた `gse-next`
//!    （CPU 157 分・`g1_mode:"marker"` のまま打鍵を記録中）** を実際に見つけた。
//! 2. ⚠️ **計測中かどうかが分からない。** `SessionActive` も `HOOK_ACTIVE` も Rust 側にあるが、
//!    Dashboard を開いていないと見えない。★ いちばん知りたい「窓を閉じた状態」で見えない。
//!
//! → ★ **窓と独立に生き続けるトレイ**に置けば両方解ける。
//!
//! 2026-12-03: O1（段 1 を含む）では本体の × で終えず窓を隠す（`lib.rs` の `close_request_action`）。
//! 終えるのは「GSE を終了」、隠した窓を出すのは「記録の画面を開く」。トレイが作れなかったときは
//! O1 でも × で終える（表示も出し直す道も無いまま記録を続けない）。
//!
//! # ⚠️ 盲検（`preregistration.md §2.12`）
//!
//! ★ **認知状態 (Flow / Incubation / Stuck) はここに出さない。** 出すのは
//! 「打鍵を記録しているか」だけである。⚠️ 状態を出すと被験者に仮説が漏れる。
//! `measure_label` が返す 3 つの文字列以外をトレイに載せないこと
//! (`tray_labels_never_leak_cognitive_state` テストで固定してある)。

use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::Arc;
use std::time::Duration;

use tauri::menu::{CheckMenuItem, Menu, MenuItem, PredefinedMenuItem};
use tauri::tray::TrayIconBuilder;
use tauri::AppHandle;

/// トレイに出す「計測の状態」。★ 認知状態ではない。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum MeasureState {
    /// セッションが動いていない = 打鍵を記録していない。
    Stopped,
    /// セッション中で、フックも生きている = 正常に記録できている。
    Measuring,
    /// ⚠️ ★ セッション中なのに**フックが死んでいる**。
    ///
    /// macOS の CGEventTap は失効しうる (memory: `macos-tap-idle-away-probe-bug`)。
    /// ★ 今まではこの状態を **画面を見ないと気づけなかった**（しかも気づけた例が無い）。
    /// ⚠️ 気づかないまま続けると、そのブロックは**打鍵ゼロのまま記録される**。
    HookDown,
}

/// 2 つの Atomic から状態を決める純関数。★ Tauri に触らないので単体で検算できる。
pub fn measure_state(session_active: bool, hook_active: bool) -> MeasureState {
    match (session_active, hook_active) {
        (false, _) => MeasureState::Stopped,
        (true, true) => MeasureState::Measuring,
        (true, false) => MeasureState::HookDown,
    }
}

/// トレイに出す文字列。⚠️ ★ **ここに認知状態を書かない**（盲検）。
pub fn measure_label(state: MeasureState) -> &'static str {
    match state {
        MeasureState::Stopped => "GSE — 停止中（記録していません）",
        MeasureState::Measuring => "GSE — 計測中",
        MeasureState::HookDown => "⚠ GSE — 計測できていません（研究者に連絡してください）",
    }
}

/// macOS のメニューバーに出す短い見出し。★ 常時見えるので最小限にする。
///
/// ⚠️ Windows のトレイに題名は出ない（tooltip 側で見せる）。
pub fn measure_title(state: MeasureState) -> &'static str {
    match state {
        MeasureState::Stopped => "○",
        MeasureState::Measuring => "● 計測中",
        MeasureState::HookDown => "⚠ 計測できていません",
    }
}

/// 招待の「印の説明と設定」をトレイに出すか（純関数）。
///
/// EH3 は常に出す（起動時に作る項目・今のまま）。通常のモードは、招待が許されているセッションの間
/// （`NORMAL_INVITATION_ALLOWED` が真の間）だけ出す。第 1 週・セッションが無い・O1・G1 では出さない。
pub fn invitation_item_visible(eh3: bool, normal_allowed: bool) -> bool {
    eh3 || normal_allowed
}

/// いまの状態を Atomic から読む。
///
/// ⚠️★★ 「フックが生きている」は **2 つの AND** である:
/// - `HOOK_ACTIVE` … 設置に成功した (`SetWindowsHookExW` / `CGEventTap`)
/// - `!HOOK_STARVED` … ★ **イベントが実際に届いている** (`input::liveness` が判定)
///
/// 2026-08-09 の Windows 実機では前者だけが `true` のまま、5 分間 0 打のブロックが
/// 「● 計測中」の表示で自動提出された (`windows-verification.md` §5-7)。
/// ★ 純関数 `measure_state()` の意味 (第 2 引数 = 「フックが生きているか」) は変えていない。
/// ⚠️★★★ **O1 (R3-a) では第 1 引数が `session_active` ではない。**
///
/// ★ O1 は「開始する」を押さないので `session_active` は **永久に false** である。
/// そのまま渡すと `measure_state(false, _) == Stopped` → 逐語
/// 「**GSE — 停止中（記録していません）**」を出しながら**実際には記録し続ける**。
/// → ⚠️ **同意文書 §4 の逐語「印が出ていないときは記録していません」と正面から矛盾する。**
/// ★ 判定は `o1::recording_active` (純関数) に置いてある。⚠️ **非 O1 は従来どおり
/// `session_active` そのもの**なので、Phase1 / G1 の表示は 1 バイトも変わらない。
fn current_state(session_active: &AtomicBool) -> MeasureState {
    let installed = crate::input::hook::HOOK_ACTIVE.load(Ordering::Relaxed);
    let starved = crate::input::hook::HOOK_STARVED.load(Ordering::Relaxed);
    measure_state(
        crate::o1::recording_active(
            crate::o1::is_o1(),
            session_active.load(Ordering::Acquire),
            crate::recording::is_paused(),
        ),
        installed && !starved,
    )
}

/// 手跡の「やめる」／「描く」の項目の ID(段 1 の後期・ADR-051)。
const MENU_HANDMARK: &str = "gse-tray-handmark";

/// 手跡のトレイの項目の状態(駆動役が書き、更新スレッドが読む)。0 = 出さない・1 = やめる・2 = 描く。
static HANDMARK_TRAY: std::sync::atomic::AtomicU8 = std::sync::atomic::AtomicU8::new(0);

/// メニューに実際に出している手跡の項目の状態(更新スレッドが書き、押下の処理が読む)。
static HANDMARK_TRAY_SHOWN: std::sync::atomic::AtomicU8 = std::sync::atomic::AtomicU8::new(0);

fn handmark_item_code(t: crate::handmark_driver::TrayItem) -> u8 {
    use crate::handmark_driver::TrayItem;
    match t {
        TrayItem::Hidden => 0,
        TrayItem::Stop => 1,
        TrayItem::Restore => 2,
    }
}

fn handmark_item_from_code(c: u8) -> crate::handmark_driver::TrayItem {
    use crate::handmark_driver::TrayItem;
    match c {
        1 => TrayItem::Stop,
        2 => TrayItem::Restore,
        _ => TrayItem::Hidden,
    }
}

/// 手跡の項目の出し入れの計画(純関数で決め、ループはその結果だけを反映する)。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum HandmarkTrayPlan {
    Nothing,
    Remove,
    /// 項目を出す(文言を決めて差し込む)。
    Insert(&'static str),
    /// 出ている項目の文言だけを替える。
    Relabel(&'static str),
}

fn handmark_tray_plan(
    want: crate::handmark_driver::TrayItem,
    shown: crate::handmark_driver::TrayItem,
) -> HandmarkTrayPlan {
    use crate::handmark_driver::TrayItem;
    if want == shown {
        return HandmarkTrayPlan::Nothing;
    }
    match (want.label(), shown) {
        (None, _) => HandmarkTrayPlan::Remove,
        (Some(label), TrayItem::Hidden) => HandmarkTrayPlan::Insert(label),
        (Some(label), _) => HandmarkTrayPlan::Relabel(label),
    }
}

/// 計画を実行した結果(`ok`)から、メニューに実際に出ている状態を返す。この値を押下の照合に使う。
fn handmark_tray_after(
    plan: HandmarkTrayPlan,
    want: crate::handmark_driver::TrayItem,
    shown: crate::handmark_driver::TrayItem,
    ok: bool,
) -> crate::handmark_driver::TrayItem {
    if plan == HandmarkTrayPlan::Nothing || !ok {
        shown
    } else {
        want
    }
}

/// しおりの「しおりを挟む」／「しおりから戻る」の項目の ID(段 1 の後期・ADR-059)。
const MENU_SHIORI: &str = "gse-tray-shiori";

/// しおりのトレイの項目の状態(しおりの部品が書き、更新スレッドが読む)。`shiori::TrayItem::code`。
static SHIORI_TRAY: std::sync::atomic::AtomicU8 = std::sync::atomic::AtomicU8::new(0);
/// メニューに実際に出しているしおりの項目(更新スレッドが書き、押下の処理が読む)。
static SHIORI_TRAY_SHOWN: std::sync::atomic::AtomicU8 = std::sync::atomic::AtomicU8::new(0);
/// アイコンにしおりの印を重ねるか(しおりの部品が書き、更新スレッドが読む)。
static SHIORI_ICON_MARKED: AtomicBool = AtomicBool::new(false);

/// しおりの項目の出し入れの計画(手跡の項目と同じ純関数の形)。
fn shiori_tray_plan(
    want: crate::shiori::TrayItem,
    shown: crate::shiori::TrayItem,
) -> HandmarkTrayPlan {
    use crate::shiori::TrayItem;
    if want == shown {
        return HandmarkTrayPlan::Nothing;
    }
    match (want.label(), shown) {
        (None, _) => HandmarkTrayPlan::Remove,
        (Some(label), TrayItem::Hidden) => HandmarkTrayPlan::Insert(label),
        (Some(label), _) => HandmarkTrayPlan::Relabel(label),
    }
}

/// しおりの部品が項目の状態を知らせる(項目の出し入れは更新スレッドが 1 秒ごとに行う)。
pub fn set_shiori_item(t: crate::shiori::TrayItem) {
    SHIORI_TRAY.store(t.code(), Ordering::Release);
}

/// しおりの部品がアイコンの印を知らせる(差し替えは更新スレッドが行う・記録しない)。
pub fn set_shiori_icon(marked: bool) {
    SHIORI_ICON_MARKED.store(marked, Ordering::Release);
}

/// しおりの印の色(琥珀)と縁の色。
const SHIORI_MARK_FILL: [u8; 4] = [0xE8, 0xA3, 0x3D, 0xFF];
const SHIORI_MARK_EDGE: [u8; 4] = [0x3A, 0x2A, 0x10, 0xFF];

/// 点 `(x, y)` が、幅 `w`・高さ `h` のアイコンの右上に重ねるしおりの形(下が V 字に切れた帯)の中か。
fn in_shiori_mark(x: i64, y: i64, w: i64, h: i64) -> bool {
    let left = w * 62 / 100;
    let right = w * 94 / 100;
    let bottom = h * 56 / 100;
    if x < left || x >= right || y < 0 || y >= bottom {
        return false;
    }
    // 下の切れ込み: 帯の中央で深さ h の 14%
    let mid2 = left + right; // 中央の 2 倍
    let notch = h * 14 / 100;
    let half = (right - left).max(1);
    let dist2 = (2 * x + 1 - mid2).abs(); // 中央からの距離の 2 倍
                                          // 中央ほど上まで切る(縁では切らない)
    let cut = notch * (half - dist2).max(0) / half;
    y < bottom - cut
}

/// 元のアイコンの RGBA に、しおりの印を重ねた RGBA を返す(大きさは変えない・純関数)。
fn shiori_marked_rgba(rgba: &[u8], width: u32, height: u32) -> Vec<u8> {
    let (w, h) = (i64::from(width), i64::from(height));
    let mut out = rgba.to_vec();
    if out.len() != (w * h * 4) as usize {
        return out;
    }
    for y in 0..h {
        for x in 0..w {
            if !in_shiori_mark(x, y, w, h) {
                continue;
            }
            let edge = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                .iter()
                .any(|(dx, dy)| !in_shiori_mark(x + dx, y + dy, w, h));
            let i = ((y * w + x) * 4) as usize;
            out[i..i + 4].copy_from_slice(if edge {
                &SHIORI_MARK_EDGE
            } else {
                &SHIORI_MARK_FILL
            });
        }
    }
    out
}

/// 手跡の「ほかの窓をどける」／「窓を戻す」の項目の ID(窓を出している間だけ「やめる」の上に出す)。
const MENU_HANDMARK_REVEAL: &str = "gse-tray-handmark-reveal";

/// どける項目の状態(駆動役が書き、更新スレッドが読む)。0 = 出さない・1 = どける・2 = 戻す。
static HANDMARK_REVEAL: std::sync::atomic::AtomicU8 = std::sync::atomic::AtomicU8::new(0);
/// メニューに実際に出しているどける項目の状態(更新スレッドが書き、押下の処理が読む)。
static HANDMARK_REVEAL_SHOWN: std::sync::atomic::AtomicU8 = std::sync::atomic::AtomicU8::new(0);

fn reveal_item_code(t: crate::handmark_driver::RevealItem) -> u8 {
    use crate::handmark_driver::RevealItem;
    match t {
        RevealItem::Hidden => 0,
        RevealItem::Reveal => 1,
        RevealItem::Return => 2,
    }
}

fn reveal_item_from_code(c: u8) -> crate::handmark_driver::RevealItem {
    use crate::handmark_driver::RevealItem;
    match c {
        1 => RevealItem::Reveal,
        2 => RevealItem::Return,
        _ => RevealItem::Hidden,
    }
}

/// どける項目の出し入れの計画(「やめる」の項目と同じ規則・文言だけが違う)。
fn reveal_tray_plan(
    want: crate::handmark_driver::RevealItem,
    shown: crate::handmark_driver::RevealItem,
) -> HandmarkTrayPlan {
    use crate::handmark_driver::RevealItem;
    if want == shown {
        return HandmarkTrayPlan::Nothing;
    }
    match (want.label(), shown) {
        (None, _) => HandmarkTrayPlan::Remove,
        (Some(label), RevealItem::Hidden) => HandmarkTrayPlan::Insert(label),
        (Some(label), _) => HandmarkTrayPlan::Relabel(label),
    }
}

/// 駆動役がどける項目の状態を知らせる(出し入れは更新スレッドが 1 秒ごとに行う)。
pub fn set_handmark_reveal_item(t: crate::handmark_driver::RevealItem) {
    HANDMARK_REVEAL.store(reveal_item_code(t), Ordering::Release);
}

/// 手跡の「カーソル」「クリック」のチェックの項目の ID(窓を出している日だけ出す)。
const MENU_HANDMARK_CURSOR: &str = "gse-tray-handmark-cursor";
const MENU_HANDMARK_CLICK: &str = "gse-tray-handmark-click";
/// 項目の添字(カーソル = 0・クリック = 1)。
const INPUT_CURSOR: usize = 0;
const INPUT_CLICK: usize = 1;

/// 入力の項目の「あるべき状態」(駆動役が書き、更新スレッドが読む)。符号は [`input_code`]。
static HANDMARK_INPUT_WANT: [std::sync::atomic::AtomicU8; 2] = [
    std::sync::atomic::AtomicU8::new(0),
    std::sync::atomic::AtomicU8::new(0),
];
/// メニューに実際に出している入力の項目の状態(更新スレッドが書き、押下の処理が読む)。
static HANDMARK_INPUT_SHOWN: [std::sync::atomic::AtomicU8; 2] = [
    std::sync::atomic::AtomicU8::new(0),
    std::sync::atomic::AtomicU8::new(0),
];
/// 押された直後に印の表示を駆動役の状態へ合わせ直す(メニューの項目は押すと自分で印が反転するため)。
static HANDMARK_INPUT_RESYNC: AtomicBool = AtomicBool::new(false);

/// 入力の項目の状態の符号。`None` = 出さない・`Some(印が入っているか)`。
fn input_code(v: Option<bool>) -> u8 {
    match v {
        None => 0,
        Some(false) => 1,
        Some(true) => 2,
    }
}

fn input_from_code(c: u8) -> Option<bool> {
    match c {
        1 => Some(false),
        2 => Some(true),
        _ => None,
    }
}

/// 入力の項目の出し入れの計画(純関数で決め、ループはその結果だけを反映する)。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum InputPlan {
    Nothing,
    Remove,
    /// 項目を出す(印の状態を決めて差し込む)。
    Insert(bool),
    /// 出ている項目の印だけを合わせる。
    SetChecked(bool),
}

/// `want` = 駆動役が望む状態、`shown` = 実際に出している状態。`force` は印を言い直す(押した直後)。
fn handmark_input_plan(want: Option<bool>, shown: Option<bool>, force: bool) -> InputPlan {
    match (want, shown) {
        (None, None) => InputPlan::Nothing,
        (None, Some(_)) => InputPlan::Remove,
        (Some(c), None) => InputPlan::Insert(c),
        (Some(c), Some(s)) => {
            if force || c != s {
                InputPlan::SetChecked(c)
            } else {
                InputPlan::Nothing
            }
        }
    }
}

/// 計画を実行した結果(`ok`)から、メニューに実際に出ている状態を返す。この値を押下の照合に使う。
fn handmark_input_after(
    plan: InputPlan,
    want: Option<bool>,
    shown: Option<bool>,
    ok: bool,
) -> Option<bool> {
    match (plan, ok) {
        (InputPlan::Nothing, _) | (_, false) => shown,
        (InputPlan::Remove, true) => None,
        (InputPlan::Insert(_) | InputPlan::SetChecked(_), true) => want,
    }
}

/// 1 項目ぶんの更新。計画を決め、`apply` で実行し、実際の状態を返す(呼び出し側がそれを照合の値に書く)。
fn handmark_input_step(
    want: Option<bool>,
    shown: Option<bool>,
    force: bool,
    apply: impl FnOnce(InputPlan) -> bool,
) -> Option<bool> {
    let plan = handmark_input_plan(want, shown, force);
    if plan == InputPlan::Nothing {
        return shown;
    }
    let ok = apply(plan);
    handmark_input_after(plan, want, shown, ok)
}

/// 項目を差し込む位置。`ids` は今のメニューの ID の並び、`before` はその前に置きたい項目(最初に見つかったもの)。
/// どれも無ければ、最後の項目(終了)の前。
fn handmark_input_index(ids: &[&str], before: &[&str]) -> usize {
    ids.iter()
        .position(|i| before.contains(i))
        .unwrap_or_else(|| ids.len().saturating_sub(1))
}

/// 駆動役が入力の項目の状態を知らせる。`None` = 窓を出していない(項目を出さない)・
/// `Some((カーソルが入っているか, クリックが入っているか))`。
pub fn set_handmark_inputs(v: Option<(bool, bool)>) {
    HANDMARK_INPUT_WANT[INPUT_CURSOR].store(input_code(v.map(|x| x.0)), Ordering::Release);
    HANDMARK_INPUT_WANT[INPUT_CLICK].store(input_code(v.map(|x| x.1)), Ordering::Release);
}

/// 駆動役の `Effect::PointerGate { open, cursor, click }` を項目の状態へ写す（窓を出していなければ出さない）。
pub fn set_handmark_inputs_from_gate(open: bool, cursor: bool, click: bool) {
    set_handmark_inputs(open.then_some((cursor, click)));
}

/// 押された項目（添字 `which`）の、駆動役へ渡す値。メニューに出ていた印を返し（出ていなければ `None`）、
/// 印の言い直しを頼む（メニューの項目は押すと自分で印が反転するので、駆動役の結果に合わせ直させる）。
fn handmark_input_request(
    which: usize,
) -> Option<(crate::analysis::handmark::day::PointerInput, bool)> {
    use crate::analysis::handmark::day::PointerInput;
    let shown = input_from_code(HANDMARK_INPUT_SHOWN[which].load(Ordering::Acquire));
    HANDMARK_INPUT_RESYNC.store(true, Ordering::Release);
    let checked = shown?;
    let input = if which == INPUT_CURSOR {
        PointerInput::Cursor
    } else {
        PointerInput::Click
    };
    Some((input, checked))
}

/// 押下の後に書く「出している印」。出ている項目で、駆動役の望む状態があるときだけ、それへ進める
/// （メニューの項目は押すと自分で印が反転するので、表示とも合う）。出ていない項目は書かない。
fn shown_after_press(want: Option<bool>, shown: Option<bool>) -> Option<bool> {
    match (want, shown) {
        (Some(w), Some(_)) => Some(w),
        (_, s) => s,
    }
}

/// 計画の実行に失敗したとき、次の周回で印の言い直しをやり直すか。印の合わせだけが対象
/// （出し入れの失敗は、出している状態が変わらないので次の周回の計画がまた同じになる）。
fn handmark_input_retry(plan: InputPlan, ok: bool) -> bool {
    matches!(plan, InputPlan::SetChecked(_)) && !ok
}

/// 押下が駆動役まで通って入れ切りが変わった直後に、メニューに出している印の記録（`HANDMARK_INPUT_SHOWN`）を
/// 新しい状態へ書く。
fn handmark_input_after_press(which: usize) {
    let want = input_from_code(HANDMARK_INPUT_WANT[which].load(Ordering::Acquire));
    let shown = input_from_code(HANDMARK_INPUT_SHOWN[which].load(Ordering::Acquire));
    HANDMARK_INPUT_SHOWN[which].store(
        input_code(shown_after_press(want, shown)),
        Ordering::Release,
    );
}

/// 入力の項目が押された。`which` は添字。押された時点で出ていた印を駆動役へ渡す（照合は
/// `handmark_driver::decide_tray_input`）。
fn handmark_input_pressed(app: &AppHandle, which: usize) {
    let req = handmark_input_request(which);
    if req.is_none() {
        // 表示の印が分からない押下は捨てる。捨てたことだけ残す(lib.rs の handmark_set_input_from_tray の注記)。
        tracing::warn!("handmark: input press ignored (menu mark unknown)");
    }
    if let Some((input, checked)) = req {
        // 駆動役まで通って入れ切りが変わったら、表示の印の記録を新しい状態へ進める（更新スレッドは 1 秒ごと
        // にしか書かないので、1 秒以内の次の押下が「表示が古い」で捨てられないように）。
        if crate::handmark_set_input_from_tray(app, input, checked) {
            handmark_input_after_press(which);
        }
    }
}

/// 入力の項目 1 つをメニューに反映する(更新スレッドから)。結果の状態を返す。
fn handmark_input_reconcile(
    menu: &Menu<tauri::Wry>,
    item: &CheckMenuItem<tauri::Wry>,
    which: usize,
    shown: Option<bool>,
    force: bool,
) -> Option<bool> {
    let want = input_from_code(HANDMARK_INPUT_WANT[which].load(Ordering::Acquire));
    // 並び: カーソル・クリック・ほかの窓をどける・やめる・終了
    let before: &[&str] = if which == INPUT_CURSOR {
        &[MENU_HANDMARK_CLICK, MENU_HANDMARK_REVEAL, MENU_HANDMARK]
    } else {
        &[MENU_HANDMARK_REVEAL, MENU_HANDMARK]
    };
    let mut retry = false;
    let after = handmark_input_step(want, shown, force, |plan| {
        let ok = match plan {
            InputPlan::Nothing => true,
            InputPlan::Remove => menu.remove(item).is_ok(),
            InputPlan::SetChecked(c) => item.set_checked(c).is_ok(),
            InputPlan::Insert(c) => {
                let ids: Vec<String> = menu
                    .items()
                    .map(|v| v.iter().map(|k| k.id().as_ref().to_string()).collect())
                    .unwrap_or_default();
                let refs: Vec<&str> = ids.iter().map(String::as_str).collect();
                let position = handmark_input_index(&refs, before);
                item.set_checked(c).is_ok() && menu.insert(item, position).is_ok()
            }
        };
        retry |= handmark_input_retry(plan, ok);
        ok
    });
    if retry {
        // 印の言い直しに失敗した: 合図は呼び出し側が消費済みなので、立て直して次の周回でやり直す。
        HANDMARK_INPUT_RESYNC.store(true, Ordering::Release);
    }
    HANDMARK_INPUT_SHOWN[which].store(input_code(after), Ordering::Release);
    after
}

/// 駆動役が手跡の項目の状態を知らせる(項目の出し入れは更新スレッドが 1 秒ごとに行う)。
pub fn set_handmark_item(t: crate::handmark_driver::TrayItem) {
    HANDMARK_TRAY.store(handmark_item_code(t), Ordering::Release);
}

/// メニュー項目の ID。
const MENU_QUIT: &str = "gse-tray-quit";
/// 本体の窓を出す項目（O1 では本体の × で隠すので、出し直す道・2026-12-03）。
const MENU_OPEN_MAIN: &str = "gse-tray-open-main";
const MENU_STATUS: &str = "gse-tray-status";
/// EH3: 招待の説明と設定の窓を開く（招待を止めた後でも、ここから戻せる・ADR-035 D1 / D2）。
const MENU_INVITATION: &str = "gse-tray-invitation";
/// EH3: 肖像を止めて元の壁紙に戻す（いつでも・記録しない・R-P8 / R-P9）。
const MENU_PORTRAIT_STOP: &str = "gse-tray-portrait-stop";

/// トレイを作り、1Hz で状態を追う更新スレッドを起こす。
///
/// ★ 更新を polling にしているのは、セッションの on/off が
/// `start_session` / ブロック自動終了 / 停止 と**複数の箇所**で切り替わるためである。
/// ⚠️ 呼び出し側に通知を足して回ると、足し忘れた経路だけ古い表示が残る
/// （★ 静かに間違う）。1Hz の読み取りは `FeatSnapshot` のゲートと同じ粒度で、費用も無い。
/// ⚠️ ★ ランタイムは `Wry` に固定する（generic にしない）。
/// `TrayIconBuilder::build` が `Manager<Wry>` を要求するうえ、終了経路
/// (`crate::shutdown_and_exit`) も `AppHandle<Wry>` を取る。★ generic にすると
/// 呼び出し側で必ず型が合わなくなる（実際に合わずに落ちた）。
pub fn setup(app: &AppHandle, session_active: Arc<AtomicBool>) -> tauri::Result<()> {
    // ★ 初期値を決め打ちにしない。⚠️ `false, false` と書くと、setup の順序が変わったときに
    //   **最大 1 秒間だけ嘘を表示する**（2026-08-08 の cross-review）。実際の値から始める。
    let initial = current_state(&session_active);
    // ⚠️★★ **初期状態もログに残す** (2026-08-27)。★ 更新スレッドは**変化したときだけ**
    //   書くので、初期値のまま動き続けたセッションは `gse-app.log` から
    //   「トレイに何が出ていたか」を**事後に確認できなかった**。
    //   ★ O1 は「記録しているのに『記録していません』と出ていないか」を後から検証する
    //   必要がある (同意文書 §4 の逐語) ので、1 行だけ残す。
    tracing::info!(
        o1_mode = ?crate::o1::mode(),
        paused = crate::recording::is_paused(),
        "tray state (initial) -> {:?} ({})",
        initial,
        measure_label(initial)
    );

    // ★ 状態表示は**押せない項目**にする（押しても何も起きないのに押させない）。
    let status = MenuItem::with_id(
        app,
        MENU_STATUS,
        measure_label(initial),
        false,
        None::<&str>,
    )?;
    let quit = MenuItem::with_id(app, MENU_QUIT, "GSE を終了", true, None::<&str>)?;
    // ★ 終了の直前の静的な項目。招待は区切りの直後（index 2）、手跡・しおりは最後の項目の前に
    //   差し込むので、どちらの位置の決め方とも食い違わない。
    let open_main = MenuItem::with_id(app, MENU_OPEN_MAIN, "記録の画面を開く", true, None::<&str>)?;
    let separator = PredefinedMenuItem::separator(app)?;
    // 通常のモード用: 招待が許されている間だけ後から差し込む項目（EH3 は下の静的な項目を使う）。
    let dynamic_invitation = if crate::eh3::is_eh3() {
        None
    } else {
        Some(MenuItem::with_id(
            app,
            MENU_INVITATION,
            "印の説明と設定",
            true,
            None::<&str>,
        )?)
    };
    let menu = if crate::eh3::is_eh3() {
        let invitation =
            MenuItem::with_id(app, MENU_INVITATION, "印の説明と設定", true, None::<&str>)?;
        let portrait_stop = MenuItem::with_id(
            app,
            MENU_PORTRAIT_STOP,
            "壁紙を元に戻す",
            true,
            None::<&str>,
        )?;
        Menu::with_items(
            app,
            &[
                &status,
                &separator,
                &invitation,
                &portrait_stop,
                &open_main,
                &quit,
            ],
        )?
    } else {
        Menu::with_items(app, &[&status, &separator, &open_main, &quit])?
    };

    let mut builder = TrayIconBuilder::with_id("gse-tray")
        .menu(&menu)
        .tooltip(measure_label(initial))
        .title(measure_title(initial))
        // ★ アイコンだけを左クリックしてもメニューを出す（macOS の既定に合わせる）。
        .show_menu_on_left_click(true)
        .on_menu_event(|app, event| {
            if event.id.as_ref() == MENU_QUIT {
                tracing::info!("tray: quit requested");
                // 段 1 では日の終わりの問いを挟みうる（段 1 でなければ今のまま `shutdown_and_exit`）。
                crate::request_quit(app);
            } else if event.id.as_ref() == MENU_OPEN_MAIN {
                // ⚠️ 開いたことは記録しない（applog にも出さない・他の項目と同じ）。
                crate::show_main_window(app);
            } else if event.id.as_ref() == MENU_PORTRAIT_STOP {
                // ⚠️ 選んだことは記録しない（applog にも出さない・R-P9）。
                crate::stop_portrait_by_person();
            } else if event.id.as_ref() == MENU_HANDMARK {
                // ⚠️ 選んだことは applog にも出さない(日の行に切った／戻した時刻が残るだけ)。
                // 押された項目の文言(メニューに出ていた状態)を渡し、駆動役の今の状態と照らす
                crate::handmark_toggle_from_tray(
                    app,
                    handmark_item_from_code(HANDMARK_TRAY_SHOWN.load(Ordering::Acquire)),
                );
            } else if event.id.as_ref() == MENU_SHIORI {
                // ⚠️ 選んだことは applog にも出さない(`shiori` の行に挟んだ・戻した時刻が残るだけ)。
                crate::shiori_press_from_tray(
                    app,
                    crate::shiori::TrayItem::from_code(SHIORI_TRAY_SHOWN.load(Ordering::Acquire)),
                );
            } else if event.id.as_ref() == MENU_HANDMARK_REVEAL {
                // ⚠️ 選んだことは applog にも出さない(どけた回数が日の累計に足されるだけ)。
                crate::handmark_reveal_from_tray(
                    app,
                    reveal_item_from_code(HANDMARK_REVEAL_SHOWN.load(Ordering::Acquire)),
                );
            } else if event.id.as_ref() == MENU_HANDMARK_CURSOR {
                // ⚠️ 選んだことは applog にも出さない(日の行に入れ切りの時刻が残るだけ)。
                handmark_input_pressed(app, INPUT_CURSOR);
            } else if event.id.as_ref() == MENU_HANDMARK_CLICK {
                handmark_input_pressed(app, INPUT_CLICK);
            } else if event.id.as_ref() == MENU_INVITATION {
                // ⚠️ 開いたことは記録しない（applog にも出さない・R-I1）。
                let _ = crate::show_invitation_settings_window(app);
            }
        });
    // しおりの印つきのアイコン(元のアイコンが無ければ印も出さない)
    let base_icon = app.default_window_icon().map(|i| i.clone().to_owned());
    let marked_icon = base_icon.as_ref().map(|i| {
        let rgba = shiori_marked_rgba(i.rgba(), i.width(), i.height());
        tauri::image::Image::new(&rgba, i.width(), i.height()).to_owned()
    });
    if let Some(icon) = base_icon.as_ref() {
        builder = builder.icon(icon.clone());
    }
    let tray = builder.build(app)?;
    // しおりの項目(段 1 の後期だけ部品が `Hidden` 以外にする)
    let shiori_menu_item = MenuItem::with_id(app, MENU_SHIORI, "しおりを挟む", true, None::<&str>)?;
    // 手跡の項目(今日の割付が出す日のときだけ駆動役が `Hidden` 以外にする)
    let handmark_menu_item = MenuItem::with_id(app, MENU_HANDMARK, "やめる", true, None::<&str>)?;
    // ほかの窓をどける(窓を出している間だけ「やめる」の上に出す)
    let handmark_reveal_item = MenuItem::with_id(
        app,
        MENU_HANDMARK_REVEAL,
        "ほかの窓をどける",
        true,
        None::<&str>,
    )?;
    // 入力ごとの入れ切り(窓を出している日だけ「やめる」の上に出す。文言は入力の名前だけ)
    let handmark_cursor_item = CheckMenuItem::with_id(
        app,
        MENU_HANDMARK_CURSOR,
        "カーソル",
        true,
        true,
        None::<&str>,
    )?;
    let handmark_click_item = CheckMenuItem::with_id(
        app,
        MENU_HANDMARK_CLICK,
        "クリック",
        true,
        true,
        None::<&str>,
    )?;

    std::thread::Builder::new()
        .name("gse-tray".to_string())
        .spawn(move || {
            let mut last = initial;
            // 通常のモード: 項目をいま差し込んでいるか
            let mut invitation_shown = false;
            // 差し込みの失敗は最初の 1 回だけ警告する(毎秒の連投を避ける・内容は書かない)
            let mut insert_failure_warned = false;
            // 手跡の項目をいま差し込んでいる文言
            let mut handmark_shown = crate::handmark_driver::TrayItem::Hidden;
            // どける項目をいま差し込んでいる文言
            let mut reveal_shown = crate::handmark_driver::RevealItem::Hidden;
            // 入力の項目(カーソル・クリック)をいま出している状態
            let mut input_shown: [Option<bool>; 2] = [None, None];
            // しおりの項目をいま差し込んでいる状態と、アイコンの印
            let mut shiori_shown = crate::shiori::TrayItem::Hidden;
            let mut icon_marked = false;
            loop {
                std::thread::sleep(Duration::from_millis(1000));
                // ★ 終了処理が始まったら抜ける。⚠️ 落ちるまでの数百 ms のあいだ
                //   トレイを触り続けると、破棄済みのハンドルに書きに行くことになる。
                if crate::is_shutting_down() {
                    tracing::info!("tray updater stopping (shutdown in progress)");
                    return;
                }
                // ⚠️ 項目の出し入れは記録しない（applog にも出さない・R-I1）。
                if let Some(item) = dynamic_invitation.as_ref() {
                    let want =
                        invitation_item_visible(false, crate::normal_invitation_allowed_now());
                    if want && !invitation_shown {
                        // 状態表示・区切りの次（静的な並びの「印の説明と設定」と同じ位置）
                        invitation_shown = menu.insert(item, 2).is_ok();
                        if !invitation_shown && !insert_failure_warned {
                            insert_failure_warned = true;
                            tracing::warn!("tray invitation item could not be inserted");
                        }
                    } else if !want && invitation_shown && menu.remove(item).is_ok() {
                        invitation_shown = false;
                    }
                }
                // 手跡の項目: 状態が変わったときだけ触る(出し入れは記録しない)
                let want = handmark_item_from_code(HANDMARK_TRAY.load(Ordering::Acquire));
                let plan = handmark_tray_plan(want, handmark_shown);
                let ok = match plan {
                    HandmarkTrayPlan::Nothing => true,
                    HandmarkTrayPlan::Remove => menu.remove(&handmark_menu_item).is_ok(),
                    HandmarkTrayPlan::Relabel(label) => handmark_menu_item.set_text(label).is_ok(),
                    HandmarkTrayPlan::Insert(label) => {
                        // 終了の直前に差し込む(招待の項目は静的な並びの 2 番目なので食い違わない)
                        let position = menu.items().map_or(2, |i| i.len().saturating_sub(1));
                        handmark_menu_item.set_text(label).is_ok()
                            && menu.insert(&handmark_menu_item, position).is_ok()
                    }
                };
                if plan != HandmarkTrayPlan::Nothing {
                    handmark_shown = handmark_tray_after(plan, want, handmark_shown, ok);
                    // 押下の照合に使う値は、出し入れ・文言の変更のどれでも成功したときに更新する
                    HANDMARK_TRAY_SHOWN
                        .store(handmark_item_code(handmark_shown), Ordering::Release);
                }
                // しおりの項目: 状態が変わったときだけ触る(出し入れは記録しない)。終了の直前に差し込む
                let want = crate::shiori::TrayItem::from_code(SHIORI_TRAY.load(Ordering::Acquire));
                let plan = shiori_tray_plan(want, shiori_shown);
                let ok = match plan {
                    HandmarkTrayPlan::Nothing => true,
                    HandmarkTrayPlan::Remove => menu.remove(&shiori_menu_item).is_ok(),
                    HandmarkTrayPlan::Relabel(label) => shiori_menu_item.set_text(label).is_ok(),
                    HandmarkTrayPlan::Insert(label) => {
                        let position = menu.items().map_or(2, |i| i.len().saturating_sub(1));
                        shiori_menu_item.set_text(label).is_ok()
                            && menu.insert(&shiori_menu_item, position).is_ok()
                    }
                };
                if plan != HandmarkTrayPlan::Nothing && ok {
                    shiori_shown = want;
                    SHIORI_TRAY_SHOWN.store(shiori_shown.code(), Ordering::Release);
                }
                // しおりの印(アイコンの差し替え・記録しない)
                let marked = SHIORI_ICON_MARKED.load(Ordering::Acquire);
                if marked != icon_marked {
                    let icon = if marked {
                        marked_icon.clone()
                    } else {
                        base_icon.clone()
                    };
                    if icon.is_some() && tray.set_icon(icon).is_ok() {
                        icon_marked = marked;
                    }
                }
                // どける項目: 「やめる」の直前(無ければ終了の直前)に差し込む
                let want = reveal_item_from_code(HANDMARK_REVEAL.load(Ordering::Acquire));
                let plan = reveal_tray_plan(want, reveal_shown);
                let ok = match plan {
                    HandmarkTrayPlan::Nothing => true,
                    HandmarkTrayPlan::Remove => menu.remove(&handmark_reveal_item).is_ok(),
                    HandmarkTrayPlan::Relabel(label) => {
                        handmark_reveal_item.set_text(label).is_ok()
                    }
                    HandmarkTrayPlan::Insert(label) => {
                        let ids: Vec<String> = menu
                            .items()
                            .map(|v| v.iter().map(|k| k.id().as_ref().to_string()).collect())
                            .unwrap_or_default();
                        let refs: Vec<&str> = ids.iter().map(String::as_str).collect();
                        let position = handmark_input_index(&refs, &[MENU_HANDMARK]);
                        handmark_reveal_item.set_text(label).is_ok()
                            && menu.insert(&handmark_reveal_item, position).is_ok()
                    }
                };
                if plan != HandmarkTrayPlan::Nothing {
                    reveal_shown = if ok { want } else { reveal_shown };
                    HANDMARK_REVEAL_SHOWN.store(reveal_item_code(reveal_shown), Ordering::Release);
                }
                // 入力の項目: クリックが先(カーソルの項目の位置がクリックの前に決まるように)
                let force = HANDMARK_INPUT_RESYNC.swap(false, Ordering::AcqRel);
                input_shown[INPUT_CLICK] = handmark_input_reconcile(
                    &menu,
                    &handmark_click_item,
                    INPUT_CLICK,
                    input_shown[INPUT_CLICK],
                    force,
                );
                input_shown[INPUT_CURSOR] = handmark_input_reconcile(
                    &menu,
                    &handmark_cursor_item,
                    INPUT_CURSOR,
                    input_shown[INPUT_CURSOR],
                    force,
                );
                let next = current_state(&session_active);
                if next == last {
                    continue; // ★ 変わっていないなら触らない（無用な UI 更新を出さない）
                }
                last = next;
                // ⚠️ ★ 「計測できていません」は**ログにも残す**。トレイは後から読み返せない
                //   （`gse-app.log` があれば研究者が後から追える）。
                if next == MeasureState::HookDown {
                    tracing::error!(
                        "keyboard hook is down while a session is active; \
                         keystrokes are NOT being recorded"
                    );
                } else {
                    tracing::info!("tray state -> {:?}", next);
                }
                let _ = status.set_text(measure_label(next));
                let _ = tray.set_tooltip(Some(measure_label(next)));
                let _ = tray.set_title(Some(measure_title(next)));
            }
        })?;

    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    /// しおりの文に手跡の語と状態の名前が入らない(判断 3・`handmark_driver.rs` の規則)。
    #[test]
    fn shiori_labels_do_not_name_the_handmark_or_states() {
        for t in crate::shiori::TrayItem::ALL {
            if let Some(l) = t.label() {
                for w in ["手跡", "風", "やめる", "描く", "記録", "停止"] {
                    assert!(!l.contains(w), "{l:?} に {w:?}");
                }
            }
        }
    }

    #[test]
    fn shiori_tray_plan_inserts_relabels_and_removes() {
        use crate::shiori::TrayItem;
        assert_eq!(
            shiori_tray_plan(TrayItem::Insert, TrayItem::Hidden),
            HandmarkTrayPlan::Insert("しおりを挟む")
        );
        assert_eq!(
            shiori_tray_plan(TrayItem::Return, TrayItem::Insert),
            HandmarkTrayPlan::Relabel("しおりから戻る")
        );
        assert_eq!(
            shiori_tray_plan(TrayItem::Hidden, TrayItem::Return),
            HandmarkTrayPlan::Remove
        );
        assert_eq!(
            shiori_tray_plan(TrayItem::Return, TrayItem::Return),
            HandmarkTrayPlan::Nothing
        );
    }

    /// 印は右上の帯の中だけを塗り、大きさと他の画素を変えない。下は V 字に切れている。
    #[test]
    fn shiori_mark_paints_only_the_ribbon() {
        let (w, h) = (32u32, 32u32);
        let base: Vec<u8> = (0..w * h * 4).map(|i| (i % 251) as u8).collect();
        let out = shiori_marked_rgba(&base, w, h);
        assert_eq!(out.len(), base.len());
        let mut changed = 0;
        for y in 0..h as i64 {
            for x in 0..w as i64 {
                let i = ((y * w as i64 + x) * 4) as usize;
                if in_shiori_mark(x, y, w as i64, h as i64) {
                    changed += 1;
                    assert_eq!(out[i + 3], 0xFF);
                } else {
                    assert_eq!(&out[i..i + 4], &base[i..i + 4], "({x},{y}) が変わった");
                }
            }
        }
        assert!(changed > 20);
        assert!(!in_shiori_mark(2, 2, 32, 32), "左上は塗らない");
        // 帯の下の縁: 両脇は下まで、中央は切れ込み
        let bottom = 32 * 56 / 100 - 1;
        assert!(in_shiori_mark(32 * 62 / 100, bottom, 32, 32));
        assert!(!in_shiori_mark(25, bottom, 32, 32));
        // 大きさが合わなければそのまま返す
        assert_eq!(shiori_marked_rgba(&base[..8], w, h), base[..8].to_vec());
    }

    #[test]
    fn stopped_when_no_session_regardless_of_hook() {
        assert_eq!(measure_state(false, false), MeasureState::Stopped);
        assert_eq!(measure_state(false, true), MeasureState::Stopped);
    }

    #[test]
    fn measuring_only_when_session_and_hook_are_both_up() {
        assert_eq!(measure_state(true, true), MeasureState::Measuring);
    }

    /// ⚠️★★ ここがこの機能のいちばんの値打ち。
    ///
    /// セッション中にフックが死ぬ (macOS の CGEventTap 失効) と、
    /// ★ **打鍵ゼロのブロックが静かに記録される**。今までは気づく手段が無かった。
    #[test]
    fn hook_down_is_distinguished_from_stopped() {
        let s = measure_state(true, false);
        assert_eq!(s, MeasureState::HookDown);
        assert_ne!(
            s,
            MeasureState::Stopped,
            "★ 「止めた」と「壊れている」を同じ表示にしてはならない"
        );
        assert!(
            measure_label(s).contains("計測できていません"),
            "★ 異常だと分かる言葉になっていない: {}",
            measure_label(s)
        );
    }

    /// ⚠️ ★ 盲検: トレイに認知状態を出さない (`preregistration.md §2.12`)。
    ///
    /// ★ ここを緩めると、被験者はトレイを見るだけで「いま Stuck 判定だ」と分かってしまう。
    #[test]
    fn tray_labels_never_leak_cognitive_state() {
        let banned = [
            "Flow",
            "flow",
            "Incubation",
            "incubation",
            "Stuck",
            "stuck",
            "フロー",
            "インキュベーション",
            "スタック",
            "停滞",
            "沈思",
            "確率",
            "p_",
        ];
        for state in [
            MeasureState::Stopped,
            MeasureState::Measuring,
            MeasureState::HookDown,
        ] {
            // 手跡の「やめる」／「描く」も同じ禁止語の対象(状態に依らない文言)
            let handmark = [
                crate::handmark_driver::TrayItem::Stop.label().unwrap_or(""),
                crate::handmark_driver::TrayItem::Restore
                    .label()
                    .unwrap_or(""),
            ];
            for text in [
                measure_label(state),
                measure_title(state),
                handmark[0],
                handmark[1],
                crate::shiori::TrayItem::Insert.label().unwrap_or(""),
                crate::shiori::TrayItem::Return.label().unwrap_or(""),
            ] {
                for word in banned {
                    assert!(
                        !text.contains(word),
                        "★ トレイの文言に非開示語 {word:?} が入っている: {text:?}"
                    );
                }
            }
        }
    }

    /// 手跡のトレイの文言(「やめる」／「描く」)も非開示語を含まず、手跡の語を出さない。
    #[test]
    fn handmark_tray_labels_are_plain() {
        use crate::handmark_driver::TrayItem;
        let banned = [
            "Flow",
            "flow",
            "Incubation",
            "incubation",
            "Stuck",
            "stuck",
            "フロー",
            "スタック",
            "停滞",
            "確率",
            "p_",
            "手跡",
            "Handmark",
            "handmark",
            "背景",
            "状態",
        ];
        for t in [TrayItem::Stop, TrayItem::Restore] {
            let label = t.label().expect("label");
            for w in banned {
                assert!(!label.contains(w), "{label:?} has {w:?}");
            }
        }
        assert_eq!(TrayItem::Hidden.label(), None);
        for t in [TrayItem::Hidden, TrayItem::Stop, TrayItem::Restore] {
            assert_eq!(handmark_item_from_code(handmark_item_code(t)), t);
        }
        // 「ほかの窓をどける」／「窓を戻す」も同じ語の検査（同意文書の語にそろえる・判断 4）
        use crate::handmark_driver::RevealItem;
        for t in [RevealItem::Reveal, RevealItem::Return] {
            let label = t.label().expect("label");
            for w in banned {
                assert!(!label.contains(w), "{label:?} has {w:?}");
            }
        }
        assert_eq!(RevealItem::Reveal.label(), Some("ほかの窓をどける"));
        assert_eq!(RevealItem::Return.label(), Some("窓を戻す"));
        assert_eq!(RevealItem::Hidden.label(), None);
        for t in [RevealItem::Hidden, RevealItem::Reveal, RevealItem::Return] {
            assert_eq!(reveal_item_from_code(reveal_item_code(t)), t);
        }
    }

    /// どける項目の出し入れの計画と、並び（カーソル・クリック・ほかの窓をどける・やめる・終了）。
    #[test]
    fn reveal_item_plan_and_position() {
        use crate::handmark_driver::RevealItem;
        assert_eq!(
            reveal_tray_plan(RevealItem::Reveal, RevealItem::Reveal),
            HandmarkTrayPlan::Nothing
        );
        assert_eq!(
            reveal_tray_plan(RevealItem::Reveal, RevealItem::Hidden),
            HandmarkTrayPlan::Insert("ほかの窓をどける")
        );
        assert_eq!(
            reveal_tray_plan(RevealItem::Return, RevealItem::Reveal),
            HandmarkTrayPlan::Relabel("窓を戻す")
        );
        assert_eq!(
            reveal_tray_plan(RevealItem::Hidden, RevealItem::Return),
            HandmarkTrayPlan::Remove
        );
        let quit = "gse-tray-quit";
        // やめるの直前
        let ids = ["status", "sep", MENU_HANDMARK, quit];
        assert_eq!(handmark_input_index(&ids, &[MENU_HANDMARK]), 2);
        // クリックはどける項目の前、カーソルはクリックの前
        let ids = ["status", "sep", MENU_HANDMARK_REVEAL, MENU_HANDMARK, quit];
        assert_eq!(
            handmark_input_index(&ids, &[MENU_HANDMARK_REVEAL, MENU_HANDMARK]),
            2
        );
        let ids = [
            "status",
            "sep",
            MENU_HANDMARK_CLICK,
            MENU_HANDMARK_REVEAL,
            MENU_HANDMARK,
            quit,
        ];
        assert_eq!(
            handmark_input_index(
                &ids,
                &[MENU_HANDMARK_CLICK, MENU_HANDMARK_REVEAL, MENU_HANDMARK]
            ),
            2
        );
    }

    /// 手跡の項目: 出す・文言を替える・隠すのどれでも、成功したときに照合の値が実際の表示になる。
    #[test]
    fn handmark_tray_step_updates_the_match_value_on_every_success() {
        use crate::handmark_driver::TrayItem::{Hidden, Restore, Stop};
        // Hidden -> Stop(挿入成功): 照合の値が Stop になる(押下が通る)
        let plan = handmark_tray_plan(Stop, Hidden);
        assert_eq!(plan, HandmarkTrayPlan::Insert("やめる"));
        assert_eq!(handmark_tray_after(plan, Stop, Hidden, true), Stop);
        // 挿入の失敗では Hidden のまま
        assert_eq!(handmark_tray_after(plan, Stop, Hidden, false), Hidden);
        // Stop -> Restore(文言の変更成功)
        let plan = handmark_tray_plan(Restore, Stop);
        assert_eq!(plan, HandmarkTrayPlan::Relabel("描く"));
        assert_eq!(handmark_tray_after(plan, Restore, Stop, true), Restore);
        assert_eq!(handmark_tray_after(plan, Restore, Stop, false), Stop);
        // 隠す
        let plan = handmark_tray_plan(Hidden, Restore);
        assert_eq!(plan, HandmarkTrayPlan::Remove);
        assert_eq!(handmark_tray_after(plan, Hidden, Restore, true), Hidden);
        assert_eq!(handmark_tray_after(plan, Hidden, Restore, false), Restore);
        // 変わらなければ何もしない
        assert_eq!(handmark_tray_plan(Stop, Stop), HandmarkTrayPlan::Nothing);
        assert_eq!(
            handmark_tray_plan(Hidden, Hidden),
            HandmarkTrayPlan::Nothing
        );
        // 照合の値の符号化は往復する
        for t in [Hidden, Stop, Restore] {
            assert_eq!(handmark_item_from_code(handmark_item_code(t)), t);
        }
    }

    /// 入力の項目(カーソル・クリック)の文言は入力の名前だけで、手跡の語・状態の名前を出さない。
    #[test]
    fn handmark_input_labels_are_plain() {
        let labels = ["カーソル", "クリック"];
        let banned = [
            "Flow",
            "flow",
            "Incubation",
            "incubation",
            "Stuck",
            "stuck",
            "フロー",
            "スタック",
            "停滞",
            "確率",
            "p_",
            "手跡",
            "Handmark",
            "handmark",
            "背景",
            "状態",
            "跡",
            "波紋",
        ];
        for l in labels {
            for w in banned {
                assert!(!l.contains(w), "{l:?} has {w:?}");
            }
        }
        for v in [None, Some(false), Some(true)] {
            assert_eq!(input_from_code(input_code(v)), v);
        }
    }

    /// 出す日・出さない日・入れ切りの反転(印だけを合わせる)・何も変わらない日。
    #[test]
    fn handmark_input_plan_matrix() {
        use InputPlan::{Insert, Nothing, Remove, SetChecked};
        // 出さない日
        assert_eq!(handmark_input_plan(None, None, false), Nothing);
        assert_eq!(handmark_input_plan(None, None, true), Nothing);
        // 出す日(印は入れ切りの状態)
        assert_eq!(handmark_input_plan(Some(true), None, false), Insert(true));
        assert_eq!(handmark_input_plan(Some(false), None, false), Insert(false));
        // 反転
        assert_eq!(
            handmark_input_plan(Some(false), Some(true), false),
            SetChecked(false)
        );
        assert_eq!(
            handmark_input_plan(Some(true), Some(false), false),
            SetChecked(true)
        );
        // 変わらない
        assert_eq!(handmark_input_plan(Some(true), Some(true), false), Nothing);
        // 押した直後(メニューが自分で反転している)は、同じでも言い直す
        assert_eq!(
            handmark_input_plan(Some(true), Some(true), true),
            SetChecked(true)
        );
        // 窓を閉じた日は消す
        assert_eq!(handmark_input_plan(None, Some(true), false), Remove);
        assert_eq!(handmark_input_plan(None, Some(false), false), Remove);
    }

    /// 照合の値(出している状態)は、挿入・印の変更・削除のどれでも成功したときに実際の表示になる。
    #[test]
    fn handmark_input_step_updates_the_match_value_on_every_success() {
        // 挿入: 成功で Some(want)・失敗で None のまま
        assert_eq!(
            handmark_input_step(Some(true), None, false, |p| {
                assert_eq!(p, InputPlan::Insert(true));
                true
            }),
            Some(true)
        );
        assert_eq!(
            handmark_input_step(Some(true), None, false, |_| false),
            None
        );
        // 反転: 成功で新しい印・失敗で前の印のまま
        assert_eq!(
            handmark_input_step(Some(false), Some(true), false, |_| true),
            Some(false)
        );
        assert_eq!(
            handmark_input_step(Some(false), Some(true), false, |_| false),
            Some(true)
        );
        // 押した直後の言い直し: 同じ印でも実行され、成功の値が残る
        let mut called = false;
        assert_eq!(
            handmark_input_step(Some(false), Some(false), true, |_| {
                called = true;
                true
            }),
            Some(false)
        );
        assert!(called);
        // 削除
        assert_eq!(handmark_input_step(None, Some(true), false, |_| true), None);
        assert_eq!(
            handmark_input_step(None, Some(true), false, |_| false),
            Some(true)
        );
        // 何も変わらないときは実行しない
        assert_eq!(
            handmark_input_step(Some(true), Some(true), false, |_| panic!("apply")),
            Some(true)
        );
    }

    /// 入力の項目は「やめる」の上・無ければ終了の前に差し込む。
    #[test]
    fn handmark_input_index_goes_above_the_handmark_item() {
        let quit = "gse-tray-quit";
        let ids = ["status", "sep", MENU_HANDMARK, quit];
        assert_eq!(handmark_input_index(&ids, &[MENU_HANDMARK]), 2);
        // 「やめる」が無ければ終了の前
        let ids = ["status", "sep", quit];
        assert_eq!(handmark_input_index(&ids, &[MENU_HANDMARK]), 2);
        // カーソルはクリックの前
        let ids = ["status", "sep", MENU_HANDMARK_CLICK, MENU_HANDMARK, quit];
        assert_eq!(
            handmark_input_index(&ids, &[MENU_HANDMARK_CLICK, MENU_HANDMARK]),
            2
        );
        assert_eq!(handmark_input_index(&[], &[MENU_HANDMARK]), 0);
    }

    /// 入力の項目の Atomic（`HANDMARK_INPUT_*`）は全体で 1 組なので、触るテストは直列にする。
    static INPUT_ATOMICS: std::sync::Mutex<()> = std::sync::Mutex::new(());

    /// 駆動役の出来事のうち `PointerGate` を、実際の経路（`set_handmark_inputs_from_gate`）で項目の「あるべき状態」へ。
    fn apply_gate(fx: &[crate::handmark_driver::Effect]) -> usize {
        let mut n = 0;
        for e in fx {
            if let crate::handmark_driver::Effect::PointerGate {
                open,
                cursor,
                click,
            } = e
            {
                set_handmark_inputs_from_gate(*open, *cursor, *click);
                n += 1;
            }
        }
        n
    }

    /// 更新スレッドが 1 秒ごとにする「あるべき状態に合わせ、実際に出している状態を書く」を、メニューなしで写す。
    fn reconcile_without_menu(force: bool) {
        for i in [INPUT_CURSOR, INPUT_CLICK] {
            let want = input_from_code(HANDMARK_INPUT_WANT[i].load(Ordering::Acquire));
            let shown = input_from_code(HANDMARK_INPUT_SHOWN[i].load(Ordering::Acquire));
            let after = handmark_input_step(want, shown, force, |_| true);
            HANDMARK_INPUT_SHOWN[i].store(input_code(after), Ordering::Release);
        }
    }

    /// 押下 → 照合 → `set_input` → `PointerGate` → `set_handmark_inputs_from_gate` → 印の Atomic まで 1 本で通す
    /// （PR 1 判断 10: 純関数だけのテストで、押しても効かない不具合を出した）。
    #[test]
    fn a_tray_press_reaches_the_marks_through_the_driver() {
        use crate::analysis::handmark::day::PointerInput;
        use crate::handmark_driver::{decide_tray_input, HandmarkDriver};
        use crate::handmark_store::testfs::with_table;
        let _lock = INPUT_ATOMICS.lock().unwrap_or_else(|p| p.into_inner());
        const T0: u64 = 1_800_000_000_000;
        let fs = with_table();
        let (mut d, fx) = HandmarkDriver::new(&fs, true, T0, 20_411);
        assert_eq!(apply_gate(&fx), 1);
        reconcile_without_menu(false);
        let want = |i: usize| input_from_code(HANDMARK_INPUT_WANT[i].load(Ordering::Acquire));
        let shown = |i: usize| input_from_code(HANDMARK_INPUT_SHOWN[i].load(Ordering::Acquire));
        assert_eq!(
            (shown(INPUT_CURSOR), shown(INPUT_CLICK)),
            (Some(true), Some(true))
        );

        // 押す（カーソル）: 印は入っている → 切る。
        let (input, checked) = handmark_input_request(INPUT_CURSOR).expect("shown");
        assert!(input == PointerInput::Cursor && checked);
        let on = decide_tray_input(checked, d.input_items(), input).expect("fresh");
        assert!(!on);
        let fx = d.set_input(&fs, input, on, T0 + 1_000);
        assert_eq!(apply_gate(&fx), 1);
        assert_eq!(d.input_items(), Some((false, true)));
        assert_eq!(
            (want(INPUT_CURSOR), want(INPUT_CLICK)),
            (Some(false), Some(true))
        );
        // 押した直後は印の言い直しが頼まれている（メニューの自動反転を戻す）
        assert!(HANDMARK_INPUT_RESYNC.swap(false, Ordering::AcqRel));
        reconcile_without_menu(true);
        assert_eq!(
            (shown(INPUT_CURSOR), shown(INPUT_CLICK)),
            (Some(false), Some(true))
        );

        // 古い表示で押す（まだ入っている印のつもり）→ 何も起きない。
        assert_eq!(
            decide_tray_input(true, d.input_items(), PointerInput::Cursor),
            None
        );

        // 押す（クリック）→ 切る・もう一度カーソルを押す → 入れる。
        let (input, checked) = handmark_input_request(INPUT_CLICK).expect("shown");
        let on = decide_tray_input(checked, d.input_items(), input).expect("fresh");
        apply_gate(&d.set_input(&fs, input, on, T0 + 2_000));
        reconcile_without_menu(true);
        let (input, checked) = handmark_input_request(INPUT_CURSOR).expect("shown");
        assert!(!checked);
        let on = decide_tray_input(checked, d.input_items(), input).expect("fresh");
        assert!(on);
        apply_gate(&d.set_input(&fs, input, on, T0 + 3_000));
        reconcile_without_menu(true);
        // 印の Atomic が、駆動役の状態と一致する。
        let (c, k) = d.input_items().expect("open");
        assert_eq!((c, k), (true, false));
        assert_eq!((want(INPUT_CURSOR), want(INPUT_CLICK)), (Some(c), Some(k)));
        assert_eq!(
            (shown(INPUT_CURSOR), shown(INPUT_CLICK)),
            (Some(c), Some(k))
        );
        HANDMARK_INPUT_RESYNC.store(false, Ordering::Release);
        // 窓を閉じる（全体のやめる）→ 項目が消える。
        let fx = d.turn_off(&fs, T0 + 4_000);
        apply_gate(&fx);
        reconcile_without_menu(false);
        assert_eq!((shown(INPUT_CURSOR), shown(INPUT_CLICK)), (None, None));
        // 出ていない項目の押下は何も渡さない（言い直しだけ頼む）。
        assert!(handmark_input_request(INPUT_CURSOR).is_none());
        HANDMARK_INPUT_RESYNC.store(false, Ordering::Release);
        set_handmark_inputs(None);
    }

    /// 1 秒以内の 2 回目の押下も駆動役に届く（更新スレッドは 1 秒ごとにしか表示の印を書かないので、押下の側が
    /// 書かないと 2 回目が「表示が古い」で捨てられる・2026-11-09 の画面の確かめ）。
    #[test]
    fn two_presses_within_one_second_both_reach_the_driver() {
        use crate::handmark_driver::{decide_tray_input, HandmarkDriver};
        use crate::handmark_store::testfs::with_table;
        let _lock = INPUT_ATOMICS.lock().unwrap_or_else(|p| p.into_inner());
        const T0: u64 = 1_800_000_000_000;
        let fs = with_table();
        let (mut d, fx) = HandmarkDriver::new(&fs, true, T0, 20_411);
        apply_gate(&fx);
        reconcile_without_menu(false);
        let mut changes = 0;
        // 更新スレッドを挟まずに、カーソルを 3 回続けて押す（切る → 入れる → 切る）。
        for (k, expect_on) in [(1u64, false), (2, true), (3, false)] {
            let (input, checked) = handmark_input_request(INPUT_CURSOR).expect("shown");
            let on = decide_tray_input(checked, d.input_items(), input);
            assert_eq!(on, Some(expect_on), "press {k} must reach set_input");
            let fx = d.set_input(&fs, input, expect_on, T0 + k * 100);
            assert_eq!(apply_gate(&fx), 1);
            handmark_input_after_press(INPUT_CURSOR);
            changes += 1;
        }
        assert_eq!(changes, 3);
        assert_eq!(d.input_items(), Some((false, true)));
        let shown = |i: usize| input_from_code(HANDMARK_INPUT_SHOWN[i].load(Ordering::Acquire));
        assert_eq!(
            (shown(INPUT_CURSOR), shown(INPUT_CLICK)),
            (Some(false), Some(true))
        );
        HANDMARK_INPUT_RESYNC.store(false, Ordering::Release);
        set_handmark_inputs(None);
        reconcile_without_menu(false);
    }

    /// 押下の後の「出している印」: 出ていて・望む状態がある項目だけを望む状態へ。出ていない項目は書かない。
    #[test]
    fn shown_after_press_follows_want_only_for_a_shown_item() {
        assert_eq!(shown_after_press(Some(true), Some(false)), Some(true));
        assert_eq!(shown_after_press(Some(false), None), None);
        // 望む状態が無い（窓が閉じた）ときは触らない（項目の取り外しは更新スレッドの仕事）。
        assert_eq!(shown_after_press(None, Some(true)), Some(true));
        assert_eq!(shown_after_press(None, None), None);
    }

    /// 印の言い直しが失敗したら、次の周回でやり直す（消費した合図を立て直す）。
    #[test]
    fn a_failed_set_checked_asks_for_a_retry() {
        let mut retry = false;
        let after = handmark_input_step(Some(false), Some(false), true, |p| {
            assert_eq!(p, InputPlan::SetChecked(false));
            false
        });
        assert_eq!(after, Some(false));
        assert!(handmark_input_retry(InputPlan::SetChecked(false), false));
        assert!(!handmark_input_retry(InputPlan::SetChecked(false), true));
        assert!(!handmark_input_retry(InputPlan::Insert(true), false));
        assert!(!handmark_input_retry(InputPlan::Nothing, false));
        retry |= handmark_input_retry(InputPlan::Remove, false);
        assert!(!retry);
    }

    /// 駆動役が知らせた状態が、項目ごとの「あるべき状態」になる(出さない日は両方 None)。
    #[test]
    fn set_handmark_inputs_writes_both_wants() {
        let _lock = INPUT_ATOMICS.lock().unwrap_or_else(|p| p.into_inner());
        let read = |i: usize| input_from_code(HANDMARK_INPUT_WANT[i].load(Ordering::Acquire));
        set_handmark_inputs(Some((false, true)));
        assert_eq!(
            (read(INPUT_CURSOR), read(INPUT_CLICK)),
            (Some(false), Some(true))
        );
        set_handmark_inputs(None);
        assert_eq!((read(INPUT_CURSOR), read(INPUT_CLICK)), (None, None));
    }

    /// 招待の項目の出し入れ: EH3 は常に、通常のモードは許されている間だけ。
    #[test]
    fn invitation_item_visibility() {
        assert!(invitation_item_visible(true, false));
        assert!(invitation_item_visible(true, true));
        assert!(invitation_item_visible(false, true));
        assert!(!invitation_item_visible(false, false));
    }

    /// 3 状態が**互いに違う文言**であること（同じだと区別できない）。
    #[test]
    fn all_three_states_are_visually_distinct() {
        let labels = [
            measure_label(MeasureState::Stopped),
            measure_label(MeasureState::Measuring),
            measure_label(MeasureState::HookDown),
        ];
        let titles = [
            measure_title(MeasureState::Stopped),
            measure_title(MeasureState::Measuring),
            measure_title(MeasureState::HookDown),
        ];
        for set in [labels, titles] {
            assert_eq!(
                std::collections::HashSet::from(set).len(),
                3,
                "★ 3 状態のうち 2 つが同じ文言になっている: {set:?}"
            );
        }
    }
}
