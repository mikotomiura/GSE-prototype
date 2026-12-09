//! ADR-026 M11 の検査を、招待面（段 1 の右の縁のしおりのタブ・ADR-060 D4）の最初のコードと同じコミットで入れる。
//!
//! M11 が先に確定した失敗条件のうち、コードで縛れる 3 つ:
//!
//! 1. **文字・量を出さない**（A20・ADR-025 D1・PC-8・PC-10）: `S1Tab.tsx` の JSX にテキストの子が無い・
//!    `title`・`aria-label`・数を文字にする関数・日時を使わない。タブへ送る値は 3 つの真偽値だけ
//!    （`s1_tab::tests::the_view_serializes_to_three_booleans_only`）。
//! 2. **共有状態を読む API を呼ばない**（A19・`data-privacy` ルール 7）: タブの Rust と React に、
//!    画面共有・収録の有無や他のアプリの窓を読む API の名前が無い。
//! 3. **誘いが開いている間タブが空でない**（PC-12）: `s1_tab::tests::an_open_invite_never_leaves_the_tab_empty`
//!    （形と大きさ）と、下の `the_tab_component_draws_a_shape_while_visible`（部品が描く要素を持つ）。
//!
//! どの検査も、正常で緑・仕込むと赤になることを同じテストの中で確かめる（検査対象が無いから緑、を作らない）。
//! ⚠️ `s1_tab_window` は macOS だけのモジュールなので、本文は `include_str!` で読む（Windows でも走る）。

// ⚠️ Windows の CI は CRLF で checkout するので、本文は LF にそろえてから照合する（`"\n}\n"` などが空振りして赤になった・2026-12-02）。
fn lf(cell: &'static std::sync::OnceLock<String>, raw: &'static str) -> &'static str {
    cell.get_or_init(|| raw.replace("\r\n", "\n"))
}
fn tab_tsx() -> &'static str {
    static C: std::sync::OnceLock<String> = std::sync::OnceLock::new();
    lf(&C, include_str!("../../src/components/S1Tab.tsx"))
}
fn tab_rs() -> &'static str {
    static C: std::sync::OnceLock<String> = std::sync::OnceLock::new();
    lf(&C, include_str!("s1_tab.rs"))
}
fn tab_window_rs() -> &'static str {
    static C: std::sync::OnceLock<String> = std::sync::OnceLock::new();
    lf(&C, include_str!("s1_tab_window.rs"))
}
/// Windows の窓の層（`#[cfg(windows)]` のときだけコンパイルされるが、検査は両 OS で本文を読む）。
fn tab_window_win_rs() -> &'static str {
    static C: std::sync::OnceLock<String> = std::sync::OnceLock::new();
    lf(&C, include_str!("s1_tab_window_windows.rs"))
}
fn lib_rs() -> &'static str {
    static C: std::sync::OnceLock<String> = std::sync::OnceLock::new();
    lf(&C, include_str!("lib.rs"))
}

/// 注釈（`//` から行末・`/* … */`）を除く。注釈の中の語で赤にしない。
fn strip_comments(src: &str) -> String {
    let mut out = String::with_capacity(src.len());
    let mut in_block = false;
    for line in src.lines() {
        let mut rest = line;
        let mut kept = String::new();
        loop {
            if in_block {
                match rest.find("*/") {
                    Some(i) => {
                        in_block = false;
                        rest = &rest[i + 2..];
                    }
                    None => break,
                }
            } else {
                let line_c = rest.find("//");
                let block = rest.find("/*");
                match (line_c, block) {
                    (Some(l), Some(b)) if b < l => {
                        kept.push_str(&rest[..b]);
                        in_block = true;
                        rest = &rest[b + 2..];
                    }
                    (Some(l), _) => {
                        kept.push_str(&rest[..l]);
                        break;
                    }
                    (None, Some(b)) => {
                        kept.push_str(&rest[..b]);
                        in_block = true;
                        rest = &rest[b + 2..];
                    }
                    (None, None) => {
                        kept.push_str(rest);
                        break;
                    }
                }
            }
        }
        out.push_str(&kept);
        out.push('\n');
    }
    out
}

/// `return (` から始まる JSX の塊（部品が描くもの）を取り出す。見つからなければ `None`。
fn jsx_block(src: &str) -> Option<&str> {
    let start = src.rfind("return (")?;
    let rest = &src[start..];
    let end = rest.find("\n  );")?;
    Some(&rest[..end])
}

/// JSX の要素の間（`>` と `<` の間）に、空白でも `{` で始まる式でもない文字があるか。
/// ★ 式の子（`{count}` など）も文字・数を出しうるので、子として置かれた `{` も赤にする。
fn jsx_text_children(jsx: &str) -> Vec<String> {
    let mut found = Vec::new();
    let bytes: Vec<char> = jsx.chars().collect();
    let mut i = 0;
    let mut depth_brace = 0i32;
    let mut in_tag = false;
    let mut text = String::new();
    // 最初の要素より前（`return (` など）は JSX の外なので見ない。
    while i < bytes.len() && bytes[i] != '<' {
        i += 1;
    }
    while i < bytes.len() {
        let c = bytes[i];
        if in_tag {
            match c {
                '{' => depth_brace += 1,
                '}' => depth_brace -= 1,
                '>' if depth_brace == 0 => {
                    in_tag = false;
                    text.clear();
                }
                _ => {}
            }
        } else if c == '<' {
            let t = text.trim();
            if !t.is_empty() {
                found.push(t.to_string());
            }
            text.clear();
            in_tag = true;
        } else {
            text.push(c);
        }
        i += 1;
    }
    // 最後の閉じタグの後は JSX の外（`)` など）なので見ない。
    found
}

