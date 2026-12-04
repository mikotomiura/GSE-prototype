//! 段 1 のしおりのメモの欄の窓（ADR-060 D5・配る前の条件 16・判断 6〜8）。純粋な部分は `s1_memo`。
//!
//! 右の縁のタブの左に、一行の欄の小さな窓（`s1-memo`）を出す。
//!
//! - 書く（`Mode::Write`）: しおりを挟んだ直後に出し、**焦点を取る**（打たせるのが目的）。閉じたら隠し、焦点を返す。
//!   - macOS: 非アクティブの NSPanel（`overlay_panel::convert_overlay_to_panel`・アプリを前に出さない印）を、出す間だけ
//!     key にする。非アクティブの NSPanel は、アプリを前に出さずに key になれ、隠すと key は前のアプリの窓へ戻る。
//!     ⚠️ overlay は IME の件で key にしない（`overlay_panel.rs`）。この窓は打たせるのが目的なので key にするが、
//!     Floating より上へ上げない（tauri-nspanel #104 の IME の件）。
//!   - Windows: 焦点を取る窓として出す（`set_focus`）。隠すと Windows が前の窓へ焦点を返す。
//! - 見せる（`Mode::Read`）: しおりを戻したとき、窓の中にメモが残っていれば一度だけ見せる。焦点を取らない。
//! - ★ 両 OS とも画面の共有・収録に写さない。出すたびに読み返し、外れていなければ出さない（fail-closed・タブと同じ）。
//! - ★ メモの文字はこの層にも来ない（窓の webview の中だけ・`s1_memo` の約束）。
//! - 窓は壊さない（NSPanel を壊すとプロセスが落ちる・webview の中のメモが消える）。閉じる要求は隠すだけにする。

/// メモの窓の label。
const LABEL: &str = crate::s1_memo::WINDOW_LABEL;

/// 窓の大きさ（論理の点）。一行の欄とボタンが入る大きさ。
pub const WIDTH: f64 = 380.0;
pub const HEIGHT: f64 = 84.0;
/// 右の縁からの離れ（タブの左に置く・論理の点）。
pub const RIGHT_MARGIN: f64 = 56.0;

/// 窓の出し方。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Mode {
    /// 書く（焦点を取る）。
    Write,
    /// 見せる（焦点を取らない）。
    Read,
}

/// 右の縁（`right`）と縦の中ほど（`mid_y`）から、窓の左下（macOS）・左上（Windows）の原点を決める。
/// 縦は中ほどに窓の中ほどを合わせるので、どちらの座標系でも同じ式になる。
pub fn origin(right: f64, mid_y: f64, scale: f64) -> (f64, f64) {
    (
        right - (WIDTH + RIGHT_MARGIN) * scale,
        mid_y - HEIGHT * scale / 2.0,
    )
}

#[cfg(target_os = "macos")]
mod imp {
    use super::*;
    use std::sync::atomic::{AtomicBool, Ordering};
    use tauri::{AppHandle, Manager, Wry};
    use tauri_nspanel::ManagerExt;

    /// `setup()` で窓を作れなかった（以後は出さない）。
    static BUILD_FAILED: AtomicBool = AtomicBool::new(false);
    /// 「作れなかった」警告を出した（1 走行に 1 回）。
    static WARNED: AtomicBool = AtomicBool::new(false);

    fn warn_once(reason: &str) {
        if !WARNED.swap(true, Ordering::AcqRel) {
            tracing::warn!("s1 memo window: {}", reason);
        }
    }

    fn ns_window(window: &tauri::WebviewWindow<Wry>) -> Result<&objc2_app_kit::NSWindow, String> {
        let ptr = window
            .ns_window()
            .map_err(|e| format!("ns_window failed: {e}"))?;
        if ptr.is_null() {
            return Err("ns_window is null".to_string());
        }
        // SAFETY: Tauri が返す NSWindow のポインタで、この窓は壊さない（隠すだけ）のでアプリの終了まで生きている。
        //   呼び出しはすべてメインスレッド（setup と run_on_main_thread の中）で行う。
        Ok(unsafe { &*(ptr as *const objc2_app_kit::NSWindow) })
    }

