//! 段 1 の問いのカード（overlay の窓）を、Windows で焦点を取らない窓にする。`lib.rs` が `#[cfg(windows)]` かつ
//! 段 1 のときだけ呼ぶ（macOS は `overlay_panel.rs` の `_setPreventsActivation:`）。
//!
//! ★ なぜ: 直す前の開発版（G-GEAR・2026-12-02）で、カードを押すたびに前面の窓がメモ帳から overlay に移り、
//!   カードが画面外へ引っ込んだ後も overlay が前面のままだった（打鍵が見えない窓へ行く）。焦点を奪うと、本人の
//!   書いているアプリから打鍵が外れ、問いの代価（問うと手がどれだけ止まるか）の記録を汚す
//!   （`.steering/20261202-s1-overlay-focus-windows/decisions.md` 判断 1）。
//!
//! 作り（右の縁のタブの窓 `s1_tab_window_windows.rs` と同じ作法）:
//! - 拡張スタイル `WS_EX_NOACTIVATE` は、窓の作りの `focusable(false)` で Tauri（tao）に付けさせる。
//!   ⚠️ 自分で `SetWindowLongPtrW` で足すと、クリックの透過を切り替えるたびに tao が拡張スタイルを自分の旗から
//!   書き直して消す（overlay は idle とカードの間で `set_ignore_cursor_events` を切り替える）。
//!   ここでは付いているかを読み返すだけ。
//! - 初めて出すときの `ShowWindow` は、窓の作りの `focused(false)` で tao が `SW_SHOWNOACTIVATE` にする。
//!   段 1 の overlay は出したまま隠さない（Overlay.tsx D10）ので、以後の `show()` は tao の中で何もしない。
//! - `WM_MOUSEACTIVATE` に `MA_NOACTIVATE` を返すサブクラス（押しても窓を前に出さない）。
//! - ★ 失敗しても窓は出す（カードは段 1 の主の道具で、出さないほうが記録を失う・Mac の判断 2 と同じ扱い）。
//!   警告を 1 度だけ残し、付けられたら info を 1 度だけ残す（「警告が無い＝効いている」と読ませない）。

use windows::Win32::Foundation::{HWND, LPARAM, LRESULT, WPARAM};
use windows::Win32::UI::Shell::{DefSubclassProc, RemoveWindowSubclass, SetWindowSubclass};
use windows::Win32::UI::WindowsAndMessaging::{
    GetWindowLongPtrW, GWL_EXSTYLE, MA_NOACTIVATE, WM_MOUSEACTIVATE, WM_NCDESTROY, WS_EX_NOACTIVATE,
};

/// `WM_MOUSEACTIVATE` のサブクラスの識別子（タブの "S1ta" と別の値）。
const SUBCLASS_ID: usize = 0x5331_6f76; // "S1ov"

/// overlay の窓に、押しても前に出さない印を付け、`WS_EX_NOACTIVATE` が付いているかを読み返す。
/// `setup()`（メインスレッド＝窓を作ったスレッド）から、窓を作った直後に呼ぶ。
pub fn make_overlay_no_activate(window: &tauri::WebviewWindow) {
    match try_make_no_activate(window) {
        Ok(()) => tracing::info!(
            "stage 1 overlay: no-activate is set (WS_EX_NOACTIVATE read back, WM_MOUSEACTIVATE -> MA_NOACTIVATE)"
        ),
        Err(e) => tracing::warn!(
            "stage 1 overlay: no-activate could not be set; pressing the card may take the focus: {e}"
        ),
    }
}

