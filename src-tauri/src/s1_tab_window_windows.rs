//! 段 1 の右の縁のしおりのタブの窓（Windows・ADR-060 D4）。`s1_tab_window.rs` が `#[cfg(windows)]` のときだけ読む。
//!
//! macOS の窓（`s1_tab_window.rs` の `imp`）と同じ作り: 形は `lib.rs` が [`crate::s1_tab::view`] で決めて [`apply`] に
//! 渡し、世代で古い動きと知らせを捨て、伸び縮みは窓の大きさを 40ms ごとの段で動かし、見張りは 250ms ごとに
//! `lib.rs` の提示の記録（`s1_tab_presence_sample`）へ渡す。違うのは窓の作りだけ:
//!
//! - ★ 焦点を取らない: 拡張スタイル `WS_EX_NOACTIVATE`（読み返す）と、`WM_MOUSEACTIVATE` に `MA_NOACTIVATE` を返す
//!   サブクラス。出すのは `SW_SHOWNOACTIVATE`、動かすのは `SWP_NOACTIVATE`。タスクバーに出さない（`WS_EX_TOOLWINDOW`）。
//! - ★ クリックを受ける。窓はタブの大きさだけにし、伸びるときは窓ごと伸ばす
//!   （透明な WebView2 の窓は `setIgnoreCursorEvents(true)` でもクリックを後ろへ通さない・Tauri #11461・#13070・#2090）。
//! - ★ 画面の共有・収録に写さない: `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` を読み返し、違えば出さない
//!   （fail-closed）。隠すと外れるので、出すたびにかけ直してから読み返し、出した後にも読み返す（12-06 の 4c）。
//! - ★ 共有・収録が起きているか・他のアプリの窓を読む API は使わない（ADR-026 PC-8・M11 の 2 を `s1_tab_guard` が縛る）。
//!   見えているかは、自窓が見えているか・自窓が cloak されていないか・画面がロックされていないか・画面が点いているか
//!   （`GUID_CONSOLE_DISPLAY_STATE` を自窓で受ける・macOS の `is_asleep` に当たる）、だけで読む
//!   （最前面の窓は、ウィンドウの全画面のアプリより上に出るので、前面の窓の矩形は読まない）。
//!   ⚠️ 排他的全画面（ゲームなど）や他の最前面の窓に覆われていても「見えていた」と数えうる（読める範囲の限界）。
//!   ⚠️ 仮想デスクトップを切り替えると、タブの窓は cloak されうる（macOS は全 Space に出す）。そのときは
//!   cloak の読みで「見えていない」に倒れる（記録の意味は両 OS でそろう・出ている範囲は違いうる）。
//! - ★ 出している間も 250ms ごとに affinity を読み返し、外れていたら隠す。出すたびに拡張スタイルも読み返し、
//!   置いた後には矩形を読み返す（タブの大きさに置けなければ出さない）。

use super::LABEL;
use crate::s1_tab::{geometry, TabView};
use std::sync::atomic::{AtomicBool, AtomicIsize, AtomicU64, AtomicU8, Ordering};
use std::sync::{mpsc, Mutex};
use std::time::{Duration, Instant};
use tauri::{AppHandle, Emitter, Manager, Wry};
use windows::Win32::Foundation::{HANDLE, HWND, LPARAM, LRESULT, RECT, WPARAM};
use windows::Win32::Graphics::Dwm::{DwmGetWindowAttribute, DWMWA_CLOAKED};
use windows::Win32::System::Power::{RegisterPowerSettingNotification, POWERBROADCAST_SETTING};
use windows::Win32::System::StationsAndDesktops::{
    CloseDesktop, GetUserObjectInformationW, OpenInputDesktop, DESKTOP_ACCESS_FLAGS,
    DESKTOP_CONTROL_FLAGS, UOI_NAME,
};
use windows::Win32::UI::Shell::{DefSubclassProc, RemoveWindowSubclass, SetWindowSubclass};
use windows::Win32::UI::WindowsAndMessaging::{
    GetWindowDisplayAffinity, GetWindowLongPtrW, GetWindowRect, IsWindowVisible,
    SetWindowDisplayAffinity, SetWindowLongPtrW, SetWindowPos, ShowWindow, SystemParametersInfoW,
    DEVICE_NOTIFY_WINDOW_HANDLE, GWL_EXSTYLE, HWND_TOPMOST, MA_NOACTIVATE, PBT_POWERSETTINGCHANGE,
    SPI_GETWORKAREA, SWP_FRAMECHANGED, SWP_NOACTIVATE, SWP_NOMOVE, SWP_NOSIZE, SWP_NOZORDER,
    SW_HIDE, SW_SHOWNOACTIVATE, SYSTEM_PARAMETERS_INFO_UPDATE_FLAGS, WDA_EXCLUDEFROMCAPTURE,
    WM_MOUSEACTIVATE, WM_NCDESTROY, WM_POWERBROADCAST, WS_EX_NOACTIVATE, WS_EX_TOOLWINDOW,
};

/// `GUID_CONSOLE_DISPLAY_STATE`（画面が点いているか・切れているか・暗くなったか）。windows crate では
/// `Win32_System_SystemServices` の feature にあるので、feature を増やさずに値を写す（同じ GUID）。
const GUID_CONSOLE_DISPLAY_STATE: windows::core::GUID =
    windows::core::GUID::from_u128(0x6fe69556_704a_47a0_8f24_c28d936fda47);
/// 画面の状態（`DISPLAY_STATE`）: まだ知らない・点いている・切れている・暗い（見えている）。
const DISPLAY_UNKNOWN: u8 = 0;
const DISPLAY_ON: u8 = 1;
const DISPLAY_OFF: u8 = 2;
const DISPLAY_DIMMED: u8 = 3;

