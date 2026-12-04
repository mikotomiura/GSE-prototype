//! しおりのメモの欄（段 1・ADR-060 D5・同意文書 s1-n3-2 の注 G・配る前の条件 16）の純粋な部分。
//!
//! しおりを挟んだ直後に一行の欄の窓（`s1-memo`）を出し、閉じたら欄を開いていた区間を `shiori_memo` の行に書く。
//!
//! ## 約束
//!
//! - ★ メモの文字は、この部品にも backend のどこにも来ない。文字は `s1-memo` の webview の状態だけに置き
//!   （`src/components/S1Memo.tsx`）、invoke・emit に載せない（判断 7）。窓から届くのは閉じ方（[`WindowClose`]）だけ。
//! - 行は区間（開いた時刻・閉じた時刻・閉じ方）だけ。書いたかどうか・長さの欄はつくらない（改訂の判断 1）。
//! - 1 度に開く欄は 1 つ。開いている間にもう一度開けと言われても、区間を作り直さない。
//! - Tauri・logger・OS API を持たない（`lib.rs` が窓と行へ配る・`shiori.rs` と同じ作法）。

use serde::Deserialize;

/// メモの窓の label（`src/main.tsx` の分岐・`capabilities/s1-memo.json` と一致させる）。
pub const WINDOW_LABEL: &str = "s1-memo";

/// 窓へ様子を配るイベント名（`src/components/S1Memo.tsx` と一致させる）。
pub const MODE_EVENT: &str = "s1-memo-mode";

/// 欄を開いていた長さの上限（区間の削除で、壊れた値から epoch まで広げないための頭打ち・`redaction.rs`）。
/// 欄は触れずに 30 秒で閉じるので、ふつうは数十秒。
pub const OPEN_CAP_MS: u64 = 3_600_000;

/// backend が欄を開いたままにする上限（ms）。窓の 30 秒の閉じが届かない（最初の知らせの取りこぼし・窓の詰まり）
/// ときに、駆動スレッドが `timeout` で閉じる。区間の削除の頭打ち（[`OPEN_CAP_MS`]）はこれより長い。
pub const MAX_OPEN_MS: u64 = 5 * 60_000;

/// 窓の側で閉じた閉じ方（`s1_memo_closed` の引数）。★ 文字を運ぶ変種を作らない。
#[derive(Debug, Clone, Copy, PartialEq, Eq, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum WindowClose {
    /// Enter で置いた（書かずに Enter でも同じ）。
    Enter,
    /// Esc で閉じた（書いた文字は捨てる）。
    Esc,
    /// 欄の外を押した・焦点が外れた。
    Blur,
    /// 触れないまま時間が来た。
    Timeout,
}

/// `shiori_memo.closed_by`。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ClosedBy {
    Window(WindowClose),
    /// 欄を開いたまましおりを戻した。
    Return,
    /// 欄を開いたまま一時停止した。
    Pause,
    /// 欄を開いたまま、しおりを使えなくなった（同意の取り消し・段 1 でなくなった）。
    Unavailable,
    /// 欄を開いたままアプリを終了した。
    Quit,
}

impl ClosedBy {
    /// 行に書く固定の文字列。
    pub fn as_str(self) -> &'static str {
        match self {
            ClosedBy::Window(WindowClose::Enter) => "enter",
            ClosedBy::Window(WindowClose::Esc) => "esc",
            ClosedBy::Window(WindowClose::Blur) => "blur",
            ClosedBy::Window(WindowClose::Timeout) => "timeout",
            ClosedBy::Return => "return",
            ClosedBy::Pause => "pause",
            ClosedBy::Unavailable => "unavailable",
            ClosedBy::Quit => "quit",
        }
    }
}

/// `shiori_memo.closed_by` に書いてよい値（schema の enum・`ClosedBy::as_str` と一致させる）。
pub const CLOSED_BY_VALUES: [&str; 8] = [
    "enter",
    "esc",
    "blur",
    "timeout",
    "return",
    "pause",
    "unavailable",
    "quit",
];

/// `shiori_memo` 行の中身。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct MemoRow {
    /// 閉じた時刻（★ 区間の削除の鍵 `"t"`）。
    pub t: u64,
    /// 開いた時刻。
    pub open_ts: u64,
    pub closed_by: ClosedBy,
}

/// メモの欄の状態（開いた時刻だけ）。
#[derive(Debug, Default)]
pub struct Memo {
    open_ts: Option<u64>,
}

impl Memo {
    pub const fn new() -> Self {
        Self { open_ts: None }
    }

    /// 欄が開いているか。
    pub fn is_open(&self) -> bool {
        self.open_ts.is_some()
    }