fn try_make_no_activate(window: &tauri::WebviewWindow) -> Result<(), String> {
    // バージョン橋渡し: Tauri の `hwnd()` は windows 0.61 の HWND を返す。本クレートの windows 0.58 の HWND と
    // 同じ配置（`HWND(pub *mut c_void)`）なので、生ポインタで作り直す（`s1_tab_window_windows.rs` と同じ）。
    let h = HWND(window.hwnd().map_err(|e| format!("hwnd failed: {e}"))?.0);
    if h.is_invalid() {
        return Err("hwnd is null".to_string());
    }
    // 2 つの印は独立に効くので、片方が失敗してももう片方は付ける（失敗はまとめて返す）。
    // SAFETY: `h` はこのスレッド（メインスレッド＝窓を作ったスレッド）が持つ生きた窓。コールバックは
    //   このモジュールの `extern "system"` 関数で、参照データは使わない（0）。
    let subclassed =
        unsafe { SetWindowSubclass(h, Some(no_activate_on_click), SUBCLASS_ID, 0) }.as_bool();
    let style = check_no_activate_style(h);
    match (subclassed, style) {
        (true, Ok(())) => Ok(()),
        (true, Err(e)) => Err(e),
        (false, Ok(())) => Err("SetWindowSubclass failed".to_string()),
        (false, Err(e)) => Err(format!("SetWindowSubclass failed; {e}")),
    }
}

/// 拡張スタイルに `WS_EX_NOACTIVATE` が付いているかを読み返す（`focusable(false)` が効いたか）。
fn check_no_activate_style(h: HWND) -> Result<(), String> {
    // SAFETY: `h` は生きた窓。拡張スタイルを読むだけ。
    let now = unsafe { GetWindowLongPtrW(h, GWL_EXSTYLE) };
    if !has_no_activate(now) {
        return Err(format!(
            "extended style read back is {now:#x}, without WS_EX_NOACTIVATE"
        ));
    }
    Ok(())
}

fn has_no_activate(ex_style: isize) -> bool {
    let want = WS_EX_NOACTIVATE.0 as isize;
    ex_style & want == want
}