/// 1 の失敗条件（文字・量）を `src` に当てて、見つかったものを返す。
fn text_or_quantity_violations(src: &str) -> Vec<String> {
    let code = strip_comments(src);
    let mut v = Vec::new();
    match jsx_block(&code) {
        Some(jsx) => {
            for t in jsx_text_children(jsx) {
                v.push(format!("JSX の子に文字・式: {t:?}"));
            }
        }
        None => v.push("JSX の塊（return (…)）が見つからない".to_string()),
    }
    for needle in [
        "title=",
        "aria-label",
        "aria-valuenow",
        "aria-valuetext",
        "<text",
        "<title",
        "toFixed",
        "toString",
        "toLocaleString",
        "String(",
        "Intl.",
        "new Date",
        "Date.now",
        "innerText",
        "textContent",
        "innerHTML",
    ] {
        if code.contains(needle) {
            v.push(format!("文字・量の口: {needle}"));
        }
    }
    v
}

/// 2 の失敗条件（共有状態・他のアプリの窓を読む API）。前の 12 個は macOS、後ろの 29 個は Windows（2026-12-02）:
/// 他のプロセスの窓の列挙・前面の窓・窓の題名・画面の取り込み（Graphics Capture・DXGI の複製・GDI の写し）。
/// ⚠️ 名前どうしが部分文字列にならないように選ぶ（仕込みの検査が 1 つだけ赤になることを見る）。
/// ⚠️ 取り込みの名前は `concat!` で 2 つに分けて書く。`scripts/check_invitation_surface.py`（条件 2）は注釈を除いた
/// 本文に名前があるだけで「呼んでいる」と数えるので、この一覧そのものが CI で赤になった（2026-12-02）。
const SHARING_STATE_APIS: [&str; 41] = [
    concat!("SCShareable", "Content"),
    concat!("SC", "Stream"),
    "SCContentFilter",
    concat!("CGWindowList", "CopyWindowInfo"),
    "copy_window_info",
    concat!("CGWindowList", "CreateImage"),
    "CGDisplayStream",
    "CGDisplayIsCaptured",
    concat!("CGPreflight", "ScreenCaptureAccess"),
    "CGRequestScreenCaptureAccess",
    concat!("getDisplay", "Media"),
    "kCGWindowSharingState",
    "EnumWindows",
    "EnumDesktopWindows",
    "EnumChildWindows",
    "FindWindow",
    "GetForegroundWindow",
    "GetWindowTextW",
    concat!("GraphicsCapture", "Item"),
    concat!("GraphicsCapture", "Session"),
    "Direct3D11CaptureFramePool",
    "DuplicateOutput",
    concat!("Print", "Window"),
    "BitBlt",
    // /cross-review の Claude M5・security-checker L1（2026-12-02）: 他の窓・前面・画面の中身を読む口
    "GetWindowTextA",
    "InternalGetWindowText",
    "GetWindowThreadProcessId",
    "GetGUIThreadInfo",
    "WindowFromPoint",
    "GetTopWindow",
    "GetShellWindow",
    "GetWindow(",
    "GetClassName",
    concat!("SetWinEvent", "Hook"),
    "IUIAutomation",
    "SHQueryUserNotificationState",
    "GetDC(",
    "GetWindowDC",
    "GetPixel",
    "GetDCEx",
    "StretchBlt",
];

fn sharing_state_violations(src: &str) -> Vec<&'static str> {
    let code = strip_comments(src);
    SHARING_STATE_APIS
        .iter()
        .copied()
        .filter(|api| code.contains(api))
        .collect()
}

/// ★ M11 の 1: タブの部品は文字も量も出さない。正常で緑・仕込むと赤。
#[test]
fn the_tab_component_shows_no_text_or_quantity() {
    assert_eq!(
        text_or_quantity_violations(tab_tsx()),
        Vec::<String>::new(),
        "S1Tab.tsx が文字・量を出している"
    );
    // 仕込み: 文字の子・式の子・title・数の文字化はどれも赤になる
    let planted_text = tab_tsx().replacen("</svg>", "しおり</svg>", 1);
    assert!(
        !text_or_quantity_violations(&planted_text).is_empty(),
        "文字の子を見逃した"
    );
    let planted_expr = tab_tsx().replacen("</svg>", "{view.extended}</svg>", 1);
    assert!(
        !text_or_quantity_violations(&planted_expr).is_empty(),
        "式の子を見逃した"
    );
    let planted_title = tab_tsx().replacen("<svg", "<svg title=\"x\"", 1);
    assert!(
        !text_or_quantity_violations(&planted_title).is_empty(),
        "title を見逃した"
    );
    let planted_num =
        tab_tsx().replacen("const press", "const n = (3).toFixed(0);\n  const press", 1);
    assert!(
        !text_or_quantity_violations(&planted_num).is_empty(),
        "数の文字化を見逃した"
    );
    // 塊が無い（壊れた）ときも赤
    assert!(!text_or_quantity_violations("export default 1;").is_empty());
    // 注釈の中の語では赤にしない
    let commented = tab_tsx().replacen("const press", "// title= toFixed\n  const press", 1);
    assert_eq!(
        text_or_quantity_violations(&commented),
        Vec::<String>::new()
    );
}