    /// `setup()`（メインスレッド）から呼ぶ。窓を隠したまま作り、NSPanel にして共有から外す。
    pub fn setup(app: &tauri::App<Wry>) {
        let window = match tauri::WebviewWindowBuilder::new(
            app,
            LABEL,
            tauri::WebviewUrl::App("index.html".into()),
        )
        .title("GSE")
        .inner_size(WIDTH, HEIGHT)
        .resizable(false)
        .decorations(false)
        .transparent(true)
        .shadow(false)
        .skip_taskbar(true)
        .focused(false)
        .visible(false)
        .accept_first_mouse(true)
        // 隠している間も、モードの知らせを取りこぼさない（タブと同じ）。
        .background_throttling(tauri::utils::config::BackgroundThrottlingPolicy::Disabled)
        .build()
        {
            Ok(w) => w,
            Err(e) => {
                BUILD_FAILED.store(true, Ordering::Release);
                warn_once(&format!("unavailable: window could not be built: {e}"));
                return;
            }
        };
        let handle = app.handle().clone();
        window.on_window_event(move |event| {
            if let tauri::WindowEvent::CloseRequested { api, .. } = event {
                api.prevent_close();
                hide_now(&handle);
            }
        });
        if let Err(e) = make_panel(app.handle(), &window) {
            BUILD_FAILED.store(true, Ordering::Release);
            warn_once(&format!("unavailable: {e}"));
            hide_now(app.handle());
        }
    }

    fn make_panel(app: &AppHandle<Wry>, window: &tauri::WebviewWindow<Wry>) -> Result<(), String> {
        crate::overlay_panel::convert_overlay_to_panel(window)
            .map_err(|e| format!("NSPanel conversion failed: {e}"))?;
        let panel = app
            .get_webview_panel(LABEL)
            .map_err(|_| "panel is not available".to_string())?;
        panel.set_ignore_mouse_events(false);
        let ns = ns_window(window)?;
        ns.setCollectionBehavior(
            objc2_app_kit::NSWindowCollectionBehavior::CanJoinAllSpaces
                | objc2_app_kit::NSWindowCollectionBehavior::Stationary
                | objc2_app_kit::NSWindowCollectionBehavior::IgnoresCycle
                | objc2_app_kit::NSWindowCollectionBehavior::FullScreenAuxiliary,
        );
        window
            .set_content_protected(true)
            .map_err(|e| format!("set_content_protected failed: {e}"))?;
        if ns.sharingType() != objc2_app_kit::NSWindowSharingType::None {
            return Err("sharingType read back is not None (fail-closed)".to_string());
        }
        Ok(())
    }

    fn hide_now(app: &AppHandle<Wry>) {
        match app.get_webview_panel(LABEL) {
            Ok(panel) => {
                panel.resign_key_window();
                panel.order_out(None);
            }
            Err(_) => {
                if let Some(w) = app.get_webview_window(LABEL) {
                    let _ = w.hide();
                }
            }
        }
    }

    /// 主画面の使える領域の右端と縦の中ほど（点・AppKit の座標）。メインスレッドから呼ぶ。
    fn anchor() -> Option<(f64, f64)> {
        let mtm = objc2::MainThreadMarker::new()?;
        let screen = objc2_app_kit::NSScreen::screens(mtm).firstObject()?;
        let vf = screen.visibleFrame();
        Some((
            vf.origin.x + vf.size.width,
            vf.origin.y + vf.size.height / 2.0,
        ))
    }

    /// 出す。メインスレッドから呼ぶ。
    fn show_now(app: &AppHandle<Wry>, mode: Mode) -> Result<(), String> {
        if BUILD_FAILED.load(Ordering::Acquire) {
            return Err("window is not available".to_string());
        }
        let window = app
            .get_webview_window(LABEL)
            .ok_or_else(|| "window is not available".to_string())?;
        let panel = app
            .get_webview_panel(LABEL)
            .map_err(|_| "panel is not available".to_string())?;
        let ns = ns_window(&window)?;
        // 出すたびに共有から外れているかを読み返す（fail-closed）。
        if ns.sharingType() != objc2_app_kit::NSWindowSharingType::None {
            return Err("sharingType read back is not None (fail-closed)".to_string());
        }
        let (right, mid_y) = anchor().ok_or_else(|| "no main screen".to_string())?;
        let (x, y) = origin(right, mid_y, 1.0);
        ns.setFrame_display(
            objc2_foundation::NSRect::new(
                objc2_foundation::NSPoint::new(x, y),
                objc2_foundation::NSSize::new(WIDTH, HEIGHT),
            ),
            true,
        );
        ns.orderFrontRegardless();
        match mode {
            // ★ 非アクティブのパネルを key にする（アプリは前に出ない・前のアプリは active のまま）
            Mode::Write => panel.make_key_window(),
            Mode::Read => panel.resign_key_window(),
        }
        Ok(())
    }