/// 見張りの間隔。
const PROBE_EVERY: Duration = Duration::from_millis(250);
/// 伸び縮みの 1 段の間隔。
const STEP_EVERY: Duration = Duration::from_millis(40);
/// 動きの段が続けて届かなかったら諦める回数（1 回 400ms 待つので約 10 秒）。
const MAX_MISSES: u32 = 25;
/// `WM_MOUSEACTIVATE` のサブクラスの識別子（このモジュールの中で 1 つ）。
const SUBCLASS_ID: usize = 0x5131_7461; // "S1ta"

/// `setup()` で窓を作れなかった（以後は出さない）。
static BUILD_FAILED: AtomicBool = AtomicBool::new(false);
/// 「作れなかった・出せなかった」警告を出した（1 走行に 1 回）。
static WARNED: AtomicBool = AtomicBool::new(false);
/// 出している間に affinity が外れて隠したことを 1 回だけ残したか（安全上の 1 行を他の警告に埋もれさせない）。
static AFFINITY_WARNED: AtomicBool = AtomicBool::new(false);
/// 見張りがタブの大きさに置けず窓を引っ込めたことを 1 回だけ残したか。
static PLACE_WARNED: AtomicBool = AtomicBool::new(false);
/// 見張りが、タブの大きさに置けないので窓を引っ込めている（出している形のまま・置けたら出し直す）。
static WITHDRAWN: AtomicBool = AtomicBool::new(false);
/// 走っている動きの世代（0 = 走っていない）。見張りは、今の世代の動きが走っていなければ形の最終の大きさへ置く。
static MOTION_ACTIVE: AtomicU64 = AtomicU64::new(0);
/// ロックが読めなかったことを 1 回だけ残したか。
static SESSION_WARNED: AtomicBool = AtomicBool::new(false);
/// 画面の状態の知らせを登録できなかったことを 1 回だけ残したか。
static DISPLAY_WARNED: AtomicBool = AtomicBool::new(false);
/// 窓が出ている間だけ true。
static SHOWN: AtomicBool = AtomicBool::new(false);
/// 見張りのスレッドが生きている（1 本だけ）。
static PROBE_RUNNING: AtomicBool = AtomicBool::new(false);
/// 動きの世代（新しい形が来たら前の動きを止める）。
static MOTION_GEN: AtomicU64 = AtomicU64::new(0);
/// 窓が伸びきった大きさに達した世代（0 = 達していない）。見張りは「今の世代と同じ」ときだけ伸びきったと読む。
/// ★ 真偽値で持つと、`apply` が新しい世代で偽を書いた後に、古い世代の処理が真を書き戻しうる（/cross-review の
///   Claude L10）。世代の番号で持てば、`apply` が世代を進めた時点で古い印は自動で無効になる。
static EXTENDED_GEN: AtomicU64 = AtomicU64::new(0);

/// 窓が今の世代で伸びきった大きさに達しているか。
fn at_extended() -> bool {
    let g = EXTENDED_GEN.load(Ordering::Acquire);
    g != 0 && g == MOTION_GEN.load(Ordering::SeqCst)
}

/// 世代 `gen` で伸びきったと書く（伸びの形でなければ印を消す）。
fn mark_extended(gen: u64, extended: bool) {
    EXTENDED_GEN.store(if extended { gen } else { 0 }, Ordering::Release);
}
/// 画面の状態（`GUID_CONSOLE_DISPLAY_STATE` の知らせを自窓のサブクラスが書く・見張りが読む）。
/// 登録の直後に今の状態が 1 回届く。届くまで（と登録に失敗したとき）は「知らない」＝見えていない側。
static DISPLAY_STATE: AtomicU8 = AtomicU8::new(DISPLAY_UNKNOWN);
/// タブの窓の HWND（`setup()` で 1 度だけ書く。窓は壊さない＝隠すだけなので、アプリの終了まで生きている）。
static HWND_RAW: AtomicIsize = AtomicIsize::new(0);
/// 最後に渡された形と、今の窓の大きさ（論理の点）。
static TARGET: Mutex<(TabView, (f64, f64))> = Mutex::new((
    TabView {
        visible: false,
        bookmarked: false,
        extended: false,
    },
    (geometry::WIDTH_REST, geometry::HEIGHT_REST),
));

fn target_lock() -> std::sync::MutexGuard<'static, (TabView, (f64, f64))> {
    TARGET.lock().unwrap_or_else(|p| p.into_inner())
}

fn warn_once(flag: &AtomicBool, reason: &str) {
    if !flag.swap(true, Ordering::AcqRel) {
        tracing::warn!("s1 tab: {}", reason);
    }
}

/// `setup()` で覚えた HWND（無ければ `None`）。
fn hwnd() -> Option<HWND> {
    match HWND_RAW.load(Ordering::Acquire) {
        0 => None,
        raw => Some(HWND(raw as _)),
    }
}

/// `setup()`（メインスレッド）から呼ぶ。窓を隠したまま作り、焦点を取らない・共有から外す印を付ける。
pub fn setup(app: &tauri::App<Wry>) {
    let window = match tauri::WebviewWindowBuilder::new(
        app,
        LABEL,
        tauri::WebviewUrl::App("index.html".into()),
    )
    .title("GSE")
    .inner_size(geometry::WIDTH_REST, geometry::HEIGHT_REST)
    .resizable(false)
    .decorations(false)
    .transparent(true)
    .shadow(false)
    .skip_taskbar(true)
    .focused(false)
    .visible(false)
    .always_on_top(true)
    // 他の窓に覆われても、形の切り替えを取りこぼさない（帯と同じ）。
    .background_throttling(tauri::utils::config::BackgroundThrottlingPolicy::Disabled)
    .build()
    {
        Ok(w) => w,
        Err(e) => {
            BUILD_FAILED.store(true, Ordering::Release);
            warn_once(
                &WARNED,
                &format!("unavailable: window could not be built: {e}"),
            );
            return;
        }
    };
    // 窓を壊すと HWND が無効になる。閉じる要求は隠すだけにする。
    let handle = app.handle().clone();
    window.on_window_event(move |event| {
        if let tauri::WindowEvent::CloseRequested { api, .. } = event {
            api.prevent_close();
            hide(&handle);
        }
    });
    if let Err(e) = make_tab_window(&window) {
        BUILD_FAILED.store(true, Ordering::Release);
        warn_once(&WARNED, &format!("unavailable: {e}"));
        hide(app.handle());
    }
}