/// ★ M11 の 2: タブの層は共有状態・他のアプリの窓を読む API を呼ばない。正常で緑・仕込むと赤。
#[test]
fn the_tab_layers_never_read_sharing_state() {
    for (name, src) in [
        ("S1Tab.tsx", tab_tsx()),
        ("s1_tab.rs", tab_rs()),
        ("s1_tab_window.rs", tab_window_rs()),
        ("s1_tab_window_windows.rs", tab_window_win_rs()),
    ] {
        assert_eq!(
            sharing_state_violations(src),
            Vec::<&str>::new(),
            "{name} が共有状態を読む API を使っている"
        );
    }
    for api in SHARING_STATE_APIS {
        let planted = format!("{}\nfn x() {{ {api}(); }}\n", tab_window_rs());
        assert_eq!(
            sharing_state_violations(&planted),
            vec![api],
            "{api} を見逃した"
        );
        let planted_win = format!(
            "{}\nfn x() {{ unsafe {{ {api}(); }} }}\n",
            tab_window_win_rs()
        );
        assert_eq!(
            sharing_state_violations(&planted_win),
            vec![api],
            "{api} を Windows の窓で見逃した"
        );
    }
    // Windows: 自窓を共有から外し、読み返す（設定の後と、出すたびの 2 か所以上）
    let win = strip_comments(tab_window_win_rs());
    assert!(win.contains("SetWindowDisplayAffinity(h, WDA_EXCLUDEFROMCAPTURE)"));
    assert!(win.matches("check_excluded_from_capture(h)?;").count() >= 2);
    // 出している間も見張りが読み返し、外れていたら隠す（security-checker M1）
    //（引っ込めて窓を隠している間だけ読まない・出し直す前にかけ直す・`the_windows_tab_reapplies_capture_exclusion_on_every_show`）
    assert!(win.contains(
        "} else {\n                check_excluded_from_capture(h)\n            }\n            .and_then(|()| place_and_read(&handle, h));"
    ));
    assert!(win.contains("if affinity != WDA_EXCLUDEFROMCAPTURE.0 {"));
    // 共有から外す受動的な印（自窓の sharingType を None にする）は使ってよく、使っている（fail-closed の読み返し）
    let code = strip_comments(tab_window_rs());
    assert!(code.contains("set_content_protected(true)"));
    assert!(
        code.matches("sharingType() != objc2_app_kit::NSWindowSharingType::None")
            .count()
            >= 2
    );
}

/// 3 の失敗条件（静的）: 見えているはずの形を見えなくする書き方。
/// ⚠️ 決まった並びの一覧なので、言い換えの全部は拾えない（/cross-review 2 巡目）。新しい書き方を足したら一覧も足す。
const HIDING: [&str; 18] = [
    "opacity: 0",
    "opacity:0",
    "opacity={0}",
    "Opacity={0}",
    "Opacity=\"0\"",
    "Opacity='0'",
    "'transparent'",
    "fillOpacity={0}",
    "display: \"none\"",
    "display:\"none\"",
    "visibility",
    "\"transparent\"",
    "width=\"0\"",
    "height=\"0\"",
    "scale(0",
    "hidden",
    "fill=\"none\"",
    "fill='none'",
];

fn hiding_violations(src: &str) -> Vec<&'static str> {
    let code = strip_comments(src);
    HIDING
        .iter()
        .copied()
        .filter(|h| code.contains(h))
        .collect()
}

/// ★ M11 の 3（静的の側）: 部品は `visible` の間、形の要素を必ず描く（空の窓を出さない）。
/// 形と大きさは `s1_tab::tests::an_open_invite_never_leaves_the_tab_empty` が縛る。
#[test]
fn the_tab_component_draws_a_shape_while_visible() {
    let code = strip_comments(tab_tsx());
    let jsx = jsx_block(&code).expect("JSX の塊");
    assert!(
        jsx.contains("<svg") && jsx.contains("<path"),
        "形を描いていない"
    );
    assert!(jsx.contains("d={view.bookmarked ? BOOKMARKED_PATH : REST_PATH}"));
    // 見えなくする書き方が無い。仕込むとどれも赤（/cross-review の Codex: 要素があるだけでは素通りする）
    assert_eq!(hiding_violations(tab_tsx()), Vec::<&str>::new());
    for h in HIDING {
        let planted = tab_tsx().replacen("<path", &format!("<path data-x='{h}'"), 1);
        assert!(hiding_violations(&planted).contains(&h), "{h} を見逃した");
    }
    // 隠すのは `visible` が偽のときだけ（早い `return` を足すと赤）
    assert_eq!(code.matches("return null;").count(), 1);
    assert_eq!(
        code.matches("return (\n    <svg").count(),
        1,
        "描く経路は 1 つだけ"
    );
    assert_eq!(code.matches("<svg").count(), 1);
    // 部品の中の早い return（`return <></>;` など）も赤にする: 部品の本文の return の数を固定する
    let comp = &code[code.find("export default function S1Tab").expect("部品")..];
    let n_return = |c: &str| c.matches("return").count();
    let base = n_return(comp);
    let planted = comp.replacen(
        "  const press",
        "  if (view.bookmarked) {\n    return <></>;\n  }\n  const press",
        1,
    );
    assert_ne!(planted, comp, "仕込めていない");
    assert_ne!(n_return(&planted), base, "早い return を見逃した");
    assert_eq!(
        base, EXPECTED_RETURNS,
        "部品の中の return の数が変わった（早い return を足していないか）"
    );
    assert!(code.contains("if (!view.visible) {\n    return null;"));
    // イベント名・label が Rust と一致する
    assert!(tab_tsx().contains(&format!("\"{}\"", crate::s1_tab::STATE_EVENT)));
    let main = include_str!("../../src/main.tsx").replace("\r\n", "\n");
    assert!(main.contains(&format!("\"{}\"", crate::s1_tab::WINDOW_LABEL)));
    let cap = include_str!("../capabilities/s1-tab.json").replace("\r\n", "\n");
    assert!(cap.contains(&format!("\"{}\"", crate::s1_tab::WINDOW_LABEL)));
}

/// タブの窓は、伸び縮みを窓の大きさで行う（透明な余白を作らない）。クリックを受けるのはタブの窓だけ。
#[test]
fn the_tab_window_is_sized_to_the_tab() {
    let code = strip_comments(tab_window_rs());
    assert!(code.contains("geometry::size(view)"));
    assert!(code.contains("set_frame(ns, size.0, size.1)"));
    assert!(code.contains("panel.set_ignore_mouse_events(false)"));
    assert!(code.contains("accept_first_mouse(true)"));
    // key を返す（フォーカスを奪わない）
    assert!(code.contains("resign_key_window()"));
    // ★ 押してもアプリを前に出さない（2026-12-01 の実測で、無いと押すたびに前面が開発版に変わった・判断 8）
    assert!(code.contains("prevent_activation(ns);"));
    assert!(code.contains("_setPreventsActivation: true"));
    // 上げない（IME の件）: 層を変えない
    assert!(!code.contains("setLevel"));
}

