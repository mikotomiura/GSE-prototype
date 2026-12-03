//! 鏡の本人の課題の再生の元を、端末のセッションの記録から読む（ADR-060 D6・`.steering/20261202-stage1-mirror/` 判断 6）。
//!
//! ★ 読むのは記録のディレクトリの `gse_*.ndjson`（いま書いているファイルを除く）の `key` 行の時刻と押下かだけ。
//!   キーの種類（`category`）は読まない（`analysis::handmark::mirror::task::press_time_of_line`）。
//! ★ 新しい保存はしない。読んだ時刻は課題の間だけメモリに持ち、外へ出さない（記録に残るのは区間の始まりの時刻だけ）。
//! ★ 区間指定削除で消した区間・一時停止の区間は記録に無いので、再生にも出ない。
//! ★ 段 1 の記録（先頭の `meta` 行に `s1_mode` がある）だけを使う。O1 などほかの研究の記録は使わない
//!   （3 名の同意文書の改訂案の注 H・§5-2・`.steering/20261203-s1-mirror-source-s1-only/`）。
//!
//! 過去の日を無作為に引き（ファイルを種で並べ替えて先頭から）、その日に打鍵の続いた 10 秒の区間が 6 つ取れれば使う。
//! 取れなければ次のファイル。[`MAX_FILES_TRIED`] 本で見つからなければ `None`（その日は課題を出さない）。

use std::fs;
use std::io::{BufRead, BufReader, Read};
use std::path::{Path, PathBuf};

use crate::analysis::handmark::mirror::task::{
    group_by_day, press_time_of_line, segments_from_day,
};
use crate::analysis::handmark::state::SplitMix64;

/// 読みに行くファイルの数の上限（大きな記録を何本も読んで課題の窓を待たせない）。
pub const MAX_FILES_TRIED: usize = 8;

/// 先頭の行を読む上限（バイト）。★ 改行の無い巨大なファイルを丸ごとメモリに載せない（/cross-review の指摘）。
/// 本物の meta 行は数百バイト（`capabilities` を含めても数 KB）。
const HEAD_LINE_MAX_BYTES: u64 = 64 * 1024;

/// 1 行が段 1 の `meta`（session_start）行か。★ `type == "meta"`・`session_start` が数・`s1_mode` が
/// `logger.rs` の書く値（`S1Source` の `marker` か `env`）のときだけ `true`。
pub(crate) fn is_s1_meta_line(line: &str) -> bool {
    let Ok(v) = serde_json::from_str::<serde_json::Value>(line.trim_end()) else {
        return false;
    };
    v.get("type").and_then(serde_json::Value::as_str) == Some("meta")
        && v.get("session_start")
            .is_some_and(serde_json::Value::is_u64)
        && matches!(
            v.get("s1_mode").and_then(serde_json::Value::as_str),
            Some("marker" | "env")
        )
}

/// ファイルの先頭の行が段 1 の `meta` 行か。★ 先頭の 1 行だけを、[`HEAD_LINE_MAX_BYTES`] まで読む（読めない・
/// 壊れている・上限までに改行が無い・`s1_mode` が無いなら `false`＝候補にしない・fail-closed）。
/// ファイルを回したときも、新しいファイルの先頭に `write_meta_start` が書く（`logger.rs`）。
fn head_is_s1_meta(path: &Path) -> bool {
    let Ok(f) = fs::File::open(path) else {
        return false;
    };
    let mut first = String::new();
    match BufReader::new(f.take(HEAD_LINE_MAX_BYTES)).read_line(&mut first) {
        Ok(_) if first.ends_with('\n') => is_s1_meta_line(&first),
        _ => false,
    }
}

/// 記録のディレクトリの、再生の元の候補のファイル（いま書いているファイルを除く・段 1 の記録だけ・名前の順）。
pub fn candidate_files(dir: &Path, current: Option<&Path>) -> Vec<PathBuf> {
    let Ok(entries) = fs::read_dir(dir) else {
        return Vec::new();
    };
    // ★ 正規化に失敗したら元のパスで比べる（比べられないことを理由に除外を外さない・security-checker LOW）
    let canon = |p: &Path| fs::canonicalize(p).unwrap_or_else(|_| p.to_path_buf());
    let current = current.map(canon);
    let mut out: Vec<PathBuf> = entries
        .flatten()
        // ★ シンボリックリンクを辿らない（ふつうのファイルだけ・security-checker LOW）
        .filter(|e| e.file_type().is_ok_and(|t| t.is_file()))
        .map(|e| e.path())
        .filter(|p| crate::redaction::is_redactable_session_file(p))
        .filter(|p| current.as_ref().is_none_or(|c| canon(p) != *c))
        .filter(|p| head_is_s1_meta(p))
        .collect();
    out.sort();
    out
}