/// 焦点を取らない・タスクバーに出さない・押しても前に出さない・共有から外す。どれかが失敗したら Err。
fn make_tab_window(window: &tauri::WebviewWindow<Wry>) -> Result<(), String> {
    // バージョン橋渡し: Tauri の `hwnd()` は windows 0.61 の HWND を返す。本クレートの windows 0.58 の HWND と
    // 同じ配置（`HWND(pub *mut c_void)`）なので、生ポインタで作り直す（`lib.rs` の debug_overlay_window_state と同じ）。
    let h = HWND(window.hwnd().map_err(|e| format!("hwnd failed: {e}"))?.0);
    if h.is_invalid() {
        return Err("hwnd is null".to_string());
    }
    set_no_activate_style(h)?;
    // SAFETY: `h` はこのスレッド（メインスレッド＝窓を作ったスレッド）が持つ生きた窓。コールバックは
    //   このモジュールの `extern "system"` 関数で、参照データは使わない（0）。
    if !unsafe { SetWindowSubclass(h, Some(no_activate_on_click), SUBCLASS_ID, 0) }.as_bool() {
        return Err("SetWindowSubclass failed".to_string());
    }
    // 画面が切れたか（macOS の `is_asleep` に当たる）の知らせを自窓で受ける。失敗しても窓は出す
    // （状態は「知らない」のまま＝提示の記録は見えていない側に倒れる・理由を 1 行残す）。
    // SAFETY: `h` は生きた窓で、知らせはサブクラスが受ける。GUID はこの関数の中で生きている定数への参照。
    //   登録のハンドルは窓と同じくアプリの終了まで使うので解除しない。
    if let Err(e) = unsafe {
        RegisterPowerSettingNotification(
            HANDLE(h.0),
            &GUID_CONSOLE_DISPLAY_STATE,
            DEVICE_NOTIFY_WINDOW_HANDLE,
        )
    } {
        warn_once(
            &DISPLAY_WARNED,
            &format!("display state notification unavailable: {e}"),
        );
    }
    apply_exclusion(h)?;
    HWND_RAW.store(h.0 as isize, Ordering::Release);
    Ok(())
}

/// 共有から外し、読み返した結果を返す。窓を作るときと、出すたび（`show_at`・見張りの出し直し）に呼ぶ。
///
/// ★ 隠す（`SW_HIDE`）と affinity が 0 に戻る（12-06 の G-GEAR の確かめの 4c・12-05 のメモの窓でも同じ）。
///   作るときに 1 回かけて読み返すだけだと、一時停止で一度隠したタブは出すたびの読み返しで落ち続け、
///   起動し直すまで出なかった。
fn apply_exclusion(h: HWND) -> Result<(), String> {
    // SAFETY: `h` はこのプロセスのメインスレッド（窓を作ったスレッド）が持つ生きた窓。WDA_EXCLUDEFROMCAPTURE は
    //   Windows 10 2004 以降で効く（それより前は WDA_MONITOR として振る舞い、呼び出しは成功しうる。下の読み返しが
    //   0x11 でないので出さない）。
    unsafe { SetWindowDisplayAffinity(h, WDA_EXCLUDEFROMCAPTURE) }
        .map_err(|e| format!("SetWindowDisplayAffinity failed: {e}"))?;
    check_excluded_from_capture(h)
}

/// 焦点を取らない・タスクバーに出さない印（拡張スタイル）。
const NO_ACTIVATE_STYLE: isize = (WS_EX_NOACTIVATE.0 | WS_EX_TOOLWINDOW.0) as isize;

/// 拡張スタイルに `WS_EX_NOACTIVATE | WS_EX_TOOLWINDOW` を足し、読み返す。
fn set_no_activate_style(h: HWND) -> Result<(), String> {
    // SAFETY: `h` は生きた窓。拡張スタイルを読み、足して書き、枠の変更を知らせる（位置・大きさ・順は変えない）。
    unsafe {
        let ex = GetWindowLongPtrW(h, GWL_EXSTYLE);
        SetWindowLongPtrW(h, GWL_EXSTYLE, ex | NO_ACTIVATE_STYLE);
        let _ = SetWindowPos(
            h,
            None,
            0,
            0,
            0,
            0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED,
        );
    }
    check_no_activate_style(h)
}

/// 拡張スタイルに `WS_EX_NOACTIVATE | WS_EX_TOOLWINDOW` が付いているかを読み返す（出すたびにも呼ぶ・
/// Tauri の窓の設定が拡張スタイルを書き直しても、印の落ちた窓を出さない）。
fn check_no_activate_style(h: HWND) -> Result<(), String> {
    let want = NO_ACTIVATE_STYLE;
    // SAFETY: `h` は生きた窓。拡張スタイルを読むだけ。
    let now = unsafe { GetWindowLongPtrW(h, GWL_EXSTYLE) };
    if now & want != want {
        return Err(format!(
            "extended style read back is {now:#x}, without WS_EX_NOACTIVATE|WS_EX_TOOLWINDOW"
        ));
    }
    Ok(())
}