/// Windows のタブの窓も、伸び縮みを窓の大きさで行い、クリックを受け、焦点を取らない（2026-12-02）。
///
/// 仕込みは「赤になるべき理由」（違反の文字列の一部）と組にし、その理由で赤になることを確かめる
/// （別の理由でたまたま赤になるのを「見つけた」と数えない・/cross-review 2 巡目の Claude L3）。
#[test]
fn the_windows_tab_window_is_sized_to_the_tab_and_never_takes_focus() {
    assert_eq!(
        windows_window_violations(tab_window_win_rs()),
        Vec::<String>::new()
    );
    for (from, to, reason) in [
        // 焦点を奪う呼び出し
        ("fn hide(", "fn z() { unsafe { SetForegroundWindow(h); } }\nfn hide(", "SetForegroundWindow"),
        ("fn hide(", "fn z() { unsafe { SetFocus(h); } }\nfn hide(", "SetFocus"),
        ("fn hide(", "fn z() { unsafe { SetActiveWindow(h); } }\nfn hide(", "SetActiveWindow"),
        // 焦点を取って出す
        ("ShowWindow(h, SW_SHOWNOACTIVATE)", "ShowWindow(h, SW_SHOW)", "SW_SHOW)"),
        ("ShowWindow(h, SW_SHOWNOACTIVATE)", "ShowWindow(h, SW_RESTORE)", "SW_RESTORE"),
        // クリックを後ろへ通す印（透明な余白で後ろのクリックを奪う型に戻る）
        ("fn hide(", "fn z(w: &tauri::WebviewWindow<Wry>) { let _ = w.set_ignore_cursor_events(true); }\nfn hide(", "set_ignore_cursor_events"),
        // 押しても前に出さない答えを外す
        ("return LRESULT(MA_NOACTIVATE as isize);", "return LRESULT(0);", "MA_NOACTIVATE"),
        // 窓の大きさで動かさない
        ("hwnd().is_some_and(|h| set_frame(&handle, h, size.0, size.1, false))", "true", "set_frame(&handle, h, size.0, size.1, false)"),
        // Tauri の窓の出し方・設定（拡張スタイルを書き直しうる）・UFCS の書き方も
        ("fn hide(", "fn z(w: &tauri::WebviewWindow<Wry>) { let _ = w.show(); }\nfn hide(", ".show()"),
        ("fn hide(", "fn z(w: &tauri::WebviewWindow<Wry>) { let _ = tauri::WebviewWindow::show(w); }\nfn hide(", "::show("),
        ("fn hide(", "fn z(w: &tauri::WebviewWindow<Wry>) { let _ = w.set_always_on_top(true); }\nfn hide(", ".set_"),
        // 出すと同時に見せる・焦点を取りうる出し方
        ("let mut flags = SWP_NOACTIVATE;", "let mut flags = SWP_NOACTIVATE | SWP_SHOWWINDOW;", "SWP_SHOWWINDOW"),
        // 2 本目の SetWindowPos（SWP_NOACTIVATE の無い置き方）
        ("fn hide(", "fn z(h: HWND) { let _ = unsafe { SetWindowPos(h, None, 0, 0, 1, 1, SWP_NOZORDER) }; }\nfn hide(", "SetWindowPos の数"),
        // 拡張スタイルの反映の SetWindowPos から SWP_NOACTIVATE を外す（2 巡目の Claude L2）
        ("SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED", "SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_FRAMECHANGED", "SWP_NOACTIVATE | SWP_FRAMECHANGED"),
        // 読み返しを外す・意味を潰す（出すたびの拡張スタイル・置いた後の矩形・見張りの affinity）
        ("    check_no_activate_style(h)?;\n    if !set_frame(", "    if !set_frame(", "check_no_activate_style(h)?;"),
        ("        && frame_is(h, (x, y, cw, ch))\n", "\n", "&& frame_is(h, (x, y, cw, ch))"),
        ("        ) == want\n", "        ) == want || true\n", "== want || true"),
        ("    if now & want != want {", "    if false {", "if now & want != want {"),
        ("} else {\n                check_excluded_from_capture(h)\n            }", "} else {\n                Ok(())\n            }", "} else {\n                check_excluded_from_capture(h)"),
        // 外れたのに隠さない
        ("format!(\"hidden: {e}\"));\n                    hide(&handle);", "format!(\"hidden: {e}\"));", "AFFINITY_WARNED"),
        // affinity で隠した後に提示の記録を閉じない
        ("crate::s1_tab_presence_end_now();", "", "s1_tab_presence_end_now"),
        // 置けないのに窓を出したままにする
        ("let _ = unsafe { ShowWindow(h, SW_HIDE) };\n    }\n    Ok(TabRead {", "\n    }\n    Ok(TabRead {", "ShowWindow(h, SW_HIDE) };\n    }\n    Ok(TabRead {"),
        // 動きの印をロックの外で立てる・世代の照合を外す
        ("MOTION_ACTIVE.store(if will_move { gen } else { 0 }, Ordering::SeqCst);", "", "MOTION_ACTIVE.store(if will_move"),
        ("let applied = read.applied && MOTION_GEN.load(Ordering::SeqCst) == read.gen;", "let applied = read.applied;", "read.gen"),
        // 画面が切れていても見えていたと数える
        ("&& matches!(display, DISPLAY_ON | DISPLAY_DIMMED)", "", "DISPLAY_ON | DISPLAY_DIMMED"),
    ] {
        let planted = tab_window_win_rs().replacen(from, to, 1);
        assert_ne!(planted, tab_window_win_rs(), "仕込めていない: {to}");
        let found = windows_window_violations(&planted);
        assert!(
            found.iter().any(|f| f.contains(reason)),
            "正しい理由で赤にならない: {to:?} → {found:?}"
        );
    }
}

