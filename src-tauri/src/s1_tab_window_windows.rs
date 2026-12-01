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
//!   （fail-closed・出すたびに読み返す）。
//! - ★ 共有・収録が起きているか・他のアプリの窓を読む API は使わない（ADR-026 PC-8・M11 の 2 を `s1_tab_guard` が縛る）。
//!   見えているかは、自窓が見えているか・自窓が cloak されていないか・画面がロックされていないか、だけで読む
//!   （最前面の窓は、ウィンドウの全画面のアプリより上に出るので、前面の窓の矩形は読まない）。
//!   ⚠️ 排他的全画面（ゲームなど）や他の最前面の窓に覆われていても「見えていた」と数えうる（読める範囲の限界）。

use super::LABEL;
use crate::s1_tab::{geometry, TabView};
use std::sync::atomic::{AtomicBool, AtomicIsize, AtomicU64, Ordering};
use std::sync::{mpsc, Mutex};
use std::time::{Duration, Instant};
use tauri::{AppHandle, Emitter, Manager, Wry};
use windows::Win32::Foundation::{HANDLE, HWND, LPARAM, LRESULT, RECT, WPARAM};
use windows::Win32::Graphics::Dwm::{DwmGetWindowAttribute, DWMWA_CLOAKED};
use windows::Win32::System::StationsAndDesktops::{
    CloseDesktop, GetUserObjectInformationW, OpenInputDesktop, DESKTOP_ACCESS_FLAGS,
    DESKTOP_CONTROL_FLAGS, UOI_NAME,
};
use windows::Win32::UI::Shell::{DefSubclassProc, SetWindowSubclass};
use windows::Win32::UI::WindowsAndMessaging::{
    GetWindowDisplayAffinity, GetWindowLongPtrW, GetWindowRect, IsWindowVisible,
    SetWindowDisplayAffinity, SetWindowLongPtrW, SetWindowPos, ShowWindow, SystemParametersInfoW,
    GWL_EXSTYLE, HWND_TOPMOST, MA_NOACTIVATE, SPI_GETWORKAREA, SWP_FRAMECHANGED, SWP_NOACTIVATE,
    SWP_NOMOVE, SWP_NOSIZE, SWP_NOZORDER, SW_HIDE, SW_SHOWNOACTIVATE,
    SYSTEM_PARAMETERS_INFO_UPDATE_FLAGS, WDA_EXCLUDEFROMCAPTURE, WM_MOUSEACTIVATE,
    WS_EX_NOACTIVATE, WS_EX_TOOLWINDOW,
};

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
/// ロックが読めなかったことを 1 回だけ残したか。
static SESSION_WARNED: AtomicBool = AtomicBool::new(false);
/// 窓が出ている間だけ true。
static SHOWN: AtomicBool = AtomicBool::new(false);
/// 見張りのスレッドが生きている（1 本だけ）。
static PROBE_RUNNING: AtomicBool = AtomicBool::new(false);
/// 動きの世代（新しい形が来たら前の動きを止める）。
static MOTION_GEN: AtomicU64 = AtomicU64::new(0);
/// 窓が伸びきった大きさに達している（見張りが読む・動きが書く）。
static AT_EXTENDED: AtomicBool = AtomicBool::new(false);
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
    // SAFETY: `h` は生きた窓。WDA_EXCLUDEFROMCAPTURE は Windows 10 2004 以降で効く（以前は失敗し Err になる）。
    unsafe { SetWindowDisplayAffinity(h, WDA_EXCLUDEFROMCAPTURE) }
        .map_err(|e| format!("SetWindowDisplayAffinity failed: {e}"))?;
    check_excluded_from_capture(h)?;
    HWND_RAW.store(h.0 as isize, Ordering::Release);
    Ok(())
}

/// 拡張スタイルに `WS_EX_NOACTIVATE | WS_EX_TOOLWINDOW` を足し、読み返す。
fn set_no_activate_style(h: HWND) -> Result<(), String> {
    let want = (WS_EX_NOACTIVATE.0 | WS_EX_TOOLWINDOW.0) as isize;
    // SAFETY: `h` は生きた窓。拡張スタイルを読み、足して書き、枠の変更を知らせる（位置・大きさ・順は変えない）。
    let now = unsafe {
        let ex = GetWindowLongPtrW(h, GWL_EXSTYLE);
        SetWindowLongPtrW(h, GWL_EXSTYLE, ex | want);
        let _ = SetWindowPos(
            h,
            None,
            0,
            0,
            0,
            0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED,
        );
        GetWindowLongPtrW(h, GWL_EXSTYLE)
    };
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
    // SAFETY: サブクラスの既定の処理へそのまま渡す（同じ窓・同じ引数）。
    unsafe { DefSubclassProc(hwnd, msg, wparam, lparam) }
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
    AT_EXTENDED.store(false, Ordering::Release);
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
    let mut now = RECT::default();
    // SAFETY: `h` は生きた窓。矩形をこの関数の中の RECT に読むだけ。
    let same = unsafe { GetWindowRect(h, &mut now) }.is_ok()
        && (
            now.left,
            now.top,
            now.right - now.left,
            now.bottom - now.top,
        ) == (x, y, cw, ch);
    if same && !topmost {
        return true;
    }
    let mut flags = SWP_NOACTIVATE;
    if !topmost {
        flags |= SWP_NOZORDER;
    }
    // SAFETY: `h` は生きた窓。位置と大きさを決める（焦点は動かさない）。
    unsafe { SetWindowPos(h, HWND_TOPMOST, x, y, cw, ch, flags) }.is_ok()
}