/// `WM_MOUSEACTIVATE` に `MA_NOACTIVATE` を返す（押しても窓を前に出さない・焦点を奪わない）。他は既定に渡す。
///
/// ★ Mac では押すとアプリが前に出た（非アクティブの印が窓サーバーに付いていなかった・Mac の判断 8）。
///   Windows では `WS_EX_NOACTIVATE` に加えて、クリックの起動の問いにも明示で「起こさない」と答える。
unsafe extern "system" fn no_activate_on_click(
    hwnd: HWND,
    msg: u32,
    wparam: WPARAM,
    lparam: LPARAM,
    _id: usize,
    _data: usize,
) -> LRESULT {
    if msg == WM_MOUSEACTIVATE {
        return LRESULT(MA_NOACTIVATE as isize);
    }
    if msg == WM_POWERBROADCAST && wparam.0 == PBT_POWERSETTINGCHANGE as usize {
        // SAFETY: PBT_POWERSETTINGCHANGE の lparam は、この呼び出しの間だけ生きている POWERBROADCAST_SETTING を指す
        //   （null は弾く）。中身は読むだけで、Data は DataLength バイトの可変長なので、4 バイト以上あるときだけ
        //   先頭の u32 を揃っていない読みで読む。
        if let Some(state) = unsafe { display_state_from(lparam) } {
            DISPLAY_STATE.store(state, Ordering::Release);
        }
    }
    if msg == WM_NCDESTROY {
        // 窓が壊れる前にサブクラスを外す（MS の文書の作法。タブの窓は隠すだけで壊さないが、終了の時に来る）。
        // SAFETY: 同じ窓・同じコールバック・同じ識別子で付けたものを外すだけ。
        let _ = unsafe { RemoveWindowSubclass(hwnd, Some(no_activate_on_click), SUBCLASS_ID) };
    }
    // SAFETY: サブクラスの既定の処理へそのまま渡す（同じ窓・同じ引数）。
    unsafe { DefSubclassProc(hwnd, msg, wparam, lparam) }
}

/// `PBT_POWERSETTINGCHANGE` の lparam から画面の状態を読む。画面の状態の知らせでなければ None。
///
/// # Safety
/// `lparam` は 0 か、`WM_POWERBROADCAST` が渡した生きた `POWERBROADCAST_SETTING` を指すこと。
unsafe fn display_state_from(lparam: LPARAM) -> Option<u8> {
    let p = lparam.0 as *const POWERBROADCAST_SETTING;
    if p.is_null() {
        return None;
    }
    // SAFETY: 呼び手の約束（生きた POWERBROADCAST_SETTING）。頭の固定部分だけを読む。
    let (guid, len) = unsafe { ((*p).PowerSetting, (*p).DataLength) };
    if guid != GUID_CONSOLE_DISPLAY_STATE || len < 4 {
        return None;
    }
    // SAFETY: DataLength が 4 以上なので、Data の先頭から 4 バイトは同じ塊の中にある。
    let raw = unsafe { std::ptr::addr_of!((*p).Data).cast::<u32>().read_unaligned() };
    Some(display_state_code(raw))
}

/// `GUID_CONSOLE_DISPLAY_STATE` の値（0 = 切れた・1 = 点いた・2 = 暗い）を状態にする（純粋）。
fn display_state_code(raw: u32) -> u8 {
    match raw {
        0 => DISPLAY_OFF,
        1 => DISPLAY_ON,
        2 => DISPLAY_DIMMED,
        _ => DISPLAY_UNKNOWN,
    }
}

/// 取り込みの除外を読み返す。`WDA_EXCLUDEFROMCAPTURE` でなければ Err（fail-closed）。
fn check_excluded_from_capture(h: HWND) -> Result<(), String> {
    let mut affinity = 0u32;
    // SAFETY: `h` は生きた窓。`affinity` はこの関数の中の書き込み先。
    unsafe { GetWindowDisplayAffinity(h, &mut affinity) }
        .map_err(|e| format!("GetWindowDisplayAffinity failed: {e}"))?;
    if affinity != WDA_EXCLUDEFROMCAPTURE.0 {
        return Err(format!(
            "display affinity read back is {affinity:#x}, not WDA_EXCLUDEFROMCAPTURE (fail-closed)"
        ));
    }
    Ok(())
}

/// 隠す（壊さない）。メインスレッドから呼ぶ。
fn hide(app: &AppHandle<Wry>) {
    SHOWN.store(false, Ordering::SeqCst);
    WITHDRAWN.store(false, Ordering::SeqCst);
    EXTENDED_GEN.store(0, Ordering::Release);
    match hwnd() {
        // SAFETY: `setup()` で覚えた生きた窓を隠すだけ（戻り値は前に見えていたか）。
        Some(h) => {
            let _ = unsafe { ShowWindow(h, SW_HIDE) };
        }
        None => {
            if let Some(w) = app.get_webview_window(LABEL) {
                let _ = w.hide();
            }
        }
    }
}

/// 主画面の作業領域（タスクバーを除く・物理ピクセル）。読めなければ None。
fn work_area() -> Option<RECT> {
    let mut r = RECT::default();
    // SAFETY: 書き込み先はこの関数の中の RECT で、SPI_GETWORKAREA はそこに主画面の作業領域を書くだけ。
    unsafe {
        SystemParametersInfoW(
            SPI_GETWORKAREA,
            0,
            Some(&mut r as *mut RECT as *mut core::ffi::c_void),
            SYSTEM_PARAMETERS_INFO_UPDATE_FLAGS(0),
        )
    }
    .ok()?;
    (r.right > r.left && r.bottom > r.top).then_some(r)
}

/// 主画面の倍率（論理→物理）。読めなければ None。
fn primary_scale(app: &AppHandle<Wry>) -> Option<f64> {
    let s = app.primary_monitor().ok()??.scale_factor();
    (s.is_finite() && s > 0.0).then_some(s)
}