/// Windows の窓の層の失敗条件（焦点を取る・クリックを通す・窓の大きさで動かさない・読み返しを外す）。
fn windows_window_violations(src: &str) -> Vec<String> {
    let code = strip_comments(src);
    let mut v = Vec::new();
    for needle in [
        "SetForegroundWindow",
        "SetFocus",
        "SetActiveWindow",
        "BringWindowToTop",
        "set_ignore_cursor_events",
        "set_focus",
        "SW_SHOW)",
        "SW_SHOWNORMAL",
        "SW_SHOWDEFAULT",
        "SW_RESTORE",
        "SW_SHOWMAXIMIZED",
        "SW_NORMAL",
        "SWP_SHOWWINDOW",
        ".show()",
        "::show(",
        ".set_",
        "== want || true",
    ] {
        if code.contains(needle) {
            v.push(format!("使ってはいけない: {needle}"));
        }
    }
    for needle in [
        "geometry::size(view)",
        "geometry::frame_px(",
        "let ok = hwnd().is_some_and(|h| set_frame(&handle, h, size.0, size.1, false));",
        "WS_EX_NOACTIVATE.0 | WS_EX_TOOLWINDOW.0",
        "if now & want != want {",
        "SetWindowSubclass(h, Some(no_activate_on_click), SUBCLASS_ID, 0)",
        "if msg == WM_MOUSEACTIVATE {\n        return LRESULT(MA_NOACTIVATE as isize);",
        "ShowWindow(h, SW_SHOWNOACTIVATE)",
        ".focused(false)",
        "SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED",
        // 出すたびの拡張スタイルの読み返し・置いた後の矩形の読み返し・見張りの affinity の読み返し
        "    check_no_activate_style(h)?;\n    if !set_frame(",
        "        && frame_is(h, (x, y, cw, ch))\n",
        "        ) == want\n}",
        "} else {\n                check_excluded_from_capture(h)\n            }\n            .and_then(|()| place_and_read(&handle, h));",
        "Err(e) => {\n                    warn_once(&AFFINITY_WARNED, &format!(\"hidden: {e}\"));\n                    hide(&handle);",
        "let _ = tx.send(ProbeRead::Hidden);",
        "crate::s1_tab_presence_end_now();",
        // 置けなければ引っ込める・置けたら焦点を取らずに出し直す
        "} else if !WITHDRAWN.swap(true, Ordering::SeqCst) {",
        "let _ = unsafe { ShowWindow(h, SW_HIDE) };\n    }\n    Ok(TabRead {",
        // 世代・形・動きの印をロックの中で書く・読んだ世代と照合する
        "MOTION_ACTIVE.store(if will_move { gen } else { 0 }, Ordering::SeqCst);",
        "let applied = read.applied && MOTION_GEN.load(Ordering::SeqCst) == read.gen;",
        // 画面が切れている間は見えていない
        "&& matches!(display, DISPLAY_ON | DISPLAY_DIMMED)",
    ] {
        if !code.contains(needle) {
            v.push(format!("無い: {needle}"));
        }
    }
    // 動かすときは焦点を取らない印を必ず付ける
    if !code.contains("let mut flags = SWP_NOACTIVATE;") {
        v.push("SetWindowPos に SWP_NOACTIVATE が無い".to_string());
    }
    // SetWindowPos は 2 か所だけ（拡張スタイルの反映と set_frame・どちらも SWP_NOACTIVATE）
    let n = code.matches("SetWindowPos(").count();
    if n != 2 {
        v.push(format!("SetWindowPos の数が 2 でない: {n}"));
    }
    v
}

/// `src` の中で `handmark_edge_strip::` の後に続く名前（`(` まで）を集める。
fn strip_calls(src: &str) -> Vec<String> {
    let code = strip_comments(src);
    code.match_indices("handmark_edge_strip::")
        .map(|(i, m)| {
            code[i + m.len()..]
                .chars()
                .take_while(|c| c.is_alphanumeric() || *c == '_')
                .collect()
        })
        .collect()
}

/// ★ M11 の 2 の続き: タブの窓が使ってよい `handmark_edge_strip` の口は、見えているかの読みの 2 つだけ
/// （そのモジュールは全画面の判定に他のアプリの窓の一覧を読む。そこを経由させない・/cross-review の Claude LOW）。
#[test]
fn the_tab_window_uses_only_the_two_visibility_reads_from_the_strip() {
    const ALLOWED: [&str; 2] = ["session_view", "strip_seen"];
    let used = strip_calls(tab_window_rs());
    assert_eq!(
        used.len(),
        2,
        "見えているかの読みが見つからない・増えた: {used:?}"
    );
    for u in &used {
        assert!(ALLOWED.contains(&u.as_str()), "許していない口: {u}");
    }
    // 仕込み: 他の口を使うと赤
    let planted = format!(
        "{}\nfn y() {{ crate::handmark_edge_strip::spot(); }}\n",
        tab_window_rs()
    );
    assert!(
        strip_calls(&planted)
            .iter()
            .any(|u| !ALLOWED.contains(&u.as_str())),
        "許していない口を見逃した"
    );
}

/// 部品（`export default function S1Tab` 以降）の `return` の数（`readNow`・聞き始め・後始末・隠す・描く）。
const EXPECTED_RETURNS: usize = 5;

