//! macOS 限定: overlay 窓を非アクティブ NSPanel へ変換する (decisions D7)。
//!
//! 透明 always_on_top overlay 窓は **非 key (非アクティブ) 窓**のため、macOS は
//! クリックを content view (WKWebView) へルーティングせず、カードのボタンが押せなかった
//! (実測で確定した真因)。`accept_first_mouse` も独立した別ゲートで不足する。
//!
//! Spotlight / Raycast と同じく `NSWindowStyleMaskNonActivatingPanel` (1<<7) の NSPanel に
//! 変換すると、**アプリをアクティブ化せず (フォーカスを奪わず) クリックを webview へ配送**できる。
//! `canBecomeKeyWindow → YES` は tauri-nspanel v2 の `RawNSPanel` 側で自動付与されるため、
//! ここで subclass override を書く必要はない。
//!
//! 制約:
//! - **panel level は Floating (4) 固定。昇格させない**: tauri-nspanel #104 で高 level が
//!   IME をブロックする。GSE は日本語 IME 合成パイプラインがあるため必須 (hook-constraints)。
//! - `to_panel()` は既存 NSWindow を `object_setClass` でその場で再クラス化する (新窓を作らない)。
//!   AppKit の窓/クラス操作はメインスレッド限定。呼び出しは setup() (メインスレッド) から行う。
//! - 透明性・show/hide・setSize/setPosition・setIgnoreCursorEvents は標準 Tauri 窓 API の
//!   ままで動作する (NSPanel は NSWindow のサブクラスで、同一オブジェクトを再クラス化するため)。

use std::sync::atomic::{AtomicBool, Ordering};
use tauri::{AppHandle, Runtime, WebviewWindow};
#[allow(deprecated)]
use tauri_nspanel::cocoa::appkit::NSWindowCollectionBehavior;
use tauri_nspanel::{ManagerExt, WebviewWindowExt};

/// NSWindowStyleMaskNonActivatingPanel (cocoa crate が定数を省くため自前定義。nspanel #19)。
/// borderless (= 0) を内包するので、これ単独で「非アクティブ + 枠なし」になる。
const NS_NONACTIVATING_PANEL: i32 = 1 << 7;
/// NSFloatingWindowLevel。Wall/カードを他窓の上に出すのに十分。**昇格させない** (IME ブロック回避)。
const NS_FLOATING_WINDOW_LEVEL: i32 = 4;

/// 既存の overlay 窓を非アクティブ NSPanel へ変換する。
/// **メインスレッドから呼ぶこと** (AppKit 制約。setup() がこれを満たす)。
///
/// `NSWindowCollectionBehavior` は tauri-nspanel が再エクスポートする旧 `cocoa` crate 由来で
/// deprecated 扱い (objc2-app-kit へ移行推奨) だが、プラグインの `set_collection_behaviour` が
/// この型を要求するため踏襲する。プラグインが objc2 へ移行したら追従する。
#[allow(deprecated)]
pub fn convert_overlay_to_panel<R: Runtime>(window: &WebviewWindow<R>) -> tauri::Result<()> {
    // 同一 NSWindow をその場で NSPanel 化する。canBecomeKeyWindow=YES はプラグインが自動付与。
    // 戻り値は `tauri::Result` (このリポジトリは anyhow を依存に持たず Result<_,String>/tauri::Result
    // を使う規約。bin/replay.rs 参照)。to_panel 失敗は呼び出し側 (setup) が tracing で握る。
    let panel = window.to_panel()?;

    // 非アクティブ Panel: アプリをアクティブ化せずクリックを受ける (フォーカス非奪取)。
    // 注: `setStyleMask:` は既存マスクを**置換**する (OR ではない)。overlay は decorations(false)
    // で生成済 = 既存マスクは NSWindowStyleMaskBorderless(=0) なので、1<<7 単独でも borderless を
    // 内包し既存ビットは失われない。Pluely の Tauri 2.x レシピと同一 (set_style_mask(1<<7))。
    panel.set_style_mask(NS_NONACTIVATING_PANEL);

    // Floating level (昇格禁止)。style mask の後に設定する (mask 変更で level がリセットされる
    // AppKit のエッジケースを避ける)。
    panel.set_level(NS_FLOATING_WINDOW_LEVEL);

    // 全 Space + フルスクリーンアプリ上に重ねる。Wall (全画面ブロック) を Space 切替で
    // 回避されないためにも望ましい。idle (Probe/Nudge/Wall 非表示) 時は Overlay.tsx が窓を
    // 画面外 (-20000,-20000) + 1x1 へ退避するので、常駐窓が背後クリックを奪わない・常駐コストも
    // 無視できる (CanJoinAllSpaces のまま退避するため Space 切替でも露出しない)。
    panel.set_collection_behaviour(
        NSWindowCollectionBehavior::NSWindowCollectionBehaviorCanJoinAllSpaces
            | NSWindowCollectionBehavior::NSWindowCollectionBehaviorFullScreenAuxiliary,
    );

    // becomesKeyOnlyIfNeeded=YES: テキスト編集等が必要な時だけ key 化する (decisions D12)。
    // カードはマウス操作のみ (テキスト入力なし) のため key を取らず、前面アプリの
    // タイピングフォーカスを奪わない (非ブロック設計の維持)。クリックは accept_first_mouse +
    // ignoresMouseEvents=false で届く。
    panel.set_becomes_key_only_if_needed(true);

    // ★ 押してもアプリを前に出さない（2026-12-02 実測）。後から NonactivatingPanel の印を足した
    //   NSPanel は、押すたびにアプリが前面に出ていた（開発版でカードの余白を 1 回押すと、前面の pid が
    //   テキストエディットから GSE に変わった）。段 1 の問いのカードを押すと本人の書いている
    //   アプリから焦点を奪い、問いの代価の記録を汚す。右の縁のタブ（`s1_tab_window.rs`）と同じ直し。
    prevent_activation(window);

    Ok(())
}