/// 窓を (w, h)（論理の点）の大きさで右の縁へ置く。`topmost` なら最前面へ上げ直す。メインスレッドから呼ぶ。
fn set_frame(app: &AppHandle<Wry>, h: HWND, w: f64, hgt: f64, topmost: bool) -> bool {
    let (Some(wa), Some(scale)) = (work_area(), primary_scale(app)) else {
        return false;
    };
    let (x, y, cw, ch) = geometry::frame_px(wa.right, wa.top, wa.bottom, scale, w, hgt);
    if frame_is(h, (x, y, cw, ch)) && !topmost {
        return true;
    }
    let mut flags = SWP_NOACTIVATE;
    if !topmost {
        flags |= SWP_NOZORDER;
    }
    // SAFETY: `h` は生きた窓。位置と大きさを決める（焦点は動かさない）。
    unsafe { SetWindowPos(h, HWND_TOPMOST, x, y, cw, ch, flags) }.is_ok()
        // ★ 置いた後に読み返す（最小の大きさなどで広げられ、透明な余白が後ろのクリックを奪う窓を出さない）。
        && frame_is(h, (x, y, cw, ch))
}

/// 窓の矩形が `(x, y, 幅, 高さ)`（物理ピクセル）と同じか。読めなければ偽。
fn frame_is(h: HWND, want: (i32, i32, i32, i32)) -> bool {
    let mut now = RECT::default();
    // SAFETY: `h` は生きた窓。矩形をこの関数の中の RECT に読むだけ。
    unsafe { GetWindowRect(h, &mut now) }.is_ok()
        && (
            now.left,
            now.top,
            now.right - now.left,
            now.bottom - now.top,
        ) == want
}

/// 窓を出す（焦点を取らない）。メインスレッドから呼ぶ。
fn show_at(app: &AppHandle<Wry>, w: f64, hgt: f64) -> Result<(), String> {
    let h = hwnd().ok_or_else(|| "window is not available".to_string())?;
    // 出すたびに共有から外し直して読み返し、焦点を取らない印が付いているかを読み返す（fail-closed）。
    apply_exclusion(h)?;
    check_no_activate_style(h)?;
    if !set_frame(app, h, w, hgt, true) {
        return Err("could not place the window at the tab size on the right edge".to_string());
    }
    // 引っ込めの印を下ろしてから出す（印が立ったまま窓が見えると、見張りが読み返しを飛ばしうる・
    // /cross-review の 3 系統一致）。
    WITHDRAWN.store(false, Ordering::SeqCst);
    // SAFETY: `h` は生きた窓。焦点を取らずに見せる（戻り値は前に見えていたか）。
    let _ = unsafe { ShowWindow(h, SW_SHOWNOACTIVATE) };
    // 出した後にも読み返す（外れる段を切り分けていないので、出す段で外れても見逃さない・メモの窓と同じ）。
    // 外れていれば Err（呼び出し側が隠す）。
    check_excluded_from_capture(h)?;
    Ok(())
}

/// タブの窓の HWND の値（0 は無し）。メモの窓が「前面がまだ自分の側か」を見分けるのに使う
/// （`s1_memo_window` の焦点の戻し）。窓の取っ手にすぎず、記録には出さない。
pub fn hwnd_raw() -> isize {
    HWND_RAW.load(Ordering::Acquire)
}

/// 新しい形を窓に当てる（`lib.rs` の `s1_tab_sync` が `S1_TAB` を持ったまま、形の変わったときだけ呼ぶ）。
pub fn apply(app: &AppHandle<Wry>, view: TabView) {
    if BUILD_FAILED.load(Ordering::Acquire) {
        return;
    }
    // ★ 世代を進める・形を書く・動きが走る印を立てる、を `TARGET` のロックの中で 1 度に行う。見張りも同じロックの中で
    //   世代・形・印を読むので、新しい世代に古い形（や走る前の動き）を組み合わせて最終の大きさへ跳ばしたり、
    //   古い形の「伸びきった」を新しい世代に付けたりしない。
    let (gen, from_view, from_size, shown) = {
        let mut g = target_lock();
        let gen = MOTION_GEN.fetch_add(1, Ordering::SeqCst) + 1;
        let prev = *g;
        g.0 = view;
        let shown = SHOWN.load(Ordering::Acquire);
        let will_move = shown && prev.0.visible && geometry::size(view).is_some();
        MOTION_ACTIVE.store(if will_move { gen } else { 0 }, Ordering::SeqCst);
        (gen, prev.0, prev.1, shown)
    };
    // 形を窓の部品へ知らせるのも、窓の大きさと同じ世代で確かめるメインスレッドの処理の中で行う
    // （macOS と同じ・/cross-review 2 巡目の両者一致 MEDIUM）。
    let handle = app.clone();
    let _ = app.run_on_main_thread(move || {
        if MOTION_GEN.load(Ordering::SeqCst) == gen {
            if let Err(e) = handle.emit_to(LABEL, crate::s1_tab::STATE_EVENT, view) {
                tracing::warn!("s1-tab-state emit failed: {}", e);
            }
        }
    });
    let Some(to_size) = geometry::size(view) else {
        let handle = app.clone();
        let _ = app.run_on_main_thread(move || {
            if MOTION_GEN.load(Ordering::SeqCst) == gen {
                hide(&handle);
            }
        });
        return;
    };
    // 隠れていたら、動かさずにその形で出す。
    if !shown || !from_view.visible {
        let handle = app.clone();
        let dispatched = app.run_on_main_thread(move || {
            if MOTION_GEN.load(Ordering::SeqCst) != gen {
                return;
            }
            match show_at(&handle, to_size.0, to_size.1) {
                Ok(()) => {
                    target_lock().1 = to_size;
                    mark_extended(gen, view.extended);
                    SHOWN.store(true, Ordering::SeqCst);
                    start_probe(handle.clone());
                }
                Err(e) => {
                    warn_once(&WARNED, &format!("NOT shown: {e}"));
                    hide(&handle);
                }
            }
        });
        if dispatched.is_err() {
            warn_once(&WARNED, "NOT shown: main thread is not available");
        }
        return;
    }
    // 出ていれば、前の大きさから次の大きさへ段で動かす（動きが走る印は上のロックの中で立ててある）。
    let total = Duration::from_millis(geometry::duration_ms(from_view, view));
    let app = app.clone();
    let spawned = std::thread::Builder::new()
        .name("gse-s1-tab-motion".to_string())
        .spawn(move || motion(app, gen, from_size, to_size, total, view.extended));
    if spawned.is_err() {
        let _ = MOTION_ACTIVE.compare_exchange(gen, 0, Ordering::SeqCst, Ordering::SeqCst);
        warn_once(&WARNED, "motion thread could not start");
    }
}