/// 窓を出す（焦点を取らない）。メインスレッドから呼ぶ。
fn show_at(app: &AppHandle<Wry>, w: f64, hgt: f64) -> Result<(), String> {
    let h = hwnd().ok_or_else(|| "window is not available".to_string())?;
    // 出すたびに共有から外れているかを読み返す（fail-closed）。
    check_excluded_from_capture(h)?;
    if !set_frame(app, h, w, hgt, true) {
        return Err("no work area or monitor scale".to_string());
    }
    // SAFETY: `h` は生きた窓。焦点を取らずに見せる（戻り値は前に見えていたか）。
    let _ = unsafe { ShowWindow(h, SW_SHOWNOACTIVATE) };
    Ok(())
}

/// 新しい形を窓に当てる（`lib.rs` の `s1_tab_sync` が `S1_TAB` を持ったまま、形の変わったときだけ呼ぶ）。
pub fn apply(app: &AppHandle<Wry>, view: TabView) {
    if BUILD_FAILED.load(Ordering::Acquire) {
        return;
    }
    let gen = MOTION_GEN.fetch_add(1, Ordering::SeqCst) + 1;
    let (from_view, from_size) = {
        let mut g = target_lock();
        let prev = *g;
        g.0 = view;
        prev
    };
    AT_EXTENDED.store(false, Ordering::Release);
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
    if !SHOWN.load(Ordering::Acquire) || !from_view.visible {
        let handle = app.clone();
        let dispatched = app.run_on_main_thread(move || {
            if MOTION_GEN.load(Ordering::SeqCst) != gen {
                return;
            }
            match show_at(&handle, to_size.0, to_size.1) {
                Ok(()) => {
                    target_lock().1 = to_size;
                    AT_EXTENDED.store(view.extended, Ordering::Release);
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
    // 出ていれば、前の大きさから次の大きさへ段で動かす。
    let total = Duration::from_millis(geometry::duration_ms(from_view, view));
    let app = app.clone();
    let spawned = std::thread::Builder::new()
        .name("gse-s1-tab-motion".to_string())
        .spawn(move || motion(app, gen, from_size, to_size, total, view.extended));
    if spawned.is_err() {
        warn_once(&WARNED, "motion thread could not start");
    }
}

/// 大きさを `from` から `to` へ `total` かけて段で動かす。新しい形が来たら（世代が変わったら）止める。
fn motion(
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
                let _ = tx.send(false);
                return;
            }
            let ok = hwnd().is_some_and(|h| set_frame(&handle, h, size.0, size.1, false));
            if ok {
                target_lock().1 = size;
                if done {
                    AT_EXTENDED.store(extended, Ordering::Release);
                }
            }
            let _ = tx.send(ok);
        });
        if dispatched.is_err() {
            warn_once(&WARNED, "motion stopped: main thread is not available");
            return;
        }
        match rx.recv_timeout(STEP_EVERY * 10) {
            Ok(true) => misses = 0,
            // 新しい形が来た・隠した・窓が無い（その経路が後を引き受ける）
            Ok(false) => return,
            Err(mpsc::RecvTimeoutError::Disconnected) => return,
            // 待ち切れ: 次の段（時間の進んだ大きさ）でやり直す。続けば諦めて警告を残す。
            Err(mpsc::RecvTimeoutError::Timeout) => {
                misses += 1;
                if misses >= MAX_MISSES {
                    warn_once(&WARNED, "motion stopped: main thread did not answer");
                    return;
                }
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
fn tab_seen(window_visible: bool, cloaked: Option<bool>, locked: Option<bool>) -> bool {
    window_visible && cloaked == Some(false) && locked == Some(false)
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
            warn_once(&SESSION_WARNED, "input desktop unavailable");
        }
        // 置き直し（タスクバーの移動・倍率の変更）と自窓の読みはメインスレッドで行う。
        let (tx, rx) = mpsc::channel();
        let handle = app.clone();
        let dispatched = app.run_on_main_thread(move || {
            let Some(h) = hwnd() else { return };
            if !SHOWN.load(Ordering::Acquire) {
                return;
            }
            let size = target_lock().1;
            let placed = set_frame(&handle, h, size.0, size.1, false);
            // SAFETY: `h` は生きた自窓。見えているかを問うだけ。
            let visible = placed && unsafe { IsWindowVisible(h) }.as_bool();
            let _ = tx.send((visible, is_cloaked(h)));
        });
        // 読めなかった刻みは見えていない側に倒す。
        let (visible, cloaked) = if dispatched.is_ok() {
            rx.recv_timeout(PROBE_EVERY * 4).unwrap_or((false, None))
        } else {
            (false, None)
        };
        let seen = tab_seen(visible, cloaked, locked);
        let applied = SHOWN.load(Ordering::Acquire) && AT_EXTENDED.load(Ordering::Acquire);
        crate::s1_tab_presence_sample(applied, seen);
    }
}

#[cfg(test)]
mod tests {
    use super::tab_seen;

    #[test]
    fn unreadable_reads_count_as_not_seen() {
        assert!(tab_seen(true, Some(false), Some(false)));
        assert!(!tab_seen(false, Some(false), Some(false)));
        assert!(!tab_seen(true, Some(true), Some(false)), "cloak");
        assert!(!tab_seen(true, Some(false), Some(true)), "ロック");
        assert!(!tab_seen(true, None, Some(false)), "cloak が読めない");
        assert!(!tab_seen(true, Some(false), None), "ロックが読めない");
    }
}