/// ★ タブの形の同期は、入力の読み・`last` の書き・行の送り・窓への配りを `S1_TAB` を持ったまま行う
/// （/cross-review の両者一致・security-checker MEDIUM。ロックを途中で放すと古い形が後から窓に当たる）。
/// 形の知らせ（emit）は macOS では窓の層の世代の中で配る（2 巡目の両者一致）。
#[test]
fn the_tab_sync_holds_the_lock_through_the_dispatch() {
    let lib = lib_rs();
    let from = lib
        .find("fn s1_tab_sync(app: &tauri::AppHandle) {")
        .expect("s1_tab_sync");
    let body = &lib[from..from + lib[from..].find("\n}\n").expect("終わり")];
    const AFTER: [&str; 3] = [
        "s1_tab_input()",
        "s1_tab_window::apply(app, view)",
        "app.emit_to(",
    ];
    assert!(lock_held_through(body, &AFTER));
    assert!(body.contains("if g.closed {"));
    for f in [
        "fn s1_tab_presence_sample(",
        "fn s1_tab_finish_before_end(",
        "fn s1_tab_presence_end_now(",
    ] {
        let from = lib.find(f).expect(f);
        let body = &lib[from..from + lib[from..].find("\n}\n").unwrap()];
        assert!(lock_held_through(body, &["s1_tab_send_row_locked("]), "{f}");
    }
    // 仕込み: ロックを放す・動かす・入れ子で取る変異はどれも赤
    for (from, to) in [
        ("    g.last = view;", "    g.last = view;\n    drop (g);"),
        (
            "    g.last = view;",
            "    g.last = view;\n    std::mem::drop(g);",
        ),
        (
            "    let mut g = s1_tab_lock();",
            "    {\n        let mut g = s1_tab_lock();\n    }\n    let mut g = s1_tab_lock();",
        ),
        (
            "    let mut g = s1_tab_lock();",
            "    let mut g = s1_tab_lock();\n    let g2 = g;\n    let mut g = g2;",
        ),
    ] {
        let planted = body.replacen(from, to, 1);
        assert_ne!(planted, body, "仕込めていない: {to}");
        assert!(
            !lock_held_through(&planted, &AFTER),
            "ロックを放す変異を見逃した: {to}"
        );
    }
    // 窓の層の知らせは世代を確かめてから送る（macOS と Windows）
    for src in [tab_window_rs(), tab_window_win_rs()] {
        let win = strip_comments(src);
        let apply = &win[win.find("pub fn apply(").expect("apply")..];
        let gen_check = apply
            .find("if MOTION_GEN.load(Ordering::SeqCst) == gen {")
            .expect("世代");
        let emit = apply
            .find("handle.emit_to(LABEL, crate::s1_tab::STATE_EVENT, view)")
            .expect("emit");
        assert!(gen_check < emit);
    }
}

/// `body` で、関数の頭の字下げ（4 空白）でガード `g` を 1 度だけ取り、`after` のどれよりも前にあり、
/// 途中でガードを放す・動かす書き方が無いか。
fn lock_held_through(body: &str, after: &[&str]) -> bool {
    let Some(lock) = body.find("\n    let mut g = s1_tab_lock();") else {
        return false;
    };
    let squashed: String = body.chars().filter(|c| !c.is_whitespace()).collect();
    if squashed.contains("drop(g)")
        || squashed.matches("s1_tab_lock()").count() != 1
        || squashed.contains("=g;")
    {
        return false;
    }
    after
        .iter()
        .filter_map(|a| body.find(a))
        .all(|at| at > lock)
}

// ---- 出すたびに共有から外し直す（Windows・2026-12-06 の G-GEAR の 4c） ----

/// 注釈を除き、空白をすべて取る（rustfmt の改行の違いで赤にしない）。
fn squash(src: &str) -> String {
    strip_comments(src)
        .chars()
        .filter(|c| !c.is_whitespace())
        .collect()
}

/// 注釈を除いた本文から、行頭の `fn name(` で始まる最上位の関数を、rustfmt が置く行頭の `}` まで切り出して
/// 押しつぶす（無ければ空）。波括弧を数えないので、文字列の中の波括弧で範囲がずれない（/cross-review の Claude L1）。
fn squashed_fn(src: &str, name: &str) -> String {
    let code = strip_comments(src);
    let Some(start) = code.find(&format!("\nfn {name}(")) else {
        return String::new();
    };
    let Some(len) = code[start..].find("\n}\n") else {
        return String::new();
    };
    squash(&code[start..start + len + 2])
}

fn at(hay: &str, needle: &str) -> Option<usize> {
    hay.find(needle)
}