/// 動きの 1 段の結果。
enum Step {
    /// 置けた。
    Placed,
    /// 新しい形が来た・隠した（やり直さない）。
    Stale,
    /// 置けなかった（やり直す）。
    Failed,
}

/// 動きを走らせ、終わったら（諦めた時も）走っている印を下ろす。印が下りれば、見張りが最終の大きさへ置く
/// （やり直しを使い切って途中の大きさで止まっても戻る・/cross-review 2 巡目の Codex P2）。
fn motion(
    app: AppHandle<Wry>,
    gen: u64,
    from: (f64, f64),
    to: (f64, f64),
    total: Duration,
    extended: bool,
) {
    motion_steps(app, gen, from, to, total, extended);
    let _ = MOTION_ACTIVE.compare_exchange(gen, 0, Ordering::SeqCst, Ordering::SeqCst);
}

/// 大きさを `from` から `to` へ `total` かけて段で動かす。新しい形が来たら（世代が変わったら）止める。
fn motion_steps(
    app: AppHandle<Wry>,
    gen: u64,
    from: (f64, f64),
    to: (f64, f64),
    total: Duration,
    extended: bool,
) {
    let start = Instant::now();
    // メインスレッドが忙しくて段が届かなかった回数（続けて）。macOS と同じ。
    let mut misses = 0u32;
    loop {
        if MOTION_GEN.load(Ordering::SeqCst) != gen || crate::is_shutting_down() {
            return;
        }
        let p = if total.is_zero() {
            1.0
        } else {
            (start.elapsed().as_secs_f64() / total.as_secs_f64()).min(1.0)
        };
        let e = geometry::ease(p);
        let size = (from.0 + (to.0 - from.0) * e, from.1 + (to.1 - from.1) * e);
        let done = p >= 1.0;
        let handle = app.clone();
        let (tx, rx) = mpsc::channel();
        let dispatched = app.run_on_main_thread(move || {
            if MOTION_GEN.load(Ordering::SeqCst) != gen || !SHOWN.load(Ordering::Acquire) {
                let _ = tx.send(Step::Stale);
                return;
            }
            let ok = hwnd().is_some_and(|h| set_frame(&handle, h, size.0, size.1, false));
            if ok {
                target_lock().1 = size;
                if done {
                    mark_extended(gen, extended);
                }
            }
            let _ = tx.send(if ok { Step::Placed } else { Step::Failed });
        });
        if dispatched.is_err() {
            warn_once(&WARNED, "motion stopped: main thread is not available");
            return;
        }
        match rx.recv_timeout(STEP_EVERY * 10) {
            Ok(Step::Placed) => misses = 0,
            // 新しい形が来た・隠した（その経路が後を引き受ける）
            Ok(Step::Stale) => return,
            Err(mpsc::RecvTimeoutError::Disconnected) => return,
            // 置けなかった（画面の抜き差し・眠りからの戻りの瞬間など）・待ち切れ: 次の段（時間の進んだ大きさ）で
            // やり直す。1 回で諦めると伸びかけのまま止まり、見張りは途中の大きさを当て直すだけで戻らない
            // （/cross-review の Codex P2・Claude M4 の一致）。続けば諦めて警告を残す。
            Ok(Step::Failed) | Err(mpsc::RecvTimeoutError::Timeout) => {
                misses += 1;
                if misses >= MAX_MISSES {
                    warn_once(&WARNED, "motion stopped: the window could not be placed");
                    return;
                }
                std::thread::sleep(STEP_EVERY);
                continue;
            }
        }
        if done {
            return;
        }
        std::thread::sleep(STEP_EVERY);
    }
}

/// 見張りを 1 本だけ起こす。
fn start_probe(app: AppHandle<Wry>) {
    if PROBE_RUNNING.swap(true, Ordering::SeqCst) {
        return;
    }
    let spawned = std::thread::Builder::new()
        .name("gse-s1-tab-probe".to_string())
        .spawn(move || probe_loop(app));
    if spawned.is_err() {
        PROBE_RUNNING.store(false, Ordering::Release);
        warn_once(&WARNED, "probe thread could not start");
    }
}

/// 自窓が cloak されているか（仮想デスクトップの切り替えなど）。読めなければ None。
fn is_cloaked(h: HWND) -> Option<bool> {
    let mut v: u32 = 0;
    // SAFETY: `h` は生きた自窓。出力先はこの関数の中の u32 で、大きさも合わせている。
    unsafe {
        DwmGetWindowAttribute(
            h,
            DWMWA_CLOAKED,
            (&mut v as *mut u32).cast(),
            std::mem::size_of::<u32>() as u32,
        )
    }
    .ok()?;
    Some(v != 0)
}

/// 画面がロックされているか（入力のデスクトップが `Default` でない）。読めなければ None。
/// main の手跡の帯の Windows 版（`handmark_edge_strip.rs` の `read_locked`）と同じ読み方。
fn read_locked() -> Option<bool> {
    // SAFETY: 入力のデスクトップを読みの権限なしで開き、名前を手元の配列に読み、同じ関数で閉じる。
    //   ロック中は開けない（Winlogon のデスクトップ）ことがあり、そのときは None を返す。
    unsafe {
        let desk =
            OpenInputDesktop(DESKTOP_CONTROL_FLAGS(0), false, DESKTOP_ACCESS_FLAGS(0)).ok()?;
        let mut buf = [0u16; 64];
        let mut needed = 0u32;
        let read = GetUserObjectInformationW(
            HANDLE(desk.0),
            UOI_NAME,
            Some(buf.as_mut_ptr() as *mut core::ffi::c_void),
            (buf.len() * 2) as u32,
            Some(&mut needed),
        );
        let _ = CloseDesktop(desk);
        read.ok()?;
        let len = buf.iter().position(|&c| c == 0).unwrap_or(buf.len());
        Some(String::from_utf16_lossy(&buf[..len]) != "Default")
    }
}

