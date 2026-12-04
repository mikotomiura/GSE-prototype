//! 段 1 の右の縁のしおりのタブの窓（ADR-060 D4）。下の `imp` は macOS、Windows は `s1_tab_window_windows.rs`。
//!
//! 主画面の使える領域（Dock とメニューバーを除く）の右端の中ほどに、タブの大きさだけの透明な窓を 1 枚出す。
//! 非アクティブの NSPanel・浮く層（Floating・昇格させない）・全 Space・全画面の補助。
//! ★ クリックを受ける（押すとしおりを挟む・戻す）。窓はタブの大きさだけにし、伸びるときは窓も伸ばす
//!   （透明な余白がクリックを奪う型を 2 回踏んでいる・memory `macos-overlay-clickthrough-bug`）。
//! ★ フォーカスを奪わない（key にしない・押した後も key を返す）。
//! ★ 画面の共有・収録に写さない（`sharingType = None` を読み返し、`None` でなければ出さない・fail-closed）。
//!   ⚠️ 読み返しが `None` でも、ScreenCaptureKit の収録で効くかは画面で確かめる（ADR-060 決めずに残すもの 1）。
//! ★ 共有・収録が起きているかを読む API は使わない（ADR-026 PC-8・M11 の 2 を `s1_tab_guard` が縛る）。
//!   他のアプリの窓の一覧も読まない。読むのは自窓の `occlusionState`・画面のセッション（ロック・前に出ているか）・
//!   主画面の眠りだけ（`handmark_edge_strip` と同じ読み方）。
//!
//! 形は `lib.rs` が [`crate::s1_tab::view`] で決めて [`apply`] に渡す。窓は形を描くだけで、押下は
//! `s1_tab_press` のコマンドで `lib.rs` に返す。見張りは開いている間だけ 250ms ごとに、窓が伸びきった大きさに
//! なっているかと見えているかを `lib.rs` の提示の記録（`s1_tab_presence_sample`）へ渡す。

/// タブの窓の label（`s1_tab::WINDOW_LABEL`）。
const LABEL: &str = crate::s1_tab::WINDOW_LABEL;

#[cfg(target_os = "macos")]
mod imp {
    use super::*;
    use crate::s1_tab::{geometry, TabView};
    use std::sync::atomic::{AtomicBool, AtomicU64, Ordering};
    use std::sync::{mpsc, Mutex};
    use std::time::{Duration, Instant};
    use tauri::{AppHandle, Emitter, Manager, Wry};
    use tauri_nspanel::ManagerExt;

    /// 見張りの間隔。
    const PROBE_EVERY: Duration = Duration::from_millis(250);
    /// 伸び縮みの 1 段の間隔。
    const STEP_EVERY: Duration = Duration::from_millis(40);
    /// 動きの段が続けて届かなかったら諦める回数（1 回 400ms 待つので約 10 秒）。
    const MAX_MISSES: u32 = 25;

    /// `setup()` で窓を作れなかった（以後は出さない）。
    static BUILD_FAILED: AtomicBool = AtomicBool::new(false);
    /// 「作れなかった・出せなかった」警告を出した（1 走行に 1 回）。
    static WARNED: AtomicBool = AtomicBool::new(false);
    /// セッションが読めなかったことを 1 回だけ残したか。
    static SESSION_WARNED: AtomicBool = AtomicBool::new(false);
    /// 窓が出ている間だけ true。
    static SHOWN: AtomicBool = AtomicBool::new(false);
    /// 見張りのスレッドが生きている（1 本だけ）。
    static PROBE_RUNNING: AtomicBool = AtomicBool::new(false);
    /// 動きの世代（新しい形が来たら前の動きを止める）。
    static MOTION_GEN: AtomicU64 = AtomicU64::new(0);
    /// 窓が伸びきった大きさに達している（見張りが読む・動きが書く）。
    static AT_EXTENDED: AtomicBool = AtomicBool::new(false);
    /// 最後に渡された形と、今の窓の大きさ（点）。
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

    fn ns_window(window: &tauri::WebviewWindow<Wry>) -> Result<&objc2_app_kit::NSWindow, String> {
        let ptr = window
            .ns_window()
            .map_err(|e| format!("ns_window failed: {e}"))?;
        if ptr.is_null() {
            return Err("ns_window is null".to_string());
        }
        // SAFETY: Tauri が返す NSWindow のポインタで、タブの窓は壊さない（隠すだけ）のでアプリの終了まで生きている。
        //   呼び出しはすべてメインスレッド（setup と run_on_main_thread の中）で行う。
        Ok(unsafe { &*(ptr as *const objc2_app_kit::NSWindow) })
    }