/// `_setPreventsActivation: YES` を送る（AppKit の private の setter・応じる場合だけ）。
/// ★ `convert_overlay_to_panel` の呼び手 3 つ（問いのカードの overlay・手跡の縁の帯・右の縁のタブ）すべてに効く。
///   帯はクリックを通す窓なので振る舞いは変わらず、タブは自分でも同じ値を送る（同じ値を 2 度送るだけ）。
/// 応じない OS では警告を 1 度だけ残す（カードは押せるが、押すとアプリが前に出うる）。送れたら 1 度だけ info を残す
/// （「警告が無い＝効いている」と読ませない・security-checker LOW）。⚠️ セレクタが応じたまま何もしなくなる劣化は
/// ここでは見えない → OS を上げたら前面の pid で実機を確かめる（`.steering/20261202-stage1-v050-overlay-focus/`）。
fn prevent_activation<R: Runtime>(window: &WebviewWindow<R>) {
    static WARNED: AtomicBool = AtomicBool::new(false);
    static SENT: AtomicBool = AtomicBool::new(false);
    // 約束（メインスレッド）を検査にする（code-reviewer LOW・タブの `anchor()` と同じ印）
    debug_assert!(objc2::MainThreadMarker::new().is_some());
    let label = window.label().to_string();
    let ptr = match window.ns_window() {
        Ok(p) if !p.is_null() => p,
        Ok(_) => {
            warn_once(
                &WARNED,
                &format!("{label}: ns_window is null; a press may activate the app"),
            );
            return;
        }
        Err(e) => {
            warn_once(
                &WARNED,
                &format!("{label}: ns_window failed ({e}); a press may activate the app"),
            );
            return;
        }
    };
    // SAFETY: Tauri が返す NSWindow のポインタ（3 つの窓はどれもアプリの終了まで壊さない・隠すだけ）。
    //   呼び出しはメインスレッド（3 つの呼び手とも setup の中）。参照は関数の外に出さない。
    let ns = unsafe { &*(ptr as *const objc2_app_kit::NSWindow) };
    let sel = objc2::sel!(_setPreventsActivation:);
    // SAFETY: NSObject の respondsToSelector: と、応じる場合だけ BOOL 1 つを取る private の setter を送る。
    let responds: bool = unsafe { objc2::msg_send![ns, respondsToSelector: sel] };
    if responds {
        // SAFETY: 上で応じることを確かめた。引数は BOOL 1 つ。
        let _: () = unsafe { objc2::msg_send![ns, _setPreventsActivation: true] };
        if !SENT.swap(true, Ordering::Relaxed) {
            tracing::info!(
                "overlay panel: _setPreventsActivation: sent (a press does not activate the app)"
            );
        }
    } else {
        warn_once(
            &WARNED,
            &format!(
                "{label}: _setPreventsActivation: is not available; a press may activate the app"
            ),
        );
    }
}

fn warn_once(flag: &AtomicBool, reason: &str) {
    if !flag.swap(true, Ordering::Relaxed) {
        tracing::warn!("overlay panel: {reason}");
    }
}