/// 自窓の読みから「見えている」を決める（純粋）。読めないものは見えていない側に倒す。
/// 画面が切れている・状態を知らない間は見えていない（macOS の `is_asleep` に当たる）。暗くなっただけは見えている。
fn tab_seen(
    window_visible: bool,
    cloaked: Option<bool>,
    locked: Option<bool>,
    display: u8,
) -> bool {
    window_visible
        && cloaked == Some(false)
        && locked == Some(false)
        && matches!(display, DISPLAY_ON | DISPLAY_DIMMED)
}

/// 250ms ごとに、伸びきっているかと見えているかを読み、提示の記録へ渡す。作業領域が変わっていれば置き直す。隠れたら抜ける。
fn probe_loop(app: AppHandle<Wry>) {
    loop {
        std::thread::sleep(PROBE_EVERY);
        if !SHOWN.load(Ordering::Acquire) || crate::is_shutting_down() {
            PROBE_RUNNING.store(false, Ordering::SeqCst);
            if SHOWN.load(Ordering::SeqCst)
                && !crate::is_shutting_down()
                && !PROBE_RUNNING.swap(true, Ordering::SeqCst)
            {
                continue;
            }
            return;
        }
        let locked = read_locked();
        if locked.is_none() {
            // ロック中は入力のデスクトップを開けないことがある（見えていない側に倒れる）。
            warn_once(
                &SESSION_WARNED,
                "input desktop unavailable (the screen may be locked)",
            );
        }
        // 共有から外れているかの読み返し・置き直し（タスクバーの移動・倍率の変更）・自窓の読み・伸びきったかの読みを、
        // メインスレッドの同じ処理の中で行う（別の時点の読みを組み合わせない・/cross-review の Codex P2）。
        let (tx, rx) = mpsc::channel();
        let handle = app.clone();
        let dispatched = app.run_on_main_thread(move || {
            let Some(h) = hwnd() else { return };
            if !SHOWN.load(Ordering::Acquire) {
                return;
            }
            // ★ 出している間も読み返す（出す瞬間だけでなく、出し続ける間も fail-closed・security-checker M1）。
            //   出している間はかけ直さない（外れたことを隠さない）。引っ込めていて窓が本当に隠れている間だけは
            //   （隠すと外れる・4c）写るものが無いので読まず、出し直す前に `place_and_read` がかけ直す。
            //   飛ばすかは印だけでなく窓の実際の状態で決める（印と窓がずれても、見えている窓は必ず読む・
            //   /cross-review の 3 系統一致）。
            // SAFETY: `h` は生きた自窓。見えているかを問うだけ。
            let skip = WITHDRAWN.load(Ordering::SeqCst) && !unsafe { IsWindowVisible(h) }.as_bool();
            let read = if skip {
                Ok(())
            } else {
                check_excluded_from_capture(h)
            }
            .and_then(|()| place_and_read(&handle, h));
            match read {
                Ok(r) => {
                    let _ = tx.send(ProbeRead::Read(r));
                }
                Err(e) => {
                    warn_once(&AFFINITY_WARNED, &format!("hidden: {e}"));
                    hide(&handle);
                    // 伸びの提示の記録を閉じる（隠れていた間を「伸びて出ていた」と数えない・2 巡目の Claude M1）。
                    let _ = tx.send(ProbeRead::Hidden);
                }
            }
        });
        // 読めなかった刻みは見えていない側に倒す（伸びきったとも数えない）。
        let read = if dispatched.is_ok() {
            rx.recv_timeout(PROBE_EVERY * 4).ok()
        } else {
            None
        };
        let read = match read {
            Some(ProbeRead::Hidden) => {
                crate::s1_tab_presence_end_now();
                continue;
            }
            Some(ProbeRead::Read(r)) => r,
            None => TabRead::default(),
        };
        // ★ 読んだ後に形が変わっていれば、伸びきったとは数えない（古い読みを新しい伸びに付けない・2 巡目の Codex P2）。
        let applied = read.applied && MOTION_GEN.load(Ordering::SeqCst) == read.gen;
        let seen = tab_seen(
            read.visible,
            read.cloaked,
            locked,
            DISPLAY_STATE.load(Ordering::Acquire),
        );
        crate::s1_tab_presence_sample(applied, seen);
    }
}

/// 見張りの 1 刻みの読み（メインスレッドの同じ処理の中で読んだもの）。
#[derive(Default)]
struct TabRead {
    visible: bool,
    cloaked: Option<bool>,
    applied: bool,
    /// 読んだ時の世代。
    gen: u64,
}

/// 見張りのメインスレッドの処理の結果。
enum ProbeRead {
    /// affinity が外れていた・出し直す前のかけ直しに失敗したので隠した。
    Hidden,
    Read(TabRead),
}