/// タブの窓（Windows）が、出す口で毎回 affinity をかけ直し、読み返してから出し、出した後にも読み返すか（違反の一覧）。
///
/// ★ 隠す（`SW_HIDE`）と affinity が 0 に戻る。窓を作るときに 1 回かけて読み返すだけだと、一時停止で一度隠した
///   タブは読み返しで落ち続け、起動し直すまで出ない（12-06 の 4c）。
fn reapply_violations(src: &str) -> Vec<&'static str> {
    let code = squash(src);
    let mut v = Vec::new();
    let set = "SetWindowDisplayAffinity(h,WDA_EXCLUDEFROMCAPTURE)";
    let check = "check_excluded_from_capture(h)";
    let show = "ShowWindow(h,SW_SHOWNOACTIVATE)";
    // かけ直しの口は 1 つ: 書いて、読み返しの結果を返す
    let apply = squashed_fn(src, "apply_exclusion");
    match (at(&apply, set), at(&apply, check)) {
        (Some(s), Some(c)) if s < c && apply.ends_with(&format!("{check}}}")) => {}
        _ => v.push("apply_exclusion が書いて読み返した結果を返さない"),
    }
    if code.matches("SetWindowDisplayAffinity(").count() != 1 {
        v.push("SetWindowDisplayAffinity を apply_exclusion の外で呼ぶ");
    }
    if !squashed_fn(src, "make_tab_window").contains("apply_exclusion(h)?;") {
        v.push("窓を作るときに apply_exclusion を使わない");
    }
    // 出す口は 2 つだけ（show_at・見張りの出し直し）。隠す以外の `ShowWindow(` を書き方によらず数える
    // （変数名・SW_SHOWNA などの言い換えでも数える・Claude L3）。
    let shows = code.matches("ShowWindow(").count() - code.matches("ShowWindow(h,SW_HIDE)").count();
    if shows != 2 || code.matches(show).count() != 2 {
        v.push("SW_SHOWNOACTIVATE で出す口が 2 つでない");
    }
    // 出す口はどちらも、隣り合う並びで かけ直し → 印を下ろす → 出す → 読み返し
    // （前にあるかだけでなく並びで縛る・Claude L2）。show_at は関数の頭からの並びに固定する（取っ手を得た直後に
    // かけ直す。`if false { … }` の中に同じ並びを置いても頭の並びは崩れる・2 巡目の Codex）。
    let show_at = squashed_fn(src, "show_at");
    let Some(s) = at(&show_at, show) else {
        v.push("show_at が出す前にかけ直さない");
        return v;
    };
    if !show_at.starts_with(
        "fnshow_at(app:&AppHandle<Wry>,w:f64,hgt:f64)->Result<(),String>{leth=hwnd().ok_or_else(||\"windowisnotavailable\".to_string())?;apply_exclusion(h)?;check_no_activate_style(h)?;",
    ) || !at(&show_at, "apply_exclusion(h)?;").is_some_and(|a| a < s)
    {
        v.push("show_at が出す前にかけ直さない");
    }
    if !show_at.ends_with(&format!(
        "WITHDRAWN.store(false,Ordering::SeqCst);let_=unsafe{{{show}}};{check}?;Ok(())}}"
    )) {
        v.push("show_at が引っ込めの印を下ろして出し、出した後に読み返す、になっていない");
    }
    let place = squashed_fn(src, "place_and_read");
    let reshow_head = "ifWITHDRAWN.load(Ordering::SeqCst)&&check_no_activate_style(h).is_ok(){";
    if !place.contains(&format!(
        "{reshow_head}apply_exclusion(h)?;WITHDRAWN.store(false,Ordering::SeqCst);let_=unsafe{{{show}}};"
    )) {
        v.push("place_and_read が出し直す前にかけ直さない");
    }
    if !place.contains(&format!("let_=unsafe{{{show}}};{check}?;}}")) {
        v.push("place_and_read が出し直した後に読み返さない");
    }
    // place_and_read の失敗は見張りへ返す（見張りが隠しきって提示の記録を閉じる）
    if !place.starts_with("fnplace_and_read(app:&AppHandle<Wry>,h:HWND)->Result<TabRead,String>{") {
        v.push("place_and_read が失敗を返さない");
    }
    // 見張りが読み返しを飛ばすのは、引っ込めの印が立ち、かつ窓が本当に隠れている間だけ
    let probe = squashed_fn(src, "probe_loop");
    if !probe.contains(&format!(
        "letskip=WITHDRAWN.load(Ordering::SeqCst)&&!unsafe{{IsWindowVisible(h)}}.as_bool();letread=ifskip{{Ok(())}}else{{{check}}}.and_then(|()|place_and_read(&handle,h));"
    )) {
        v.push("見張りが出している間の読み返しを飛ばす");
    }
    v
}

