//! 段 1 のしおりのメモの欄の窓（ADR-060 D5・配る前の条件 16・判断 6〜8）。純粋な部分は `s1_memo`。
//!
//! 右の縁のタブの左に、一行の欄の小さな窓（`s1-memo`）を出す。
//!
//! - 書く（`Mode::Write`）: しおりを挟んだ直後に出し、**焦点を取る**（打たせるのが目的）。閉じたら隠し、焦点を返す。
//!   - macOS: 非アクティブの NSPanel（`overlay_panel::convert_overlay_to_panel`・アプリを前に出さない印）を、出す間だけ
//!     key にする。非アクティブの NSPanel は、アプリを前に出さずに key になれ、隠すと key は前のアプリの窓へ戻る。
//!     ⚠️ overlay は IME の件で key にしない（`overlay_panel.rs`）。この窓は打たせるのが目的なので key にするが、
//!     Floating より上へ上げない（tauri-nspanel #104 の IME の件）。
//!   - Windows: 焦点を取る窓として出す（`set_focus`）。⚠️ `SW_HIDE` だけでは Windows は z 順の次の窓（タブ）を
//!     前面にし、閉じた直後の打鍵が行き場を失った（G-GEAR の下見・2026-12-05）。そこで出す前の前面の窓を覚え、
//!     隠す**前に**その窓を前面へ戻す（[`focus_to_remember`]・[`should_restore_focus`]）。HWND は取っ手にすぎず、
//!     記録・applog に出さない。他の窓の中身・名前・持ち主のプロセスは読まない。
//! - 見せる（`Mode::Read`）: しおりを戻したとき、窓の中にメモが残っていれば一度だけ見せる。焦点を取らない。
//! - ★ 両 OS とも画面の共有・収録に写さない。**出すたびにかけ直してから**読み返し、外れていれば出さない
//!   （fail-closed・タブと同じ）。⚠️ Windows では隠した後に affinity が `0x0` に外れていた（G-GEAR の下見・
//!   2026-12-05。どの段で外れるかは切り分けていない）ので、かけるのを `setup()` の 1 回にしない。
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

/// 書く欄を出す前の前面の窓（`fg`）のうち、閉じたときに焦点を戻す先として覚えるもの（0 は覚えない）。
/// 前面が無い・自分の窓（メモ・タブ）なら覚えない。値は HWND の数（取っ手）で、記録には出さない。
#[cfg_attr(not(windows), allow(dead_code))]
pub(crate) fn focus_to_remember(fg: isize, memo: isize, tab: isize) -> isize {
    if fg == 0 || fg == memo || fg == tab {
        0
    } else {
        fg
    }
}

/// 書く欄を隠すときに、覚えた窓（`prev`）へ焦点を戻すか。
///
/// 戻すのは、前面がまだ自分の側（メモの窓・タブ・前面なし）にあるときだけ。ユーザーが自分で別の窓へ移った
/// （欄の外を押した）なら奪い返さない。覚えた窓が無い・もう無い（`prev_alive` が偽）なら戻さない。
#[cfg_attr(not(windows), allow(dead_code))]
pub(crate) fn should_restore_focus(
    fg: isize,
    memo: isize,
    tab: isize,
    prev: isize,
    prev_alive: bool,
) -> bool {
    let ours = fg == 0 || fg == memo || (tab != 0 && fg == tab);
    prev != 0 && prev != memo && prev != tab && prev_alive && ours
}

/// macOS: 欄を隠した後に GSE を退かせるか（M1・判断 9）。退かせるのは、見えていた欄（`was_shown`）を隠すときで、
/// 出す前に研究者が GSE の窓を使っていなかった（`in_use_before` が偽）、かつ隠す時点でも使っていない
/// （`in_use_now` が偽・欄が出ている間に研究者が GSE の主窓へ移っていない）ときだけ。
#[cfg_attr(not(target_os = "macos"), allow(dead_code))]
pub(crate) fn should_let_go(was_shown: bool, in_use_before: bool, in_use_now: bool) -> bool {
    was_shown && !in_use_before && !in_use_now
}

#[cfg(target_os = "macos")]
mod imp {
    use super::*;
    use std::sync::atomic::{AtomicBool, Ordering};
    use tauri::{AppHandle, Manager, Wry};
    use tauri_nspanel::ManagerExt;