/// 見張りの 1 刻み（メインスレッド）: 置き直し・引っ込め／出し直し・自窓の読み。
///
/// - 今の世代の動きが走っていなければ、形の最終の大きさへ置く（動きがやり直しを使い切って途中で止まっても戻る・
///   伸びきったら印を付ける）。走っていれば、動きの今の大きさを当て直すだけ。
/// - ★ タブの大きさに置けなければ窓を引っ込める（透明な余白で後ろのクリックを奪う窓を出したままにしない・
///   2 巡目の Codex P1・Claude M2）。置けたら、焦点を取らない印を読み返し、共有から外し直して読み返してから
///   出し直し、出した後にも読み返す（引っ込めて隠すと affinity が外れる・4c）。
/// - かけ直し・読み返しに失敗したら Err（見張りが隠しきって提示の記録を閉じる・fail-closed）。
fn place_and_read(app: &AppHandle<Wry>, h: HWND) -> Result<TabRead, String> {
    // 世代・形・動きの印を、`apply` が書くのと同じロックの中で読む。
    let (gen, view, now_size, moving) = {
        let g = target_lock();
        let gen = MOTION_GEN.load(Ordering::SeqCst);
        (gen, g.0, g.1, MOTION_ACTIVE.load(Ordering::SeqCst) == gen)
    };
    let want = if moving {
        now_size
    } else {
        geometry::size(view).unwrap_or(now_size)
    };
    let placed = set_frame(app, h, want.0, want.1, false);
    if placed {
        if !moving {
            // 読んだ後に形が変わっていれば書かない（新しい形の大きさや印を古い読みで上書きしない）。
            let mut g = target_lock();
            if MOTION_GEN.load(Ordering::SeqCst) == gen {
                g.1 = want;
                if view.extended && !at_extended() {
                    mark_extended(gen, true);
                }
            }
        }
        if WITHDRAWN.load(Ordering::SeqCst) && check_no_activate_style(h).is_ok() {
            apply_exclusion(h)?;
            WITHDRAWN.store(false, Ordering::SeqCst);
            // SAFETY: `h` は生きた自窓。焦点を取らずに見せる（戻り値は前に見えていたか）。
            let _ = unsafe { ShowWindow(h, SW_SHOWNOACTIVATE) };
            check_excluded_from_capture(h)?;
        }
    } else if !WITHDRAWN.swap(true, Ordering::SeqCst) {
        warn_once(
            &PLACE_WARNED,
            "withdrawn: the window could not be placed at the tab size",
        );
        // SAFETY: `h` は生きた自窓を隠すだけ（壊さない・出している形は保つ）。
        let _ = unsafe { ShowWindow(h, SW_HIDE) };
    }
    Ok(TabRead {
        // SAFETY: `h` は生きた自窓。見えているかを問うだけ。
        visible: placed && unsafe { IsWindowVisible(h) }.as_bool(),
        cloaked: is_cloaked(h),
        applied: SHOWN.load(Ordering::Acquire) && at_extended(),
        gen,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn unreadable_reads_count_as_not_seen() {
        let on = DISPLAY_ON;
        assert!(tab_seen(true, Some(false), Some(false), on));
        assert!(
            tab_seen(true, Some(false), Some(false), DISPLAY_DIMMED),
            "暗いだけ"
        );
        assert!(!tab_seen(false, Some(false), Some(false), on));
        assert!(!tab_seen(true, Some(true), Some(false), on), "cloak");
        assert!(!tab_seen(true, Some(false), Some(true), on), "ロック");
        assert!(!tab_seen(true, None, Some(false), on), "cloak が読めない");
        assert!(!tab_seen(true, Some(false), None, on), "ロックが読めない");
        assert!(
            !tab_seen(true, Some(false), Some(false), DISPLAY_OFF),
            "画面が切れた"
        );
        assert!(
            !tab_seen(true, Some(false), Some(false), DISPLAY_UNKNOWN),
            "画面の状態を知らない"
        );
    }

    #[test]
    fn display_state_codes_follow_the_power_setting_values() {
        assert_eq!(display_state_code(0), DISPLAY_OFF);
        assert_eq!(display_state_code(1), DISPLAY_ON);
        assert_eq!(display_state_code(2), DISPLAY_DIMMED);
        assert_eq!(display_state_code(7), DISPLAY_UNKNOWN);
    }

    #[test]
    fn display_state_is_read_only_from_the_display_guid() {
        // SAFETY: 0 は弾く約束。
        assert_eq!(unsafe { display_state_from(LPARAM(0)) }, None);
        // Data（可変長）の後ろに余白を持たせた塊を作り、先頭の 4 バイトに値を書いて読む
        for (raw, want) in [(0u32, DISPLAY_OFF), (1, DISPLAY_ON), (2, DISPLAY_DIMMED)] {
            let mut blob = Blob2 {
                s: POWERBROADCAST_SETTING {
                    PowerSetting: GUID_CONSOLE_DISPLAY_STATE,
                    DataLength: 4,
                    Data: [0],
                },
                rest: [0; 8],
            };
            let data = std::ptr::addr_of_mut!(blob.s.Data).cast::<u32>();
            // SAFETY: Blob2 は repr(C) で、Data の後ろに 8 バイトの余白を持つので 4 バイトは塊の中に収まる。
            unsafe { data.write_unaligned(raw) };
            let lp = LPARAM(std::ptr::addr_of!(blob) as isize);
            // SAFETY: lp は生きた Blob2（先頭が POWERBROADCAST_SETTING）を指す。
            assert_eq!(unsafe { display_state_from(lp) }, Some(want));
        }
        // 別の GUID・短い長さは読まない
        let other = Blob2 {
            s: POWERBROADCAST_SETTING {
                PowerSetting: windows::core::GUID::from_u128(1),
                DataLength: 4,
                Data: [1],
            },
            rest: [0; 8],
        };
        // SAFETY: 同上。
        assert_eq!(
            unsafe { display_state_from(LPARAM(std::ptr::addr_of!(other) as isize)) },
            None
        );
        let short = Blob2 {
            s: POWERBROADCAST_SETTING {
                PowerSetting: GUID_CONSOLE_DISPLAY_STATE,
                DataLength: 1,
                Data: [1],
            },
            rest: [0; 8],
        };
        // SAFETY: 同上。
        assert_eq!(
            unsafe { display_state_from(LPARAM(std::ptr::addr_of!(short) as isize)) },
            None
        );
    }

    #[repr(C)]
    struct Blob2 {
        s: POWERBROADCAST_SETTING,
        rest: [u8; 8],
    }
}
