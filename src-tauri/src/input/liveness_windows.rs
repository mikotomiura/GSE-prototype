// 生存監視の「人が鍵盤を触った」を、フックとは別の経路で数える — Windows 実装。
//
// ## なぜ要るか（2026-11-29・G-GEAR）
//
// 生存監視（`input::liveness`）は「システムには入力があったのに、自前のフックが呼ばれていない」時間を
// 数える。旧い源の `GetLastInputInfo` はマウスを含むので、マウスだけで読んでいる時間を飢えと数え、
// 約 1 時間に 10 回 ERROR を出し、`Down` まで進むと生きているフックを再設置して NDJSON に
// `alive:false` を残していた。研究者の判断（`.steering/20261129-s1-windows-answer-key-fixes/`
// 判断 2）で、源を鍵盤だけに替える。
//
// ## 何を取り、何を取らないか（`data-privacy`）
//
// - 鍵盤の Raw Input（usage page 0x01 / usage 0x06）を `RIDEV_INPUTSINK` で受け、
//   `WM_INPUT` ごとに **見出し（`RAWINPUTHEADER`）だけ**を `RID_HEADER` で読む。
//   `dwType` が鍵盤なら数を 1 足す。それ以外は何もしない。
// - `RID_INPUT` で本体（`RAWKEYBOARD`：仮想キー・スキャンコード・フラグ）を読むことは無い。
//   本体はプロセスのメモリに一度も写らない（方針ではなく構造で守る）。
//   ソースの検査テスト（下の `the_source_never_reads_the_keyboard_payload`）がこれを縛る。
// - 見出しの `hDevice`（機器の識別子）・`wParam` も使わない。
// - 数はどこにも記録しない。生存監視が「変わったか」を見るだけである（`liveness::step`）。
//
// ## スレッドを分ける理由
//
// - `WH_KEYBOARD_LL` のスレッドに載せると、詰まったとき OS がフックを無通知で外す
//   （`observe_windows.rs` の冒頭と同じ理由）。
// - O1 の観測スレッド（`observe_windows.rs`）にも載せない。生存監視は O1 でないときも動く。
//   また向こうは `GetRawInputBuffer` でスレッドのキューをまとめて読むので、同じスレッドに
//   鍵盤を登録すると本体を読む経路ができてしまう。
//
// ## 登録の取り合い
//
// Raw Input の登録はプロセスごと・usage ごとに 1 つで、後の登録が勝つ。tao（0.34.5）は
// event loop の生成時に鍵盤とマウスを `RIDEV_DEVNOTIFY`（前面のときだけ）で登録し、アプリが
// `set_device_event_filter` を呼ばない限り登録し直さない（本 repo は呼んでいない）。
// マウスの登録（`observe_windows.rs`）も同じく後から上書きしている。

use std::sync::atomic::{AtomicBool, AtomicU32, Ordering};
use std::thread;

use windows::core::PCWSTR;
use windows::Win32::Foundation::{HINSTANCE, HWND, LPARAM, LRESULT, WPARAM};
use windows::Win32::System::LibraryLoader::GetModuleHandleW;
use windows::Win32::UI::Input::{
    GetRawInputData, RegisterRawInputDevices, HRAWINPUT, RAWINPUTDEVICE, RAWINPUTHEADER,
    RIDEV_INPUTSINK, RID_HEADER, RIM_TYPEKEYBOARD,
};
use windows::Win32::UI::WindowsAndMessaging::{
    CreateWindowExW, DefWindowProcW, DispatchMessageW, GetMessageW, RegisterClassW, HWND_MESSAGE,
    MSG, WINDOW_EX_STYLE, WINDOW_STYLE, WM_INPUT, WNDCLASSW,
};

/// 鍵盤の HID usage（`usUsagePage=0x01` / `usUsage=0x06`）。
const HID_USAGE_PAGE_GENERIC: u16 = 0x01;
const HID_USAGE_GENERIC_KEYBOARD: u16 = 0x06;

/// 鍵盤の Raw Input を受けた回数（押下と離しの両方）。値の**変化**だけに意味がある。
/// ラップアラウンドしても等値比較なので無害（`liveness::tick_indicates_input`）。
static KEY_INPUT_COUNT: AtomicU32 = AtomicU32::new(0);

/// 登録に成功したか。`false` の間、`liveness` は旧い源（`GetLastInputInfo`）を使う。
static REGISTERED: AtomicBool = AtomicBool::new(false);

/// 二重起動の防止。
static STARTED: AtomicBool = AtomicBool::new(false);

/// 登録に成功していれば、鍵盤の入力の数を返す。失敗・未起動なら `None`。
pub fn key_input_tick() -> Option<u32> {
    if REGISTERED.load(Ordering::Acquire) {
        Some(KEY_INPUT_COUNT.load(Ordering::Relaxed))
    } else {
        None
    }
}