    /// `setup()` で窓を作れなかった（以後は出さない）。
    static BUILD_FAILED: AtomicBool = AtomicBool::new(false);
    /// 警告を出した（1 走行に 1 回・最初の 1 件だけ。作れなかった・出せなかった・M1 の読みの失敗が同じ旗を使う）。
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
                // 窓のイベントを配っている間に窓の取っ手を読まない（`app_in_use`）。メインスレッドへ回して隠す
                hide(&handle);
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

    /// 欄を出す前に、研究者が GSE の窓（主窓・招待の設定の窓）を使っていたか。偽なら、隠した後に GSE を退かせる
    /// （M1・判断 9）。書くのは `show_now`（見えていないときだけ）、読んで消すのは `hide_now` の 1 か所ずつ。
    static WAS_IN_USE: AtomicBool = AtomicBool::new(false);

    /// 研究者が使う GSE の窓の label（主窓・招待の設定の窓）。パネル（欄・タブ・overlay・手跡の帯）と手跡の背景の窓は
    /// 入れない（背景の窓が key に残ったときに「使っていた」と読まない・/cross-review の code-reviewer）。
    const IN_USE_LABELS: [&str; 2] = ["main", "invitation-settings"];

    /// GSE が active で、key の窓が研究者の使う GSE の窓（[`IN_USE_LABELS`]）か。メインスレッドから呼ぶ。
    /// ★ 読むのは自分のアプリの状態だけ（他のアプリは読まない）。
    fn app_in_use(app: &AppHandle<Wry>) -> bool {
        let Some(mtm) = objc2::MainThreadMarker::new() else {
            warn_once("not on the main thread: cannot read whether GSE is in use");
            return false;
        };
        let nsapp = objc2_app_kit::NSApplication::sharedApplication(mtm);
        let Some(key) = nsapp.keyWindow().filter(|_| nsapp.isActive()) else {
            return false;
        };
        let key = objc2::rc::Retained::as_ptr(&key) as usize;
        IN_USE_LABELS.iter().any(|label| {
            app.get_webview_window(label)
                .and_then(|w| match w.ns_window() {
                    Ok(p) => Some(p),
                    Err(e) => {
                        warn_once(&format!("ns_window failed for {label}: {e}"));
                        None
                    }
                })
                .is_some_and(|p| p as usize == key)
        })
    }