/// ★ 4c: 一時停止の後にタブが消えない（出すたびにかけ直す）。正常で緑・崩すと赤。
#[test]
fn the_windows_tab_reapplies_capture_exclusion_on_every_show() {
    let src = tab_window_win_rs();
    assert_eq!(reapply_violations(src), Vec::<&str>::new());
    // 仕込みは「赤になるべき理由」と組にし、その理由で赤になることを確かめる。
    for (from, to, reason) in [
        // 直す前の形: 出す前に読み返すだけ
        (
            "    apply_exclusion(h)?;\n    check_no_activate_style(h)?;",
            "    check_excluded_from_capture(h)?;\n    check_no_activate_style(h)?;",
            "show_at が出す前にかけ直さない",
        ),
        // 出した後の読み返しを外す
        (
            "    check_excluded_from_capture(h)?;\n    Ok(())\n}",
            "    Ok(())\n}",
            "show_at が引っ込めの印を下ろして出し、出した後に読み返す、になっていない",
        ),
        // 引っ込めた後の出し直しでかけ直さない・出した後に読み返さない
        (
            "            apply_exclusion(h)?;\n            WITHDRAWN.store(false",
            "            WITHDRAWN.store(false",
            "place_and_read が出し直す前にかけ直さない",
        ),
        (
            "            check_excluded_from_capture(h)?;\n        }",
            "        }",
            "place_and_read が出し直した後に読み返さない",
        ),
        // かけ直しの読み返しの結果を捨てる
        (
            "    check_excluded_from_capture(h)\n}",
            "    let _ = check_excluded_from_capture(h);\n    Ok(())\n}",
            "apply_exclusion が書いて読み返した結果を返さない",
        ),
        // 窓を作るときに直に書く（かけ直しの口を 2 つにする）
        (
            "    apply_exclusion(h)?;\n    HWND_RAW.store",
            "    unsafe { SetWindowDisplayAffinity(h, WDA_EXCLUDEFROMCAPTURE) }.map_err(|e| e.to_string())?;\n    HWND_RAW.store",
            "SetWindowDisplayAffinity を apply_exclusion の外で呼ぶ",
        ),
        // 出している間も読み返しを飛ばす・出している間にかけ直して外れを隠す
        (
            "let read = if skip {",
            "let read = if true {",
            "見張りが出している間の読み返しを飛ばす",
        ),
        // 飛ばすかを印だけで決める（印と窓がずれると見えている窓を読まない・/cross-review の 3 系統一致）
        (
            "WITHDRAWN.load(Ordering::SeqCst) && !unsafe { IsWindowVisible(h) }.as_bool();",
            "WITHDRAWN.load(Ordering::SeqCst);",
            "見張りが出している間の読み返しを飛ばす",
        ),
        // show_at が引っ込めの印を下ろさずに出す
        (
            "    WITHDRAWN.store(false, Ordering::SeqCst);\n    // SAFETY: `h` は生きた窓。焦点を取らずに見せる",
            "    // SAFETY: `h` は生きた窓。焦点を取らずに見せる",
            "show_at が引っ込めの印を下ろして出し、出した後に読み返す、になっていない",
        ),
        // 実行されない分岐に入れる（前にあるかだけの検査は通っていた・Claude L2）
        (
            "    apply_exclusion(h)?;\n    check_no_activate_style(h)?;",
            "    if false {\n        apply_exclusion(h)?;\n    }\n    check_no_activate_style(h)?;",
            "show_at が出す前にかけ直さない",
        ),
        (
            "            apply_exclusion(h)?;\n            WITHDRAWN.store(false",
            "            if false {\n                apply_exclusion(h)?;\n            }\n            WITHDRAWN.store(false",
            "place_and_read が出し直す前にかけ直さない",
        ),
        // 実際のかけ直しを消し、実行されない分岐に同じ並びを置く（2 巡目の Codex の筋書き）
        (
            "    apply_exclusion(h)?;\n    check_no_activate_style(h)?;",
            "    if false {\n        check_no_activate_style(h)?;\n        apply_exclusion(h)?;\n        check_no_activate_style(h)?;\n    }\n    check_no_activate_style(h)?;",
            "show_at が出す前にかけ直さない",
        ),
        // 別の書き方の出す口（変数名・SW_SHOWNA・Claude L3）
        (
            "fn hide(app: &AppHandle<Wry>) {",
            "fn z(w: HWND) {\n    let _ = unsafe { ShowWindow(w, SW_SHOWNA) };\n}\nfn hide(app: &AppHandle<Wry>) {",
            "SW_SHOWNOACTIVATE で出す口が 2 つでない",
        ),
        // 文字列の中の閉じ波括弧で関数の範囲がずれない（Claude L1）: show_at の頭に閉じ波括弧だけの文字列を置いても、
        // 後ろの関数の読み返しで緑にならない（出した後の読み返しを外して赤のまま）
        (
            "    check_excluded_from_capture(h)?;\n    Ok(())\n}\n\n/// タブの窓の HWND",
            "    let _ = \"}\";\n    Ok(())\n}\n\n/// タブの窓の HWND",
            "show_at が引っ込めの印を下ろして出し、出した後に読み返す、になっていない",
        ),
        (
            "            } else {\n                check_excluded_from_capture(h)\n            }",
            "            } else {\n                apply_exclusion(h)\n            }",
            "見張りが出している間の読み返しを飛ばす",
        ),
        // 3 つ目の出す口（かけ直さずに出す）
        (
            "fn hide(app: &AppHandle<Wry>) {",
            "fn z(h: HWND) {\n    let _ = unsafe { ShowWindow(h, SW_SHOWNOACTIVATE) };\n}\nfn hide(app: &AppHandle<Wry>) {",
            "SW_SHOWNOACTIVATE で出す口が 2 つでない",
        ),
        // 出し直しの失敗を見張りへ返さない
        (
            "fn place_and_read(app: &AppHandle<Wry>, h: HWND) -> Result<TabRead, String> {",
            "fn place_and_read(app: &AppHandle<Wry>, h: HWND) -> Option<TabRead> {",
            "place_and_read が失敗を返さない",
        ),
    ] {
        assert_eq!(src.matches(from).count(), 1, "変異の場所が 1 つでない: {from:?}");
        let planted = src.replacen(from, to, 1);
        let found = reapply_violations(&planted);
        assert!(
            found.contains(&reason),
            "正しい理由で赤にならない: {to:?} → {found:?}"
        );
    }
}

/// 起動の setup で、しおりのタブとメモの欄の窓の setup を呼ぶ箇所の数（注釈を除く本文で数える）。
fn setup_call_counts(lib: &str) -> (usize, usize) {
    let code = strip_comments(lib);
    (
        code.matches("s1_tab_window::setup(").count(),
        code.matches("s1_memo_window::setup(").count(),
    )
}

/// ★ タブとメモの欄の窓の setup は lib.rs でそれぞれ 1 回だけ呼ぶ（2026-12-10）。
/// 2 回呼ぶと 2 回目が「同じ名前の窓がもうある」で失敗し、`BUILD_FAILED` が立って 1 回目の窓も出ない。
/// v0.1.54 の Windows で、手跡の塊（macOS か Windows）と `#[cfg(windows)]` の塊の両方が呼び、
/// タブとメモの欄が一度も出なかった（`.steering/20261210-s1-windows-setup-dup/`・マージ 657b8ba7）。
/// macOS では片方の塊しかコンパイルされないので、手元の検査では見えない。本文で数えて両 OS で縛る。
/// ⚠️ 数えるのは本文の呼び出し箇所で、cfg と実行の回数は縛らない（Windows で呼ばれるかは実機の applog で見る）。
#[test]
fn the_tab_and_memo_windows_are_set_up_once() {
    assert_eq!(
        setup_call_counts(lib_rs()),
        (1, 1),
        "lib.rs がタブかメモの欄の窓の setup を 1 回でない数だけ呼ぶ（2 回目で BUILD_FAILED が立つ）"
    );
    // 仕込むと赤: 呼び出しを 1 つ足すと 2 になり、注釈の中の呼び出しは数えない。
    let planted = format!("{}\n    crate::s1_tab_window::setup(app);\n", lib_rs());
    assert_eq!(setup_call_counts(&planted).0, 2);
    let commented = format!("{}\n    // crate::s1_memo_window::setup(app);\n", lib_rs());
    assert_eq!(
        setup_call_counts(&commented).1,
        setup_call_counts(lib_rs()).1
    );
}