/// `WM_MOUSEACTIVATE` に `MA_NOACTIVATE` を返す（押しても窓を前に出さない・焦点を奪わない）。他は既定に渡す。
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
    if msg == WM_NCDESTROY {
        // 窓が壊れる前にサブクラスを外す（MS の文書の作法）。
        // SAFETY: 同じ窓・同じコールバック・同じ識別子で付けたものを外すだけ。
        let _ = unsafe { RemoveWindowSubclass(hwnd, Some(no_activate_on_click), SUBCLASS_ID) };
    }
    // SAFETY: サブクラスの既定の処理へそのまま渡す（同じ窓・同じ引数）。
    unsafe { DefSubclassProc(hwnd, msg, wparam, lparam) }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn no_activate_bit_is_read_from_the_extended_style() {
        let bit = WS_EX_NOACTIVATE.0 as isize;
        assert!(has_no_activate(bit));
        assert!(has_no_activate(bit | 0x40118));
        // 直す前の実測の拡張スタイル（idle・カード）には付いていなかった。
        assert!(!has_no_activate(0x40118));
        assert!(!has_no_activate(0xc0138));
    }

    #[test]
    fn mouse_activate_is_answered_with_no_activate() {
        // SAFETY: WM_MOUSEACTIVATE の枝は窓に触れずに返る（DefSubclassProc に届かない）。
        let r = unsafe {
            no_activate_on_click(
                HWND(std::ptr::null_mut()),
                WM_MOUSEACTIVATE,
                WPARAM(0),
                LPARAM(0),
                0,
                0,
            )
        };
        assert_eq!(r.0, MA_NOACTIVATE as isize);
    }

    /// 改行を LF にそろえる（Windows の CI は CRLF で checkout する・タブの判断 9）。
    fn lf(s: &str) -> String {
        s.replace("\r\n", "\n")
    }

    /// `start` の後で最初に `end` が出るまでの区間（無ければ None）。
    fn between<'a>(src: &'a str, start: &str, end: &str) -> Option<&'a str> {
        let from = src.find(start)? + start.len();
        let to = from + src[from..].find(end)?;
        Some(&src[from..to])
    }

    /// 段 1 の Windows の overlay が焦点を取らない作りになっているか（`lib.rs` の窓の作りと、このモジュール）。
    fn no_activation_is_wired(lib: &str, this: &str) -> bool {
        let builder_ok = between(
            lib,
            "            .visible(false);\n",
            "            match overlay_builder.build() {\n",
        )
        .is_some_and(|seg| {
            seg.contains(
                "            #[cfg(windows)]\n            let overlay_builder = if crate::s1::is_s1() {\n                overlay_builder.focusable(false).focused(false)\n            } else {\n",
            )
        });
        let called_ok = between(
            lib,
            "            match overlay_builder.build() {\n                Ok(w) => {\n",
            "                Err(e) => tracing::error!(\"Failed to pre-create overlay window",
        )
        .is_some_and(|seg| {
            seg.contains(
                "                    #[cfg(windows)]\n                    if crate::s1::is_s1() {\n                        crate::overlay_window_windows::make_overlay_no_activate(&w);\n",
            )
        });
        let subclass_ok = between(this, "fn try_make_no_activate(", "\n}\n").is_some_and(|seg| {
            seg.contains("SetWindowSubclass(h, Some(no_activate_on_click), SUBCLASS_ID, 0)")
                && seg.contains("        (true, Ok(())) => Ok(()),\n")
        });
        let answer_ok = between(this, "unsafe extern \"system\" fn no_activate_on_click(", "\n}\n")
            .is_some_and(|seg| {
                seg.contains(
                    "    if msg == WM_MOUSEACTIVATE {\n        return LRESULT(MA_NOACTIVATE as isize);\n    }\n",
                )
            });
        builder_ok && called_ok && subclass_ok && answer_ok
    }

    /// ★ 段 1 の問いのカードを押すと、本人の書いているアプリ（メモ帳）から焦点を奪っていた（2026-12-02 G-GEAR で実測）。
    /// 直しを外すと赤になることも確かめる。⚠️ これは配線の検査で、前面が変わらないことそのものは見ない
    /// （CI の自前ランナーはサービスとして動き、前面の窓を持たない）。振る舞いは実機で測った（decisions 判断 1・3）。
    #[test]
    fn the_stage1_overlay_is_wired_not_to_take_the_focus_on_windows() {
        let lib = lf(include_str!("lib.rs"));
        let this = lf(include_str!("overlay_window_windows.rs"));
        assert!(no_activation_is_wired(&lib, &this));
        for (from, to) in [
            (".focusable(false).focused(false)", ".focused(false)"),
            (".focusable(false).focused(false)", ".focusable(false)"),
            (".focusable(false).focused(false)", ".focusable(true).focused(false)"),
            (
                "            let overlay_builder = if crate::s1::is_s1() {\n                overlay_builder.focusable",
                "            let overlay_builder = if false {\n                overlay_builder.focusable",
            ),
            (
                "                        crate::overlay_window_windows::make_overlay_no_activate(&w);\n",
                "\n",
            ),
            (
                "                    if crate::s1::is_s1() {\n                        crate::overlay_window_windows",
                "                    if false {\n                        crate::overlay_window_windows",
            ),
        ] {
            assert!(lib.contains(from), "仕込みの元が無い: {from}");
            assert!(
                !no_activation_is_wired(&lib.replacen(from, to, 1), &this),
                "仕込んでも緑: {from}"
            );
        }
        for (from, to) in [
            (
                "return LRESULT(MA_NOACTIVATE as isize);",
                "return LRESULT(1);",
            ),
            ("    if msg == WM_MOUSEACTIVATE {\n", "    if msg == 0 {\n"),
            (
                "SetWindowSubclass(h, Some(no_activate_on_click), SUBCLASS_ID, 0)",
                "windows::core::BOOL(1)",
            ),
            (
                "        (true, Ok(())) => Ok(()),\n",
                "        (true, Ok(())) => Err(String::new()),\n",
            ),
        ] {
            assert!(this.contains(from), "仕込みの元が無い: {from}");
            assert!(
                !no_activation_is_wired(&lib, &this.replacen(from, to, 1)),
                "仕込んでも緑: {from}"
            );
        }
    }
}