    fn hide_now(app: &AppHandle<Wry>) {
        match app.get_webview_panel(LABEL) {
            Ok(panel) => {
                let was_shown = panel.is_visible();
                let in_use_now = app_in_use(app);
                panel.resign_key_window();
                panel.order_out(None);
                let in_use_before = WAS_IN_USE.swap(false, Ordering::AcqRel);
                // ★ M1（判断 9・2026-12-06 開発版で測った）: 欄を key にすると前面のアプリはそのままでも GSE が
                //   active になり、隠しても active のまま key が GSE の別の窓へ移って、打鍵が前面のアプリへ届かなかった。
                //   隠した後に GSE を退かせると、キーボードは前面のアプリへ戻る。退かせない場合は `should_let_go`。
                if should_let_go(was_shown, in_use_before, in_use_now) {
                    let Some(mtm) = objc2::MainThreadMarker::new() else {
                        warn_once("not on the main thread: cannot let GSE go after hiding");
                        return;
                    };
                    objc2_app_kit::NSApplication::sharedApplication(mtm).deactivate();
                }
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
        // 出すたびに共有から外し直してから読み返す（fail-closed）。Windows では隠すと外れていたので、
        // macOS でも `setup()` の 1 回に頼らない（macOS で外れるかは確かめていない）。
        window
            .set_content_protected(true)
            .map_err(|e| format!("set_content_protected failed: {e}"))?;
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
        // 出す前に、研究者が GSE を使っていたかを覚える（隠すときに退かせるか・M1・判断 9）。見えている間に出し直した
        // ときは覚え直さない（欄が key だと「使っていない」と読み、最初の値を上書きする・/cross-review の Codex）。
        if !ns.isVisible() {
            WAS_IN_USE.store(app_in_use(app), Ordering::Release);
        }
        ns.orderFrontRegardless();
        match mode {
            // ★ 非アクティブのパネルを key にする（アプリは前に出ない・前のアプリは active のまま）
            Mode::Write => panel.make_key_window(),
            Mode::Read => panel.resign_key_window(),
        }
        // 出した後にも読み返す（外れる段を切り分けていないので、出す段で外れても見逃さない）。
        // 外れていれば Err（呼び出し側が隠して `on_fail` を呼ぶ）。
        if ns.sharingType() != objc2_app_kit::NSWindowSharingType::None {
            return Err(
                "sharingType read back after showing is not None (fail-closed)".to_string(),
            );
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
        GetForegroundWindow, GetWindowDisplayAffinity, IsWindow, SetForegroundWindow,
        SetWindowDisplayAffinity, ShowWindow, SW_HIDE, SW_SHOWNOACTIVATE, WDA_EXCLUDEFROMCAPTURE,
    };

    static BUILD_FAILED: AtomicBool = AtomicBool::new(false);
    static WARNED: AtomicBool = AtomicBool::new(false);
    /// `setup()` で覚えた HWND（0 は無し）。
    static HWND_RAW: AtomicIsize = AtomicIsize::new(0);
    /// 書く欄を出す前の前面の窓（0 は無し）。隠すときに 1 度だけ取り出す。★ 取っ手だけで、記録に出さない。
    static PREV_FG: AtomicIsize = AtomicIsize::new(0);
    /// 焦点を戻せなかった警告（1 走行に 1 回・他の警告に埋もれさせない）。
    static FOCUS_WARNED: AtomicBool = AtomicBool::new(false);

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
        apply_exclusion(h)?;
        HWND_RAW.store(h.0 as isize, Ordering::Release);
        Ok(())
    }

    /// 共有から外し、読み返す。`setup()` と、出すたび（`show_now`）に呼ぶ。
    fn apply_exclusion(h: HWND) -> Result<(), String> {
        // SAFETY: `h` はこのプロセスのメインスレッド（窓を作ったスレッド）が持つ生きた最上位の窓。
        unsafe { SetWindowDisplayAffinity(h, WDA_EXCLUDEFROMCAPTURE) }
            .map_err(|e| format!("SetWindowDisplayAffinity failed: {e}"))?;
        check_excluded_from_capture(h)
    }

    /// 前面の窓の取っ手（0 は無し）。★ 取っ手を比べるだけで、窓の中身・名前・持ち主は読まない。
    fn foreground_raw() -> isize {
        // SAFETY: 引数なしの読み取り。前面が無いときは NULL（0）が返る。
        unsafe { GetForegroundWindow() }.0 as isize
    }

    /// 書く欄を隠す前に、出す前の前面の窓へ焦点を戻す（前面がまだ自分の側にあるときだけ）。
    /// ★ 隠す**前**に呼ぶ: 自分が前面のうちなら `SetForegroundWindow` の制限
    /// （呼ぶプロセスが前面のプロセスであること）にかからない。
    fn restore_focus(memo: HWND) {
        let prev = PREV_FG.swap(0, Ordering::AcqRel);
        if prev == 0 {
            return;
        }
        let prev_h = HWND(prev as _);
        // SAFETY: 取っ手が今も窓を指すかを読むだけ（壊れた取っ手でも安全に偽を返す）。
        let alive = unsafe { IsWindow(prev_h) }.as_bool();
        let fg = foreground_raw();
        let tab = crate::s1_tab_window::hwnd_raw();
        if !should_restore_focus(fg, memo.0 as isize, tab, prev, alive) {
            return;
        }
        // SAFETY: `prev_h` は直前に IsWindow で生きていると読んだ窓。前面を移すだけ。
        if !unsafe { SetForegroundWindow(prev_h) }.as_bool()
            && !FOCUS_WARNED.swap(true, Ordering::AcqRel)
        {
            tracing::warn!("s1 memo window: could not return the focus to the previous window");
        }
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
        if let Some(h) = hwnd() {
            // 先に焦点を戻す（隠した後だと Windows が z 順の次の窓＝タブを前面にする）。
            restore_focus(h);
            // SAFETY: `setup()` で覚えた生きた窓を隠すだけ。
            let _ = unsafe { ShowWindow(h, SW_HIDE) };
        }
        // tao の「見える」の旗も下ろす。直に隠しただけだと旗が立ったままで、次の `window.show()` が何もせず
        // （tao は旗が変わったときだけ `ShowWindow` を呼ぶ）、`set_focus()` は旗を見て隠れた窓を前面にし、
        // 見えない欄が打鍵を取った（不具合 A・G-GEAR・2026-12-05）。旗が下りていれば何もしない。
        if let Some(w) = app.get_webview_window(LABEL) {
            let _ = w.hide();
        }
    }

    fn show_now(app: &AppHandle<Wry>, mode: Mode) -> Result<(), String> {
        if BUILD_FAILED.load(Ordering::Acquire) {
            return Err("window is not available".to_string());
        }
        let h = hwnd().ok_or_else(|| "window is not available".to_string())?;
        // 出すたびにかけ直してから読み返す（隠すと外れていた・G-GEAR の下見）。外れていれば出さない。
        apply_exclusion(h)?;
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
        // 閉じたときに戻す先（出す前の前面の窓）を覚える。自分の窓なら覚えない。
        // 見せる（Read）も覚える: 焦点は取らないが、「閉じる」を押すとこの窓が前面になるので、隠すときに戻す。
        let prev = focus_to_remember(
            foreground_raw(),
            h.0 as isize,
            crate::s1_tab_window::hwnd_raw(),
        );
        // 0（前面が自分の窓・前面なし）では上書きしない: 見せる窓を押して前面にした後に挟んでも、
        // 見せる窓を出したときに覚えた元の窓を失わない。隠すたびに取り出して 0 に戻る。
        if prev != 0 {
            PREV_FG.store(prev, Ordering::Release);
        }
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
        // 出した後にも読み返す（外れる段を切り分けていないので、出す段・焦点を取る段で外れても見逃さない）。
        // 外れていれば Err（呼び出し側が隠して `on_fail` を呼ぶ）。
        check_excluded_from_capture(h)?;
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

    const MEMO: isize = 0x100;
    const TAB: isize = 0x200;
    const APP: isize = 0x300;
    const OTHER: isize = 0x400;

    /// 出す前の前面が他のアプリなら覚え、前面なし・自分の窓（メモ・タブ）なら覚えない。
    #[test]
    fn focus_to_remember_keeps_only_another_window() {
        assert_eq!(focus_to_remember(APP, MEMO, TAB), APP);
        assert_eq!(focus_to_remember(0, MEMO, TAB), 0);
        assert_eq!(focus_to_remember(MEMO, MEMO, TAB), 0);
        assert_eq!(focus_to_remember(TAB, MEMO, TAB), 0);
        // タブの窓が無い（0）ときも、他のアプリは覚える
        assert_eq!(focus_to_remember(APP, MEMO, 0), APP);
    }

    /// ★ 不具合 2・3（G-GEAR の下見）: 閉じた時に前面がまだ自分の側（メモ・タブ・前面なし）なら、元の窓へ戻す。
    #[test]
    fn focus_returns_to_the_previous_window_while_the_foreground_is_still_ours() {
        // Enter・Esc・Alt+F4・時間切れ・Tab（メモの窓が前面のまま）
        assert!(should_restore_focus(MEMO, MEMO, TAB, APP, true));
        // 戻した（タブが前面になっていた）
        assert!(should_restore_focus(TAB, MEMO, TAB, APP, true));
        // 隠す途中で前面が無い
        assert!(should_restore_focus(0, MEMO, TAB, APP, true));
    }

    /// ユーザーが自分で別の窓へ移ったら奪い返さない。覚えた窓が無い・もう無いときも戻さない。
    #[test]
    fn focus_is_not_taken_back_from_a_window_the_user_moved_to() {
        // 欄の外（他のアプリ・GSE の本体の窓）を押した
        assert!(!should_restore_focus(OTHER, MEMO, TAB, APP, true));
        // 前面がすでに元の窓（戻す要が無い）
        assert!(!should_restore_focus(APP, MEMO, TAB, APP, true));
        // 覚えた窓が無い・閉じられた
        assert!(!should_restore_focus(MEMO, MEMO, TAB, 0, true));
        assert!(!should_restore_focus(MEMO, MEMO, TAB, APP, false));
        // 覚えた先が自分の窓（壊れた値）
        assert!(!should_restore_focus(MEMO, MEMO, TAB, MEMO, true));
        assert!(!should_restore_focus(MEMO, MEMO, TAB, TAB, true));
        // タブの窓が無い（0）とき、前面が他の窓なら「タブが前面」と取り違えない
        assert!(!should_restore_focus(OTHER, MEMO, 0, APP, true));
    }

    // ---- 本文の順を縛る（Windows の窓の層は macOS ではコンパイルされないので、本文を読む） ----

    fn src() -> String {
        include_str!("s1_memo_window.rs").replace("\r\n", "\n")
    }

    /// `marker` から次の `\n    }\n`（4 字下げの関数の終わり）までを返す。
    fn body<'a>(s: &'a str, from: &str, marker: &str) -> &'a str {
        let base = s.find(from).expect("区画が無い");
        let start = base + s[base..].find(marker).expect("関数が無い");
        let end = start + s[start..].find("\n    }\n").expect("関数の終わりが無い");
        &s[start..end]
    }

    fn before(hay: &str, a: &str, b: &str) -> bool {
        match (hay.find(a), hay.find(b)) {
            (Some(i), Some(j)) => i < j,
            _ => false,
        }
    }

    /// 出す前の順・隠す前の順が守られているか（違反の一覧・空なら守られている）。
    fn order_violations(s: &str) -> Vec<&'static str> {
        let mut out = Vec::new();
        let win = body(s, "mod imp_windows {", "fn show_now(");
        if !before(win, "apply_exclusion(h)?", "window.show()")
            || !before(
                win,
                "apply_exclusion(h)?",
                "ShowWindow(h, SW_SHOWNOACTIVATE)",
            )
        {
            out.push("windows: show_now が affinity をかけ直す前に出す");
        }
        if !before(win, "focus_to_remember(", "window.show()") {
            out.push("windows: 前の前面を覚える前に出す");
        }
        if !win.ends_with("\n        check_excluded_from_capture(h)?;\n        Ok(())") {
            out.push("windows: 出した後に読み返さない");
        }
        if !win.contains("if prev != 0 {\n            PREV_FG.store(prev") {
            out.push("windows: 覚えた窓を 0 で上書きする");
        }
        let apply = body(s, "mod imp_windows {", "fn apply_exclusion(");
        if !before(
            apply,
            "SetWindowDisplayAffinity(h, WDA_EXCLUDEFROMCAPTURE)",
            "check_excluded_from_capture(h)",
        ) || !apply.ends_with("\n        check_excluded_from_capture(h)")
        {
            out.push("windows: かけ直した後に読み返していない（読み返しの結果を返さない）");
        }
        let check = body(s, "mod imp_windows {", "fn check_excluded_from_capture(");
        if !check.contains("if affinity != WDA_EXCLUDEFROMCAPTURE.0 {\n            return Err(") {
            out.push("windows: 読み返しが外れを Err にしない");
        }
        let hide = body(s, "mod imp_windows {", "fn hide_now(");
        if !before(hide, "restore_focus(h);", "ShowWindow(h, SW_HIDE)") {
            out.push("windows: 焦点を戻す前に隠す");
        }
        // 旗を下ろすのは窓の取っ手の有無によらず毎回（直す前は取っ手が無いときだけだった）。関数の最後の文であること。
        if !before(hide, "ShowWindow(h, SW_HIDE)", "let _ = w.hide();")
            || hide.matches("let _ = w.hide();").count() != 1
            || !hide.ends_with(
                "\n        if let Some(w) = app.get_webview_window(LABEL) {\n            let _ = w.hide();\n        }",
            )
            || ["return", "None =>", "else"].iter().any(|k| hide.contains(k))
        {
            out.push("windows: 直に隠した後に tao の見える旗を下ろさない");
        }
        let mac = body(s, "mod imp {", "fn show_now(");
        let read_before = "if ns.sharingType() != objc2_app_kit::NSWindowSharingType::None {\n            return Err(\"sharingType read back is not None";
        let read_after = "if ns.sharingType() != objc2_app_kit::NSWindowSharingType::None {\n            return Err(\n                \"sharingType read back after showing";
        if !before(mac, "set_content_protected(true)", read_before)
            || !before(mac, read_before, "orderFrontRegardless()")
        {
            out.push("macos: show_now が共有外しをかけ直して読み返す前に出す");
        }
        if !before(mac, "orderFrontRegardless()", read_after)
            || !mac.ends_with(
                "(fail-closed)\".to_string(),\n            );\n        }\n        Ok(())",
            )
        {
            out.push("macos: 出した後に読み返さない");
        }
        out
    }