    /// 出す（メインスレッドへ回す）。出せなかったら `on_fail` を呼ぶ（書く欄なら区間を閉じる）。
    pub fn show(app: &AppHandle<Wry>, mode: Mode, on_fail: fn(&AppHandle<Wry>)) {
        let handle = app.clone();
        let queued = app.run_on_main_thread(move || {
            if let Err(e) = show_now(&handle, mode) {
                warn_once(&format!("could not show: {e}"));
                hide_now(&handle);
                on_fail(&handle);
            }
        });
        if queued.is_err() {
            warn_once("could not reach the main thread");
            on_fail(app);
        }
    }

    /// 隠す（メインスレッドへ回す）。
    pub fn hide(app: &AppHandle<Wry>) {
        let handle = app.clone();
        let _ = app.run_on_main_thread(move || hide_now(&handle));
    }
}

#[cfg(target_os = "macos")]
pub use imp::{hide, setup, show};

// Windows の窓の層（`WDA_EXCLUDEFROMCAPTURE` の読み返し・焦点を取らずに見せる）。作り方の約束は macOS と同じ。
#[cfg(windows)]
mod imp_windows {
    use super::*;
    use std::sync::atomic::{AtomicBool, AtomicIsize, Ordering};
    use tauri::{AppHandle, Manager, Wry};
    use windows::Win32::Foundation::HWND;
    use windows::Win32::UI::WindowsAndMessaging::{
        GetWindowDisplayAffinity, SetWindowDisplayAffinity, ShowWindow, SW_HIDE, SW_SHOWNOACTIVATE,
        WDA_EXCLUDEFROMCAPTURE,
    };

    static BUILD_FAILED: AtomicBool = AtomicBool::new(false);
    static WARNED: AtomicBool = AtomicBool::new(false);
    /// `setup()` で覚えた HWND（0 は無し）。
    static HWND_RAW: AtomicIsize = AtomicIsize::new(0);

    fn warn_once(reason: &str) {
        if !WARNED.swap(true, Ordering::AcqRel) {
            tracing::warn!("s1 memo window: {}", reason);
        }
    }

    fn hwnd() -> Option<HWND> {
        match HWND_RAW.load(Ordering::Acquire) {
            0 => None,
            raw => Some(HWND(raw as _)),
        }
    }

    /// `setup()`（メインスレッド）から呼ぶ。窓を隠したまま作り、共有から外す。
    pub fn setup(app: &tauri::App<Wry>) {
        let window = match tauri::WebviewWindowBuilder::new(
            app,
            LABEL,
            tauri::WebviewUrl::App("index.html".into()),
        )
        .title("GSE")
        .inner_size(WIDTH, HEIGHT)
        .resizable(false)
        .decorations(false)
        .transparent(true)
        .shadow(false)
        .skip_taskbar(true)
        .focused(false)
        .visible(false)
        .always_on_top(true)
        .background_throttling(tauri::utils::config::BackgroundThrottlingPolicy::Disabled)
        .build()
        {
            Ok(w) => w,
            Err(e) => {
                BUILD_FAILED.store(true, Ordering::Release);
                warn_once(&format!("unavailable: window could not be built: {e}"));
                return;
            }
        };
        let handle = app.handle().clone();
        window.on_window_event(move |event| {
            if let tauri::WindowEvent::CloseRequested { api, .. } = event {
                api.prevent_close();
                hide_now(&handle);
            }
        });
        if let Err(e) = exclude_from_capture(&window) {
            BUILD_FAILED.store(true, Ordering::Release);
            warn_once(&format!("unavailable: {e}"));
            hide_now(app.handle());
        }
    }