    /// 開いてから [`MAX_OPEN_MS`] を過ぎたか（窓から閉じの知らせが来ないときの保険・/cross-review の両者一致）。
    pub fn overdue(&self, now: u64) -> bool {
        self.open_ts
            .is_some_and(|o| now.saturating_sub(o) > MAX_OPEN_MS)
    }

    /// 欄を開く。開けたら true（すでに開いていれば区間を作り直さず false）。
    pub fn open(&mut self, t: u64) -> bool {
        if self.open_ts.is_some() {
            return false;
        }
        self.open_ts = Some(t);
        true
    }

    /// 欄を閉じる。開いていれば行を返す（閉じた時刻は開いた時刻より前にしない）。
    pub fn close(&mut self, t: u64, closed_by: ClosedBy) -> Option<MemoRow> {
        let open_ts = self.open_ts.take()?;
        Some(MemoRow {
            t: t.max(open_ts),
            open_ts,
            closed_by,
        })
    }
}

/// メモの窓の画面のソース（`src/components/S1Memo.tsx`）から、メモの文字が外へ出うる箇所を挙げる（空なら無い）。
///
/// 見るもの: (1) `invoke(` の引数に文字の変数（`draft`・`saved`・入力の値）が出る、(2) 保存・送信の口
/// （localStorage・sessionStorage・indexedDB・emit・fetch・クリップボード・cookie）を使う、(3) console に文字の変数を渡す。
/// ★ 文字の変数の名はこのファイルの約束（`draft`・`saved`）。名を変えたらここも変える（テストが赤で知らせる）。
#[cfg(test)]
pub(crate) fn memo_text_leaks(src: &str) -> Vec<String> {
    const TEXT_NAMES: [&str; 4] = ["draft", "saved", "target.value", "currentTarget.value"];
    // ★ import はこの 4 行だけ（`as` の名の付け替えで invoke・emit を隠させない・security-checker LOW）
    const IMPORTS: [&str; 4] = [
        r#"import { useCallback, useEffect, useRef, useState } from "react";"#,
        r#"import type { CSSProperties } from "react";"#,
        r#"import { invoke } from "@tauri-apps/api/core";"#,
        r#"import { getCurrentWebviewWindow } from "@tauri-apps/api/webviewWindow";"#,
    ];
    const SINKS: &[&str] = &[
        "sendBeacon",
        "XMLHttpRequest",
        "WebSocket",
        "window.open",
        "document.title",
        "setTitle",
        "location.",
        "history.",
        "window.name",
        "caches",
        "console[",
        " = console.",
        "require(",
        "import(",
        "localStorage",
        "sessionStorage",
        "indexedDB",
        "emit(",
        "emitTo(",
        "fetch(",
        "clipboard",
        "document.cookie",
        "postMessage(",
    ];
    let mut out = Vec::new();
    for line in src
        .lines()
        .filter(|l| l.trim_start().starts_with("import "))
    {
        if !IMPORTS.contains(&line.trim()) {
            out.push(format!("import not allowed: {}", line.trim()));
        }
    }
    for sink in SINKS {
        if src.contains(sink) {
            out.push(format!("uses {sink}"));
        }
    }
    // 呼び出しの括弧の中身（入れ子を数える）
    let args_of = |from: usize| -> &str {
        let bytes = src.as_bytes();
        let mut depth = 0i32;
        for (i, &b) in bytes.iter().enumerate().skip(from) {
            match b {
                b'(' => depth += 1,
                b')' => {
                    depth -= 1;
                    if depth == 0 {
                        return &src[from..=i];
                    }
                }
                _ => {}
            }
        }
        &src[from..]
    };
    for call in ["invoke(", "invoke<", "console."] {
        let mut at = 0;
        while let Some(k) = src[at..].find(call) {
            let start = at + k;
            let open = src[start..].find('(').map_or(start, |o| start + o);
            let args = args_of(open);
            for name in TEXT_NAMES {
                if args.contains(name) {
                    out.push(format!("{call} carries {name}: {}", args.trim()));
                }
            }
            at = start + call.len();
        }
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    /// ★ 判断 7: メモの文字は窓の中だけ。画面のソースに外へ出す口が無い。
    #[test]
    fn memo_window_source_does_not_send_or_store_the_text() {
        let src = include_str!("../../src/components/S1Memo.tsx");
        assert_eq!(memo_text_leaks(src), Vec::<String>::new());
        // 文字の変数がこの名で実在する（名を変えて検査が空振りしない）
        for name in [
            "draftRef.current",
            "savedRef.current",
            "setDraftBoth(",
            "setSavedBoth(",
        ] {
            assert!(
                src.contains(name),
                "{name} が画面のソースに無い（検査の前提が崩れた）"
            );
        }
    }

    /// 検査が漏れの型を拾うこと（偽陰性を変異で確かめる）。
    #[test]
    fn memo_leak_check_catches_mutations() {
        let src = include_str!("../../src/components/S1Memo.tsx");
        let needle = r#"invoke("s1_memo_closed", { by })"#;
        assert!(src.contains(needle), "変異を入れる場所が無い");
        for bad in [
            r#"invoke("s1_memo_closed", { by, text: draftRef.current })"#,
            r#"invoke("s1_memo_closed", { by, memo: saved })"#,
        ] {
            let m = src.replacen(needle, bad, 1);
            assert!(!memo_text_leaks(&m).is_empty(), "見逃した: {bad}");
        }
        let renamed = src.replacen(
            r#"import { invoke } from "@tauri-apps/api/core";"#,
            r#"import { invoke as call } from "@tauri-apps/api/core";"#,
            1,
        );
        assert!(
            !memo_text_leaks(&renamed).is_empty(),
            "import の付け替えを見逃した"
        );
        for (from, to) in [
            (
                "setSavedBoth(\"\");",
                "setSavedBoth(\"\"); localStorage.setItem(\"m\", savedRef.current);",
            ),
            (
                "setSavedBoth(\"\");",
                "setSavedBoth(\"\"); console.log(draftRef.current);",
            ),
            (
                "setSavedBoth(\"\");",
                "setSavedBoth(\"\"); void emit(\"x\", 1);",
            ),
        ] {
            assert!(src.contains(from));
            let m = src.replacen(from, to, 1);
            assert!(!memo_text_leaks(&m).is_empty(), "見逃した: {to}");
        }
    }

    /// ★ 判断 7: 窓から呼ぶコマンドは文字を受けない（閉じ方の語だけ・引数なし）。
    #[test]
    fn memo_commands_take_no_text() {
        let lib: String = include_str!("lib.rs")
            .chars()
            .filter(|c| !c.is_whitespace())
            .collect();
        for sig in [
            "fns1_memo_closed(app:tauri::AppHandle,by:crate::s1_memo::WindowClose)",
            "fns1_memo_reveal(app:tauri::AppHandle)",
            "fns1_memo_hide(app:tauri::AppHandle)",
        ] {
            assert!(lib.contains(sig), "{sig} の形が変わった");
        }
        // 窓へ送る様子にも文字の欄が無い
        assert!(lib.contains("structS1MemoModeDto{mode:S1MemoMode,}"));
    }

    #[test]
    fn open_then_close_gives_one_interval_row() {
        let mut m = Memo::new();
        assert!(!m.is_open());
        assert!(m.open(1_000));
        assert!(m.is_open());
        let r = m
            .close(4_000, ClosedBy::Window(WindowClose::Enter))
            .expect("row");
        assert_eq!(
            (r.open_ts, r.t, r.closed_by.as_str()),
            (1_000, 4_000, "enter")
        );
        assert!(!m.is_open());
        // 2 度目は何もしない
        assert!(m.close(5_000, ClosedBy::Return).is_none());
    }

    #[test]
    fn a_second_open_does_not_restart_the_interval() {
        let mut m = Memo::new();
        assert!(m.open(1_000));
        assert!(!m.open(2_000));
        let r = m.close(3_000, ClosedBy::Pause).unwrap();
        assert_eq!(r.open_ts, 1_000);
    }

    #[test]
    fn close_time_never_precedes_open_time() {
        let mut m = Memo::new();
        m.open(5_000);
        let r = m.close(4_000, ClosedBy::Quit).unwrap();
        assert_eq!((r.open_ts, r.t), (5_000, 5_000));
    }

    #[test]
    fn closed_by_strings_match_the_declared_values() {
        let all = [
            ClosedBy::Window(WindowClose::Enter),
            ClosedBy::Window(WindowClose::Esc),
            ClosedBy::Window(WindowClose::Blur),
            ClosedBy::Window(WindowClose::Timeout),
            ClosedBy::Return,
            ClosedBy::Pause,
            ClosedBy::Unavailable,
            ClosedBy::Quit,
        ];
        let got: Vec<&str> = all.iter().map(|c| c.as_str()).collect();
        assert_eq!(got, CLOSED_BY_VALUES);
    }

    /// 窓から届く引数は閉じ方だけ。文字を運ぶ形（文字列・欄つきの形）は受けない。
    #[test]
    fn window_close_accepts_only_the_four_words() {
        for (w, want) in [
            ("\"enter\"", WindowClose::Enter),
            ("\"esc\"", WindowClose::Esc),
            ("\"blur\"", WindowClose::Blur),
            ("\"timeout\"", WindowClose::Timeout),
        ] {
            assert_eq!(serde_json::from_str::<WindowClose>(w).unwrap(), want);
        }
        for bad in [
            "\"return\"",
            "\"memo text\"",
            r#"{"enter":"memo text"}"#,
            r#"{"by":"enter","text":"x"}"#,
        ] {
            assert!(serde_json::from_str::<WindowClose>(bad).is_err(), "{bad}");
        }
    }
}