/// 見出しの型が鍵盤なら数える（純関数）。
fn counts_as_key_input(header_type: u32) -> bool {
    header_type == RIM_TYPEKEYBOARD.0
}

/// 登録する構造体（純関数・テストで固定する）。
fn keyboard_device(hwnd: HWND) -> RAWINPUTDEVICE {
    RAWINPUTDEVICE {
        usUsagePage: HID_USAGE_PAGE_GENERIC,
        usUsage: HID_USAGE_GENERIC_KEYBOARD,
        // `RIDEV_NOLEGACY` は付けない（付けると自プロセスの窓に WM_KEYDOWN が来なくなる）。
        dwFlags: RIDEV_INPUTSINK,
        hwndTarget: hwnd,
    }
}

/// `WM_INPUT` の見出しだけを読み、鍵盤なら数える。
///
/// # Safety
///
/// `lparam` は本スレッドに届いた `WM_INPUT` の `lParam`（`HRAWINPUT`）であること。
unsafe fn count_from_header(lparam: LPARAM) {
    let mut header = RAWINPUTHEADER::default();
    let mut size = std::mem::size_of::<RAWINPUTHEADER>() as u32;
    // SAFETY: `RID_HEADER` は見出しだけを `header` に書く。`size` に `header` の大きさを渡し、
    //   API はそれを超えて書かない。`lparam` は呼び出し側の契約により有効な `HRAWINPUT`。
    let written = unsafe {
        GetRawInputData(
            HRAWINPUT(lparam.0 as *mut core::ffi::c_void),
            RID_HEADER,
            Some(&mut header as *mut RAWINPUTHEADER as *mut core::ffi::c_void),
            &mut size,
            std::mem::size_of::<RAWINPUTHEADER>() as u32,
        )
    };
    // 失敗は `u32::MAX`。そのときは数えない（数え落としは生存監視を安全側＝進めない側に倒す）。
    if written != u32::MAX && counts_as_key_input(header.dwType) {
        KEY_INPUT_COUNT.fetch_add(1, Ordering::Relaxed);
    }
}

unsafe extern "system" fn wnd_proc(
    hwnd: HWND,
    msg: u32,
    wparam: WPARAM,
    lparam: LPARAM,
) -> LRESULT {
    if msg == WM_INPUT {
        // SAFETY: `WM_INPUT` の `lParam` は `HRAWINPUT` である（Win32 の規定）。
        unsafe { count_from_header(lparam) };
    }
    // `WM_INPUT` も既定処理へ渡す（Raw Input の後始末は `DefWindowProcW` が行う）。
    // SAFETY: `DefWindowProcW` は任意のメッセージに対して安全に呼べる既定処理である。
    unsafe { DefWindowProcW(hwnd, msg, wparam, lparam) }
}

/// メッセージ専用の窓を作る（`observe_windows.rs` と同じ作法・クラス名だけ別）。
fn create_message_window() -> Option<HWND> {
    let class_name: Vec<u16> = "GseLivenessKeySink\0".encode_utf16().collect();
    // SAFETY: `GetModuleHandleW(None)` は自プロセスのモジュールハンドルを返す。失敗時は Err。
    let hinstance = match unsafe { GetModuleHandleW(None) } {
        Ok(h) => h,
        Err(e) => {
            tracing::warn!("liveness: GetModuleHandleW failed: {e:?}");
            return None;
        }
    };
    let wc = WNDCLASSW {
        lpfnWndProc: Some(wnd_proc),
        hInstance: hinstance.into(),
        lpszClassName: PCWSTR(class_name.as_ptr()),
        ..Default::default()
    };
    // SAFETY: `wc` と `class_name` は呼び出しの間生存している。二重登録は 0 を返すだけで無害。
    let _atom = unsafe { RegisterClassW(&wc) };
    // SAFETY: `HWND_MESSAGE` を親に渡すとメッセージ専用の窓になる（Win32 の規定）。
    let hwnd = unsafe {
        CreateWindowExW(
            WINDOW_EX_STYLE(0),
            PCWSTR(class_name.as_ptr()),
            PCWSTR(class_name.as_ptr()),
            WINDOW_STYLE(0),
            0,
            0,
            0,
            0,
            HWND_MESSAGE,
            None,
            HINSTANCE(hinstance.0),
            None,
        )
    };
    match hwnd {
        Ok(h) if !h.0.is_null() => Some(h),
        Ok(_) => None,
        Err(e) => {
            tracing::warn!("liveness: CreateWindowExW (message-only) failed: {e:?}");
            None
        }
    }
}

fn register(hwnd: HWND) -> bool {
    let rid = keyboard_device(hwnd);
    // SAFETY: `rid` は本関数のスコープで生存する有効な構造体で、`cbSize` も対の型から取る。
    unsafe { RegisterRawInputDevices(&[rid], std::mem::size_of::<RAWINPUTDEVICE>() as u32).is_ok() }
}