/// 1 本のファイルの押下の時刻（読めなければ空）。
fn presses_in(path: &Path) -> Vec<u64> {
    let Ok(f) = fs::File::open(path) else {
        return Vec::new();
    };
    BufReader::new(f)
        .lines()
        .map_while(Result::ok)
        .filter_map(|l| press_time_of_line(&l))
        .collect()
}

/// 再生の区間を 6 つ（区間の始まり・区間の中の打鍵の ms）。今日より前の日だけを使う。
pub fn load_segments(
    dir: &Path,
    current: Option<&Path>,
    today: i64,
    utc_offset_secs: i32,
    rng: &mut SplitMix64,
) -> Option<Vec<(u64, Vec<u64>)>> {
    let mut files = candidate_files(dir, current);
    for i in (1..files.len()).rev() {
        let j = rng.below(i as u64 + 1) as usize;
        files.swap(i, j);
    }
    for path in files.iter().take(MAX_FILES_TRIED) {
        let days = group_by_day(&presses_in(path), utc_offset_secs);
        let mut past: Vec<&Vec<u64>> = days
            .iter()
            .filter(|(d, _)| **d < today)
            .map(|(_, v)| v)
            .collect();
        for i in (1..past.len()).rev() {
            let j = rng.below(i as u64 + 1) as usize;
            past.swap(i, j);
        }
        for ps in past {
            if let Some(segs) = segments_from_day(ps, rng) {
                return Some(segs);
            }
        }
    }
    None
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::analysis::handmark::mirror::task::{SPARE_SEGMENTS, TRIALS_PER_DAY, TRIAL_MS};

    const JST: i32 = 9 * 3600;
    /// JST 2027-01-15 12:00（4:00 区切りの日の真ん中）。
    const NOON: u64 = 1_800_000_000_000 - (1_800_000_000_000 % 86_400_000) + 3 * 3_600_000;

    fn temp_dir(name: &str) -> PathBuf {
        let d = std::env::temp_dir().join(format!("gse-mirror-src-{name}-{}", std::process::id()));
        let _ = fs::remove_dir_all(&d);
        fs::create_dir_all(&d).unwrap();
        d
    }

    /// 段 1 の記録の先頭の meta 行（O1 の上に立つ段 1）。
    const S1_META: &str = "{\"type\":\"meta\",\"session_start\":1,\"hmm_version\":\"v\",\"o1_mode\":\"marker\",\"o1_install_id\":\"0123456789abcdef\",\"s1_mode\":\"marker\",\"app_version\":\"0.1.52\",\"capabilities\":{}}\n";
    /// O1 だけの記録の先頭の meta 行（`s1_mode` が無い）。
    const O1_META: &str = "{\"type\":\"meta\",\"session_start\":1,\"hmm_version\":\"v\",\"o1_mode\":\"marker\",\"o1_install_id\":\"0123456789abcdef\",\"app_version\":\"0.1.38\",\"capabilities\":{}}\n";

    fn key_lines(from: u64, n: u64, every: u64) -> String {
        (0..n)
            .map(|k| {
                format!(
                    "{{\"type\":\"key\",\"t\":{},\"category\":\"alphabetic\",\"press\":true}}\n{{\"type\":\"key\",\"t\":{},\"category\":\"alphabetic\",\"press\":false}}\n",
                    from + k * every,
                    from + k * every + 40
                )
            })
            .collect()
    }

    #[test]
    fn segments_come_from_a_past_day_and_skip_the_current_file() {
        let dir = temp_dir("past");
        let today = crate::eh3::local_day(NOON, JST);
        // 過去の日: 10 分間 300 ms ごと（区間は十分）。今日のファイル（いま書いている）も同じ形
        let past = NOON - 3 * 86_400_000;
        fs::write(
            dir.join("gse_o1_a.ndjson"),
            format!("{S1_META}{}", key_lines(past, 2_000, 300)),
        )
        .unwrap();
        let cur = dir.join("gse_o1_b.ndjson");
        fs::write(&cur, format!("{S1_META}{}", key_lines(NOON, 2_000, 300))).unwrap();
        fs::write(dir.join("other.txt"), "x").unwrap();
        assert_eq!(candidate_files(&dir, Some(&cur)).len(), 1);
        for seed in 0..10 {
            let mut rng = SplitMix64::new(seed);
            let segs = load_segments(&dir, Some(&cur), today, JST, &mut rng).expect("segments");
            assert!(segs.len() == TRIALS_PER_DAY || segs.len() == TRIALS_PER_DAY + SPARE_SEGMENTS);
            for (s, offs) in &segs {
                assert!((past..past + 600_000).contains(s), "from the past day");
                assert!(offs.iter().all(|o| *o < TRIAL_MS));
                assert!(!offs.is_empty());
            }
        }
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn no_past_day_with_enough_typing_gives_none() {
        let dir = temp_dir("none");
        let today = crate::eh3::local_day(NOON, JST);
        // 今日の打鍵だけ（今日は使わない）・過去の日は 30 秒しか打っていない
        fs::write(
            dir.join("gse_a.ndjson"),
            format!("{S1_META}{}", key_lines(NOON, 2_000, 300)),
        )
        .unwrap();
        fs::write(
            dir.join("gse_b.ndjson"),
            format!("{S1_META}{}", key_lines(NOON - 86_400_000, 100, 300)),
        )
        .unwrap();
        let mut rng = SplitMix64::new(1);
        assert!(load_segments(&dir, None, today, JST, &mut rng).is_none());
        assert!(load_segments(&dir.join("missing"), None, today, JST, &mut rng).is_none());
        let _ = fs::remove_dir_all(&dir);
    }

    /// ★ 段 1 の同意文書（改訂案の注 H・§5-2）: ほかの研究（O1 など）の記録は再生に使わない。
    /// 先頭の meta 行に `s1_mode` が無いファイルは、打鍵が十分でも候補にしない。
    #[test]
    fn files_without_s1_mode_in_the_head_meta_are_never_sources() {
        let dir = temp_dir("o1only");
        let today = crate::eh3::local_day(NOON, JST);
        let past = NOON - 3 * 86_400_000;
        let typing = key_lines(past, 2_000, 300);
        // O1 だけの記録
        fs::write(dir.join("gse_o1_a.ndjson"), format!("{O1_META}{typing}")).unwrap();
        // meta 行が無い
        fs::write(dir.join("gse_b.ndjson"), typing.clone()).unwrap();
        // 先頭が壊れている
        fs::write(
            dir.join("gse_c.ndjson"),
            format!("{{not json\n{S1_META}{typing}"),
        )
        .unwrap();
        // 先頭は O1 の meta で、後ろの行に s1_mode の文字がある（先頭の meta だけを見る）
        fs::write(
            dir.join("gse_d.ndjson"),
            format!("{O1_META}{typing}{S1_META}"),
        )
        .unwrap();
        // 空のファイル
        fs::write(dir.join("gse_e.ndjson"), "").unwrap();
        assert!(candidate_files(&dir, None).is_empty());
        for seed in 0..10 {
            let mut rng = SplitMix64::new(seed);
            assert!(load_segments(&dir, None, today, JST, &mut rng).is_none());
        }
        // 段 1 の記録を 1 本足すと、それだけが候補になる
        let s1 = dir.join("gse_o1_z.ndjson");
        fs::write(&s1, format!("{S1_META}{typing}")).unwrap();
        assert_eq!(candidate_files(&dir, None), vec![s1]);
        let _ = fs::remove_dir_all(&dir);
    }

    /// 改行の無い巨大な先頭行は上限で読みを止め、候補にしない。値の外の `s1_mode`・数でない `session_start` も通さない。
    #[test]
    fn oversized_or_out_of_range_head_lines_are_not_sources() {
        let dir = temp_dir("oversized");
        let huge = dir.join("gse_huge.ndjson");
        fs::write(&huge, "x".repeat(2 * 1024 * 1024)).unwrap();
        assert!(!head_is_s1_meta(&huge));
        // 段 1 の meta でも、改行が無ければ（書きかけ）通さない
        let partial = dir.join("gse_partial.ndjson");
        fs::write(&partial, S1_META.trim_end()).unwrap();
        assert!(!head_is_s1_meta(&partial));
        assert!(is_s1_meta_line(S1_META));
        assert!(!is_s1_meta_line(O1_META));
        for bad in [
            r#"{"type":"meta","session_start":1,"s1_mode":""}"#,
            r#"{"type":"meta","session_start":1,"s1_mode":"other"}"#,
            r#"{"type":"meta","session_start":null,"s1_mode":"marker"}"#,
            r#"{"type":"meta","session_end":1,"s1_mode":"marker"}"#,
            r#"{"type":"key","session_start":1,"s1_mode":"marker"}"#,
        ] {
            assert!(!is_s1_meta_line(bad), "{bad}");
        }
        assert!(is_s1_meta_line(
            r#"{"type":"meta","session_start":1,"s1_mode":"env"}"#
        ));
        let _ = fs::remove_dir_all(&dir);
    }
}