/// overlay panel のクリック受理を切り替える (decisions D9)。
/// `interactive=true` で `ignoresMouseEvents=NO` (カード/Wall がクリックを捕捉)、
/// `false` で `=YES` (背後アプリへクリック透過)。
///
/// 真因: NSPanel 化した窓では JS の `setIgnoreCursorEvents` が `ignoresMouseEvents` に実効せず
/// クリックが素通りしていた (実機確認・ゲート1)。プラグインの `set_ignore_mouse_events` を
/// **Rust 権威**で直接叩いて確実に効かせる。
///
/// クリックの webview への配送 (ゲート2) は overlay builder の `accept_first_mouse(true)` +
/// 非アクティブ panel が担うため、ここでは **key 化しない** (`make_key_window` を呼ばない)。
/// これにより前面アプリのタイピングフォーカスを奪わない (非ブロック設計の維持)。
pub fn set_panel_interactive<R: Runtime>(
    app: &AppHandle<R>,
    interactive: bool,
) -> Result<(), String> {
    let panel = app
        .get_webview_panel("overlay")
        .map_err(|e| format!("get_webview_panel(overlay) failed: {e:?}"))?;
    panel.set_ignore_mouse_events(!interactive);

    // フォーカス非奪取 (decisions D12): Tauri の `win.show()` が `makeKeyAndOrderFront` で panel を
    // key 化してしまう (becomesKeyOnlyIfNeeded では抑止できなかった)。GSE は被験者が書き続ける
    // 研究ツールで、カード表示が前面アプリ (エディタ) のタイピングフォーカスを奪うと執筆データが
    // 壊れる。カードはマウス操作のみで key 不要なので、ここで即座に key を返す。クリックは
    // `accept_first_mouse(true)` + `ignoresMouseEvents=false` で非 key のまま webview へ届く。
    panel.resign_key_window();

    Ok(())
}

#[cfg(test)]
mod tests {
    /// 変換の本文（`convert_overlay_to_panel` の中）に、押してもアプリを前に出さない設定がある。
    fn activation_is_prevented(src: &str) -> bool {
        let src = src.replace("\r\n", "\n");
        let Some(from) = src.find("pub fn convert_overlay_to_panel<") else {
            return false;
        };
        let Some(len) = src[from..].find("\n}\n") else {
            return false;
        };
        let body = &src[from..from + len];
        let Some(at) = src.find("fn prevent_activation<") else {
            return false;
        };
        // 関数の本文だけを見る（下のテストの文字列で緑にしない）
        let Some(hlen) = src[at..].find("\n}\n") else {
            return false;
        };
        let helper = &src[at..at + hlen];
        // 送る経路: ポインタを取り → 応じるかを確かめ → 応じたら送る。途中で戻る・条件を潰す変更で赤にする
        // （Codex P2: 文字列の有無だけだと、冒頭の `return;` や `if false` を見逃す）。
        let send = "    if responds {\n        // SAFETY: 上で応じることを確かめた。引数は BOOL 1 つ。\n        let _: () = unsafe { objc2::msg_send![ns, _setPreventsActivation: true] };";
        let Some(ask) = helper
            .find("let responds: bool = unsafe { objc2::msg_send![ns, respondsToSelector: sel] };")
        else {
            return false;
        };
        let Some(sent) = helper.find(send) else {
            return false;
        };
        let Some(ptr_ok) = helper.find("        Ok(p) if !p.is_null() => p,\n") else {
            return false;
        };
        let Some(ptr_end) = helper.find("    };\n") else {
            return false;
        };
        // ポインタの match の外（成功の経路）に `return` が無い
        let straight = format!(
            "{}{}",
            &helper[..helper.find("    let ptr = match").unwrap_or(0)],
            &helper[ptr_end..sent]
        );
        body.contains("\n    prevent_activation(window);\n")
            && ptr_ok < ptr_end
            && ptr_end < ask
            && ask < sent
            && !straight.contains("return")
    }

    /// ★ 問いのカードを押すと、本人の書いているアプリから焦点を奪っていた（2026-12-02 実測・
    /// 前面の pid が GSE に変わった）。直しを外すと赤になることも確かめる。
    #[test]
    fn the_overlay_panel_never_activates_the_app_on_a_press() {
        let src = include_str!("overlay_panel.rs");
        assert!(activation_is_prevented(src));
        for (from, to) in [
            ("    prevent_activation(window);\n", "\n"),
            (
                "_setPreventsActivation: true]",
                "_setPreventsActivation: false]",
            ),
            ("respondsToSelector: sel]", "class]"),
            ("    if responds {\n", "    if false {\n"),
            ("    if responds {\n", "    if !responds {\n"),
            (
                "    // SAFETY: Tauri が返す NSWindow のポインタ",
                "    return;\n    // SAFETY: Tauri が返す NSWindow のポインタ",
            ),
            (
                "        Ok(p) if !p.is_null() => p,\n",
                "        Ok(p) if !p.is_null() => return,\n",
            ),
        ] {
            assert!(src.contains(from), "仕込みの元が無い: {from}");
            assert!(
                !activation_is_prevented(&src.replacen(from, to, 1)),
                "仕込んでも緑: {from}"
            );
        }
    }
}