    fn exclude_from_capture(window: &tauri::WebviewWindow<Wry>) -> Result<(), String> {
        // Tauri の `hwnd()` は windows 0.61 の HWND。本クレートの windows 0.58 の HWND と同じ配置なので
        // 生ポインタで作り直す（`s1_tab_window_windows.rs` と同じ）。
        let h = HWND(window.hwnd().map_err(|e| format!("hwnd failed: {e}"))?.0);
        if h.is_invalid() {
            return Err("hwnd is null".to_string());
        }
        // SAFETY: `h` はこのスレッド（メインスレッド＝窓を作ったスレッド）が持つ生きた窓。
        unsafe { SetWindowDisplayAffinity(h, WDA_EXCLUDEFROMCAPTURE) }
            .map_err(|e| format!("SetWindowDisplayAffinity failed: {e}"))?;
        check_excluded_from_capture(h)?;
        HWND_RAW.store(h.0 as isize, Ordering::Release);
        Ok(())
    }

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

    fn hide_now(app: &AppHandle<Wry>) {
        match hwnd() {
            // SAFETY: `setup()` で覚えた生きた窓を隠すだけ。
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

    fn show_now(app: &AppHandle<Wry>, mode: Mode) -> Result<(), String> {
        if BUILD_FAILED.load(Ordering::Acquire) {
            return Err("window is not available".to_string());
        }
        let h = hwnd().ok_or_else(|| "window is not available".to_string())?;
        check_excluded_from_capture(h)?;
        let window = app
            .get_webview_window(LABEL)
            .ok_or_else(|| "window is not available".to_string())?;
        let monitor = window
            .primary_monitor()
            .map_err(|e| format!("primary_monitor failed: {e}"))?
            .ok_or_else(|| "no primary monitor".to_string())?;
        let scale = monitor.scale_factor();
        let area = monitor.work_area();
        let right = f64::from(area.position.x) + f64::from(area.size.width);
        let mid_y = f64::from(area.position.y) + f64::from(area.size.height) / 2.0;
        let (x, y) = origin(right, mid_y, scale);
        window
            .set_position(tauri::PhysicalPosition::new(
                x.round() as i32,
                y.round() as i32,
            ))
            .map_err(|e| format!("set_position failed: {e}"))?;
        match mode {
            Mode::Write => {
                window.show().map_err(|e| format!("show failed: {e}"))?;
                window
                    .set_focus()
                    .map_err(|e| format!("set_focus failed: {e}"))?;
            }
            Mode::Read => {
                // SAFETY: `h` は生きた窓。焦点を取らずに見せる。
                let _ = unsafe { ShowWindow(h, SW_SHOWNOACTIVATE) };
            }
        }
        Ok(())
    }

    /// 出す（メインスレッドへ回す）。出せなかったら `on_fail` を呼ぶ。
    pub fn show(app: &AppHandle<Wry>, mode: Mode, on_fail: fn(&AppHandle<Wry>)) {
        let handle = app.clone();
        let queued = app.run_on_main_thread(move || {
            if let Err(e) = show_now(&handle, mode) {
                warn_once(&format!("could not show: {e}"));
                hide_now(&handle);
                on_fail(&handle);
            }
        });
        if queued.is_err() {
            warn_once("could not reach the main thread");
            on_fail(app);
        }
    }

    /// 隠す（メインスレッドへ回す）。
    pub fn hide(app: &AppHandle<Wry>) {
        let handle = app.clone();
        let _ = app.run_on_main_thread(move || hide_now(&handle));
    }
}

#[cfg(windows)]
pub use imp_windows::{hide, setup, show};

#[cfg(test)]
mod tests {
    use super::*;

    /// 窓はタブの左（右の縁から離れた所）で、縦の中ほどに置く。倍率で同じ形に伸びる。
    #[test]
    fn origin_puts_the_window_left_of_the_tab_at_mid_height() {
        let (x, y) = origin(1440.0, 450.0, 1.0);
        assert_eq!(x, 1440.0 - WIDTH - RIGHT_MARGIN);
        assert_eq!(y, 450.0 - HEIGHT / 2.0);
        let (x2, y2) = origin(2880.0, 900.0, 2.0);
        assert_eq!((x2, y2), (x * 2.0, y * 2.0));
    }
}