    /// ★ 不具合 1・2: 出すたびに affinity をかけ直して読み返してから出す・隠す前に焦点を戻す。正常で緑・崩すと赤。
    #[test]
    fn show_reapplies_exclusion_and_hide_returns_focus_first() {
        let s = src();
        assert_eq!(order_violations(&s), Vec::<&str>::new());
        for (from, to, why) in [
            (
                "        apply_exclusion(h)?;\n        let window = app",
                "        let window = app",
                "かけ直しを外す",
            ),
            (
                "            restore_focus(h);\n",
                "",
                "焦点の戻しを外す",
            ),
            (
                "        if let Some(w) = app.get_webview_window(LABEL) {\n            let _ = w.hide();\n        }\n",
                "",
                "tao の見える旗を下ろさない（不具合 A）",
            ),
            (
                "        if let Some(h) = hwnd() {\n            // 先に焦点を戻す（隠した後だと Windows が z 順の次の窓＝タブを前面にする）。\n            restore_focus(h);\n            // SAFETY: `setup()` で覚えた生きた窓を隠すだけ。\n            let _ = unsafe { ShowWindow(h, SW_HIDE) };\n        }\n",
                "        if let Some(h) = hwnd() {\n            restore_focus(h);\n            let _ = unsafe { ShowWindow(h, SW_HIDE) };\n            return;\n        }\n",
                "取っ手があるときに旗を下ろさない（直す前の分かれ方・不具合 A）",
            ),
            (
                "        check_excluded_from_capture(h)?;\n        Ok(())",
                "        Ok(())",
                "出した後の読み返しを外す",
            ),
            (
                "        if prev != 0 {\n            PREV_FG.store(prev, Ordering::Release);\n        }",
                "        PREV_FG.store(prev, Ordering::Release);",
                "覚えた窓を 0 で上書きする",
            ),
            (
                "        check_excluded_from_capture(h)\n    }\n\n    /// 前面の窓の取っ手",
                "        let _ = check_excluded_from_capture(h);\n        Ok(())\n    }\n\n    /// 前面の窓の取っ手",
                "かけ直しの読み返しの結果を捨てる",
            ),
            (
                "        if affinity != WDA_EXCLUDEFROMCAPTURE.0 {\n            return Err(",
                "        if affinity == u32::MAX {\n            return Err(",
                "読み返しが外れを Err にしない",
            ),
        ] {
            assert_eq!(s.matches(from).count(), 1, "変異の場所が 1 つでない: {why}");
            let m = s.replacen(from, to, 1);
            assert!(!order_violations(&m).is_empty(), "見逃した: {why}");
        }
        // macOS の show_now の中だけを変える（`make_panel` に同じ行がある）
        let start = s.find("mod imp {").unwrap();
        let start = start + s[start..].find("fn show_now(").unwrap();
        let end = start + s[start..].find("\n    }\n").unwrap();
        for (from, to, why) in [
            (
                "        window\n            .set_content_protected(true)\n            .map_err(|e| format!(\"set_content_protected failed: {e}\"))?;\n",
                "",
                "macOS のかけ直しを外す",
            ),
            (
                "return Err(\n                \"sharingType read back after showing",
                "let _ = (\n                \"sharingType read back after showing",
                "macOS の出した後の読み返しを外す",
            ),
        ] {
            let mac = &s[start..end];
            assert_eq!(mac.matches(from).count(), 1, "変異の場所が 1 つでない: {why}");
            let m = format!("{}{}{}", &s[..start], mac.replacen(from, to, 1), &s[end..]);
            assert!(!order_violations(&m).is_empty(), "見逃した: {why}");
        }
    }