    /// `setup()`（メインスレッド）から呼ぶ。窓を隠したまま作り、NSPanel にして振る舞いを決める。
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
        // 非 key の窓でも最初のクリックを webview へ届ける（overlay と同じ・NSPanel と合わせて効く）。
        .accept_first_mouse(true)
        // 他のアプリの窓に覆われても、形の切り替えを取りこぼさない（帯と同じ）。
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
        // NSPanel にした窓を壊すとプロセスごと落ちる。閉じる要求は隠すだけにする。
        let handle = app.handle().clone();
        window.on_window_event(move |event| {
            if let tauri::WindowEvent::CloseRequested { api, .. } = event {
                api.prevent_close();
                hide(&handle);
            }
        });
        if let Err(e) = make_panel(app.handle(), &window) {
            BUILD_FAILED.store(true, Ordering::Release);
            warn_once(&WARNED, &format!("unavailable: {e}"));
            hide(app.handle());
        }
    }

    /// NSPanel 化・振る舞い・クリックを受ける・共有から外す。どれかが失敗したら Err。
    fn make_panel(app: &AppHandle<Wry>, window: &tauri::WebviewWindow<Wry>) -> Result<(), String> {
        // 非アクティブの NSPanel・Floating（上げない・tauri-nspanel #104 の IME の件）・becomesKeyOnlyIfNeeded。
        crate::overlay_panel::convert_overlay_to_panel(window)
            .map_err(|e| format!("NSPanel conversion failed: {e}"))?;
        let panel = app
            .get_webview_panel(LABEL)
            .map_err(|_| "panel is not available".to_string())?;
        // クリックを受ける（窓 = タブの大きさだけなので、タブの外は後ろへ通る）。
        panel.set_ignore_mouse_events(false);
        let ns = ns_window(window)?;
        ns.setCollectionBehavior(
            objc2_app_kit::NSWindowCollectionBehavior::CanJoinAllSpaces
                | objc2_app_kit::NSWindowCollectionBehavior::Stationary
                | objc2_app_kit::NSWindowCollectionBehavior::IgnoresCycle
                | objc2_app_kit::NSWindowCollectionBehavior::FullScreenAuxiliary,
        );
        ns.setIgnoresMouseEvents(false);
        prevent_activation(ns);
        // 画面の共有・収録・スクリーンショットに写さない(NSWindowSharingNone)。読み返せなければ出さない。
        window
            .set_content_protected(true)
            .map_err(|e| format!("set_content_protected failed: {e}"))?;
        if ns.sharingType() != objc2_app_kit::NSWindowSharingType::None {
            return Err("sharingType read back is not None (fail-closed)".to_string());
        }
        Ok(())
    }

    /// 押してもアプリを前に出さない（フォーカスを奪わない）。
    ///
    /// NSPanel 化（`object_setClass`）の後に `setStyleMask:` で非アクティブの印を足しても、窓サーバーの
    /// 「前に出さない」の印が付かず、押すとアプリが前に出た（2026-12-01 の実測: 合成クリックで前面が
    /// 開発版の pid に変わった）。AppKit の非公開の `_setPreventsActivation:` で印を直接付ける。
    /// 応じない OS では何もしない（警告を 1 回だけ残す・タブは出す）。
    fn prevent_activation(ns: &objc2_app_kit::NSWindow) {
        let sel = objc2::sel!(_setPreventsActivation:);
        // SAFETY: NSObject の respondsToSelector: と、応じる場合だけ BOOL 1 つを取る private の setter を送る。
        //   呼び出しはメインスレッド（setup の中）。
        let responds: bool = unsafe { objc2::msg_send![ns, respondsToSelector: sel] };
        if responds {
            // SAFETY: 上で応じることを確かめた。引数は BOOL 1 つ。
            let _: () = unsafe { objc2::msg_send![ns, _setPreventsActivation: true] };
        } else {
            warn_once(
                &WARNED,
                "_setPreventsActivation: is not available; a press may activate the app",
            );
        }
    }

    /// 隠す（壊さない）。メインスレッドから呼ぶ。
    fn hide(app: &AppHandle<Wry>) {
        SHOWN.store(false, Ordering::SeqCst);
        AT_EXTENDED.store(false, Ordering::Release);
        match app.get_webview_panel(LABEL) {
            Ok(panel) => panel.order_out(None),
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

    /// 窓を (w, h) の大きさで右の縁へ置く。メインスレッドから呼ぶ。
    fn set_frame(ns: &objc2_app_kit::NSWindow, w: f64, h: f64) -> bool {
        let Some((right, mid_y)) = anchor() else {
            return false;
        };
        let (x, y) = geometry::origin(right, mid_y, w, h);
        let target = objc2_foundation::NSRect::new(
            objc2_foundation::NSPoint::new(x, y),
            objc2_foundation::NSSize::new(w, h),
        );
        let now = ns.frame();
        let same = (now.origin.x - target.origin.x).abs() < 0.25
            && (now.origin.y - target.origin.y).abs() < 0.25
            && (now.size.width - target.size.width).abs() < 0.25
            && (now.size.height - target.size.height).abs() < 0.25;
        if !same {
            ns.setFrame_display(target, true);
        }
        true
    }

    /// 窓を前に出す（key にしない）。メインスレッドから呼ぶ。
    fn show_at(app: &AppHandle<Wry>, w: f64, h: f64) -> Result<(), String> {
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
        if !set_frame(ns, w, h) {
            return Err("no main screen".to_string());
        }
        ns.orderFrontRegardless();
        panel.resign_key_window();
        Ok(())
    }

    /// 新しい形を窓に当てる（`lib.rs` の `s1_tab_sync` が形の変わったときだけ呼ぶ）。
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
        // 形を窓の部品へ知らせるのも、窓の大きさと同じ世代で確かめるメインスレッドの処理の中で行う。
        // ★ 呼び手がメインスレッドでなければ eval は積まれるだけで、メインスレッドの呼び手の新しい形が先に
        //   届きうる（tauri-runtime-wry の send_user_message）。世代で古い知らせを捨てれば、知らせと窓の大きさが
        //   同じ規則でそろう（/cross-review 2 巡目の両者一致 MEDIUM）。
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
        // メインスレッドが忙しくて段が届かなかった回数（続けて）。1 回で諦めると途中の大きさで止まり、
        // 伸びきらないので提示の記録も書かれない（/cross-review の Claude LOW）。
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
                let ok = handle
                    .get_webview_window(LABEL)
                    .and_then(|w| ns_window(&w).ok().map(|ns| set_frame(ns, size.0, size.1)))
                    .unwrap_or(false);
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
                // 待ち切れ: 次の段（時間の進んだ大きさ）でやり直す。続けば諦めて警告を残す。
                Err(mpsc::RecvTimeoutError::Disconnected) => return,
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

    /// 押した後に key を返す（フォーカスを奪わない）。
    pub fn resign_key(app: &AppHandle<Wry>) {
        let handle = app.clone();
        let _ = app.run_on_main_thread(move || {
            if let Ok(panel) = handle.get_webview_panel(LABEL) {
                panel.resign_key_window();
            }
        });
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

    /// 250ms ごとに、伸びきっているかと見えているかを読み、提示の記録へ渡す。隠れたら抜ける。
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
            let main_display = core_graphics::display::CGDisplay::main();
            let session = crate::handmark_edge_strip::session_view();
            if session.is_none() {
                warn_once(&SESSION_WARNED, "session dictionary unavailable");
            }
            let asleep = main_display.is_asleep();
            let (tx, rx) = mpsc::channel();
            let handle = app.clone();
            let dispatched = app.run_on_main_thread(move || {
                let Some(window) = handle.get_webview_window(LABEL) else {
                    return;
                };
                let Ok(ns) = ns_window(&window) else { return };
                let _ = tx.send(
                    ns.occlusionState()
                        .contains(objc2_app_kit::NSWindowOcclusionState::Visible),
                );
            });
            // 読めなかった刻みは見えていない側に倒す。
            let occlusion_visible =
                dispatched.is_ok() && rx.recv_timeout(PROBE_EVERY * 4).unwrap_or(false);
            let seen = crate::handmark_edge_strip::strip_seen(occlusion_visible, session, asleep);
            let applied = SHOWN.load(Ordering::Acquire) && AT_EXTENDED.load(Ordering::Acquire);
            crate::s1_tab_presence_sample(applied, seen);
        }
    }
}

#[cfg(target_os = "macos")]
pub use imp::{apply, resign_key, setup};

// Windows の窓の層（`WS_EX_NOACTIVATE`・`WDA_EXCLUDEFROMCAPTURE`）。作り方の約束は macOS と同じ。
#[cfg(windows)]
#[path = "s1_tab_window_windows.rs"]
mod imp_windows;

/// タブの窓の HWND の値（メモの窓の焦点の戻しが、前面がまだ自分の側かを見分けるのに使う）。
#[cfg(windows)]
pub use imp_windows::hwnd_raw;
#[cfg(windows)]
pub use imp_windows::{apply, setup};