/// 専用スレッドを起こして即座に返る。2 回目以降の呼び出しは何もしない。
///
/// 登録に失敗したら warn を 1 回書き、`liveness` は旧い源（`GetLastInputInfo`）に戻る
/// （検出を失うより、マウスでの誤検知を残すほうを選ぶ）。
pub fn start() {
    if STARTED.swap(true, Ordering::AcqRel) {
        return;
    }
    thread::spawn(|| {
        let Some(hwnd) = create_message_window() else {
            tracing::warn!(
                "liveness: keyboard raw input sink not created; \
                 falling back to GetLastInputInfo (mouse-only use can read as starvation)"
            );
            return;
        };
        if !register(hwnd) {
            tracing::warn!(
                "liveness: RegisterRawInputDevices (keyboard, INPUTSINK, header only) failed; \
                 falling back to GetLastInputInfo (mouse-only use can read as starvation)"
            );
            return;
        }
        REGISTERED.store(true, Ordering::Release);
        tracing::info!("liveness: keyboard raw input registered (INPUTSINK, header only)");

        let mut msg = MSG::default();
        loop {
            // SAFETY: 本スレッドのキューを待って読むだけで、`msg` は有効。
            //   戻り値 0 は WM_QUIT、-1 はエラー（どちらも抜ける）。
            let r = unsafe { GetMessageW(&mut msg, None, 0, 0) };
            if r.0 == 0 || r.0 == -1 {
                break;
            }
            // SAFETY: `GetMessageW` が直前に埋めた `msg` をそのまま渡す。
            unsafe {
                DispatchMessageW(&msg);
            }
        }
        // ループを抜けたら数は止まる。旧い源に戻して、生存監視を盲目にしない。
        REGISTERED.store(false, Ordering::Release);
        tracing::warn!(
            "liveness: keyboard raw input loop exited; falling back to GetLastInputInfo"
        );
    });
}

#[cfg(test)]
mod tests {
    use super::*;

    /// 鍵盤の見出しだけを数え、マウス・HID は数えない。
    #[test]
    fn only_keyboard_headers_count() {
        assert!(counts_as_key_input(RIM_TYPEKEYBOARD.0));
        assert!(!counts_as_key_input(
            windows::Win32::UI::Input::RIM_TYPEMOUSE.0
        ));
        assert!(!counts_as_key_input(
            windows::Win32::UI::Input::RIM_TYPEHID.0
        ));
    }

    /// 登録するのは鍵盤（0x01 / 0x06）を INPUTSINK で。`RIDEV_NOLEGACY` を付けない。
    #[test]
    fn registers_the_keyboard_as_a_sink_without_nolegacy() {
        let rid = keyboard_device(HWND(std::ptr::null_mut()));
        assert_eq!(rid.usUsagePage, 0x01);
        assert_eq!(rid.usUsage, 0x06);
        assert_eq!(rid.dwFlags, RIDEV_INPUTSINK);
        assert_eq!(
            rid.dwFlags.0 & windows::Win32::UI::Input::RIDEV_NOLEGACY.0,
            0
        );
    }

    /// 未登録の間は `None`（`liveness` が旧い源に戻る）。
    #[test]
    fn unregistered_sink_reports_none() {
        // テストのプロセスでは `start()` を呼んでいない。
        assert_eq!(key_input_tick(), None);
    }

    /// 本体を読む語のうち、`code` に現れるもの。
    fn payload_words(code: &str) -> Vec<&'static str> {
        const FORBIDDEN: [&str; 9] = [
            "RID_INPUT",
            "RAWKEYBOARD",
            "GetRawInputBuffer",
            "VKey",
            "MakeCode",
            "hDevice",
            "ToUnicode",
            "MapVirtualKey",
            "GetKeyboardState",
        ];
        FORBIDDEN.into_iter().filter(|f| code.contains(f)).collect()
    }

    /// 本体（打鍵の中身）を読む経路を持たないことを、ソースの文字列で縛る。
    #[test]
    fn the_source_never_reads_the_keyboard_payload() {
        let src = include_str!("liveness_windows.rs");
        // テストモジュールより前（本体のコード）だけを見る。コメントの行は除く。
        let body = src.split("#[cfg(test)]").next().unwrap_or("");
        let code: String = body
            .lines()
            .filter(|l| !l.trim_start().starts_with("//"))
            .collect::<Vec<_>>()
            .join("\n");
        assert!(
            code.contains("GetRawInputData"),
            "検査の対象が空（読みの呼び出しが無い）"
        );
        assert_eq!(
            payload_words(&code),
            Vec::<&str>::new(),
            "本体を読む語がある"
        );
        assert!(code.contains("RID_HEADER"), "見出しだけを読む指定が無い");
        // 陽性対照: 本体を読む書き方を足すと見つかる（検査が空回りしていない）。
        let planted = format!("{code}\nlet _ = GetRawInputData(h, RID_INPUT, p, &mut n, m);");
        assert_eq!(payload_words(&planted), vec!["RID_INPUT"]);
    }
}