    /// 注釈の行を除き、空白をすべて取る（rustfmt の改行の違いで赤にしない）。
    fn squash(code: &str) -> String {
        code.lines()
            .filter(|l| !l.trim_start().starts_with("//"))
            .collect::<String>()
            .chars()
            .filter(|c| !c.is_whitespace())
            .collect()
    }

    /// M1（判断 9）の約束が守られているか（違反の一覧・空なら守られている）。関数の本文を丸ごと照合する
    /// （語の有無と順だけだと、足した文・包んだ条件を見逃す・/cross-review の code-reviewer）。
    fn m1_violations(s: &str) -> Vec<&'static str> {
        let mut out = Vec::new();
        let hide = body(s, "mod imp {", "fn hide_now(");
        let ok_branch = match (hide.find("Ok(panel) => {"), hide.find("Err(_) => {")) {
            (Some(i), Some(j)) if i < j => &hide[i..j],
            _ => "",
        };
        if squash(ok_branch)
            != squash(
                "Ok(panel) => {
                let was_shown = panel.is_visible();
                let in_use_now = app_in_use(app);
                panel.resign_key_window();
                panel.order_out(None);
                let in_use_before = WAS_IN_USE.swap(false, Ordering::AcqRel);
                if should_let_go(was_shown, in_use_before, in_use_now) {
                    let Some(mtm) = objc2::MainThreadMarker::new() else {
                        warn_once(\"not on the main thread: cannot let GSE go after hiding\");
                        return;
                    };
                    objc2_app_kit::NSApplication::sharedApplication(mtm).deactivate();
                }
            }",
            )
        {
            out.push("macos: hide_now が隠した後に GSE を退かせない（M1）");
        }
        if squash(body(s, "mod imp {", "fn app_in_use("))
            != squash(
                "fn app_in_use(app: &AppHandle<Wry>) -> bool {
        let Some(mtm) = objc2::MainThreadMarker::new() else {
            warn_once(\"not on the main thread: cannot read whether GSE is in use\");
            return false;
        };
        let nsapp = objc2_app_kit::NSApplication::sharedApplication(mtm);
        let Some(key) = nsapp.keyWindow().filter(|_| nsapp.isActive()) else {
            return false;
        };
        let key = objc2::rc::Retained::as_ptr(&key) as usize;
        IN_USE_LABELS.iter().any(|label| {
            app.get_webview_window(label)
                .and_then(|w| match w.ns_window() {
                    Ok(p) => Some(p),
                    Err(e) => {
                        warn_once(&format!(\"ns_window failed for {label}: {e}\"));
                        None
                    }
                })
                .is_some_and(|p| p as usize == key)
        })",
            )
        {
            out.push("macos: GSE を使っていたかの判定が違う");
        }
        if !s.contains("const IN_USE_LABELS: [&str; 2] = [\"main\", \"invitation-settings\"];") {
            out.push("macos: 使っていたと数える窓が主窓と設定の窓でない");
        }
        if !squash(body(s, "mod imp {", "fn show_now(")).contains(&squash(
            "if !ns.isVisible() {
            WAS_IN_USE.store(app_in_use(app), Ordering::Release);
        }
        ns.orderFrontRegardless();",
        )) {
            out.push("macos: 出す前に（見えていないときだけ）GSE を使っていたかを覚えない");
        }
        // 書くのは show_now の 1 か所・読んで消すのは hide_now の 1 か所だけ（宣言を合わせて 3 つ）
        let mac_layer = match (s.find("mod imp {"), s.find("mod imp_windows {")) {
            (Some(i), Some(j)) if i < j => &s[i..j],
            _ => "",
        };
        if squash(mac_layer).matches("WAS_IN_USE").count() != 3 {
            out.push("macos: WAS_IN_USE を他でも書き換える");
        }
        out
    }

    /// ★ M1（判断 10）: 使っていたと数える窓の label が、実際に作る窓の label と同じ（改名で黙って偽に倒れない）。
    #[test]
    fn the_in_use_labels_match_the_windows_gse_builds() {
        let lib = include_str!("lib.rs").replace("\r\n", "\n");
        assert!(lib.contains("const INVITATION_SETTINGS_LABEL: &str = \"invitation-settings\";"));
        let conf = include_str!("../tauri.conf.json");
        // 主窓は tauri.conf.json の窓で、label を書いていないので tauri の既定の "main" になる
        assert!(
            !conf.contains("\"label\""),
            "主窓に label が付いた: IN_USE_LABELS を直す"
        );
        assert!(
            src().contains("const IN_USE_LABELS: [&str; 2] = [\"main\", \"invitation-settings\"];")
        );
    }

    /// ★ M1（判断 9）: 退かせるかの移り変わり（/cross-review の Codex）。
    #[test]
    fn the_app_lets_go_only_after_a_shown_memo_while_nobody_used_gse() {
        // 前面の別のアプリで書いていて、欄を出して閉じた（Enter・Esc・時間切れ・表示の閉じる）
        assert!(should_let_go(true, false, false));
        // 研究者が GSE の主窓を使っていた → 出して閉じても退かせない
        assert!(!should_let_go(true, true, false));
        // 欄が出ている間に研究者が GSE の主窓へ移った（blur で閉じる）→ 退かせない
        assert!(!should_let_go(true, false, true));
        // 見えていない欄を隠す（一時停止・2 回目の隠す）→ 退かせない
        assert!(!should_let_go(false, false, false));
        assert!(!should_let_go(false, true, true));
    }

    /// ★ M1（判断 9）: macOS で欄を隠した後に GSE を退かせる。外す・順を崩す・条件を潰す・足すと赤。
    #[test]
    fn macos_hide_lets_the_app_go_after_ordering_out() {
        let s = src();
        assert_eq!(m1_violations(&s), Vec::<&str>::new());
        let start = s.find("mod imp {").unwrap();
        let end = start + s[start..].find("mod imp_windows {").unwrap();
        for (from, to, why) in [
            (
                "                    objc2_app_kit::NSApplication::sharedApplication(mtm).deactivate();\n",
                "",
                "退かせない",
            ),
            (
                "if should_let_go(was_shown, in_use_before, in_use_now) {",
                "if false {",
                "条件を潰す",
            ),
            (
                "if should_let_go(was_shown, in_use_before, in_use_now) {",
                "if should_let_go(true, in_use_before, in_use_now) {",
                "見えていなかった欄でも退かせる",
            ),
            (
                "                let in_use_now = app_in_use(app);\n",
                "                let in_use_now = false;\n",
                "隠す時点で使っているかを見ない",
            ),
            (
                "                panel.order_out(None);\n                let in_use_before",
                "                let in_use_before",
                "隠さない",
            ),
            (
                "                let in_use_before = WAS_IN_USE.swap(false, Ordering::AcqRel);\n",
                "                WAS_IN_USE.store(false, Ordering::Release);\n                let in_use_before = WAS_IN_USE.swap(false, Ordering::AcqRel);\n",
                "取り出す前に消す",
            ),
            (
                "        if !ns.isVisible() {\n            WAS_IN_USE.store",
                "        if true {\n            WAS_IN_USE.store",
                "見えている間に出し直すと覚え直す",
            ),
            (
                "        if !ns.isVisible() {\n            WAS_IN_USE.store",
                "        if false {\n            WAS_IN_USE.store",
                "覚えない",
            ),
            (
                "        ns.orderFrontRegardless();\n        match mode {",
                "        ns.orderFrontRegardless();\n        WAS_IN_USE.store(true, Ordering::Release);\n        match mode {",
                "出した後に書き換える",
            ),
            (
                "        let nsapp = objc2_app_kit::NSApplication::sharedApplication(mtm);\n        let Some(key)",
                "        return false;\n        let nsapp = objc2_app_kit::NSApplication::sharedApplication(mtm);\n        let Some(key)",
                "判定の先頭で偽を返す",
            ),
            (
                ".filter(|_| nsapp.isActive())",
                "",
                "active かを見ない",
            ),
            (
                "[\"main\", \"invitation-settings\"]",
                "[\"main\", \"handmark-stage\"]",
                "背景の窓を使っていたと数える",
            ),
        ] {
            let mac = &s[start..end];
            assert_eq!(mac.matches(from).count(), 1, "変異の場所が 1 つでない: {why}");
            let m = format!("{}{}{}", &s[..start], mac.replacen(from, to, 1), &s[end..]);
            assert!(!m1_violations(&m).is_empty(), "見逃した: {why}");
        }
    }

    /// 前面の窓は取っ手を比べるだけ。他の窓の中身・名前・持ち主・一覧を読む口を使わない（`s1_tab_guard` の口の一部）。
    #[test]
    fn the_memo_window_never_reads_other_windows() {
        let code: String = src()
            .lines()
            .filter(|l| !l.trim_start().starts_with("//"))
            .collect::<Vec<_>>()
            .join("\n");
        let banned = [
            concat!("GetWindow", "ThreadProcessId"),
            concat!("GetWindow", "TextW"),
            concat!("GetWindow", "TextA"),
            concat!("InternalGet", "WindowText"),
            concat!("GetClass", "Name"),
            concat!("Enum", "Windows"),
            concat!("EnumChild", "Windows"),
            concat!("Find", "Window"),
            concat!("GetGUI", "ThreadInfo"),
            concat!("WindowFrom", "Point"),
            concat!("GetWindow", "("),
            concat!("Print", "Window"),
            concat!("Bit", "Blt"),
            concat!("GetWindow", "DC"),
            concat!("GetWindow", "Rect"),
            // macOS: 他のアプリ（前面のアプリ・動いているアプリの一覧）を読まない（判断 9）
            concat!("NS", "Workspace"),
            concat!("frontmost", "Application"),
            concat!("NSRunning", "Application"),
            concat!("running", "Applications"),
            concat!("activate", "WithOptions"),
        ];
        let hits: Vec<&str> = banned
            .iter()
            .copied()
            .filter(|b| code.contains(b))
            .collect();
        assert_eq!(hits, Vec::<&str>::new());
        // 前面を読むのは `foreground_raw` の 1 か所だけ
        assert_eq!(
            code.matches(concat!("GetForeground", "Window()")).count(),
            1
        );
    }
}
