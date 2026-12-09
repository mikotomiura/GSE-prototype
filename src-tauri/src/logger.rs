use std::fs::{self, File};
use std::io::{self, BufWriter, Write};
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicU64, Ordering};
use std::sync::{Arc, Mutex};
use std::thread;
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

use crossbeam_channel::{bounded, Receiver, RecvTimeoutError, Sender};
use rand::Rng;

use crate::analysis::anonymize::KeyCategory;
use crate::analysis::heads::{HeadId, TaskDomain};

/// ユーザーが付与する Ground Truth ラベルの種別
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum UserLabelKind {
    Flow,
    Incubation,
    Stuck,
}

impl UserLabelKind {
    /// NDJSON に書き込む時の文字列表現
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Flow => "flow",
            Self::Incubation => "incubation",
            Self::Stuck => "stuck",
        }
    }

    /// `Tauri コマンド`引数 (String) から安全に変換。未知ラベルは `None`。
    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "flow" => Some(Self::Flow),
            "incubation" => Some(Self::Incubation),
            "stuck" => Some(Self::Stuck),
            _ => None,
        }
    }
}

/// v0.3 較正スモークのセッション系列 (track)。`main` = 本系列、`exploratory` = 探索系列。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Track {
    Main,
    Exploratory,
}

impl Track {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Main => "main",
            Self::Exploratory => "exploratory",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "main" => Some(Self::Main),
            "exploratory" => Some(Self::Exploratory),
            _ => None,
        }
    }
}

/// v0.3 較正スモークの課題種別 (task_kind)。session_meta で宣言する。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum TaskKind {
    Argumentative,
    Correspondence,
    Creative,
    VibeCoding,
    /// ★ O1 の「その他・細切れの作業」(ADR-037)。4 つの領域のどれとも決めづらいと本人が宣言した。
    /// ⚠️ 未宣言 (`session_meta` の不在・ADR-016 判断 4b-3) とは別の状態である。
    Other,
}

impl TaskKind {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Argumentative => "argumentative",
            Self::Correspondence => "correspondence",
            Self::Creative => "creative",
            Self::VibeCoding => "vibe_coding",
            Self::Other => "other",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "argumentative" => Some(Self::Argumentative),
            "correspondence" => Some(Self::Correspondence),
            "creative" => Some(Self::Creative),
            "vibe_coding" => Some(Self::VibeCoding),
            "other" => Some(Self::Other),
            _ => None,
        }
    }
}

/// ADR-006 Alternative C のルーティング: **宣言された `task_kind` が domain head を選ぶ**。
///
/// ⚠️ **変換をここに 1 本だけ置く。** `lib.rs` (本番) も `bin/replay.rs` (リプレイ) も
/// この経路を通す。2 箇所に書くと片方だけ更新されて本番とリプレイの挙動がずれる
/// (= ゴールデンが守れなくなる)。
///
/// ⚠️ 依存方向: `logger` → `analysis` は既存 (`HMM_VERSION` を参照している) なので
/// この向きで置く。逆に `analysis` 側へ `TaskKind` を持ち込むと
/// `analysis` が `logger` に依存してしまい `docs/repository-structure.md` §4 に反する。
///
/// ⚠️ `_ =>` を書かないこと。`TaskKind` に variant を足したら**必ず head を決めさせる**。
impl From<TaskKind> for TaskDomain {
    fn from(kind: TaskKind) -> Self {
        match kind {
            // 論述・文通は Writing head (Phase1 で走っていた挙動そのもの)
            TaskKind::Argumentative | TaskKind::Correspondence => TaskDomain::Writing,
            // Creative は打鍵 β が原理的に不適 (ADR-006 #3) だが代替 head がまだ無い。
            // 数値挙動は Writing と同一のまま、head_id だけ分けて事後に分離可能にする
            // (.steering/20260818-adr006-head-extraction-wiring/decisions.md D-6)
            // Other (ADR-037 D2) も同じ: 適合する head が無いと本人が言った区間。推論は Writing と同一。
            TaskKind::Creative | TaskKind::Other => TaskDomain::WritingFallback,
            // ここが 2b で実際に挙動が変わる唯一の分岐
            TaskKind::VibeCoding => TaskDomain::Coding,
        }
    }
}

/// `probe_assignment` の層化理由 (stratum・ADR-031 **D2**)。
///
/// ⚠️★★★ **いずれも「時計と操作の事実」だけで決まる。** ★ 推定器の出力
/// (`p_stuck` / HMM 状態) は **1 バイトも読まない** —— ★ 読むと監査 criterion が
/// 主 criterion に依存し、**criterion の二重化が意味を失う**（★ 循環）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ProbeStratum {
    /// ★ 既存のランダム枠（⚠️ **残す** —— `.idea:239` 逐語「ランダム枠を残しつつ」）。
    Random,
    /// ★ 低操作区間が終わった（打鍵が戻った）時点。
    LowOperationEnd,
    /// ★ フォーカスが戻ったあとに打鍵が戻った時点。
    Resumption,
}

impl From<crate::analysis::probe_arbiter::Stratum> for ProbeStratum {
    fn from(s: crate::analysis::probe_arbiter::Stratum) -> Self {
        use crate::analysis::probe_arbiter::Stratum;
        match s {
            Stratum::Random => Self::Random,
            Stratum::LowOperationEnd => Self::LowOperationEnd,
            Stratum::Resumption => Self::Resumption,
        }
    }
}

impl ProbeStratum {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Random => "random",
            Self::LowOperationEnd => "low_operation_end",
            Self::Resumption => "resumption",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "random" => Some(Self::Random),
            "low_operation_end" => Some(Self::LowOperationEnd),
            "resumption" => Some(Self::Resumption),
            _ => None,
        }
    }
}

/// `activity_label` の行動カテゴリ (ADR-031 **D3**・ADR-055)。固定 7 択。
///
/// 語は `.idea/20260910-mhd-feature-work-behavior-literature-gap-survey.md:140` の
/// 「熟考・詰まり・外部資料・会話・離席・回答不能」に、ADR-055 が「作業」を足した。
/// 本人の段 1 の配布物（タグ v0.1.42）は 6 択で、`working` を持たない（並べ方は ADR-055 D4）。
/// `working` の不在から版を推さない（7 択でも選ばれなければ現れない・ADR-055 D5）。
///
/// 足すには別 ADR が要る（`data-privacy` ルール 7 条件 i）。
/// ⚠️★★★ `ExternalMaterial` / `Conversation` は、**計器由来なら** ADR-014 D4 が禁じている
/// 役割カテゴリ（`editor` / `terminal` / `browser`）と**意味的に等価**である。
/// ★ **自己申告経由に限って**許可されており、条件（自由記述を置かない / 相手・アプリ・URL を
/// 持たない / 理由を求めない）は `data-privacy` **ルール 7** にある。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ActivityCategory {
    /// 熟考: 手は止まっていたが考えていた。
    Deliberating,
    /// 詰まり: 先に進めずにいた。
    Stuck,
    /// 外部資料: 本・書類・画面などを読んでいた。
    ExternalMaterial,
    /// 会話: 会話・通話・打ち合わせをしていた。
    Conversation,
    /// 離席: その場を離れていた。
    Away,
    /// 作業: 手を動かしていた（進んだかは問わない。入力・編集・単純作業を含む）。ADR-055・補訂 1。
    Working,
    /// 回答不能: 思い出せない・当てはまらない。
    CannotAnswer,
}

impl ActivityCategory {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Deliberating => "deliberating",
            Self::Stuck => "stuck",
            Self::ExternalMaterial => "external_material",
            Self::Conversation => "conversation",
            Self::Away => "away",
            Self::Working => "working",
            Self::CannotAnswer => "cannot_answer",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "deliberating" => Some(Self::Deliberating),
            "stuck" => Some(Self::Stuck),
            "external_material" => Some(Self::ExternalMaterial),
            "conversation" => Some(Self::Conversation),
            "away" => Some(Self::Away),
            "working" => Some(Self::Working),
            "cannot_answer" => Some(Self::CannotAnswer),
            _ => None,
        }
    }

    /// 7 択の全列挙（テストがここを単一の出所にする。UI の並びは `src/probeTypes.ts` が同じ順で持つ）。
    ///
    /// ⚠️★★★ **variant を足したら `exhaustive_marker` が非網羅で *コンパイルエラー* になる**
    /// （2026-09-14・security-checker LOW）。★ 旧版は `[Self; 6]` の長さしか言わず、
    /// **7 個目を足して `ALL` に入れ忘れると検査を素通り**した。
    pub const ALL: [Self; 7] = [
        Self::Deliberating,
        Self::Stuck,
        Self::ExternalMaterial,
        Self::Conversation,
        Self::Away,
        Self::Working,
        Self::CannotAnswer,
    ];

    /// 段 1 のカードで、Q3 にこれを選んだ後に Q1 摩擦・Q2 前進を続けて聞くか（ADR-057 D2）。
    ///
    /// ★ 詰まり・熟考・作業の 3 つだけ。外部資料・会話・離席・回答不能では聞かない。
    /// ★ 記録の読み手は、この関数で「聞かなかった」（q が null で正常）と「答えなかった」を分ける。
    /// ⚠️ 網羅の `match` にして、選択肢を足したら決め直しを迫る。
    pub fn asks_scales(self) -> bool {
        match self {
            Self::Stuck | Self::Deliberating | Self::Working => true,
            Self::ExternalMaterial | Self::Conversation | Self::Away | Self::CannotAnswer => false,
        }
    }

    /// ⚠️★★★ **`ALL` の網羅性をコンパイラに守らせるためだけの関数**。
    ///
    /// ★ variant を足すと本 `match` が非網羅になって**ビルドが落ちる**ので、
    /// そのとき [`Self::ALL`] も一緒に直さざるを得ない。
    #[cfg(test)]
    fn exhaustive_marker(self) -> usize {
        match self {
            Self::Deliberating => 0,
            Self::Stuck => 1,
            Self::ExternalMaterial => 2,
            Self::Conversation => 3,
            Self::Away => 4,
            Self::Working => 5,
            Self::CannotAnswer => 6,
        }
    }
}

/// `progress_label` の進みの手応え（段 1 の問いのカード・2026-11-28 の判断 23・24）。固定 4 つ。
///
/// 「作業は進みましたか」に一手で答える。何をしていたか（活動の類）は聞かない。
/// ⚠️ 1 つも足さない（足すには別の判断が要る）。自由記述を置かない（data-privacy ルール 7）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ProgressFeel {
    /// 進まなかった。
    NotProgressed,
    /// 少し。
    Slightly,
    /// 進んだ。
    Progressed,
    /// 作業から離れていた（離席・会話を含む。PC の外で作業していたときは進みで答える）。
    AwayFromTask,
}

impl ProgressFeel {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::NotProgressed => "not_progressed",
            Self::Slightly => "slightly",
            Self::Progressed => "progressed",
            Self::AwayFromTask => "away_from_task",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "not_progressed" => Some(Self::NotProgressed),
            "slightly" => Some(Self::Slightly),
            "progressed" => Some(Self::Progressed),
            "away_from_task" => Some(Self::AwayFromTask),
            _ => None,
        }
    }

    /// 4 つの全列挙（テストと UI の単一の出所）。
    pub const ALL: [Self; 4] = [
        Self::NotProgressed,
        Self::Slightly,
        Self::Progressed,
        Self::AwayFromTask,
    ];

    /// `ALL` の網羅をコンパイラに守らせるための関数（`ActivityCategory::exhaustive_marker` と同じ作り）。
    #[allow(dead_code)]
    fn exhaustive_marker(self) -> usize {
        match self {
            Self::NotProgressed => 0,
            Self::Slightly => 1,
            Self::Progressed => 2,
            Self::AwayFromTask => 3,
        }
    }
}

/// `realtime_label` の出所 (source)。`random_probe` = backend が割当てたランダムプローブ、
/// `self_marker` = ユーザー自発の hotkey マーカー (副データ)。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ProbeSource {
    RandomProbe,
    SelfMarker,
}

impl ProbeSource {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::RandomProbe => "random_probe",
            Self::SelfMarker => "self_marker",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "random_probe" => Some(Self::RandomProbe),
            "self_marker" => Some(Self::SelfMarker),
            _ => None,
        }
    }
}

/// `realtime_label` の skip 理由 (skip_reason)。`none` = 回答済み(skip でない)、
/// `dont_remember` = 直前の状態を思い出せない、`dismissed` = プローブを閉じた。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum SkipReason {
    None,
    DontRemember,
    Dismissed,
    /// 段 1: 層化のカードが未回答のまま、無作為の問いに差し替えられた（2026-11-06・計画の判断 9）。
    /// ⚠️ 調停器だけが書く値。UI からは受けない（`record_realtime_skip` が拒む）。
    /// 本人の未回答（`dismissed`）と混ぜると回答率（S1-A4・A7）が歪むので分ける。
    Superseded,
    /// 段 1: 問いのカードが答えられないまま期限（`s1_driver::S1_PROBE_CARD_EXPIRE_MS`・10 分）を過ぎて下ろされた
    /// （2026-12-09・`.steering/20261209-s1-open-card-expiry-and-config-gate/` 判断 1）。⚠️ 駆動役だけが書く値。
    Expired,
    /// 段 1: 問いのカードが答えられないまま、終了か一時停止で下ろされた（同上）。⚠️ 駆動役だけが書く値。
    /// 同意の取り消しでは書かない（ADR-057 D3）。
    Ended,
}

impl SkipReason {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::None => "none",
            Self::DontRemember => "dont_remember",
            Self::Dismissed => "dismissed",
            Self::Superseded => "superseded",
            Self::Expired => "expired",
            Self::Ended => "ended",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "none" => Some(Self::None),
            "dont_remember" => Some(Self::DontRemember),
            "dismissed" => Some(Self::Dismissed),
            "superseded" => Some(Self::Superseded),
            "expired" => Some(Self::Expired),
            "ended" => Some(Self::Ended),
            _ => None,
        }
    }

    /// 全列挙（★ 読む側の検査がここを単一の出所にする・`calibration_eval::SkipReasonKind`）。
    pub const ALL: [Self; 6] = [
        Self::None,
        Self::DontRemember,
        Self::Dismissed,
        Self::Superseded,
        Self::Expired,
        Self::Ended,
    ];

    /// 本人でなく段 1 の調停器・駆動役だけが書く値か（UI のコマンドはこれを拒む）。
    pub fn is_driver_only(self) -> bool {
        matches!(self, Self::Superseded | Self::Expired | Self::Ended)
    }

    /// ★ `ALL` の網羅をコンパイラに思い出させるための印（`ActivityCategory::exhaustive_marker` と同じ作り）。
    /// 値を足すとこの `match` が非網羅でビルドが落ちる。そのとき `ALL` も一緒に直す
    /// （直し忘れを機械で止める保証は無い・`skip_reason_all_is_exhaustive` の doc）。
    #[cfg(test)]
    fn exhaustive_marker(self) -> usize {
        match self {
            Self::None => 0,
            Self::DontRemember => 1,
            Self::Dismissed => 2,
            Self::Superseded => 3,
            Self::Expired => 4,
            Self::Ended => 5,
        }
    }
}

/// `vignette_response` の想定象限 (expected_quadrant)。尺度理解テストの正解ラベル。
/// `UserLabelKind` とは別物 (`idle` を含み、認知状態 GT ではなく教示の正解)。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ExpectedQuadrant {
    Flow,
    Stuck,
    Incubation,
    Idle,
}

impl ExpectedQuadrant {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Flow => "flow",
            Self::Stuck => "stuck",
            Self::Incubation => "incubation",
            Self::Idle => "idle",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "flow" => Some(Self::Flow),
            "stuck" => Some(Self::Stuck),
            "incubation" => Some(Self::Incubation),
            "idle" => Some(Self::Idle),
            _ => None,
        }
    }
}

/// 介入応答の理由 (reason)。`InterventionResponse` の理由カテゴリ (本文は含まない)。
///
/// **Nudge dismiss** (Need 誤りと Opportunity 誤りを分離・v0.4 §9):
/// `not_stuck` = 詰まっていない (Need 誤り)、`want_to_struggle` = 今はもがきたい (Opportunity 誤り)、
/// `just_close` = 単に閉じる、`silent` = 理由を選ばず閉じた/フェードアウト。
///
/// ⚠️★★★ **Wall 応答 (`early_unlock` / `completed` / `idle_timeout`) は 2026-08-23 に削除した**
/// (Wall 自体の削除に伴う・`.steering/20260823-wall-removal/`)。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum DismissReason {
    NotStuck,
    WantToStruggle,
    JustClose,
    Silent,
}

impl DismissReason {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::NotStuck => "not_stuck",
            Self::WantToStruggle => "want_to_struggle",
            Self::JustClose => "just_close",
            Self::Silent => "silent",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "not_stuck" => Some(Self::NotStuck),
            "want_to_struggle" => Some(Self::WantToStruggle),
            "just_close" => Some(Self::JustClose),
            "silent" => Some(Self::Silent),
            _ => None,
        }
    }
}

/// セッションの実験条件 (condition)。Phase 1b 較正=`blind_calibration`、Phase 2 AB/BA=`a`/`b`、
/// Phase 3 MRT=`nudge`/`defer`、それ以外=`baseline`。固定カテゴリのみ。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Condition {
    BlindCalibration,
    A,
    B,
    Nudge,
    Defer,
    Baseline,
}

impl Condition {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::BlindCalibration => "blind_calibration",
            Self::A => "a",
            Self::B => "b",
            Self::Nudge => "nudge",
            Self::Defer => "defer",
            Self::Baseline => "baseline",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "blind_calibration" => Some(Self::BlindCalibration),
            "a" => Some(Self::A),
            "b" => Some(Self::B),
            "nudge" => Some(Self::Nudge),
            "defer" => Some(Self::Defer),
            "baseline" => Some(Self::Baseline),
            _ => None,
        }
    }
}

/// ラベルプール (label_pool)。`calibration_blind` = blind 較正で集めたラベル (X1 判定に使用)、
/// `post_intervention` = 第2週の条件で集めたラベル (合算せず別管理)。
/// ⚠️ 介入の有無は `intervention_enabled` で分ける。ADR-040 D1 (2026-10-31) 以降の第2週は
/// `intervention_enabled=false` で、それ以前のこのプールは Nudge が出る環境で集めた。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum LabelPool {
    CalibrationBlind,
    PostIntervention,
}

impl LabelPool {
    pub fn as_str(self) -> &'static str {
        match self {
            Self::CalibrationBlind => "calibration_blind",
            Self::PostIntervention => "post_intervention",
        }
    }

    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "calibration_blind" => Some(Self::CalibrationBlind),
            "post_intervention" => Some(Self::PostIntervention),
            _ => None,
        }
    }
}

/// `realtime_label` の (source, probe_id) を結合して不変条件を型で保証する。
/// `source=self_marker ⇒ probe_id=null` を構造的に表現する: `SelfMarker` は
/// probe_id を持てず、`RandomProbe` は必ず probe_id を持つ。
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum ProbeRef {
    /// backend 割当のランダムプローブ。`probe_assignment` の probe_id と対応する。
    RandomProbe { probe_id: String },
    /// ユーザー自発の hotkey マーカー。probe_id は持たない。
    SelfMarker,
}

impl ProbeRef {
    /// NDJSON の `source` 文字列。
    fn source(&self) -> ProbeSource {
        match self {
            Self::RandomProbe { .. } => ProbeSource::RandomProbe,
            Self::SelfMarker => ProbeSource::SelfMarker,
        }
    }

    /// NDJSON の `probe_id`。`SelfMarker` は常に `None`。
    fn probe_id(&self) -> Option<&str> {
        match self {
            Self::RandomProbe { probe_id } => Some(probe_id.as_str()),
            Self::SelfMarker => None,
        }
    }
}

/// `LogEntry::UserLabel` の NDJSON 1 行を生成する純粋関数。
/// `writeln!` の format に直接持たせるとテストしにくいため分離してある。
fn format_user_label_line(
    timestamp: u64,
    label: UserLabelKind,
    recovered_at: Option<u64>,
) -> String {
    let recovered = match recovered_at {
        Some(t) => t.to_string(),
        None => "null".to_string(),
    };
    format!(
        r#"{{"type":"user_label","t":{},"label":"{}","recovered_at":{}}}"#,
        timestamp,
        label.as_str(),
        recovered,
    )
}

/// `LogEntry::ImeShadow` の NDJSON 1 行を生成する純粋関数。
fn format_ime_shadow_line(
    timestamp: u64,
    dwell_ms: u64,
    candidate_nav_count: u32,
    abandon: bool,
) -> String {
    format!(
        r#"{{"type":"ime_shadow","t":{},"dwell_ms":{},"nav":{},"abandon":{}}}"#,
        timestamp, dwell_ms, candidate_nav_count, abandon,
    )
}

/// `LogEntry::InterventionDecision` の NDJSON 1 行を生成する純粋関数。
///
/// ⚠️★★★ **手書き JSON なのでエスケープが無い。** ★ `action` / `reason` に
/// **外部由来の文字列を渡すと NDJSON の 1 行が黙って壊れ**、解析側 (`validate_blocks.py` /
/// `anonymize`) が誤読する (★ `write_meta_start` の `g1_mode` と同じ security review MEDIUM)。
/// → ★ 値域は `InterventionAction::as_str()` / `reason_for()` の**固定リテラルに閉じている**。
/// ⚠️ **引数を増やすときも、この不変条件を必ず保つこと** (★ 下の `#[allow]` は引数の個数だけを
/// 許しており、値域の緩みを許してはいない)。
///
/// ⚠️ **引数 8 個は意図的**（clippy `too_many_arguments` は 7 個まで）。
/// ★ 本ファイルの `format_*_line` は **NDJSON の 1 行のフィールドと 1:1 に並べる**のが規約で、
/// 構造体に畳むと「行に何が出るか」がシグネチャから消える。
/// ⚠️ `intervention_decision` 行はフィールドが 8 つあるので、ここだけ上限を超える。
#[allow(clippy::too_many_arguments)]
fn format_intervention_decision_line(
    timestamp: u64,
    action: &str,
    need_score: f64,
    opportunity_score: f64,
    p_stuck: f64,
    idle_ms: u64,
    reason: &str,
    suppressed_by: &[String],
) -> String {
    let suppressed = serde_json::to_string(suppressed_by).unwrap_or_else(|_| "[]".to_string());
    format!(
        r#"{{"type":"intervention_decision","t":{},"action":"{}","need_score":{:.4},"opportunity_score":{:.4},"p_stuck":{:.4},"idle_ms":{},"reason":"{}","suppressed_by":{}}}"#,
        timestamp, action, need_score, opportunity_score, p_stuck, idle_ms, reason, suppressed,
    )
}

/// 数値 (1..=5 等) の `Option<u8>` を NDJSON 値 (`数値` または `null`) に変換する。
fn json_opt_u8(v: Option<u8>) -> String {
    match v {
        Some(n) => n.to_string(),
        None => "null".to_string(),
    }
}

/// 不透明 ID の `Option<&str>` を NDJSON 値 (`"..."` または `null`) に変換する。
/// JSON injection を防ぐため必ず `serde_json` でエスケープする (プライバシー境界:
/// 値は生成済み不透明 ID のみで本文を含まない前提だが、escape は defense in depth)。
fn json_opt_str(v: Option<&str>) -> String {
    match v {
        Some(s) => serde_json::to_string(s).unwrap_or_else(|_| "null".to_string()),
        None => "null".to_string(),
    }
}

/// `Option<u64>` を NDJSON 値 (`<n>` または `null`) に変換する。
fn json_opt_u64(v: Option<u64>) -> String {
    match v {
        Some(n) => n.to_string(),
        None => "null".to_string(),
    }
}

/// `LogEntry::Paste` の NDJSON 1 行を生成する純粋関数。
/// `external_paste_chars` は**ペースト文字数 (整数) のみ**で、クリップボードの中身は含まない
/// (data-privacy: 長さは内容ではない)。取得不能時は `null`。
fn format_paste_line(timestamp: u64, external_paste_chars: Option<u64>) -> String {
    format!(
        r#"{{"type":"paste","t":{},"external_paste_chars":{}}}"#,
        timestamp,
        json_opt_u64(external_paste_chars),
    )
}

/// `format_feat_line` の引数束。
///
/// ⚠️★ **位置引数にしない理由**: `feat` 行は 13 個の `f64` が連続するため、
/// 位置引数だと呼び出し側で `p_inc`/`p_stuck` や `raw_x`/`raw_y` を**入れ替えても
/// コンパイルが通る**（型が誤りを弾かない・code-reviewer 指摘）。
/// フィールド名で束ねれば、書き出し側は field init shorthand で名前一致が強制される。
struct FeatLine {
    timestamp: u64,
    f1: f64,
    f3: f64,
    f4: f64,
    f5: f64,
    f6: f64,
    p_flow: f64,
    p_inc: f64,
    p_stuck: f64,
    raw_x: f64,
    raw_y: f64,
    ewma_x: f64,
    ewma_y: f64,
    obs: usize,
    alpha: f64,
    keys: u64,
    bs_keys: u64,
}

/// `LogEntry::Feat` の NDJSON 1 行を生成する純粋関数。
///
/// ⚠️★★★ **小数桁数はゴールデンスナップショットの byte-equal 契約そのもの**である
/// (`f1`/`f4`=`{:.2}` / `f5`=`{:.1}` / それ以外の f64=`{:.4}` / `alpha`=`{:.2}`)。
/// 桁数を変えると既存 NDJSON との比較・`gse-replay --metrics` の再解釈が壊れるため、
/// 変更するときは `docs/development-guidelines.md` §3 の手順を踏むこと。
///
/// `keys` / `bs_keys` は **Tier 0 配線 (記録のみ)** で追加した整数フィールドで、
/// 行末に append する (既存フィールドの位置・精度は 1 文字も変えない)。
/// 打鍵の**数**のみで文字内容・VK 生値は含まない (data-privacy)。
fn format_feat_line(v: &FeatLine) -> String {
    format!(
        r#"{{"type":"feat","t":{},"f1":{:.2},"f3":{:.4},"f4":{:.2},"f5":{:.1},"f6":{:.4},"p_flow":{:.4},"p_inc":{:.4},"p_stuck":{:.4},"raw_x":{:.4},"raw_y":{:.4},"ewma_x":{:.4},"ewma_y":{:.4},"obs":{},"alpha":{:.2},"keys":{},"bs_keys":{}}}"#,
        v.timestamp,
        v.f1,
        v.f3,
        v.f4,
        v.f5,
        v.f6,
        v.p_flow,
        v.p_inc,
        v.p_stuck,
        v.raw_x,
        v.raw_y,
        v.ewma_x,
        v.ewma_y,
        v.obs,
        v.alpha,
        v.keys,
        v.bs_keys,
    )
}

/// `LogEntry::InterventionResponse` の NDJSON 1 行を生成する純粋関数。
/// 介入提示に対するユーザー応答 (理由) を固定カテゴリで記録する。
/// `intervention_decision` (判定側) とは別の「ユーザー応答側」ログ。本文は含まない。
/// `action` は呼び出し側で `InterventionAction::as_str()` を通した検証済み固定値のみが渡る
/// (schema 上は `InterventionActionDto` enum と一致)。自由文字列は来ない。
/// `elapsed_ms` は `Some` の時のみ出力する。`None` (Nudge dismiss) では従来出力と byte 同一
/// (後方互換)。schema_dto は `skip_serializing_if = Option::is_none` 相当で一致させる。
fn format_intervention_response_line(
    timestamp: u64,
    action: &str,
    reason: DismissReason,
    elapsed_ms: Option<u64>,
) -> String {
    match elapsed_ms {
        Some(ms) => format!(
            r#"{{"type":"intervention_response","t":{},"action":{},"reason":"{}","elapsed_ms":{}}}"#,
            timestamp,
            json_opt_str(Some(action)),
            reason.as_str(),
            ms,
        ),
        None => format!(
            r#"{{"type":"intervention_response","t":{},"action":{},"reason":"{}"}}"#,
            timestamp,
            json_opt_str(Some(action)),
            reason.as_str(),
        ),
    }
}

/// `LogEntry::SessionMeta` の NDJSON 1 行を生成する純粋関数。
#[allow(clippy::too_many_arguments)]
fn format_session_meta_line(
    timestamp: u64,
    track: Track,
    task_kind: TaskKind,
    intervention_enabled: bool,
    condition: Option<Condition>,
    label_pool: Option<LabelPool>,
    head_id: HeadId,
) -> String {
    format!(
        r#"{{"type":"session_meta","track":"{}","task_kind":"{}","intervention_enabled":{},"condition":{},"label_pool":{},"head_id":"{}","ts":{}}}"#,
        track.as_str(),
        task_kind.as_str(),
        intervention_enabled,
        json_opt_str(condition.map(|c| c.as_str())),
        json_opt_str(label_pool.map(|p| p.as_str())),
        head_id.as_str(),
        timestamp,
    )
}

/// 段 1 の研究者の画面の確かめ用のカードの行に `"debug":true` を足す（M5 の 3 本目の判断 3）。
///
/// ★ 偽のときは 1 バイトも変えない（本物の行の byte 固定の検査がそのまま効く）。
/// 行は書式関数が作る `{...}` の 1 行なので、末尾の `}` の前に足す。
fn mark_debug(line: String, debug: bool) -> String {
    if !debug {
        return line;
    }
    match line.strip_suffix('}') {
        Some(head) => format!(r#"{head},"debug":true}}"#),
        // ★ 書式関数は必ず `}` で閉じる。閉じていなければ印を付けずに返す（行を壊さない）
        None => line,
    }
}

/// `LogEntry::ProbeAssignment` の NDJSON 1 行を生成する純粋関数。
fn format_probe_assignment_line(
    probe_id: &str,
    scheduled_ts: u64,
    session_elapsed_ms: u64,
    stratum: ProbeStratum,
) -> String {
    format!(
        r#"{{"type":"probe_assignment","probe_id":{},"scheduled_ts":{},"session_elapsed_ms":{},"stratum":"{}"}}"#,
        json_opt_str(Some(probe_id)),
        scheduled_ts,
        session_elapsed_ms,
        stratum.as_str(),
    )
}

/// `LogEntry::ActivityLabel` の NDJSON 1 行を生成する純粋関数 (ADR-031 D1 / D6)。
///
/// ⚠️★★★ **時刻キーは `"t"`** —— ★ `redaction::line_timestamp` が区間指定削除で拾えるようにする。
#[allow(clippy::too_many_arguments)]
fn format_activity_label_line(
    timestamp: u64,
    probe_id: Option<&str>,
    category: ActivityCategory,
    answered: bool,
    latency_ms: u64,
    recall_window_start_ms: u64,
    recall_window_end_ms: u64,
) -> String {
    // ⚠️★★★ **release でも不変条件を守る** (2026-09-14・`/cross-review` MEDIUM)。
    //   ★ 旧版は `debug_assert!` だけだったので、⚠️ **release では
    //   `answered=false` かつ `category=Conversation` の行が書けた**
    //   (`LogEntry::ActivityLabel` は pub variant なので直接構築できる)。
    //   → ★ それは **「答えていないのに会話と申告された」行**であり、
    //   ⚠️ 回答率 / MNAR の解析 (ADR-031 D7) を壊すだけでなく、
    //   ★★★ **第三者の在席を、被験者が選んでいないのに残す**ことになる。
    //   → ★ **assert ではなく正規化する** (★ `realtime_label_skipped` の `skip_reason`
    //   正規化と同じ作法)。⚠️ 握りつぶさず `tracing::warn!` を残す。
    //
    // ⚠️★★★ **限界を明示する** (2026-09-14・`/cross-review` 2 巡目 MEDIUM-1):
    //   ★ Codex は「正規化は呼び出し側バグを隠す。warn が未収集だと見逃す」と指摘した。**正しい。**
    //   ⚠️ ただし **NDJSON に「正規化した」フラグを足すことはしない** ——
    //   ★ それは行の意味に『実装のバグ』という被験者と無関係な情報を混ぜることになり、
    //   `data-privacy` ルール 7 条件 i（固定 6 択のみ）の趣旨から外れる。
    //   → ★ **代わりに、そもそも不正な組が作れない側で守る**:
    //   コンストラクタ経由なら型で不可能で、直接構築は本正規化が受け止める。
    //   ⚠️ **「どれだけ起きたか」は現状 warn ログでしか分からない**（★ 未解決と明記する）。
    let category = if answered || matches!(category, ActivityCategory::CannotAnswer) {
        category
    } else {
        tracing::warn!(
            got = category.as_str(),
            "activity_label: answered=false なのに category が cannot_answer でない              → cannot_answer に正規化した (呼び出し側バグの可能性)"
        );
        ActivityCategory::CannotAnswer
    };
    format!(
        r#"{{"type":"activity_label","t":{},"probe_id":{},"category":"{}","answered":{},"latency_ms":{},"recall_window_start_ms":{},"recall_window_end_ms":{}}}"#,
        timestamp,
        json_opt_str(probe_id),
        category.as_str(),
        answered,
        latency_ms,
        recall_window_start_ms,
        recall_window_end_ms,
    )
}

/// `LogEntry::ProgressLabel` の NDJSON 1 行を生成する純粋関数（判断 23）。
///
/// 時刻キーは `"t"`、`recall_window_*` は区間指定削除が拾うために要る（`activity_label` と同じ・ADR-031 D6）。
/// 答えたときだけ書く（閉じた・思い出せないは `realtime_label` の skip で表す）。
fn format_progress_label_line(
    timestamp: u64,
    probe_id: Option<&str>,
    progress: ProgressFeel,
    latency_ms: u64,
    recall_window_start_ms: u64,
    recall_window_end_ms: u64,
) -> String {
    format!(
        r#"{{"type":"progress_label","t":{},"probe_id":{},"progress":"{}","latency_ms":{},"recall_window_start_ms":{},"recall_window_end_ms":{}}}"#,
        timestamp,
        json_opt_str(probe_id),
        progress.as_str(),
        latency_ms,
        recall_window_start_ms,
        recall_window_end_ms,
    )
}

/// `LogEntry::RealtimeLabel` の NDJSON 1 行を生成する純粋関数。
/// 不変条件 (skip⇒q1/q2=null, q があれば 1..=5, self_marker⇒probe_id=null) は
/// `LogEntry::realtime_label_*` コンストラクタ側で保証する。本関数は安全網として
/// `debug_assert!` で検証してから整形する。
///
/// ⚠️ answered でも q が null の行がある（段 1 の 3 名の版・ADR-057 D3）。
/// 較正（v0.3）と本人の段 1 の書き手（`realtime_label_answered`）は今どおり q を必ず持つ。
#[allow(clippy::too_many_arguments)]
fn format_realtime_label_line(
    timestamp: u64,
    probe_id: Option<&str>,
    source: ProbeSource,
    q1_friction: Option<u8>,
    q2_progress: Option<u8>,
    answered: bool,
    skip_reason: SkipReason,
    latency_ms: u64,
    analysis_window_start_ms: u64,
    analysis_window_end_ms: u64,
) -> String {
    debug_assert!(
        answered || (q1_friction.is_none() && q2_progress.is_none()),
        "realtime_label: skip なのに q がある"
    );
    debug_assert!(
        answered || q1_friction.is_none(),
        "realtime_label: skip なのに q がある"
    );
    debug_assert!(
        q1_friction.is_none_or(|v| (1..=5).contains(&v)),
        "realtime_label: q1_friction が 1..=5 外"
    );
    debug_assert!(
        q2_progress.is_none_or(|v| (1..=5).contains(&v)),
        "realtime_label: q2_progress が 1..=5 外"
    );
    debug_assert!(
        !(matches!(source, ProbeSource::SelfMarker) && probe_id.is_some()),
        "realtime_label: self_marker は probe_id を持てない"
    );
    format!(
        r#"{{"type":"realtime_label","probe_id":{},"source":"{}","q1_friction":{},"q2_progress":{},"answered":{},"skip_reason":"{}","latency_ms":{},"analysis_window_start_ms":{},"analysis_window_end_ms":{},"ts":{}}}"#,
        json_opt_str(probe_id),
        source.as_str(),
        json_opt_u8(q1_friction),
        json_opt_u8(q2_progress),
        answered,
        skip_reason.as_str(),
        latency_ms,
        analysis_window_start_ms,
        analysis_window_end_ms,
        timestamp,
    )
}

/// `LogEntry::VignetteResponse` の NDJSON 1 行を生成する純粋関数。
fn format_vignette_response_line(
    timestamp: u64,
    vignette_id: &str,
    expected_quadrant: ExpectedQuadrant,
    q1_friction: u8,
    q2_progress: u8,
    elapsed_ms: u64,
    changes: u16,
) -> String {
    debug_assert!(
        (1..=5).contains(&q1_friction) && (1..=5).contains(&q2_progress),
        "vignette_response: q1/q2 が 1..=5 外"
    );
    format!(
        r#"{{"type":"vignette_response","vignette_id":{},"expected_quadrant":"{}","q1_friction":{},"q2_progress":{},"elapsed_ms":{},"changes":{},"ts":{}}}"#,
        json_opt_str(Some(vignette_id)),
        expected_quadrant.as_str(),
        q1_friction,
        q2_progress,
        elapsed_ms,
        changes,
        timestamp,
    )
}

/// `day_question` 行の中身（段 1・ADR-048 D3・S1-F5〜F10）。
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct DayQuestionRow {
    /// 閉じた時刻（★ 区間の削除の鍵 `"t"`）。
    pub timestamp: u64,
    pub shown_ts: u64,
    /// 問いを出したとき、現地の時刻が日の問いの時間帯の中だったか。
    /// ★ 現地の分そのものは書かない（UTC の `shown_ts` と並べると時差が分の精度で出るため・本タスクの判断 9）。
    pub in_eod_window: bool,
    /// 対象の日（現地の日の番号・`eh3::local_day` と同じ数え方）。
    pub target_day: i64,
    pub trigger: crate::analysis::probe_arbiter::DayTrigger,
    /// 翌日の拾い直しで尋ねたか。
    pub delayed: bool,
    pub answered: bool,
    pub closed_by: crate::analysis::probe_arbiter::DayClosedBy,
    /// 項目の文の版（★ 固定の文字列だけ・外部由来の文字列を入れない）。
    pub items_version: &'static str,
    /// 動機づけの 1 項目（1..5）。答えていなければ `None`。
    pub motivation: Option<u8>,
    /// 2 つ目の問い（戻る時の感じ）を出したか（対象の日にしおりを挟んでいた・ADR-060 D8・`dq-draft-2`）。
    pub return_asked: bool,
    /// 戻る時の感じ（1..5）。出して、答えたときだけ。★ 2 つ目だけ答えないときは `answered` かつ `None`。
    pub return_feel: Option<u8>,
    /// 表示から最初の操作まで。
    pub latency_ms: Option<u64>,
    /// 最初の操作から送信まで。
    pub duration_ms: Option<u64>,
    /// 研究者の画面の確かめ用のカード（M5 の 3 本目の判断 3）。★ 真のときだけ行に `"debug":true`。
    pub debug: bool,
}

/// `handmark_day` 行の中身（段 1 の後期・ADR-051 D4）。その日の累計の写し。
///
/// ★ 書く値はすべて型の決まった数・真偽・固定の文字列・16 進だけ（外部由来の文字列を入れない）。
/// ★ 打鍵の時刻・キー・風の値（速さ・不規則さ・位相）を持つ欄は無い。
/// 机上では日ごとに最後の行を採る。
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct HandmarkDayRow {
    /// 書いた時刻（UTC の ms）。
    pub timestamp: u64,
    /// 現地の日の番号（`eh3::local_day`・現地の分は書かない）。
    pub day: i64,
    /// `before`・`late_first`・`on`・`off`・`after`・`unknown`。
    pub assigned: &'static str,
    pub late_start_day: Option<i64>,
    pub first_shown_day: Option<i64>,
    pub shown_ms: u64,
    /// 見えていた時間（1a・1b では常に `None`・PR 2 で計り方が決まる）。
    pub visible_ms: Option<u64>,
    /// その日に「ほかの窓をどける」を選んだ回数（記録が無いときは `None`・押した時刻は持たない）。
    pub reveal_count: Option<u64>,
    /// 切った／戻した（時刻・出す側か）。
    pub toggles: Vec<(u64, bool)>,
    /// 入力ごとに切った／戻した（時刻・`cursor` か `click`・入れた側か）。ポインタの値は持たない。
    pub input_toggles: Vec<(u64, &'static str, bool)>,
    pub stage_starts: Vec<u64>,
    pub overflow: bool,
    /// 64 桁の小文字の 16 進（それ以外は書かない）。
    pub table_sha256: Option<String>,
    pub draw_seed: Option<u64>,
    /// 出せなかった理由（固定の文字列）。
    pub reason: Option<&'static str>,
}

/// `handmark_day` の `assigned` に書いてよい値。
pub const HANDMARK_ASSIGNED_VALUES: [&str; 6] =
    ["before", "late_first", "on", "off", "after", "unknown"];

/// 日の終わりの問いの項目の文の仮の版（S-DQ の候補の表からの仮の文・妥当性は無いものとして扱う・S1-F7）。
/// `dq-draft-2`（2026-12-04）: しおりを挟んだ日に「戻る時の感じ」（1..5）を足した（ADR-060 D8・同意 s1-n3-2 の注 E）。
/// 動機づけの 1 項目の文は `dq-draft-1` と同じ。
pub const DAY_QUESTION_ITEMS_VERSION: &str = "dq-draft-2";

/// ログエントリの種別
#[derive(Debug)]
pub enum LogEntry {
    /// キーストロークイベント (生データ)
    Key {
        vk_code: u32,
        timestamp: u64,
        is_press: bool,
    },
    /// ペーストイベント (Ctrl+V / Cmd+V) の発生時刻と文字数。
    /// AI 依存度指標 (D4) 向けに回数を、(b) 自力解決率 (v0.4 §4.2 `manual_contribution_ratio`)
    /// 向けに `external_paste_chars` (ペースト**文字数=整数のみ**) を記録する。1 ペースト = 1 行。
    /// VK + 修飾キー状態から検出し、クリップボードは**長さのみ取得して中身は即破棄**する
    /// (data-privacy: 長さは内容ではない。CD1)。取得不能時は `None`。
    Paste {
        timestamp: u64,
        external_paste_chars: Option<u64>,
    },
    /// 特徴量 + HMM状態確率 + 診断データ (分析スレッドから)
    Feat {
        timestamp: u64,
        f1: f64,
        f3: f64,
        f4: f64,
        f5: f64,
        f6: f64,
        p_flow: f64,
        p_inc: f64,
        p_stuck: f64,
        raw_x: f64,
        raw_y: f64,
        ewma_x: f64,
        ewma_y: f64,
        obs: usize,
        alpha: f64,
        /// ★ Tier 0 (記録のみ): 特徴量ウィンドウ内の総キー押下数 (= `f3` の分母)。
        ///
        /// **打鍵の「数」だけ**であり、どのキーを押したか・何を書いたかは含まない
        /// (data-privacy CD1: `vk_code` は既存の `key` 行の話で、本行には入らない)。
        /// ⚠️★ HMM にも X/Y 合成式にも流さない。消費者は将来の recovery 推定器のみ。
        /// ⚠️★★★ **累積でも毎秒の打鍵数でもない。窓の右端は最後の打鍵時刻**であり、
        /// **沈黙中は同じ値がくり返し書かれる**（★ 正本: `analysis/loop_step.rs` の
        /// `FeatSnapshot::keys` の doc）。★ **行をまたいで足し上げないこと。**
        keys: u64,
        /// ★ Tier 0 (記録のみ): 特徴量ウィンドウ内の BS/Del 押下数 (= `f3` の分子)。
        ///
        /// `f3` は `{:.4}` 丸めなので `f3 × keys` は整数に戻らない。`keys − bs_keys` を
        /// 丸め誤差なしで得るために整数で別に持つ。窓の意味は `keys` と同じ。
        bs_keys: u64,
    },
    /// IME入力モードの切替イベント
    /// on=true  → 日本語入力モード (あ/カ) に移行 → β_writing を使用
    /// on=false → 英数直接入力モード (A) に移行   → β_coding を使用
    ImeState {
        timestamp: u64,
        on: bool,
        active: bool,
    },
    /// ⚠️★★ キーボードフックの生存状態が変わった (`input::liveness`)。
    ///
    /// 2026-08-09 の Windows 実機で、**5 分間 0 打のブロックが「正常」として自動提出された**
    /// (`windows-verification.md` §5-7)。⚠️ 提出物 (`.age`) だけを見ても
    /// 「打っていない」のか「記録できていない」のか**区別できなかった**のが最大の問題である。
    ///
    /// ★ そこで本行は **判断ではなく測った量** (`starved_ms`) を載せる。
    /// 後から閾値を変えて再解釈でき、解析側 (`analyze.py` / `validate_blocks.py`) が
    /// 「このブロックは無効」と機械判定できる。
    HookHealth {
        timestamp: u64,
        /// false = 「設置済みなのにイベントが届いていない」と判断した状態。
        alive: bool,
        /// 「システムには入力があるのに自前のフックが呼ばれなかった」時間の累積 (ms)。
        starved_ms: u64,
        /// このイベントで**再設置を要求した**か。
        rehook: bool,
        /// ⚠️★ 分析スレッドへ渡せずに**捨てた**打鍵イベントの累計 (プロセス開始から)。
        ///
        /// ★ フックが呼ばれていても channel が詰まれば記録は失われる。
        /// 「呼ばれた」と「記録できた」は別なので、両方を残す。
        dropped: u64,
        /// ⚠️★★★ **前の `hook_health` 行からの `dropped` の増分** (ADR-013 D4・穴 B)。
        ///
        /// ★ `dropped` は**累積カウンタ**なのに、解析側が「この区間で落ちた」と読む誤りが
        /// **実際に起きた** (前タスクの除外規則・code-reviewer HIGH で修正)。
        /// → ⚠️ 改名 (`dropped_total`) は breaking なので採らず、**併記で誤読を消す**。
        ///
        /// ★ 最初の行では「プロセス開始からの増分」＝ `dropped` と同値になる。
        dropped_delta: u64,
    },
    /// ★ **30 秒未満の在席×非打鍵 (micro 帯) を 60 秒窓で数えた行** (ADR-013 D4・穴 A)。
    ///
    /// ## なぜ要るか
    ///
    /// ⚠️ `hook_health` は `liveness::Thresholds::log_after_ms`(30 秒) を越えないと 1 行も出ない。
    /// → ★ **30 秒未満の帯について永久に何も言えない**状態を埋める。
    ///
    /// ## ⚠️★★★ **何を測っていないか** (★ 過大に読ませない・2026-08-19 レビュー指摘)
    ///
    /// `liveness::step` は **`system_input_seen == false` のとき値を凍結する**。
    /// → ★ 本行が数えるのは「**端末に触れてはいるのに打鍵が来ていない**」時間であり、
    /// ⚠️ **マウスにも触れず静止して考えている時間は、ほぼ 0 ms しか計上されない。**
    ///
    /// ⚠️ したがって **[P121] の「局所思考」をそのまま測るものではない。**
    /// ★ 投資判断に使うなら**過小評価の向き**であることを併記すること
    /// (★ 「micro 帯はこれだけしか無い」と読むと誤る)。
    ///
    /// ⚠️ **在席の判定にマウス等の入力が効く**（`GetLastInputInfo` /
    /// `CGEventSourceSecondsSinceLastEventType` は**キー以外も含む**）。
    /// ★ マウスの動き自体は**記録しない**が、この値を左右することは同意文書に開示してある。
    ///
    /// ## ⚠️★★★ `n_lt30 == 0` の窓は出力しない
    ///
    /// 理由は 2 つ: ① ログ量が減る、② **毎分必ず 1 行出す形にしない**。
    ///
    /// ⚠️★★★ **ただし「空窓を出さない」を *プライバシー統制として* 数えてはならない**
    /// (security-checker MEDIUM・2026-08-19 の訂正)。★ 窓は連続しており行は壁時計 `t` を持つので、
    /// **1 行でも出れば窓グリッドの位相が定まり、以後の各窓について「出た/出なかった」の
    /// 二値列が復元できる** —— ★ **出さないこと自体が信号**である。
    ///
    /// ★ **実際に効いている統制はこちら**:
    /// - **60 秒に集計して *位置* を落としている** (本数と合計しか残らない)
    /// - 共有物では `analysis::anonymize` が `t` を `session_start` 相対へ直すので
    ///   **壁時計 (何時に働いたか) は出ない**
    /// - **計測中しか出ない** (セッション外は 1 行も出ない)
    /// - raw はローカル保持 ＋ **ブロック単位のオプトイン送信**
    ///
    /// ★ なお「分単位で打鍵していたか」は **`key` 行から既に完全に導出できる**ので、
    /// 本行の限界情報増分はその軸ではほぼゼロである。⚠️ 新しいのは `sum_lt30_ms` の側 (上記)。
    ///
    /// ## ★ `hook_health` の意味論は 1 文字も変えていない
    ///
    /// ⚠️ 変えると **ADR-011 の探索トラックと ADR-012 Stage 0 が再計算**になる。
    /// ★ 本行は別トラックとして足すだけなので、**≥30 秒トラックの旧ログ (G1 を含む) と
    /// 新ログが同一意味論のまま比較できる**。
    StarveWindow {
        timestamp: u64,
        /// 窓の長さ (ms)。固定 60_000。
        win_ms: u64,
        /// この窓で**閉じた** micro エピソードの本数。⚠️ ★ 0 なら行を出さない。
        n_lt30: u64,
        /// その合計時間 (ms)。⚠️ **失うのは micro 沈黙の *位置*** (本数と合計は残る)。
        sum_lt30_ms: u64,
    },
    /// ユーザーが「開始する」を押した時刻 (セッション境界マーカー)
    SessionStart { timestamp: u64 },
    /// Ground Truth ユーザーラベル (Phase 1)
    /// `recovered_at` はログ記録時は常に `None`。
    /// `gse-replay --metrics` 実行時にオフライン純粋関数で後付け計算される。
    UserLabel {
        timestamp: u64,
        label: UserLabelKind,
        recovered_at: Option<u64>,
    },
    /// 事後レビュー用ブックマークマーカー (Phase 1 GT 改善)
    /// ユーザーが「ここを後で見返したい」と思った瞬間を記録する。
    /// 認知状態の判断は含まない (UserLabel とは意味論が異なる)。
    ReviewMarker { timestamp: u64 },
    /// IME 変換セッションの影ログ (Phase 2b, Windows のみ)。
    /// HMM には統合しない。Phase 3 のデータ判断材料として蓄積。
    ImeShadow {
        timestamp: u64,
        dwell_ms: u64,
        candidate_nav_count: u32,
        abandon: bool,
    },
    /// MVP Opportunity 判定ログ。
    /// 固定カテゴリ文字列と数値のみ。本文・Unicode 文字・ウィンドウタイトルは含めない。
    InterventionDecision {
        timestamp: u64,
        action: String,
        need_score: f64,
        opportunity_score: f64,
        p_stuck: f64,
        idle_ms: u64,
        reason: String,
        suppressed_by: Vec<String>,
    },
    /// 介入提示に対するユーザー応答 (reason)。`intervention_decision` (判定側) とは別の
    /// 「ユーザー応答側」ログ。Nudge dismiss は Need/Opportunity 誤りを分離 (WBS 0.8 / v0.4 §9)、
    /// Wall は早期解除/通常解除(順守) を区別 (Phase A2)。固定カテゴリ + 時刻のみ。本文は含めない。
    /// `elapsed_ms` は Wall 提示(/shake)〜解除(/unlock) の経過時間。Nudge dismiss では `None`。
    InterventionResponse {
        timestamp: u64,
        action: String,
        reason: DismissReason,
        elapsed_ms: Option<u64>,
    },
    /// v0.3 較正スモーク: セッション開始宣言 (track / task_kind / Monk・介入トグル)。
    /// 数値・固定カテゴリのみ。`ts` で timestamp を持つ (既存 `t` とは別命名・§14 準拠)。
    /// `condition` = 実験条件 (WBS 0.11)、`label_pool` = ラベルプール (WBS 0.4)。いずれも省略可。
    SessionMeta {
        timestamp: u64,
        track: Track,
        task_kind: TaskKind,
        intervention_enabled: bool,
        condition: Option<Condition>,
        label_pool: Option<LabelPool>,
        /// ★ ADR-006 Phase 2b: **どの domain head がこのセッションを採点したか**。
        ///
        /// `task_kind` から機械的に決まる (`TaskDomain::from`) が、両方を残す。
        /// `task_kind` は**被験者の宣言**、`head_id` は**実際に走った推論器**であり、
        /// ルーティング表が変われば同じ `task_kind` でも別の head になる。
        /// 特に `writing_fallback` (= Creative を Writing head で採点している) を
        /// 事後に分離するために要る (`.steering/.../decisions.md` D-6)。
        ///
        /// ⚠️ `FeatSnapshot` ではなくここに置く。`FeatSnapshot` に足すと
        /// ゴールデン snapshot が全滅して 2b の acceptance (既存 4 本 byte-equal) が消える。
        head_id: HeadId,
    },
    /// v0.3 較正スモーク: ランダムプローブ割当の監査記録。
    /// 「モデル非依存・一様ランダム」を後から検証するため scheduled/shown を両方残す。
    /// `probe_id` は backend 生成の不透明 ID (本文非由来)。
    ProbeAssignment {
        probe_id: String,
        scheduled_ts: u64,
        session_elapsed_ms: u64,
        /// ★ **なぜ発火したか** (ADR-031 D2)。
        /// ⚠️★★★ **`Option` にしない** —— ★ `Random` を含む 3 値を常に書くので、
        /// **キーの不在がそのまま「本フィールドを持たない古いビルド」を意味する**。
        stratum: ProbeStratum,
        /// 段 1 の研究者の画面の確かめ用のカード（M5 の 3 本目の判断 3）。★ 真のときだけ行に `"debug":true`。
        debug: bool,
    },
    /// v0.3 較正スモーク: 主データ (リアルタイム/自己マーカー回答)。
    /// 不変条件は `realtime_label_answered` / `realtime_label_skipped` で保証する:
    /// skip⇒q1/q2=None、answered⇒q1/q2=Some(1..=5)、self_marker⇒probe_id=None。
    /// 直接構築せずコンストラクタ経由を推奨 (writer 側 `debug_assert!` が安全網)。
    RealtimeLabel {
        timestamp: u64,
        probe_id: Option<String>,
        source: ProbeSource,
        q1_friction: Option<u8>,
        q2_progress: Option<u8>,
        answered: bool,
        skip_reason: SkipReason,
        latency_ms: u64,
        analysis_window_start_ms: u64,
        analysis_window_end_ms: u64,
        /// 段 1 の研究者の画面の確かめ用のカード（M5 の 3 本目の判断 3）。★ 真のときだけ行に `"debug":true`。
        debug: bool,
    },
    /// v0.3 較正スモーク: 尺度理解テスト回答 (ビネット 8 問)。
    /// 常に回答あり (q1/q2 は 1..=5)。`expected_quadrant` は教示の正解ラベル。
    ///
    /// `elapsed_ms` / `changes` は「読まずに送った」回答を事後に分離するための
    /// content-free な回答挙動メタ (data-privacy ルール 1: 数値のみ・本文を含まない)。
    VignetteResponse {
        timestamp: u64,
        vignette_id: String,
        expected_quadrant: ExpectedQuadrant,
        q1_friction: u8,
        q2_progress: u8,
        /// 場面の表示から**記録に成功するまで**の所要時間 (ms)。
        /// 送信失敗による再送があった場合は初回表示からの累積。
        elapsed_ms: u64,
        /// Q1/Q2 スライダー合計の値変更回数。即答と熟慮を分ける。
        changes: u16,
    },
    /// ⚠️★★★ **O1 の監査 criterion** (ADR-031 **D1**): 「直前は何をしていたか」の自己申告。
    ///
    /// ## ★ なぜ `realtime_label` と別の行種なのか (ADR-031 **D4**)
    ///
    /// ⚠️★★★ `capabilities` は **行種粒度でしか能力を宣言しない**
    /// (`capabilities::KNOWN_LINE_TYPES`)。→ ★ `realtime_label` の nullable フィールドとして
    /// 足すと、**「計器が無かった (古いビルド)」と「被験者が答えなかった」を機械的に
    /// 分離できない** (ADR-013 D1 の判定表)。
    ///
    /// ## ⚠️★★★ 時刻キーは `"t"` である (ADR-031 **D6**)
    ///
    /// ★ `redaction::line_timestamp` は `"t"` を読む。⚠️ `"ts"` にすると
    /// **区間指定削除で消えない行**になり、同意文書 §4-3 の約束が破れる
    /// (★ 既存の `realtime_label` / `probe_assignment` が実際にそうなっていた)。
    ///
    /// ## ★ content-free の保証 (ADR-031 **D3**)
    ///
    /// ⚠️ **自由記述・相手の識別子・アプリ名・URL・理由を 1 バイトも持たない。**
    /// ★ 持つのは時刻と 6 択のどれかだけである。
    ActivityLabel {
        timestamp: u64,
        /// ★ どのプローブへの回答か。⚠️ 自発の記録なら `None`。
        probe_id: Option<String>,
        category: ActivityCategory,
        /// ★ 答えたか。⚠️ `false` なら `category` は `CannotAnswer` である
        /// (★ コンストラクタ [`LogEntry::activity_label_skipped`] が保証する)。
        answered: bool,
        latency_ms: u64,
        /// ⚠️★★★ **この回答が *指している* 区間** (ADR-031 D6・2026-09-14 追加)。
        ///
        /// ★ `timestamp` は**回答した時刻**である。⚠️ 被験者が思い出しているのは
        /// **その手前の区間**なので、`timestamp` だけで削除判定すると
        /// 「14:20-14:45 に会話していた」という申告が **14:20-14:45 を消しても残る**。
        /// → ★ `redaction::line_interval` がこの 2 つを見て**区間の交差**で落とす。
        recall_window_start_ms: u64,
        recall_window_end_ms: u64,
        /// 段 1 の研究者の画面の確かめ用のカード（M5 の 3 本目の判断 3）。★ 真のときだけ行に `"debug":true`。
        debug: bool,
    },
    /// 段 1 の問いのカードの進みの手応え（2026-11-28 の判断 23・24）。答えたときだけ書く。
    ///
    /// `activity_label` と別の行種にするのは同じ理由（ADR-031 D4: 計器の有無を行種で宣言する）。
    /// 時刻キーは `"t"`、`recall_window_*` は区間指定削除のため（ADR-031 D6）。
    /// content-free: 持つのは時刻と 4 つのどれかだけ。
    ProgressLabel {
        timestamp: u64,
        probe_id: Option<String>,
        progress: ProgressFeel,
        latency_ms: u64,
        recall_window_start_ms: u64,
        recall_window_end_ms: u64,
        /// 段 1 の研究者の画面の確かめ用のカード。真のときだけ行に `"debug":true`。
        debug: bool,
    },
    /// ⚠️★★★ **記録の一時停止 / 再開の遷移マーカー** (O1 / ADR-014 **D7-ii**)。
    ///
    /// ★ 被験者が「止める」「再開する」を押した**瞬間**に 1 行だけ書く。
    /// ⚠️ 状態が変わらない押下（連打）では**書かない** —— ★ 押した回数は研究に要らないし、
    /// **回数を残すと「何回止めたか」という行動記録になる**（同意文書に無い記録）。
    ///
    /// ## ⚠️★★★ なぜ「止めた」を記録するのか（★ 一見矛盾している）
    ///
    /// ★ ADR-013 **D1** と同じ理屈である —— ⚠️ 書かないと解析側は
    /// 「**被験者が止めていた 3 時間**」と「**本当に何も起きなかった 3 時間**」を
    /// **永久に区別できない**。→ ★ `left_observation` の内訳を割るという O1 の目的が壊れる。
    ///
    /// ⚠️ **記録するのは遷移の時刻と向きだけ**である。★ 理由は聞かないし、書かない。
    RecordingPause { timestamp: u64, paused: bool },
    /// ⚠️★★★ **フォーカス遷移の時刻**（O1 / ADR-014 **D4** の L-c）。
    ///
    /// ★ 持つのは **時刻 1 個だけ**である。⚠️ HWND / PID / アプリ識別子 /
    /// ウィンドウタイトル / 通し番号は **1 バイトも持たない**（D4 の禁止表）。
    ///
    /// ## ⚠️ これで何が言えて、何が言えないか
    ///
    /// | ★ 言える | ⚠️ 言えない |
    /// |---|---|
    /// | 遷移が**いつ**起きたか / **離脱の滞在時間**（2 時刻の差） | ⚠️ **どこへ行ったか**（アプリ・用途・役割） |
    /// | 遷移の**頻度分布** | ⚠️★★★ **「注意の逸脱の頻度」ではない** —— ★ 同一アプリ内のウィンドウ切替も同じ 1 行になる（両 OS とも識別子なしには分離不能・D4 の禁止表） |
    FocusTransition { timestamp: u64 },
    /// ⚠️★★★ **ポインタ活動の 1 秒ビン**（O1 / ADR-014 **D4** の L-b）。
    ///
    /// ★ 中身は [`crate::analysis::pointer_bin::PointerBin`] の量子化スカラだけ。
    /// ⚠️ **ゼロ抑制**されているので、活動が無い秒には行が無い（D5）。
    PointerBin {
        timestamp: u64,
        moved: u8,
        buttons: u8,
        wheel: u8,
    },
    /// ⚠️★★★ **`EnableSecureEventInput` の区間フラグ**（O1 / **macOS のみ**）。
    ///
    /// ★ 有効な間は **tap が「有効」のまま KeyDown だけが届かない**。
    /// → ⚠️ この行が無いと「**打鍵ゼロ**」と「**打鍵が見えない**」を混同し、
    /// **パスワード入力の直後に必ず Stuck / Incubation へ倒れる系統的バイアス**が入る。
    ///
    /// ⚠️ **中身は一切取得しない。** ★ on/off の遷移だけである。
    SecureInput { timestamp: u64, on: bool },
    /// EH3 のその日の条件（`schema_dto::LogRowDto::Eh3Day`）。
    ///
    /// その日を稼働日として数えた時点と、すでに数えた日にアプリが起動した・一時停止から再開した・
    /// 日次のファイルの切り替えがあった時点で出す（判断 4 G2〜G4）。
    /// 値域は `eh3::Condition` で閉じている。
    Eh3Day {
        timestamp: u64,
        day: u32,
        condition: crate::eh3::Condition,
    },
    /// EH3 の招待を出した時刻（理由を載せない・解除の時刻は記録しない）。
    InvitationPresent { timestamp: u64 },
    /// 通常のモードで招待を許すセッションの条件（契機の種類と値・推定器の版）。
    ///
    /// `session_meta` とは別の行。セッションの開始時（条件が決まった時点）に 1 行出す。EH3 は出さない
    /// （EH3 は `eh3_day` が条件を持つ）。値域は `invitation::TriggerKind` で閉じている。
    InvitationCondition {
        timestamp: u64,
        kind: crate::analysis::invitation::TriggerKind,
        /// セッションの開始時刻(`session_start` 行の `t`)。無作為の実効 seed を導く。
        session_start_ms: u64,
    },
    /// 段 1: 問いの枠（seed・起点・調停器の定数）。★ 系の設定だけで、行動も申告も持たない。
    /// ★ 区間の削除で消さない（`meta`・`invitation_condition` と同じ側・計画の判断 8）。
    ProbeFrame {
        timestamp: u64,
        frame_seed: u64,
        anchor_ms: u64,
        config: crate::analysis::probe_arbiter::ArbiterConfig,
    },
    /// 段 1: 問いの候補を出さなかった記録（計画の判断 9）。時刻と固定の理由だけ。
    ProbeSuppressed {
        timestamp: u64,
        candidate_ts: u64,
        stratum: ProbeStratum,
        reason: crate::analysis::probe_arbiter::SuppressReason,
    },
    /// 段 1: 日の終わりの問い（ADR-048 D3・閉じた時刻に 1 行）。★ 時差は書かない（計画の判断 4）。
    /// ⚠️ 自由記述・理由を持たない（`data-privacy` ルール 7）。回答は 1..5 の 1 項目か `null`。
    DayQuestion(DayQuestionRow),
    /// 段 1 の後期: 手跡の日ごとの累計の写し（ADR-051 D4）。机上では日ごとに最後の行を採る。
    /// ⚠️ 打鍵の時刻・キー・風の値を持たない（`HandmarkDayRow`）。
    HandmarkDay(HandmarkDayRow),
    /// 段 1: 連鎖を通った機会の腕のくじ（ADR-060 D2）。★ 時刻・層・腕・確率・経過の量だけ。
    ProbeArm(ProbeArmRow),
    /// 段 1: 誘い（腕 b）を開いた（`on`）・閉じた。★ 時刻と向きと機会の時刻と契機だけ。
    ProbeInvite {
        timestamp: u64,
        on: bool,
        scheduled_ts: u64,
        by: crate::s1_driver::InviteBy,
    },
    /// 段 1 の後期: しおりを挟んだ（`on`）・戻した（ADR-059）。★ 時刻と向きと `by` だけ。
    /// 推定の入力にもラベルにも使わない（コンセプトの判断 19 の 2）。
    Shiori {
        timestamp: u64,
        on: bool,
        by: crate::shiori::ShioriBy,
    },
    /// 段 1: しおりのメモの欄を開いていた区間（ADR-060 D5・同意 s1-n3-2 の注 G・配る前の条件 16）。
    /// ★ 開いた時刻・閉じた時刻・閉じ方だけ。メモの文字・書いたかどうか・長さは持たない（文字は backend に来ない）。
    ShioriMemo(crate::s1_memo::MemoRow),
    /// 段 1: 右の縁のタブが誘いで実際に伸びた（`on`）・戻った（ADR-060 D4・ADR-026 PC-12）。
    /// ★ 時刻・向き・見えていたか・伸びていた長さ・見えていた長さだけ。推定の入力にもラベルにも使わない。
    S1Tab(crate::s1_tab::TabRow),
    /// 段 1: 鏡の本人の課題の 1 回の試行（ADR-060 D6・判断 6〜9）。★ 条件・押した側・正誤・秒数・時刻だけ。
    /// ⚠️ 打ち込み欄の文字・打鍵の時刻列を持たない（`analysis::handmark::mirror::task::TrialRow`）。
    MirrorTrial(crate::analysis::handmark::mirror::task::TrialRow),
    /// **G1: ブロック終了マーカー。** 現ファイルに `session_end` を書いて flush するが、
    /// ★ **書込先は切り替えない**。切り替えは次の `Rotate` が行う。
    ///
    /// ★ なぜ 2 段階に分けるか: ブロック終了時に新ファイルを開くと、10 ブロック目の後に
    /// **中身が `meta` 1 行だけの 11 本目**が残る。`gse-submit` は
    /// `find_latest_session_ndjson` で**最新 1 本**を選ぶので、
    /// ⚠️ ★ **被験者が「提出する」を押すと空ファイルが出てしまう**。
    /// → 開くのは「次のブロックを始めるとき」だけにする。
    BlockEnd,
    /// **G1: 書込先を次のブロック用に切り替える。**
    ///
    /// 現ファイルを (まだなら `session_end` を書いてから) 閉じ、`new_path` を開いて
    /// ⚠️ ★ **新ファイルの実時刻で `meta`(session_start) を書く**。
    /// `analysis::anonymize::find_session_start` が `t` の基点にするのがこの行なので、
    /// 前ファイルの値を引き継ぐと**匿名化後の時刻が全部ずれる**。
    Rotate { new_path: PathBuf },
    /// セッション終了マーカー
    End,
}

impl LogEntry {
    /// 段 1 の研究者の画面の確かめ用のカードの行に印を立てる（M5 の 3 本目の判断 3）。
    ///
    /// ★ 組み立て関数（`realtime_label_*`・`activity_label_*`）の引数を増やさずに印を付ける。
    /// 印を持たない行種はそのまま返す。`debug` が偽なら何も変えない。
    pub fn with_s1_debug(mut self, debug: bool) -> Self {
        if debug {
            match &mut self {
                LogEntry::ProbeAssignment { debug: d, .. }
                | LogEntry::RealtimeLabel { debug: d, .. }
                | LogEntry::ActivityLabel { debug: d, .. }
                | LogEntry::ProgressLabel { debug: d, .. } => *d = true,
                LogEntry::DayQuestion(row) => row.debug = true,
                _ => {}
            }
        }
        self
    }

    /// このエントリが NDJSON に書く `"type"` の値。★ **制御用の内部エントリは `None`**。
    ///
    /// ## ⚠️★★★ なぜ要るのか
    ///
    /// ★ 一時停止 (`recording::is_writable_while_paused`) の判断を **1 か所**に閉じるため。
    /// ⚠️ 判断を writer の match 腕（19 個）に散らすと、★ **新しい行種を足した人が
    /// 一時停止の考慮を忘れ、止めたはずの記録が黙って残る**。
    ///
    /// ★ 値は `capabilities::KNOWN_LINE_TYPES` と一致していなければならない
    /// （[`tests::line_type_matches_known_line_types`] が機械的に固定する）。
    pub fn line_type(&self) -> Option<&'static str> {
        Some(match self {
            LogEntry::Key { .. } => "key",
            LogEntry::Paste { .. } => "paste",
            LogEntry::Feat { .. } => "feat",
            LogEntry::ImeState { .. } => "ime_state",
            LogEntry::ImeShadow { .. } => "ime_shadow",
            LogEntry::HookHealth { .. } => "hook_health",
            LogEntry::StarveWindow { .. } => "starve_window",
            LogEntry::SessionStart { .. } => "session_start",
            LogEntry::UserLabel { .. } => "user_label",
            LogEntry::ReviewMarker { .. } => "review_marker",
            LogEntry::SessionMeta { .. } => "session_meta",
            LogEntry::ProbeAssignment { .. } => "probe_assignment",
            LogEntry::RealtimeLabel { .. } => "realtime_label",
            LogEntry::VignetteResponse { .. } => "vignette_response",
            LogEntry::ActivityLabel { .. } => "activity_label",
            LogEntry::ProgressLabel { .. } => "progress_label",
            LogEntry::InterventionDecision { .. } => "intervention_decision",
            LogEntry::InterventionResponse { .. } => "intervention_response",
            LogEntry::RecordingPause { .. } => "recording_pause",
            LogEntry::FocusTransition { .. } => "focus_transition",
            LogEntry::PointerBin { .. } => "pointer_bin",
            LogEntry::SecureInput { .. } => "secure_input",
            LogEntry::Eh3Day { .. } => "eh3_day",
            LogEntry::InvitationPresent { .. } => "invitation_present",
            LogEntry::InvitationCondition { .. } => "invitation_condition",
            LogEntry::ProbeFrame { .. } => "probe_frame",
            LogEntry::ProbeSuppressed { .. } => "probe_suppressed",
            LogEntry::DayQuestion(_) => "day_question",
            LogEntry::HandmarkDay(_) => "handmark_day",
            LogEntry::Shiori { .. } => "shiori",
            LogEntry::ShioriMemo(_) => "shiori_memo",
            LogEntry::ProbeArm(_) => "probe_arm",
            LogEntry::ProbeInvite { .. } => "probe_invite",
            LogEntry::S1Tab(_) => "s1_tab",
            LogEntry::MirrorTrial(_) => "mirror_trial",
            // ★ ここから下は**行を書かない制御エントリ**である
            //   (`BlockEnd` / `Rotate` は `meta`(session_end/session_start) を副作用で書くが、
            //   ⚠️ それは `meta` 行であってこのエントリ自身の行ではない)。
            LogEntry::BlockEnd | LogEntry::Rotate { .. } | LogEntry::End => return None,
        })
    }

    /// `RealtimeLabel` (回答あり) を不変条件を満たして構築する。
    /// q1/q2 は `1..=5` に clamp、`answered=true`、`skip_reason=None` を設定する。
    /// `probe`/`source` の整合 (self_marker⇒probe_id=null) は `ProbeRef` が型で保証する。
    #[allow(clippy::too_many_arguments)]
    pub fn realtime_label_answered(
        timestamp: u64,
        probe: &ProbeRef,
        q1_friction: u8,
        q2_progress: u8,
        latency_ms: u64,
        analysis_window_start_ms: u64,
        analysis_window_end_ms: u64,
    ) -> Self {
        LogEntry::RealtimeLabel {
            timestamp,
            probe_id: probe.probe_id().map(str::to_string),
            source: probe.source(),
            q1_friction: Some(q1_friction.clamp(1, 5)),
            q2_progress: Some(q2_progress.clamp(1, 5)),
            answered: true,
            skip_reason: SkipReason::None,
            latency_ms,
            analysis_window_start_ms,
            analysis_window_end_ms,
            debug: false,
        }
    }

    /// 段 1 のカード（3 名の版）の `RealtimeLabel` (回答あり)。ADR-057 D3。
    ///
    /// ★ Q3 に答えたカードは answered。q1/q2 は答えた分だけ入り、聞かなかった・答えなかった分は null。
    /// 「聞かなかった」か「答えなかった」かは、対の `activity_label.category` の
    /// [`ActivityCategory::asks_scales`] で分かる。
    /// ⚠️ 範囲外の値は `clamp` せず落とす（呼び出し側が先に拒む。ここは安全網）。
    /// ★ q2 だけの行がある（作業は Q2 → Q1 の順に聞き、Q2 の後に閉じた・ADR-057 補訂 2）。
    ///   詰まり・熟考は Q1 → Q2 の順なので q2 だけの行は作らない（`s1_driver::scale_order`）。
    #[allow(clippy::too_many_arguments)]
    pub fn realtime_label_s1_answered(
        timestamp: u64,
        probe: &ProbeRef,
        q1_friction: Option<u8>,
        q2_progress: Option<u8>,
        latency_ms: u64,
        analysis_window_start_ms: u64,
        analysis_window_end_ms: u64,
    ) -> Self {
        let q1 = q1_friction.filter(|v| (1..=5).contains(v));
        let q2 = q2_progress.filter(|v| (1..=5).contains(v));
        LogEntry::RealtimeLabel {
            timestamp,
            probe_id: probe.probe_id().map(str::to_string),
            source: probe.source(),
            q1_friction: q1,
            q2_progress: q2,
            answered: true,
            skip_reason: SkipReason::None,
            latency_ms,
            analysis_window_start_ms,
            analysis_window_end_ms,
            debug: false,
        }
    }

    /// `ProgressLabel`（答えた）を構築する（判断 23）。
    ///
    /// ⚠️ 同意の門（`o1::activity_label_allowed` の戻り値）の参照を要求する。理由や自由記述の引数を足さない。
    /// `recall_window_*` は必須（区間指定削除の約束）。
    pub fn progress_label_answered(
        _consent: &crate::o1::EsmConsent,
        timestamp: u64,
        probe_id: Option<&str>,
        progress: ProgressFeel,
        latency_ms: u64,
        recall_window_start_ms: u64,
        recall_window_end_ms: u64,
    ) -> Self {
        LogEntry::ProgressLabel {
            timestamp,
            probe_id: probe_id.map(str::to_string),
            progress,
            latency_ms,
            recall_window_start_ms,
            recall_window_end_ms,
            debug: false,
        }
    }

    /// `RealtimeLabel` (skip) を不変条件を満たして構築する。
    /// `q1/q2=None`、`answered=false` を設定する。`skip_reason` は `None` を許さず
    /// `DontRemember` / `Dismissed` のみ受ける (skip なのに理由 none は不整合のため)。
    pub fn realtime_label_skipped(
        timestamp: u64,
        probe: &ProbeRef,
        skip_reason: SkipReason,
        latency_ms: u64,
        analysis_window_start_ms: u64,
        analysis_window_end_ms: u64,
    ) -> Self {
        let skip_reason = match skip_reason {
            SkipReason::None => {
                tracing::warn!(
                    "realtime_label_skipped: skip_reason=None は不整合のため Dismissed に正規化 (呼び出し側バグの可能性)"
                );
                SkipReason::Dismissed
            }
            other => other,
        };
        LogEntry::RealtimeLabel {
            timestamp,
            probe_id: probe.probe_id().map(str::to_string),
            source: probe.source(),
            q1_friction: None,
            q2_progress: None,
            answered: false,
            skip_reason,
            latency_ms,
            analysis_window_start_ms,
            analysis_window_end_ms,
            debug: false,
        }
    }

    /// `ActivityLabel` (回答あり) を構築する (ADR-031 D1)。
    ///
    /// ⚠️★★★ **理由や自由記述の引数を足してはならない** (`data-privacy` ルール 7 条件 ii / iv)。
    /// ★ 削除経路 `delete_time_range` が**引数に理由を持たない**のと同じ作法である。
    ///
    /// ⚠️★★★ **`recall_window_*` は必須である** (2026-09-14・security-checker HIGH)。
    /// ★ 無いと「その時間帯のお答えも消えます」という同意の約束が実装で保証できない。
    #[allow(clippy::too_many_arguments)]
    pub fn activity_label_answered(
        _consent: &crate::o1::EsmConsent,
        timestamp: u64,
        probe_id: Option<&str>,
        category: ActivityCategory,
        latency_ms: u64,
        recall_window_start_ms: u64,
        recall_window_end_ms: u64,
    ) -> Self {
        LogEntry::ActivityLabel {
            timestamp,
            probe_id: probe_id.map(str::to_string),
            category,
            answered: true,
            latency_ms,
            recall_window_start_ms,
            recall_window_end_ms,
            debug: false,
        }
    }

    /// `ActivityLabel` (未回答) を構築する。
    ///
    /// ★ **未回答は `CannotAnswer` で表す** —— ⚠️ 行そのものを書かないと
    /// 「**問いが出たのに答えなかった**」と「**問いが出なかった**」が区別できず、
    /// ★ `.idea` §16 が O1 で測れと言っている **回答率 / MNAR** が出せない
    /// (ADR-031 D7)。
    pub fn activity_label_skipped(
        _consent: &crate::o1::EsmConsent,
        timestamp: u64,
        probe_id: Option<&str>,
        latency_ms: u64,
        recall_window_start_ms: u64,
        recall_window_end_ms: u64,
    ) -> Self {
        LogEntry::ActivityLabel {
            timestamp,
            probe_id: probe_id.map(str::to_string),
            category: ActivityCategory::CannotAnswer,
            answered: false,
            latency_ms,
            recall_window_start_ms,
            recall_window_end_ms,
            debug: false,
        }
    }

    /// `VignetteResponse` を不変条件を満たして構築する (q1/q2 を `1..=5` clamp)。
    /// 直接構築だと clamp されない (writer 側 `debug_assert!` は release で無効) ため、
    /// producer はこの構築子経由を使う (DC-4 / cross-review)。
    pub fn vignette_response(
        timestamp: u64,
        vignette_id: String,
        expected_quadrant: ExpectedQuadrant,
        q1_friction: u8,
        q2_progress: u8,
        elapsed_ms: u64,
        changes: u16,
    ) -> Self {
        LogEntry::VignetteResponse {
            timestamp,
            vignette_id,
            expected_quadrant,
            q1_friction: q1_friction.clamp(1, 5),
            q2_progress: q2_progress.clamp(1, 5),
            elapsed_ms,
            changes,
        }
    }
}

/// ログ書込先の確定結果。`SessionLogger::start` が返し、`run()` が UI へ fail-loud するための情報源。
///
/// **背景 (#1 層2 / blockers B1)**: 旧実装は consumer スレッド内で `File::create` が失敗すると
/// `tracing::error` のみ残して early return → スレッド死亡 → 以後 channel が Disconnected になり、
/// キーストロークは `let _ = try_send` で握り潰されて **NDJSON 全損・無通知**、probe/nudge の
/// record コマンドは Err を返してカードが閉じなくなっていた。本 enum と temp フォールバックで
/// 「静かな全損」を撲滅し、書込先の状態を UI に明示する。
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum LogStatus {
    /// 意図したパス (GSE_DATASET or ~/Documents/GSE-sessions) に正常に書ける。
    Ok,
    /// primary が書けず temp へフォールバックした。データは保全されるが配置が想定外。
    Fallback {
        intended: PathBuf,
        actual: PathBuf,
        error: String,
    },
    /// primary も temp も書けず、書き込みを破棄 (sink) している。データは保全されない。
    Disabled { error: String },
}

// ---------------------------------------------------------------------------
// ⚠️★★★ 研究者向け: `ime_shadow` の生存カウンタ (★ NDJSON には 1 行も出さない)
// ---------------------------------------------------------------------------
//
// ★ **なぜここ (logger) に置くのか** (2026-09-11・review HIGH / security MEDIUM):
//   ⚠️ 初版は `lib.rs::emit_ime_shadow` の `try_send` 直後で数えていた。
//   → ★ それは「**出そうとした回数**」であって「**書かれた行数**」ではない:
//     - ⚠️ チャネルが満杯なら行は落ちるのにカウンタだけ進む
//     - ⚠️★★★ **被験者が「止める」を押した区間の変換も数える** ——
//       一時停止ゲートは**この writer ループの中**にあり (`is_writable_while_paused`)、
//       `ime_shadow` は許可 2 種に入らないので**確実に捨てられる**。
//       ★ それでもカウンタに残ると、**「止めた区間は痕跡を残さない」(ADR-014 判断 3) が破れる**。
//   → ★ **実際に `writeln!` した直後に数える**のが唯一正しい位置である。
//
// ⚠️★★★ **ローテートで 0 に戻す。** ★ 読み出しは `log_path` と件数を**並べて**出すので、
//   戻さないと「このファイルに N 件」と読めるのに**別のファイルの件数**を出すことになる
//   (★ 本機能が消そうとした「2 本できて取り違える」問題の再生産)。
//
/// ⚠️★★★ **2 つの数を 1 つの `AtomicU64` に詰める**（上位 32bit = 書いた数 / 下位 32bit = 放棄）。
///
/// # ★ なぜ 2 つの Atomic ではないのか（2026-09-11・実測で 2 度も破れた）
///
/// ⚠️ **1 度目**: 書き手が `abandoned` を先に増やしていたため、
/// **共有状態そのものが `abandoned = emitted + 1` を通っていた**
/// （★ レビューが 5000 万回中 **1034 万回**の違反を実測）。
///
/// ⚠️ **2 度目**: 増分の順序を直しても、⚠️ **ローテートの `reset` が読み出しの 2 回の
/// `load` の間に挟まる**と `abandoned` が大きいまま `emitted` が 0 に見える
/// （★ 並列テストで **44 万回**観測した。**本番でも起きうる**）。
///
/// → ★ **順序で守るのをやめる。** 1 語に詰めれば
/// **読みも書きもリセットも単一の不可分操作**になり、⚠️ **不変条件が構造的に破れなくなる**。
/// ★ `Relaxed` で足りる（★ 2 変数間の順序という概念자体が消えるため）。
///
/// # ⚠️ 桁あふれ
///
/// 下位 32bit が溢れると上位へ繰り上がる。★ ただし 1 ファイルに `ime_shadow` が
/// **42 億行**必要で（★ 1 行 ≒ 60 byte なので **250 GB 超**）、実運用では到達しない。
/// ⚠️ ローテートで 0 に戻るので累積もしない。
static IME_SHADOW_TALLY: AtomicU64 = AtomicU64::new(0);

/// 書いた 1 行ぶんの増分（★ 上位 32bit の 1）。
const IME_SHADOW_EMITTED_STEP: u64 = 1 << 32;

/// 書いた 1 行を数える。⚠️ **`writeln!` した後にだけ呼ぶ。**
pub fn tally_ime_shadow(abandon: bool) {
    // ★ 放棄なら下位も同時に +1。⚠️ **1 回の `fetch_add` で両方**動かすのが要点。
    let step = if abandon {
        IME_SHADOW_EMITTED_STEP | 1
    } else {
        IME_SHADOW_EMITTED_STEP
    };
    IME_SHADOW_TALLY.fetch_add(step, Ordering::Relaxed);
}

/// ⚠️★★★ ローテートで 0 に戻す (★ `log_path` と意味を揃える)。
pub fn reset_ime_shadow_tally() {
    IME_SHADOW_TALLY.store(0, Ordering::Relaxed);
}

/// 読み出し用スナップショット `(emitted, abandoned)`。
///
/// ★ **1 回の `load`** で取るので、⚠️ 書き込みやリセットと競合しても
/// **`abandoned <= emitted` が必ず成り立つ**。
pub fn ime_shadow_tally() -> (u64, u64) {
    let packed = IME_SHADOW_TALLY.load(Ordering::Relaxed);
    (packed >> 32, packed & 0xFFFF_FFFF)
}

/// **いま書いている先**。G1 のローテート (`LogEntry::Rotate`) で変わりうるため、
/// 起動時の値をコピーして持ち回るのではなく共有ハンドル越しに読む。
///
/// ⚠️ ★ `status` も一緒に持つのが要点である。ローテート先が書けずに temp へ落ちたとき、
/// 起動時の `LogStatus::Ok` を UI が持ち続けると **fail-loud バナーが出ないまま
/// 想定外の場所に書き続ける**。#1 (静かな全損) の再発になるため、
/// **path と status を 1 つの構造体で同時に更新する**。
#[derive(Debug, Clone)]
pub struct LogTarget {
    pub path: PathBuf,
    pub status: LogStatus,
}

/// `LogTarget` の共有ハンドル。logger スレッドが書き、UI コマンドと `quit_app` が読む。
pub type SharedLogTarget = Arc<Mutex<LogTarget>>;

/// 書込先を確定する。`primary` → temp フォールバック → `io::sink()` 縮退の順に試す。
/// 戻り値の `Box<dyn Write + Send>` を BufWriter で包めば consumer ループの `writeln!` 群は無改変
/// (sink は書き込みを捨てる)。**いずれの場合も consumer スレッドは生かし続ける**ことで channel が
/// Disconnected にならず、`record_*` コマンドのカードが閉じなくなる #1 を構造的に防ぐ。
fn open_log_target(primary: &Path) -> (Box<dyn Write + Send>, PathBuf, LogStatus) {
    match create_file_at(primary) {
        Ok(f) => (Box::new(f), primary.to_path_buf(), LogStatus::Ok),
        Err(e_primary) => {
            let fallback = temp_fallback_path(primary);
            tracing::error!(
                "SessionLogger: failed to create {:?}: {} — falling back to {:?}",
                primary,
                e_primary,
                fallback
            );
            match create_file_at(&fallback) {
                Ok(f) => (
                    Box::new(f),
                    fallback.clone(),
                    LogStatus::Fallback {
                        intended: primary.to_path_buf(),
                        actual: fallback,
                        error: e_primary.to_string(),
                    },
                ),
                Err(e_fallback) => {
                    tracing::error!(
                        "SessionLogger: fallback {:?} also failed: {} — logging DISABLED (data will be lost)",
                        fallback,
                        e_fallback
                    );
                    (
                        Box::new(io::sink()),
                        primary.to_path_buf(),
                        LogStatus::Disabled {
                            error: format!("primary: {}; fallback: {}", e_primary, e_fallback),
                        },
                    )
                }
            }
        }
    }
}

/// 親ディレクトリを作成してから NDJSON ファイルを作成する。
/// NDJSON はキーストローク動態 (VK コード列) を含むため、unix では **ファイルを所有者のみ** に
/// 制限する (file=0600)。`$TMPDIR` が共有ディレクトリに上書きされた環境でも他ユーザーが打鍵ログの
/// **内容**を読めない (data-privacy ルール 2)。
/// NOTE: 親ディレクトリの権限は変更しない。`$GSE_DATASET/raw/<id>` 等のユーザー指定・共有前提の
/// 既存ディレクトリを 0700 へ締めると研究者/別プロセスのアクセスを壊す副作用があるため
/// (cross-review 指摘)。内容保護は file=0600 で足り、ディレクトリ一覧 (ファイル名) は機微でない。
fn create_file_at(path: &Path) -> io::Result<File> {
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent)?;
    }
    #[cfg(unix)]
    {
        use std::os::unix::fs::OpenOptionsExt;
        std::fs::OpenOptions::new()
            .write(true)
            .create(true)
            .truncate(true)
            .mode(0o600)
            .open(path)
    }
    #[cfg(not(unix))]
    {
        // Windows (プライマリターゲット): NTFS の既定 ACL ではユーザープロファイル配下
        // (Documents / %TEMP%) は他ユーザーから読めないため、ここでは追加制限をしない。
        // より厳密な ACL 設定 (icacls 相当) が必要になれば別タスクで対応する (data-privacy)。
        File::create(path)
    }
}

/// temp フォールバック先 (`$TMPDIR/GSE-sessions/<pid>_<filename>`)。primary のファイル名に
/// プロセス ID を前置し、同秒起動 (ファイル名は秒粒度) や残骸との衝突で既存フォールバックを
/// truncate 上書きするのを防ぐ (cross-review 指摘)。
fn temp_fallback_path(primary: &Path) -> PathBuf {
    let name = primary
        .file_name()
        .map(|n| n.to_string_lossy().to_string())
        .unwrap_or_else(|| "gse_session.ndjson".to_string());
    let unique = format!("{}_{}", std::process::id(), name);
    std::env::temp_dir().join("GSE-sessions").join(unique)
}

/// セッション開始時に **1 回だけ** `meta` へ刻むキーボードレイアウト識別子。
///
/// ## ⚠️★★★ なぜ `OnceLock` で外から入れるのか
///
/// ★ 値の取得は **OS API**（Win: `GetKeyboardLayoutNameW` / mac: TIS）なので
/// `input/` の中でしか呼べない（`architecture-rules` ルール 2）。
/// ⚠️ `logger` から `input` を直接呼ぶと依存が増えるので、
/// ★ **`lib.rs` が起動時に解決して入れる**形にする。
///
/// ⚠️ **未設定なら `meta` にフィールドを出さない** —— ★ 「取れなかった」と
/// 「取っていない」を無理に 0 値で埋めない（ADR-013 D1 の趣旨）。
static KEYBOARD_LAYOUT_ID: std::sync::OnceLock<String> = std::sync::OnceLock::new();

/// キーボードレイアウト識別子を登録する（★ 起動時に 1 回だけ）。
///
/// ⚠️ **識別子のみ**。★ 文字変換の結果を入れてはならない（`data-privacy` ルール 7）。
pub fn set_keyboard_layout_id(id: String) {
    let _ = KEYBOARD_LAYOUT_ID.set(id);
}

/// `meta` に足すレイアウト断片（★ 未設定なら空文字列 = 従来と 1 バイトも変わらない）。
fn keyboard_layout_fragment() -> String {
    match KEYBOARD_LAYOUT_ID.get() {
        // ⚠️ 識別子は英数字とハイフン/ドットしか来ない想定だが、★ 念のため
        //   ★ **英数字と `.` `-` `_` 以外を落とす** (⚠️ JSON を壊す文字を通さない)。
        Some(id) => {
            let safe: String = id
                .chars()
                .filter(|c| c.is_ascii_alphanumeric() || matches!(c, '.' | '-' | '_'))
                .collect();
            format!(r#","keyboard_layout":"{}""#, safe)
        }
        None => String::new(),
    }
}

/// `meta` に足す O1 モードの断片 (★ 非 O1 なら空文字列 = 従来と 1 バイトも変わらない)。
///
/// ⚠️★★★ **`g1_mode` の直後・`app_version` の前**に置く (★ キー順を固定する)。
/// ★ 値域は `O1Source` で型に閉じているので、⚠️ 外部由来の文字列が JSON を壊す経路は無い
/// (`g1_mode` が security review MEDIUM で採った作法と同じ)。
fn o1_mode_fragment() -> String {
    let s1 = crate::s1::mode();
    let mut s = mode_meta_fragments(
        crate::o1::mode(),
        crate::o1::install_id().as_deref(),
        s1,
        crate::eh3::mode().zip(crate::eh3::assignment().map(|a| a.trigger)),
    );
    // 手跡の駆動役は macOS だけで起動する（`lib.rs` の `spawn_handmark_driver`）。描かない OS では印を書かない
    if cfg!(target_os = "macos") {
        s.push_str(&handmark_stage_fragment(
            s1,
            crate::handmark_driver::LIVE_MODE,
        ));
    }
    s
}

/// `meta` に足す手跡の描き方の断片（段 1 のときだけ・判断 19）。段 1 でなければ空文字列（従来と同じ）。
/// 段 1 の断片（と、立たないが EH3 の断片）の後に置く。
fn handmark_stage_fragment(
    s1: Option<crate::s1::S1Source>,
    stage: crate::handmark_driver::StageMode,
) -> String {
    match s1 {
        Some(_) => stage.meta_fragment(),
        None => String::new(),
    }
}

/// `o1_mode_fragment` の純関数部分。★ キーの順は `o1_mode` → `o1_install_id` → `s1_mode` → `eh3_*`。
///
/// ★ 段 1 と EH3 は同時に立たない（`s1::resolve`）が、順は両方あっても固定しておく。
fn mode_meta_fragments(
    o1: Option<crate::o1::O1Source>,
    install_id: Option<&str>,
    s1: Option<crate::s1::S1Source>,
    eh3: Option<(crate::eh3::Eh3Source, crate::eh3::TriggerStage)>,
) -> String {
    let mut s = o1_meta_fragment(o1, install_id);
    s.push_str(&s1_meta_fragment(s1));
    s.push_str(&eh3_meta_fragment(eh3));
    s
}

/// `meta` に足す段 1 の断片（★ 段 1 でなければ空文字列 = 従来と 1 バイトも変わらない）。
///
/// ★ `o1_mode` / `o1_install_id` の直後・`eh3_*` の前（段 1 は O1 の上でだけ立つ・`s1::resolve`）。
/// 値域は `S1Source` で閉じているので、外部由来の文字列が JSON を壊す経路は無い。
fn s1_meta_fragment(mode: Option<crate::s1::S1Source>) -> String {
    match mode {
        Some(src) => format!(r#","s1_mode":"{}""#, src.as_str()),
        None => String::new(),
    }
}

/// `meta` に足す EH3 の断片 (★ 非 EH3 なら空文字列 = 従来と 1 バイトも変わらない)。
///
/// ★ **`o1_mode` / `o1_install_id` の直後**に置く（EH3 は O1 の上でだけ立つ・`eh3::resolve`）。
/// ★ `invitation_enabled` は招待用の研究の条件で、`intervention_enabled`（Nudge）とは別に持つ
/// （`.steering/20261011-portrait-eh3-impl/decisions.md` 判断 1 #1 = R-1 (i)。O1 は `session_meta` を
/// 書かないので `meta` に置く・同 判断 3 帰結）。EH3 のときは常に真。
/// ★ `invitation_trigger` は招待の契機の段（`main` | `proto`・`.steering/20261012-eh3-trigger-values/`）。
/// 解析で試作の段の記録と本番の記録を分けるために、印に `trigger=` が無くても常に書く。
/// ⚠️ 値域は `Eh3Source`・`TriggerStage` と定数で閉じているので、外部由来の文字列が JSON を壊す経路は無い。
fn eh3_meta_fragment(mode: Option<(crate::eh3::Eh3Source, crate::eh3::TriggerStage)>) -> String {
    match mode {
        Some((src, stage)) => format!(
            r#","eh3_mode":"{}","invitation_enabled":true,"invitation_trigger":"{}""#,
            src.as_str(),
            stage.as_str()
        ),
        None => String::new(),
    }
}

/// `o1_mode_fragment` の純関数部分 (テストから O1 / 非 O1 を切り替えられるよう分けた)。
///
/// ⚠️★★★ **非 O1 なら空文字列**（★ 通常運用 / G1 の `meta` 行は 1 バイトも変わらない）。
/// ★ `o1_install_id` は **`o1_mode` の直後**・O1 でも**妥当な値のときだけ**出す
/// （⚠️ `[0-9a-f]{16}` に閉じた値なので JSON を壊す経路が無い。妥当でなければ出さない）。
fn o1_meta_fragment(mode: Option<crate::o1::O1Source>, install_id: Option<&str>) -> String {
    match mode {
        Some(src) => {
            let id = install_id
                .filter(|s| crate::o1::is_valid_install_id(s))
                .map(|s| format!(r#","o1_install_id":"{s}""#))
                .unwrap_or_default();
            format!(r#","o1_mode":"{}"{}"#, src.as_str(), id)
        }
        None => String::new(),
    }
}

/// `eh3_day` 行の本文（改行なし）。値域は `eh3::Condition` で閉じている。
fn format_eh3_day_line(timestamp: u64, day: u32, condition: crate::eh3::Condition) -> String {
    format!(
        r#"{{"type":"eh3_day","t":{},"day":{},"condition":"{}"}}"#,
        timestamp,
        day,
        condition.as_str(),
    )
}

/// `probe_frame` 行の本文（改行なし）。系の設定（seed・起点・調停器の版と定数）だけを持つ。
pub(crate) fn format_probe_frame_line(
    timestamp: u64,
    frame_seed: u64,
    anchor_ms: u64,
    c: &crate::analysis::probe_arbiter::ArbiterConfig,
) -> String {
    let num = |x: f64| serde_json::to_string(&x).unwrap_or_else(|_| "null".to_string());
    let r = &c.random;
    format!(
        concat!(
            r#"{{"type":"probe_frame","t":{},"frame_seed":{},"anchor_ms":{},"arbiter_version":"{}","#,
            r#""lambda_per_ms":{},"gap_min_ms":{},"cap_window_ms":{},"cap_count":{},"max_gap_ms":{},"#,
            r#""away_idle_ms":{},"warmup_ms":{},"#,
            r#""strata_enabled":{},"strat_low_op_min_gap_ms":{},"strat_resume_min_gap_ms":{},"#,
            r#""strat_guard_after_any_ms":{},"strat_cap_count":{},"strat_cap_window_ms":{},"#,
            r#""strat_yield_before_random_ms":{},"#,
            r#""no_ask_enabled":{},"no_ask_block_ms":{},"no_ask_fraction":{},"#,
            r#""eod_window_start_min":{},"eod_window_end_min":{},"eod_idle_ms":{},"#,
            r#""eod_yield_before_random_ms":{},"#,
            r#""arms_enabled":{},"arm_p_ask":{},"arm_p_invite":{},"arm_p_none":{},"invite_window_ms":{}}}"#
        ),
        timestamp,
        frame_seed & crate::analysis::probe_arbiter::FRAME_SEED_MAX,
        anchor_ms,
        crate::analysis::probe_arbiter::ARBITER_VERSION,
        num(r.lambda_per_ms),
        r.gap_min_ms,
        r.cap_window_ms,
        r.cap_count,
        r.max_gap_ms,
        r.away_idle_ms,
        r.min_session_elapsed_ms,
        c.strata_enabled,
        c.strat_low_op_min_gap_ms,
        c.strat_resume_min_gap_ms,
        c.strat_guard_after_any_ms,
        c.strat_cap_count,
        c.strat_cap_window_ms,
        c.strat_yield_before_random_ms,
        c.no_ask_enabled,
        c.no_ask_block_ms,
        num(c.no_ask_fraction),
        c.eod_window_start_min,
        c.eod_window_end_min,
        c.eod_idle_ms,
        c.eod_yield_before_random_ms,
        c.arms_enabled,
        num(c.arm_p_ask),
        num(c.arm_p_invite),
        num(c.arm_p_none),
        c.invite_window_ms,
    )
}

/// `probe_suppressed` 行の本文（改行なし）。時刻と固定の層・理由だけ。
fn format_probe_suppressed_line(
    timestamp: u64,
    candidate_ts: u64,
    stratum: ProbeStratum,
    reason: crate::analysis::probe_arbiter::SuppressReason,
) -> String {
    format!(
        r#"{{"type":"probe_suppressed","t":{},"candidate_ts":{},"stratum":"{}","reason":"{}"}}"#,
        timestamp,
        candidate_ts,
        stratum.as_str(),
        reason.as_str()
    )
}

/// `probe_arm` 行の中身（ADR-060 D2）。
#[derive(Debug, Clone, PartialEq)]
pub struct ProbeArmRow {
    pub timestamp: u64,
    pub scheduled_ts: u64,
    pub stratum: ProbeStratum,
    pub arm: crate::analysis::probe_arbiter::Arm,
    pub p_ask: f64,
    pub p_invite: f64,
    pub p_none: f64,
    /// (a) 問う のカードの `probe_id`（他の腕は `None`）。
    pub probe_id: Option<String>,
    pub since_press_ms: Option<u64>,
    pub since_focus_ms: Option<u64>,
}

/// `probe_arm` 行の本文（改行なし）。
fn format_probe_arm_line(r: &ProbeArmRow) -> String {
    let num = |x: f64| serde_json::to_string(&x).unwrap_or_else(|_| "null".to_string());
    let opt = |v: Option<u64>| v.map_or_else(|| "null".to_string(), |x| x.to_string());
    let id = r.probe_id.as_ref().map_or_else(
        || "null".to_string(),
        |s| serde_json::to_string(s).unwrap_or_else(|_| "null".to_string()),
    );
    format!(
        concat!(
            r#"{{"type":"probe_arm","t":{},"scheduled_ts":{},"stratum":"{}","arm":"{}","#,
            r#""p_ask":{},"p_invite":{},"p_none":{},"probe_id":{},"#,
            r#""since_press_ms":{},"since_focus_ms":{}}}"#
        ),
        r.timestamp,
        r.scheduled_ts,
        r.stratum.as_str(),
        r.arm.as_str(),
        num(r.p_ask),
        num(r.p_invite),
        num(r.p_none),
        id,
        opt(r.since_press_ms),
        opt(r.since_focus_ms),
    )
}

/// `probe_invite` 行の本文（改行なし）。
fn format_probe_invite_line(
    timestamp: u64,
    on: bool,
    scheduled_ts: u64,
    by: crate::s1_driver::InviteBy,
) -> String {
    format!(
        r#"{{"type":"probe_invite","t":{},"on":{},"scheduled_ts":{},"by":"{}"}}"#,
        timestamp,
        on,
        scheduled_ts,
        by.as_str()
    )
}

/// `shiori_memo` 行の本文（改行なし）。数と固定の文字列だけ（メモの文字の欄は無い）。
fn format_shiori_memo_line(r: &crate::s1_memo::MemoRow) -> String {
    format!(
        r#"{{"type":"shiori_memo","t":{},"open_ts":{},"closed_by":"{}"}}"#,
        r.t,
        r.open_ts,
        r.closed_by.as_str()
    )
}

/// `shiori` 行の本文（改行なし・ADR-059）。
fn format_shiori_line(timestamp: u64, on: bool, by: crate::shiori::ShioriBy) -> String {
    format!(
        r#"{{"type":"shiori","t":{},"on":{},"by":"{}"}}"#,
        timestamp,
        on,
        by.as_str()
    )
}

/// `s1_tab` 行の本文（改行なし・ADR-060 D4・判断 2）。
fn format_s1_tab_line(r: &crate::s1_tab::TabRow) -> String {
    format!(
        r#"{{"type":"s1_tab","t":{},"on":{},"seen":{},"shown_ms":{},"seen_ms":{}}}"#,
        r.t, r.on, r.seen, r.shown_ms, r.seen_ms
    )
}

/// `mirror_trial` 行の本文（改行なし）。★ 値はすべて数・真偽・固定の文字列（外部由来の文字列を入れない）。
fn format_mirror_trial_line(r: &crate::analysis::handmark::mirror::task::TrialRow) -> String {
    let opt = |v: Option<u64>| v.map_or_else(|| "null".to_string(), |x| x.to_string());
    let side = |v: Option<crate::analysis::handmark::mirror::task::Side>| {
        v.map_or_else(|| "null".to_string(), |s| format!("\"{}\"", s.as_str()))
    };
    let correct = r
        .correct
        .map_or_else(|| "null".to_string(), |c| c.to_string());
    format!(
        concat!(
            r#"{{"type":"mirror_trial","t":{},"task_seed":{},"trial":{},"bits":{},"window_ms":{},"#,
            r#""live_side":"{}","chose":{},"correct":{},"rt_ms":{},"skipped":{},"restarts":{},"#,
            r#""trial_t0":{},"source_t0":{}}}"#
        ),
        r.t,
        r.task_seed,
        r.trial,
        r.bits,
        r.window_ms,
        r.live_side.as_str(),
        side(r.chose),
        correct,
        opt(r.rt_ms),
        r.skipped,
        r.restarts,
        opt(r.trial_t0),
        r.source_t0,
    )
}

/// `day_question` 行の本文（改行なし）。回答は 1..5 に閉じ、範囲外は `null` にする。
fn format_day_question_line(r: &DayQuestionRow) -> String {
    let opt = |v: Option<u64>| v.map_or_else(|| "null".to_string(), |x| x.to_string());
    // ★ 答えていない行には回答を書かない（`answered` と食い違う行を作らない）
    let motivation = r
        .motivation
        .filter(|m| r.answered && (1..=5).contains(m))
        .map_or_else(|| "null".to_string(), |m| m.to_string());
    // ★ 2 つ目は、出して、1 つ目に答えた行だけに数を書く
    let return_feel = r
        .return_feel
        .filter(|v| r.answered && r.return_asked && (1..=5).contains(v))
        .map_or_else(|| "null".to_string(), |v| v.to_string());
    // ★ 版は固定の文字列だけを想定するが、念のため英数と `-` 以外を含むなら書かない
    let items_version = if r
        .items_version
        .bytes()
        .all(|b| b.is_ascii_alphanumeric() || b == b'-')
    {
        r.items_version
    } else {
        "invalid"
    };
    format!(
        concat!(
            r#"{{"type":"day_question","t":{},"shown_ts":{},"in_eod_window":{},"target_day":{},"#,
            r#""trigger":"{}","delayed":{},"answered":{},"closed_by":"{}","items_version":"{}","#,
            r#""motivation":{},"return_asked":{},"return_feel":{},"latency_ms":{},"duration_ms":{}}}"#
        ),
        r.timestamp,
        r.shown_ts,
        r.in_eod_window,
        r.target_day,
        r.trigger.as_str(),
        r.delayed,
        r.answered,
        r.closed_by.as_str(),
        items_version,
        motivation,
        r.return_asked,
        return_feel,
        opt(r.latency_ms),
        opt(r.duration_ms),
    )
}

/// `handmark_day` 行の本文（改行なし）。数・真偽・固定の文字列・16 進だけを書く。
fn format_handmark_day_line(r: &HandmarkDayRow) -> String {
    let opt_i = |v: Option<i64>| v.map_or_else(|| "null".to_string(), |x| x.to_string());
    let opt_u = |v: Option<u64>| v.map_or_else(|| "null".to_string(), |x| x.to_string());
    // ★ 固定の語以外は書かない（外部由来の文字列を入れない）
    let assigned = if HANDMARK_ASSIGNED_VALUES.contains(&r.assigned) {
        r.assigned
    } else {
        "unknown"
    };
    let reason_ok =
        |s: &str| !s.is_empty() && s.bytes().all(|b| b.is_ascii_lowercase() || b == b'_');
    // 理由は `CloseReason::as_str` の固定の語だけのはず。外れたら開発中に気づく（本番は null に落とす）。
    debug_assert!(
        r.reason.is_none_or(reason_ok),
        "handmark_day: invalid reason string"
    );
    let reason = r
        .reason
        .filter(|s| reason_ok(s))
        .map_or_else(|| "null".to_string(), |s| format!("\"{s}\""));
    let sha = r
        .table_sha256
        .as_deref()
        .filter(|s| s.len() == 64 && s.bytes().all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f')))
        .map_or_else(|| "null".to_string(), |s| format!("\"{s}\""));
    let seed = r
        .draw_seed
        .map_or_else(|| "null".to_string(), |v| format!("\"{v:016x}\""));
    let toggles = r
        .toggles
        .iter()
        .map(|(t, on)| format!(r#"{{"t":{t},"on":{on}}}"#))
        .collect::<Vec<_>>()
        .join(",");
    // ★ 入力の種類は固定の 2 語だけ（それ以外は書かない）
    let input_toggles = r
        .input_toggles
        .iter()
        .filter(|(_, input, _)| matches!(*input, "cursor" | "click"))
        .map(|(t, input, on)| format!(r#"{{"t":{t},"input":"{input}","on":{on}}}"#))
        .collect::<Vec<_>>()
        .join(",");
    let starts = r
        .stage_starts
        .iter()
        .map(u64::to_string)
        .collect::<Vec<_>>()
        .join(",");
    format!(
        concat!(
            r#"{{"type":"handmark_day","t":{},"day":{},"assigned":"{}","late_start_day":{},"#,
            r#""first_shown_day":{},"shown_ms":{},"visible_ms":{},"reveal_count":{},"toggles":[{}],"#,
            r#""input_toggles":[{}],"stage_starts":[{}],"overflow":{},"table_sha256":{},"draw_seed":{},"reason":{}}}"#
        ),
        r.timestamp,
        r.day,
        assigned,
        opt_i(r.late_start_day),
        opt_i(r.first_shown_day),
        r.shown_ms,
        opt_u(r.visible_ms),
        opt_u(r.reveal_count),
        toggles,
        input_toggles,
        starts,
        r.overflow,
        sha,
        seed,
        reason,
    )
}

/// 検査用: `handmark_day` の行の本文（`handmark_guard` が書く行のキーを見る）。
#[cfg(test)]
pub(crate) fn format_handmark_day_line_for_test(r: &HandmarkDayRow) -> String {
    format_handmark_day_line(r)
}

/// `invitation_present` 行の本文（改行なし）。時刻しか書けない形にしてある（理由・状態・回数を持たない）。
fn format_invitation_present_line(timestamp: u64) -> String {
    format!(r#"{{"type":"invitation_present","t":{}}}"#, timestamp)
}

/// `invitation_condition` 行の本文（改行なし）。契機の種類と値・推定器の版だけを持つ
/// （本文・打鍵・人の設定は持たない）。
fn format_invitation_condition_line(
    timestamp: u64,
    kind: crate::analysis::invitation::TriggerKind,
    session_start_ms: u64,
    hmm_version: &str,
) -> String {
    use crate::analysis::invitation::TriggerKind;
    // 数値は serde_json で書く（有限でない値は `null` になり、NaN の文字列を出さない）
    let num = |x: f64| serde_json::to_string(&x).unwrap_or_else(|_| "null".to_string());
    let extra = match kind {
        TriggerKind::Estimator { p_stuck, hold_ms } => {
            format!(r#","p_stuck":{},"hold_ms":{}"#, num(p_stuck), hold_ms)
        }
        TriggerKind::Rising { delta, window_ms } => {
            format!(r#","delta":{},"window_ms":{}"#, num(delta), window_ms)
        }
        TriggerKind::Random {
            per_active_hour,
            seed,
        } => format!(
            // 設定の seed は 2^53 以下に制限してある(JS で丸められない)。導いた実効 seed は u64 全体なので
            // 文字列で書く。
            r#","per_active_hour":{},"seed":{},"seed_effective":"{}""#,
            num(per_active_hour),
            seed,
            crate::analysis::invitation::effective_seed(seed, session_start_ms)
        ),
        TriggerKind::Off {} => String::new(),
    };
    // hmm_version は定数（semver）。念のため JSON 文字列として書く
    let hmm = serde_json::to_string(hmm_version).unwrap_or_else(|_| "null".to_string());
    format!(
        r#"{{"type":"invitation_condition","t":{},"condition":"{}"{},"hmm_version":{}}}"#,
        timestamp,
        kind.condition_name(),
        extra,
        hmm,
    )
}

/// `meta`(session_start) 行を書く。★ **新しいファイルを開くたびに必ず呼ぶ**
/// (起動時 / `LogEntry::Rotate` 時)。
///
/// - `hmm_version` は `engine.rs` の定数。`gse-replay` がゴールデンスナップショットと
///   突き合わせる際に同一バージョンであることを検証する。
/// - `g1_mode` は G1 実施時のみ `Some(..)`。⚠️ ★ **`&str` ではなく `G1Source` を受ける。**
///   手書き JSON なのでエスケープが無く、将来ここへ参加者 ID のような外部由来の文字列が
///   渡ると **NDJSON の 1 行が黙って壊れ**、解析側 (`validate_blocks.py` / `anonymize`) が
///   誤読する。★ 値域を型で閉じてその経路を作らせない (security review MEDIUM)。
///   ⚠️ ★ **`None` のときは `g1_mode` キーを出さない** (`skip_serializing_if` 相当を手書きで担保)。
///   ★ キーの順序を含めて既存キーの並びを変えないこと。
/// - `app_version` / `capabilities` は **2026-08-19 に ADR-013 D1 で追加**した。
///   ⚠️★★ **上の「従来と 1 バイトも変わらない」という記述はこの追加で成り立たなくなったので消した。**
///   ★ 代わりに確かめた事実 (2026-08-19 実測):
///   ゴールデン (`tests/snapshots/*.json`) は `FeatSnapshot` の配列で **`meta` を含まない**、
///   読み手 (`anonymize.rs:111` / `validate_blocks.py:409`) は **JSON パース**である。
///   → ★ additive なフィールド追加は**どちらも壊さない**。
///
/// ⚠️★★★ **2026-09-12: この doc は `KEYBOARD_LAYOUT_ID` に付いていたのを戻した。**
///   ★ `9eb1384` (2026-08-24) が doc と `write_meta_start` の**間に** static を挿入し、
///   doc が static のものになっていた (⚠️ clippy `doc_list_item_without_indentation` が
///   表面化させた実害)。
fn write_meta_start(
    writer: &mut impl Write,
    session_start: u64,
    g1_mode: Option<crate::g1::G1Source>,
) {
    // ⚠️★★★ **`app_version` と `capabilities` は必ず末尾に足す** (ADR-013 D1)。
    //   既存キーの順序を動かすと、`g1_mode` を足したときに担保した
    //   「G1 でないときの出力は従来と 1 バイトも変わらない」という性質のうち、
    //   ★ **キー順に依存している読み手** (目視 diff / 過去ログとの突き合わせ) が壊れる。
    // ★ なお `anonymize.rs:111` も `validate_blocks.py:409` も **JSON パース**なので、
    //   additive なフィールド追加そのものは安全である (2026-08-19 実測)。
    let app_version = crate::capabilities::app_version();
    let capabilities = crate::capabilities::capabilities_json();
    // ★ O1: セッション開始時に 1 回だけ。⚠️ 未設定なら空文字列で、従来の出力と同一になる。
    let layout = keyboard_layout_fragment();
    // ★ O1: 実施時にしか出ない (⚠️ 通常運用 / G1 の出力は 1 バイトも変わらない・R-1)。
    let o1 = o1_mode_fragment();
    match g1_mode.map(|s| s.as_str()) {
        None => {
            let _ = writeln!(
                writer,
                r#"{{"type":"meta","session_start":{},"hmm_version":"{}"{},"app_version":"{}","capabilities":{}{}}}"#,
                session_start,
                crate::analysis::engine::HMM_VERSION,
                o1,
                app_version,
                capabilities,
                layout,
            );
        }
        Some(source) => {
            let _ = writeln!(
                writer,
                r#"{{"type":"meta","session_start":{},"hmm_version":"{}","g1_mode":"{}"{},"app_version":"{}","capabilities":{}{}}}"#,
                session_start,
                crate::analysis::engine::HMM_VERSION,
                source,
                o1,
                app_version,
                capabilities,
                layout,
            );
        }
    }
}

/// `meta`(session_end) 行を書く。ブロック終了 / ローテート / 終了の 3 経路で使う。
///
/// ⚠️★★★ **`o1::close_orphaned_sessions`（孤児回収）も同じ関数を呼ぶ** (2026-09-03)。
/// ★ 以前は向こうが同じリテラルを**手で 2 回目に書いて**いたので、⚠️ ここだけ形を変えると
/// **両方緑のまま黙って drift** した（★ cross-review MEDIUM）。→ ★ `pub(crate)` にして共有する。
pub(crate) fn write_meta_end(writer: &mut impl Write, session_end: u64) {
    let _ = writeln!(writer, r#"{{"type":"meta","session_end":{}}}"#, session_end);
}

/// NDJSON形式でセッションデータを書き込むロガー。
/// バックグラウンドスレッドでファイルIOを行うため、
/// 送信側 (分析スレッド) は非ブロッキングで送信できる。
pub struct SessionLogger {
    /// 起動時に確定した書込先 (診断用の不変値)。
    /// ⚠️ ★ **ローテート後の「いま書いている先」ではない**。それは `target` を見ること。
    pub log_path: PathBuf,
    /// いま書いている先 + その状態 (ローテートで更新される共有ハンドル)。
    pub target: SharedLogTarget,
    _handle: thread::JoinHandle<()>,
    /// 記録のスレッドのループの周回数（テスト専用。空回りの回帰を数えて捕まえる）。
    #[cfg(test)]
    loop_iters: Arc<AtomicU64>,
}

/// `LogChannel` がまだ `start()` されていないことを表す `LogStatus::Disabled` の理由文字列。
///
/// ⚠️ ★ 「まだ開いていない」を **`Ok` ではなく `Disabled`** で表すのは意図的である。
/// 万一 `start()` が呼ばれないまま UI が状態を読んだら、★ **偽の緑ではなく警告バナー**が出る。
/// (`Dashboard.tsx` は起動時に 1 回だけ読み、以後ポーリングしない = 誤った値は貼り付いたままになる。)
pub const LOGGER_NOT_STARTED: &str = "session logger has not started yet";

/// ★ **NDJSON をまだ作らない**段階のロガーハンドル (channel + 共有ハンドルだけ)。
///
/// ## なぜ 2 段階に分かれているか (2026-08-06・follow-up F-3)
///
/// ⚠️ ★ `tauri-plugin-single-instance` に止められた 2 個目のプロセスは、
/// **止められる前に NDJSON を作ってから死ぬ**。実測で **0 行のファイル**ができた
/// (`.steering/20260805-g1-app-mode-and-log-rotation/decisions.md` R-8 結果 4)。
/// `gse-submit` は最新 1 本を選ぶため、★ 被験者が「提出する」を押すと空の `.age` が出る。
///
/// ★ 原因は **順序**である (一次資料: `tauri` 2.10.2 `src/app.rs`):
/// プラグインの `exit(0)` は `Builder::build()` 末尾の `initialize_plugins` で走り、
/// **ユーザーの `.setup()` クロージャはその後の `App::run()` の中**で呼ばれる。
/// → ★ `new()` を `run()` の先頭で、`start()` を `.setup()` の中で呼べば、
/// **2 個目のプロセスはファイルを作る前に死ぬ**。
///
/// ⚠️ ★ 提出側の緩和 (`packaging::has_any_data_row`) は残す。**置き換えではなく二重化**である
/// (起動直後のクラッシュ・ディスク不足など、二重起動以外の原因でも空ファイルは出るため)。
///
/// ⚠️ ★ **`start()` が返す `SessionLogger` は呼び出し側で即 drop してよい**（`lib.rs` はそうしている）。
/// `JoinHandle` は drop しても join も停止もしないので、consumer スレッドは走り続ける。
/// ★ **将来 `SessionLogger` に `Drop` を実装する場合はこの前提が壊れる**ので、
/// そのときは `lib.rs` の `.setup()` 側で保持するように直すこと（cross-review 2026-08-06）。
///
/// `tx` / `shutdown_rx` / `target` は `start()` の前から配れる。スレッドは
/// `start()` まで走らないので、それまでに送られた行は bounded(512) に溜まり、
/// `start()` 後に順に書かれる (★ 取りこぼさない)。
pub struct LogChannel {
    /// ログ行の送信端。`start()` の前から Clone して配ってよい。
    pub tx: Sender<LogEntry>,
    rx: Receiver<LogEntry>,
    shutdown_tx: Sender<()>,
    /// `LogEntry::End` 処理完了の通知端 (`quit_app` が待つ)。
    pub shutdown_rx: Receiver<()>,
    block_end_tx: Sender<()>,
    /// ★ `LogEntry::BlockEnd` を **書いて flush し終えた** ことの通知端。
    ///
    /// ⚠️★ **なぜ要るか (G1 自動提出)**: ブロック終了の直後に収束器 (`gse-submit --reconcile`)
    /// を起こすが、収束器は「`session_end` を持つファイル」しか触らない。`BlockEnd` は
    /// channel 越しの非同期処理なので、★ **送った直後にはまだ `session_end` が書かれていない**。
    /// そのまま起こすと、そのブロックは毎回 1 周遅れて拾われることになる
    /// (収束型なので損失にはならないが、⚠️ **最後のブロックはプロセスが生き続ける限り
    /// 送られない** — `lib.rs` は `overlay` 窓があるため × で閉じても終了しない)。
    ///
    /// ★ 固定 sleep で待たないのは、`ANALYSIS_IDLE` を入れたときと同じ理由である:
    /// **待つべき時間ではなく、待つべき状態を観測する**。
    pub block_end_rx: Receiver<()>,
    /// いま書いている先 + 状態。`start()` が **同じ Arc を上書き**する
    /// (★ `.manage()` に渡した後から差し替えられるようにするため)。
    pub target: SharedLogTarget,
}

impl Default for LogChannel {
    fn default() -> Self {
        Self::new()
    }
}

impl LogChannel {
    /// channel と共有ハンドルだけを用意する。★ **ファイルは作らない**。
    pub fn new() -> Self {
        let (tx, rx) = bounded::<LogEntry>(512);
        let (shutdown_tx, shutdown_rx) = bounded::<()>(1);
        // ★ 容量 1 + `try_send` にする。⚠️ 誰も待っていないブロック終了で
        //   logger スレッドを**絶対に止めない**ため (ログの遅延は打鍵の取りこぼしになる)。
        let (block_end_tx, block_end_rx) = bounded::<()>(1);
        let target: SharedLogTarget = Arc::new(Mutex::new(LogTarget {
            path: PathBuf::new(),
            status: LogStatus::Disabled {
                error: LOGGER_NOT_STARTED.to_string(),
            },
        }));
        Self {
            tx,
            rx,
            shutdown_tx,
            shutdown_rx,
            block_end_tx,
            block_end_rx,
            target,
        }
    }

    /// 書込先を開き、consumer スレッドを起こす。★ **ここで初めて NDJSON ができる**。
    ///
    /// 書込先は **spawn 前に同期的に確定** する (`open_log_target`)。これにより:
    /// - この時点で書込可否を検証できる (GSE_DATASET 妥当性・macOS Documents 権限) → `LogStatus` を UI へ。
    /// - File::create 失敗でも consumer スレッドが死なず channel が Disconnected にならない (#1 解消)。
    ///
    /// `g1_mode` は G1 実施時のみ `Some(..)`。`meta` 行に刻んで事後検証できるようにする
    /// (⚠️ ★ マーカーが外れると黙って通常モードになるため・D-7)。
    pub fn start(
        self,
        log_path: PathBuf,
        g1_mode: Option<crate::g1::G1Source>,
    ) -> (SessionLogger, LogStatus) {
        let LogChannel {
            tx: _tx,
            rx,
            shutdown_tx,
            shutdown_rx: _shutdown_rx,
            block_end_tx,
            block_end_rx: _block_end_rx,
            target,
        } = self;
        SessionLogger::spawn(log_path, g1_mode, rx, shutdown_tx, block_end_tx, target)
    }
}

impl SessionLogger {
    /// ロガーを開始し、ログエントリ送信用の `Sender`・シャットダウン通知用の `Receiver`・
    /// 書込先の `LogStatus` を返す。`Sender` を Clone して複数スレッドから送信可能。
    /// `shutdown_rx` は `LogEntry::End` 処理完了後に値を受信する。
    ///
    /// ★ `LogChannel::new()` → `start()` を 1 呼び出しにまとめた薄いラッパである
    /// (テストと、2 段階に分ける必要のない呼び出し側のため)。
    /// ⚠️ **`run()` はこれを使わない** — 2 個目のプロセスがファイルを作ってしまうため
    /// (`LogChannel` のコメント参照)。
    pub fn start(
        log_path: PathBuf,
        g1_mode: Option<crate::g1::G1Source>,
    ) -> (Self, Sender<LogEntry>, Receiver<()>, LogStatus) {
        let channel = LogChannel::new();
        let tx = channel.tx.clone();
        let shutdown_rx = channel.shutdown_rx.clone();
        let (logger, status) = channel.start(log_path, g1_mode);
        (logger, tx, shutdown_rx, status)
    }

    fn spawn(
        log_path: PathBuf,
        g1_mode: Option<crate::g1::G1Source>,
        rx: Receiver<LogEntry>,
        shutdown_tx: Sender<()>,
        block_end_tx: Sender<()>,
        target: SharedLogTarget,
    ) -> (Self, LogStatus) {
        // 書込先を spawn 前に同期確定 (primary → temp → sink)。actual_path を log_path に採用する。
        let (boxed, actual_path, status) = open_log_target(&log_path);
        let resolved_path = actual_path.clone();
        // ★ 共有ハンドルを**上書き**する (新しい Arc を作らない)。`.manage()` 済みの
        //   `LogStatusState` が同じ Arc を握っているため。poison しても保守的に上書きする。
        {
            let mut t = target.lock().unwrap_or_else(|p| p.into_inner());
            *t = LogTarget {
                path: actual_path.clone(),
                status: status.clone(),
            };
        }
        let target_for_thread = target.clone();
        #[cfg(test)]
        let loop_iters = Arc::new(AtomicU64::new(0));
        #[cfg(test)]
        let loop_iters_for_thread = loop_iters.clone();

        let handle = thread::spawn(move || {
            let mut writer = BufWriter::new(boxed);

            // セッション開始メタデータ
            let session_start = now_ms();
            write_meta_start(&mut writer, session_start, g1_mode);

            // ★ ブロックを `session_end` で閉じ済みか。`BlockEnd` → `Rotate` → `End` の
            // どの順で来ても **`session_end` を 1 ファイルにつき 1 行だけ**にするための状態。
            let mut block_closed = false;

            // ⚠️★★★ **記録の一時停止状態**（O1 / ADR-014 D7-ii）。
            // ★ **ストリーム内の `RecordingPause` 行だけ**で進める（上のゲートの doc を参照）。
            let mut recording_paused = false;

            tracing::info!("SessionLogger: writing to {:?}", actual_path);

            let mut flush_clock = FlushClock::new(FLUSH_INTERVAL, Instant::now());
            let mut dirty = false;

            loop {
                #[cfg(test)]
                loop_iters_for_thread.fetch_add(1, Ordering::Relaxed);
                // 5秒間隔でバッファフラッシュ (I/O負荷軽減)。
                // 判断はループの先頭に置く: 一時停止中に行を落とす `continue` の道も通るように。
                if flush_clock.on_tick(Instant::now(), dirty) {
                    let _ = writer.flush();
                    dirty = false;
                }
                match rx.recv_timeout(flush_clock.wait(Instant::now())) {
                    Ok(entry) => {
                        // ⚠️★★★ **一時停止中はここで落とす** (O1 / ADR-014 D7-ii)。
                        //
                        // ★ 被験者への約束は逐語「**すぐ止める**」であり、その実体は
                        //   **ファイルに 1 バイトも書かないこと**である。→ ★ **書き出しの唯一の入口**で
                        //   落とす（⚠️ 19 個の match 腕に条件を散らさない）。
                        // ★ 通すのは `recording_pause`（＝ 再開を記録できなくなる）と
                        //   `meta`（＝ ファイルの整合性）だけ。判断は `recording` の純関数が持つ。
                        // ⚠️ 制御エントリ (`BlockEnd` / `Rotate` / `End`) は `line_type()` が `None` を返し、
                        //   ★ **常に通る**（止めている間もアプリは正しく終了できなければならない）。
                        //
                        // ## ⚠️★★★ なぜグローバル Atomic を読まないのか（★ テストで再現して直した）
                        //
                        // ⚠️ `recording::is_paused()` をここで読むと、**キューに積まれた順序**と
                        //   **フラグが切り替わる時刻**がずれる —— ★ 停止中に積まれた行が、
                        //   ロガーが取り出す前に被験者が再開すると **書かれてしまう**
                        //   (2026-08-23 に `paused_logger_writes_no_data_rows` で実際に再現した)。
                        // → ★ **ストリーム内の `RecordingPause` 行で状態を進める。**
                        //   ⚠️ これなら「積まれた順」と「止まっていた区間」が定義上ずれない。
                        //   ★ グローバル Atomic は UI の稼働中インジケータ専用である。
                        if recording_paused {
                            if let Some(t) = entry.line_type() {
                                if !crate::recording::is_writable_while_paused(t) {
                                    continue;
                                }
                            }
                        }
                        match entry {
                            LogEntry::Key {
                                vk_code,
                                timestamp,
                                is_press,
                            } => {
                                // ⚠️★★★ **書き出し境界で VK をカテゴリへ量子化する** (ADR-014 判断 6)。
                                // `consent.md` の記録項目表は「キーの**種類**」と約束しており、
                                // 生 VK (キー個体) をローカル NDJSON に残すのは文言とずれていた。
                                // 匿名化 (`analysis::anonymize`) は従来 transfer 境界 (`gse-package`)
                                // でのみ効いていたが、ここへ前倒しする。
                                //
                                // **失われないもの**: `is_backspace` / `is_text_producing` は
                                // 14 カテゴリから完全復元できる (`replay.rs` の代表 VK 逆写像)。
                                // 推論は in-memory 経路 (`InputEvent.is_backspace`) なので無影響。
                                let category = KeyCategory::from_vk(vk_code).as_str();
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"key","t":{},"category":"{}","press":{}}}"#,
                                    timestamp, category, is_press,
                                );
                                dirty = true;
                            }
                            LogEntry::Paste {
                                timestamp,
                                external_paste_chars,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_paste_line(timestamp, external_paste_chars),
                                );
                                dirty = true;
                            }
                            LogEntry::Feat {
                                timestamp,
                                f1,
                                f3,
                                f4,
                                f5,
                                f6,
                                p_flow,
                                p_inc,
                                p_stuck,
                                raw_x,
                                raw_y,
                                ewma_x,
                                ewma_y,
                                obs,
                                alpha,
                                keys,
                                bs_keys,
                            } => {
                                // ★ field init shorthand なので、名前が一致しない限りコンパイルが通らない
                                // (13 個の連続する f64 の取り違えを型システムに弾かせる)。
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_feat_line(&FeatLine {
                                        timestamp,
                                        f1,
                                        f3,
                                        f4,
                                        f5,
                                        f6,
                                        p_flow,
                                        p_inc,
                                        p_stuck,
                                        raw_x,
                                        raw_y,
                                        ewma_x,
                                        ewma_y,
                                        obs,
                                        alpha,
                                        keys,
                                        bs_keys,
                                    }),
                                );
                                dirty = true;
                            }
                            LogEntry::ImeState {
                                timestamp,
                                on,
                                active,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"ime_state","t":{},"on":{},"active":{}}}"#,
                                    timestamp, on, active,
                                );
                                dirty = true;
                            }
                            LogEntry::HookHealth {
                                timestamp,
                                alive,
                                starved_ms,
                                rehook,
                                dropped,
                                dropped_delta,
                            } => {
                                // ⚠️★ `dropped` (累積) は**そのまま残す** (非破壊)。`dropped_delta` を
                                //   **末尾に併記**する (ADR-013 D4)。改名は breaking なので採らない。
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"hook_health","t":{},"alive":{},"starved_ms":{},"rehook":{},"dropped":{},"dropped_delta":{}}}"#,
                                    timestamp, alive, starved_ms, rehook, dropped, dropped_delta,
                                );
                                dirty = true;
                            }
                            LogEntry::StarveWindow {
                                timestamp,
                                win_ms,
                                n_lt30,
                                sum_lt30_ms,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"starve_window","t":{},"win_ms":{},"n_lt30":{},"sum_lt30_ms":{}}}"#,
                                    timestamp, win_ms, n_lt30, sum_lt30_ms,
                                );
                                dirty = true;
                            }
                            LogEntry::SessionStart { timestamp } => {
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"session_start","t":{}}}"#,
                                    timestamp,
                                );
                                dirty = true;
                            }
                            LogEntry::UserLabel {
                                timestamp,
                                label,
                                recovered_at,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_user_label_line(timestamp, label, recovered_at),
                                );
                                dirty = true;
                            }
                            LogEntry::ReviewMarker { timestamp } => {
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"review_marker","t":{}}}"#,
                                    timestamp,
                                );
                                dirty = true;
                            }
                            LogEntry::ImeShadow {
                                timestamp,
                                dwell_ms,
                                candidate_nav_count,
                                abandon,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_ime_shadow_line(
                                        timestamp,
                                        dwell_ms,
                                        candidate_nav_count,
                                        abandon
                                    ),
                                );
                                // ★ **書いた後**に数える (研究者向け読み出し用)。
                                //   ⚠️ 一時停止中はここへ到達しない (上の `continue`) ので、
                                //   **止めた区間はカウンタにも残らない**。
                                tally_ime_shadow(abandon);
                                dirty = true;
                            }
                            LogEntry::InterventionDecision {
                                timestamp,
                                action,
                                need_score,
                                opportunity_score,
                                p_stuck,
                                idle_ms,
                                reason,
                                suppressed_by,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_intervention_decision_line(
                                        timestamp,
                                        &action,
                                        need_score,
                                        opportunity_score,
                                        p_stuck,
                                        idle_ms,
                                        &reason,
                                        &suppressed_by
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::InterventionResponse {
                                timestamp,
                                action,
                                reason,
                                elapsed_ms,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_intervention_response_line(
                                        timestamp, &action, reason, elapsed_ms
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::SessionMeta {
                                timestamp,
                                track,
                                task_kind,
                                intervention_enabled,
                                condition,
                                label_pool,
                                head_id,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_session_meta_line(
                                        timestamp,
                                        track,
                                        task_kind,
                                        intervention_enabled,
                                        condition,
                                        label_pool,
                                        head_id
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::ProbeAssignment {
                                probe_id,
                                scheduled_ts,
                                session_elapsed_ms,
                                stratum,
                                debug,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    mark_debug(
                                        format_probe_assignment_line(
                                            &probe_id,
                                            scheduled_ts,
                                            session_elapsed_ms,
                                            stratum
                                        ),
                                        debug
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::ActivityLabel {
                                timestamp,
                                probe_id,
                                category,
                                answered,
                                latency_ms,
                                recall_window_start_ms,
                                recall_window_end_ms,
                                debug,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    mark_debug(
                                        format_activity_label_line(
                                            timestamp,
                                            probe_id.as_deref(),
                                            category,
                                            answered,
                                            latency_ms,
                                            recall_window_start_ms,
                                            recall_window_end_ms
                                        ),
                                        debug
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::ProgressLabel {
                                timestamp,
                                probe_id,
                                progress,
                                latency_ms,
                                recall_window_start_ms,
                                recall_window_end_ms,
                                debug,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    mark_debug(
                                        format_progress_label_line(
                                            timestamp,
                                            probe_id.as_deref(),
                                            progress,
                                            latency_ms,
                                            recall_window_start_ms,
                                            recall_window_end_ms
                                        ),
                                        debug
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::RealtimeLabel {
                                timestamp,
                                probe_id,
                                source,
                                q1_friction,
                                q2_progress,
                                answered,
                                skip_reason,
                                latency_ms,
                                analysis_window_start_ms,
                                analysis_window_end_ms,
                                debug,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    mark_debug(
                                        format_realtime_label_line(
                                            timestamp,
                                            probe_id.as_deref(),
                                            source,
                                            q1_friction,
                                            q2_progress,
                                            answered,
                                            skip_reason,
                                            latency_ms,
                                            analysis_window_start_ms,
                                            analysis_window_end_ms,
                                        ),
                                        debug
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::VignetteResponse {
                                timestamp,
                                vignette_id,
                                expected_quadrant,
                                q1_friction,
                                q2_progress,
                                elapsed_ms,
                                changes,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_vignette_response_line(
                                        timestamp,
                                        &vignette_id,
                                        expected_quadrant,
                                        q1_friction,
                                        q2_progress,
                                        elapsed_ms,
                                        changes
                                    ),
                                );
                                dirty = true;
                            }
                            LogEntry::RecordingPause { timestamp, paused } => {
                                // ★ **書いてから状態を進める。** ⚠️ 先に進めると「止める」の行自身が
                                //   ゲートに落ちて、**止めた事実が記録されない**。
                                recording_paused = paused;
                                // ⚠️★★★ **遷移の時刻と向きだけ**。理由も回数も書かない
                                //   (`LogEntry::RecordingPause` の doc)。
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"recording_pause","t":{},"paused":{}}}"#,
                                    timestamp, paused,
                                );
                                // ★ **すぐ flush する。** ⚠️ 5 秒バッファのままだと、
                                //   「止めた」直後にアプリが落ちたときに**止めた事実が消え**、
                                //   その先の空白が「信号が無かった」と読まれる。
                                let _ = writer.flush();
                                flush_clock.reset(Instant::now());
                                dirty = false;
                            }
                            LogEntry::FocusTransition { timestamp } => {
                                // ⚠️★★★ **時刻しか書けない形**にしてある (variant にそれしか無い)。
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"focus_transition","t":{}}}"#,
                                    timestamp,
                                );
                                dirty = true;
                            }
                            LogEntry::PointerBin {
                                timestamp,
                                moved,
                                buttons,
                                wheel,
                            } => {
                                // ★ 量子化スカラだけ。⚠️ 座標・向き・速度は型として存在しない。
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"pointer_bin","t":{},"moved":{},"buttons":{},"wheel":{}}}"#,
                                    timestamp, moved, buttons, wheel,
                                );
                                dirty = true;
                            }
                            LogEntry::SecureInput { timestamp, on } => {
                                let _ = writeln!(
                                    writer,
                                    r#"{{"type":"secure_input","t":{},"on":{}}}"#,
                                    timestamp, on,
                                );
                                dirty = true;
                            }
                            LogEntry::Eh3Day {
                                timestamp,
                                day,
                                condition,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_eh3_day_line(timestamp, day, condition)
                                );
                                dirty = true;
                            }
                            LogEntry::InvitationPresent { timestamp } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_invitation_present_line(timestamp)
                                );
                                dirty = true;
                            }
                            LogEntry::InvitationCondition {
                                timestamp,
                                kind,
                                session_start_ms,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_invitation_condition_line(
                                        timestamp,
                                        kind,
                                        session_start_ms,
                                        crate::analysis::engine::HMM_VERSION
                                    )
                                );
                                dirty = true;
                            }
                            LogEntry::ProbeFrame {
                                timestamp,
                                frame_seed,
                                anchor_ms,
                                config,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_probe_frame_line(
                                        timestamp, frame_seed, anchor_ms, &config
                                    )
                                );
                                dirty = true;
                            }
                            LogEntry::ProbeSuppressed {
                                timestamp,
                                candidate_ts,
                                stratum,
                                reason,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_probe_suppressed_line(
                                        timestamp,
                                        candidate_ts,
                                        stratum,
                                        reason
                                    )
                                );
                                dirty = true;
                            }
                            LogEntry::DayQuestion(row) => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    mark_debug(format_day_question_line(&row), row.debug)
                                );
                                dirty = true;
                            }
                            LogEntry::HandmarkDay(row) => {
                                let _ = writeln!(writer, "{}", format_handmark_day_line(&row));
                                dirty = true;
                            }
                            LogEntry::ProbeArm(row) => {
                                let _ = writeln!(writer, "{}", format_probe_arm_line(&row));
                                dirty = true;
                            }
                            LogEntry::ProbeInvite {
                                timestamp,
                                on,
                                scheduled_ts,
                                by,
                            } => {
                                let _ = writeln!(
                                    writer,
                                    "{}",
                                    format_probe_invite_line(timestamp, on, scheduled_ts, by)
                                );
                                dirty = true;
                            }
                            LogEntry::Shiori { timestamp, on, by } => {
                                let _ =
                                    writeln!(writer, "{}", format_shiori_line(timestamp, on, by));
                                dirty = true;
                            }
                            LogEntry::ShioriMemo(r) => {
                                let _ = writeln!(writer, "{}", format_shiori_memo_line(&r));
                                dirty = true;
                            }
                            LogEntry::S1Tab(r) => {
                                let _ = writeln!(writer, "{}", format_s1_tab_line(&r));
                                dirty = true;
                            }
                            LogEntry::MirrorTrial(r) => {
                                let _ = writeln!(writer, "{}", format_mirror_trial_line(&r));
                                dirty = true;
                            }
                            LogEntry::BlockEnd => {
                                // ★ 閉じるだけ。次のファイルは開かない (11 本目の空ファイル対策)。
                                if !block_closed {
                                    write_meta_end(&mut writer, now_ms());
                                    block_closed = true;
                                }
                                let _ = writer.flush();
                                flush_clock.reset(Instant::now());
                                dirty = false;
                                // ★ **flush の後**に知らせる。⚠️ 先に知らせると、収束器が
                                //   `session_end` の無いファイルを見て「まだ閉じていない」と
                                //   判断してしまう (待った意味が消える)。
                                //   `try_send` なので誰も待っていなくてもここで止まらない。
                                let _ = block_end_tx.try_send(());
                            }
                            LogEntry::Rotate { new_path } => {
                                // ⚠️★ **一意化を先に行う。** 呼び出し側 (UI スレッド) の exists 判定と
                                // 実作成の間には窓があり、ファイル名は秒粒度なので同じパスが来うる。
                                // ★ ここで先に別名へ振ることで、下の「同一パス」判定に落ちる
                                // = **2 つの論理ブロックが 1 ファイルに黙って混ざる**経路を消す
                                // (cross-review: Codex 指摘)。logger スレッドは単一なので窓が閉じる。
                                let new_path = unique_path_from(new_path);

                                // ⚠️★ **ここに「同一パスなら skip」のガードは置かない。**
                                // 上の一意化が先に走るので、書きかけのファイルは必ず存在する
                                // → `unique_path_from` が別名を返す → 同一パスには**なりえない**。
                                // ★ 実際、ガードを書いて**わざと壊しても赤にならなかった**（到達不能）。
                                // 発火しない検査を残すと「守られているつもり」を作るので置かない。
                                // 唯一同一パスになりうるのは現ファイルがディスク上に無いとき
                                // （外部削除 / LogStatus::Disabled の sink）で、その場合は開き直すほうが正しい。
                                if !block_closed {
                                    write_meta_end(&mut writer, now_ms());
                                }
                                let _ = writer.flush();

                                // ⚠️★★★ **生存カウンタを 0 に戻す** (2026-09-11・review HIGH)。
                                //   ★ 読み出し (`lib.rs::get_ime_shadow_debug`) は `log_path` と
                                //   件数を**並べて**出すので、戻さないと
                                //   「このファイルに N 件」と読めるのに**別のファイルの件数**を出す。
                                //   ⚠️ 本機能が消そうとした「2 本できて取り違える」問題の再生産になる。
                                reset_ime_shadow_tally();

                                // ★ 旧ファイルはここで drop される (writer の差し替えで閉じる)。
                                let (boxed, actual, new_status) = open_log_target(&new_path);
                                writer = BufWriter::new(boxed);

                                // ⚠️ ★ **新ファイルの実時刻**で meta を書く。
                                // anonymize.rs の find_session_start がこの行を `t` の基点にするため、
                                // 前ファイルの値を引き継ぐと匿名化後の時刻が全部ずれる。
                                write_meta_start(&mut writer, now_ms(), g1_mode);
                                let _ = writer.flush();

                                if new_status != LogStatus::Ok {
                                    // ⚠️ ★ ローテート先が書けなかった。UI のバナーへ伝える必要がある
                                    // (起動時 Ok のまま黙って temp に書き続けるのが #1 の再発)。
                                    tracing::error!(
                                        "SessionLogger: rotate to {:?} degraded: {:?}",
                                        new_path,
                                        new_status
                                    );
                                } else {
                                    tracing::info!("SessionLogger: rotated to {:?}", actual);
                                }
                                // ⚠️ poison でも黙って諦めない。他の箇所と同じく into_inner で
                                // データを取り出して更新する (ここだけ握り潰すと、ローテート先が
                                // temp に落ちたことが UI に届かない・cross-review: Codex 指摘)。
                                {
                                    let mut t =
                                        target_for_thread.lock().unwrap_or_else(|e| e.into_inner());
                                    t.path = actual;
                                    t.status = new_status;
                                }

                                block_closed = false;
                                flush_clock.reset(Instant::now());
                                dirty = false;
                            }
                            LogEntry::End => {
                                // ★ 直前に BlockEnd が来ていたら二重に書かない。
                                if !block_closed {
                                    write_meta_end(&mut writer, now_ms());
                                }
                                break;
                            }
                        }
                    }
                    Err(RecvTimeoutError::Timeout) => {
                        // 何もしない。期限の判断は次の周回の先頭 (`flush_clock.on_tick`) で行う
                    }
                    Err(RecvTimeoutError::Disconnected) => break,
                }
            }

            let _ = writer.flush();
            // ファイルを閉じ終えたことを quit_app に通知する
            let _ = shutdown_tx.send(());
            tracing::info!("SessionLogger: session closed");
        });

        let logger = Self {
            // 実際に書いている場所を log_path に採用する (fallback 時は temp パス)。
            log_path: resolved_path,
            target,
            _handle: handle,
            #[cfg(test)]
            loop_iters,
        };

        (logger, status)
    }
}

/// 記録のスレッドが書いた行を書き出す間隔。
const FLUSH_INTERVAL: Duration = Duration::from_secs(5);

/// 記録のスレッドの書き出しの時計。書いた行は最大 `interval` で書き出す。
///
/// 時刻は引数で受ける（テストで眠らずに時刻を進めるため）。
struct FlushClock {
    interval: Duration,
    last: Instant,
}

impl FlushClock {
    fn new(interval: Duration, now: Instant) -> Self {
        Self {
            interval,
            last: now,
        }
    }

    /// 次の期限までの待ち時間。
    fn wait(&self, now: Instant) -> Duration {
        self.interval
            .saturating_sub(now.saturating_duration_since(self.last))
    }

    /// 期限が来ていれば時計を進め、書いた行があれば `true`（＝ いま flush する）を返す。
    ///
    /// 書いた行が無くても期限が来たら時計を進める。進めないと `wait` が 0 のまま戻らず、
    /// 記録のスレッドが `recv_timeout(0)` で回り続ける（2026-10-30 に 1 コアの 93〜98% を実測）。
    fn on_tick(&mut self, now: Instant, dirty: bool) -> bool {
        if now.saturating_duration_since(self.last) < self.interval {
            return false;
        }
        self.last = now;
        dirty
    }

    /// 期限を待たずに flush したときに時計を合わせる。
    fn reset(&mut self, now: Instant) {
        self.last = now;
    }
}

/// UNIX時刻をミリ秒で返す
fn now_ms() -> u64 {
    SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .unwrap_or_default()
        .as_millis() as u64
}

/// 参加者 ID 未設定時の既定値 (従来挙動を不変に保つ)
const DEFAULT_PARTICIPANT_ID: &str = "P000";

/// 参加者 ID として許可する最大長 (ディレクトリ名の暴走防止)
const MAX_PARTICIPANT_ID_LEN: usize = 64;

/// Windows の予約デバイス名 (大文字小文字無視で比較)。allowlist は通過するが、
/// ディレクトリ名に使うと `create_dir_all` が `ERROR_INVALID_NAME` で失敗し、
/// 原因の分かりにくいセッションログ欠落を招くため拒否する (本機の主ターゲットは Windows 11)。
const WINDOWS_RESERVED_NAMES: &[&str] = &[
    "CON", "PRN", "AUX", "NUL", "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8",
    "COM9", "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
];

/// 参加者 ID が保存先パスの構成要素として安全かを検証する。
///
/// allowlist 方式: ASCII 英数字 + `_` + `-` のみ、長さ 1..=64。
/// これにより `.`(→`..`)・`/`・`\`・`:`・空白・null・改行・`~`・`$` 等を一括拒否し、
/// パストラバーサル / パス注入を構造的に防ぐ。参加者 ID 規約 (`P000`/`P003` 等) は
/// 完全にカバーされる。加えて Windows 予約デバイス名 (`CON`/`NUL` 等) を拒否する。
/// 検証は呼び出し側で trim 済みの値に対して行う。
fn is_valid_participant_id(id: &str) -> bool {
    if id.is_empty() || id.len() > MAX_PARTICIPANT_ID_LEN {
        return false;
    }
    if !id
        .bytes()
        .all(|b| b.is_ascii_alphanumeric() || b == b'_' || b == b'-')
    {
        return false;
    }
    let upper = id.to_ascii_uppercase();
    !WINDOWS_RESERVED_NAMES.contains(&upper.as_str())
}

/// 候補列 (優先順) から最初の妥当な参加者 ID を返す純粋関数。
///
/// env / 永続化値に依存しないため単体テスト可能。各候補は前後空白を trim してから
/// `is_valid_participant_id` で検証し、最初に妥当だったものを返す。妥当な候補が
/// なければ `None` (呼び出し側が自動生成 / 既定値に委ねる)。
fn first_valid_id(candidates: &[Option<&str>]) -> Option<String> {
    for raw in candidates.iter().flatten() {
        let id = raw.trim();
        if is_valid_participant_id(id) {
            return Some(id.to_string());
        }
    }
    None
}

/// 端末ごとに一意な不透明参加者 ID を自動生成する。
///
/// 形式は `P` + 12 桁ランダム hex (48 bit, 例 `Pa3f9c2e1b7d0`)。常に
/// `is_valid_participant_id` を通過し (ASCII 英数字のみ・13 文字)、sync スクリプトの
/// `P*` glob とも互換。値はキーストローク等の本文に一切由来しない (プライバシー境界:
/// data-privacy Skill — 自動付与 ID は不透明で被験者本人も内容を推定できない)。
fn generate_participant_id() -> String {
    // 48 bit (= 12 hex 桁) を thread_rng (CSPRNG) から引く。誕生日衝突は端末数 N に対し
    // 約 N²/2⁴⁹ で、研究運用の N (≤ 数百規模) では実用上無視できる (桁を変える際の判断材料)。
    let bits: u64 = rand::thread_rng().gen::<u64>() & 0x0000_FFFF_FFFF_FFFF;
    format!("P{bits:012x}")
}

/// 自動生成した参加者 ID を永続化するファイルのパス `~/.gse/participant_id`。
///
/// 基点は `USERPROFILE` → `HOME` の順 (`fallback_log_dir` と同流儀)。どちらも未設定で
/// home が解決できなければ `None` を返す (永続化不能 → 呼び出し側が `P000` fallback)。
fn participant_id_store_path() -> Option<PathBuf> {
    let base = std::env::var("USERPROFILE")
        .or_else(|_| std::env::var("HOME"))
        .ok()?;
    Some(PathBuf::from(base).join(".gse").join("participant_id"))
}

/// 指定パスから参加者 ID を読み出す純粋ヘルパー (I/O は `path` に対してのみ・env 非依存)。
///
/// ファイルが無い / 読めない / 値が不正なら `None`。値は trim してから
/// `is_valid_participant_id` で検証する (破損・手編集による不正値 = path injection を防ぐ)。
/// env / home に依存しないため一時ファイルで単体テスト可能。
fn load_id_from(path: &Path) -> Option<String> {
    let raw = fs::read_to_string(path).ok()?;
    let id = raw.trim();
    if is_valid_participant_id(id) {
        Some(id.to_string())
    } else {
        if !id.is_empty() {
            tracing::warn!("persisted participant id rejected (invalid format); will regenerate");
        }
        None
    }
}

/// 参加者 ID を指定パスへ **アトミックに** 書く純粋ヘルパー (env 非依存・テスト可能)。
///
/// 同一ディレクトリの一時ファイルへ書いてから `fs::rename` で差し替える。これにより
/// 途中クラッシュ / 同時起動で `path` 自身が空 / 部分書き込みになることを防ぎ、次回の
/// `load_id_from` が「空 → 再生成」に倒れて端末 ID が変わる事故を回避する
/// (D4「再起動でも ID 不変」を守る)。親ディレクトリが無ければ作成する。
fn persist_id_to(path: &Path, id: &str) -> std::io::Result<()> {
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent)?;
    }
    // 一時名に pid を含め、並行起動どうしの一時ファイル衝突を避ける。
    // 同一ボリューム内 rename のため `fs::rename` はアトミック (Windows/Unix とも既存を置換)。
    let tmp = path.with_file_name(format!("participant_id.tmp.{}", std::process::id()));
    fs::write(&tmp, id)?;
    fs::rename(&tmp, path).inspect_err(|_| {
        // rename 失敗時は一時ファイルを残さない (掃除はベストエフォート)。
        let _ = fs::remove_file(&tmp);
    })
}

/// 永続化済みの参加者 ID を読み出す。home (`USERPROFILE`/`HOME`) 不明なら `None`。
fn load_persisted_id() -> Option<String> {
    load_id_from(&participant_id_store_path()?)
}

/// 自動生成した参加者 ID を `~/.gse/participant_id` に永続化する。
///
/// home 不明 / 書込失敗は `Err` を返し、呼び出し側が `P000` fallback に倒す。`anyhow` は
/// 本 crate (lib) の依存ではないため (replay.rs と同方針)、std の `io::Result` で伝播する。
fn persist_id(id: &str) -> std::io::Result<()> {
    let path = participant_id_store_path().ok_or_else(|| {
        std::io::Error::new(
            std::io::ErrorKind::NotFound,
            "no home directory (USERPROFILE/HOME) to persist participant id",
        )
    })?;
    persist_id_to(&path, id)
}

/// `resolve_with_store` の判定結果。
///
/// `Existing` = 永続化値 / env 由来で **再永続化しない** (D4 ③: env は永続化しない)。
/// `Generated` = 新規生成のため呼び出し側が永続化を試みる。両者を型で区別することで
/// 「env を誤って永続ストアに書く」事故を構造的に防ぐ。
#[derive(Debug, PartialEq, Eq)]
enum Resolution {
    Existing(String),
    Generated(String),
}

/// 参加者 ID の解決順を表す純粋関数 (I/O 非依存・テスト可能)。
///
/// 優先順 (D4): 永続化値 → `GSE_PARTICIPANT_ID` → `GSE_PID` → 自動生成。
/// 永続化値 / env のいずれかが妥当ならそれを `Existing` で返す (再永続化しない)。
/// すべて未設定 / 不正なら `generated` を `Generated` で返す (呼び出し側が永続化)。
fn resolve_with_store(
    persisted: Option<&str>,
    env_primary: Option<&str>,
    env_secondary: Option<&str>,
    generated: &str,
) -> Resolution {
    match first_valid_id(&[persisted, env_primary, env_secondary]) {
        Some(id) => Resolution::Existing(id),
        None => Resolution::Generated(generated.to_string()),
    }
}

/// 参加者 ID を解決する (D4: 完全自動生成 + ローカル永続化)。
///
/// ## 解決順
/// 1. 永続化値 `~/.gse/participant_id` (妥当な場合) — 端末ごとに安定し再起動でも不変
/// 2. `GSE_PARTICIPANT_ID` (研究者の明示上書き、永続化はしない)
/// 3. `GSE_PID` (既存 sync スクリプト `metrics/$PID/` と共有、永続化はしない)
/// 4. 自動生成 `P`+12桁hex → `~/.gse/participant_id` に永続化 (env 未設定でも P000 衝突しない)
/// 5. 生成値の書込失敗時のみ `P000` (永続化不能時の安定 fallback)
///
/// env 由来の値は永続ストアに書かない (override に徹する)。不正な env 値は
/// `tracing::warn!` で可視化して次候補へフォールバックする (生値はログに出さない)。
/// リセットは `~/.gse/participant_id` を削除すると次回起動で再生成される。
fn resolve_participant_id() -> String {
    let persisted = load_persisted_id();
    let env_primary = std::env::var("GSE_PARTICIPANT_ID").ok();
    let env_secondary = std::env::var("GSE_PID").ok();

    // warn 出力と実際の採用 (first_valid_id) は同一述語 `is_valid_participant_id` に
    // 依存する。判定基準を変えるときは両者がズレないよう同関数のみを変更すること。
    for (key, val) in [
        ("GSE_PARTICIPANT_ID", &env_primary),
        ("GSE_PID", &env_secondary),
    ] {
        if let Some(raw) = val {
            if !is_valid_participant_id(raw.trim()) {
                tracing::warn!(
                    env_key = key,
                    "participant id from env rejected (must be [A-Za-z0-9_-], 1..=64 chars); falling back"
                );
            }
        }
    }

    let generated = generate_participant_id();
    match resolve_with_store(
        persisted.as_deref(),
        env_primary.as_deref(),
        env_secondary.as_deref(),
        &generated,
    ) {
        Resolution::Existing(id) => id,
        Resolution::Generated(id) => match persist_id(&id) {
            Ok(()) => {
                tracing::info!(
                    participant_id = %id,
                    "generated and persisted new participant id (~/.gse/participant_id)"
                );
                id
            }
            Err(e) => {
                tracing::warn!(
                    error = %e,
                    "failed to persist generated participant id; using P000 fallback"
                );
                DEFAULT_PARTICIPANT_ID.to_string()
            }
        },
    }
}

/// セッションログの保存先パスを決定する。
///
/// ## 優先順位 (2 段、明示的制御)
/// 1. 環境変数 `GSE_DATASET` が設定されていれば `$GSE_DATASET/raw/<participant_id>/`
/// 2. そうでなければ fallback `~/Documents/GSE-sessions/`
///
/// 参加者 ID は `resolve_participant_id()` が 永続化値 `~/.gse/participant_id` →
/// `GSE_PARTICIPANT_ID` → `GSE_PID` → 自動生成 (`P`+12桁hex, 永続化) → `P000` の順で
/// 解決する。env 未設定でも端末ごとに一意な ID が自動付与・永続化されるため、複数被験者が
/// 各自の端末で操作しても `P000` には衝突しない。fallback 経路 (`~/Documents/GSE-sessions/`)
/// は従来どおり参加者 ID を含まない。
///
/// ## 以前の挙動との差分
/// 旧実装は exe の兄弟を最大 5 階層上まで走査して `gse-dataset/raw/P000/` を
/// 暗黙的に優先していたが、CI・別開発マシン・Tauri bundle 配布先で予期しないパス
/// に書き込むリスクがあったため、20260416 に env + fallback の 2 段に簡素化した。
/// 20260619 に参加者 ID を `P000` 固定から env 可変へ拡張 (Part 1)、さらに完全自動生成 +
/// `~/.gse/participant_id` 永続化へ拡張した (Part 2 / D4。複数参加者のデータ収集対応)。
/// 開発者が `gse-dataset` リポジトリに書きたい場合は shell rc / PowerShell
/// `$PROFILE` で `GSE_DATASET` を明示的に設定する (docs/development-guidelines.md §Session データ管理 参照)。
///
/// ## 可観測性
/// 決定したディレクトリと参加者 ID は `tracing::info!` で常時出力する。どのセッションが
/// どの参加者 ID でどこに書かれたかが運用ログから即確認できる。
pub fn default_log_path() -> PathBuf {
    let (dir, participant_id) = session_log_dir();
    tracing::info!(
        resolved_log_dir = %dir.display(),
        participant_id = %participant_id,
        source = if std::env::var("GSE_DATASET").is_ok() { "GSE_DATASET env" } else { "fallback (Documents/GSE-sessions)" },
        "session log path resolved"
    );

    // ⚠️★★★ 同意文書 §5「クラウド同期フォルダには置きません」の**実装上の担保**（R-10）。
    //   ★ 保存先が確定したこの 1 か所で見る（⚠️ 起動のたびに 1 回だけ）。
    warn_if_cloud_synced(&dir);

    // ⚠️★★★ **既に世界読み取り可になったファイルを締め直す**（自己修復・2026-08-31）。
    //   ★ `redaction::redact_file` の修正は**再発を止めるだけ**で、
    //     ⚠️ 2026-08-30 以前に削除を実行した端末には **0644 のログが残ったまま**になる。
    //   ⚠️★★ **被験者の端末は研究者が触れない** → ★ アプリ自身が直すしかない。
    //   ★ 緩める方向には動かない（0600 のものには触らない）。失敗しても起動は止めない。
    let secured = crate::redaction::secure_existing_files(&dir);
    if secured > 0 {
        tracing::warn!(
            files = secured,
            dir = %dir.display(),
            "tightened permissions on session files that were group/other-readable \
             (self-heal for the pre-2026-08-31 redaction defect)"
        );
    }

    let ts = chrono_like_filename();
    dir.join(session_file_name(crate::o1::is_o1(), &ts))
}

/// セッション NDJSON のファイル名 (純関数)。
///
/// ## ⚠️★★★ O1 だけ接頭辞が変わる
///
/// ★ `reconcile` は「閉じ終わった NDJSON」を**ディスクの状態だけ**から拾う収束器で、
/// G1 のときは `meta` 行の `g1_mode` を根拠に「これは G1 の記録である」と判定している
/// (⚠️ 共有フォルダに Phase1 の較正セッションが同居するため・code-review HIGH)。
/// → ★ **O1 にも同じ強さの根拠が要る。**
///
/// ⚠️ 本来は `g1_mode` と同じく `meta` 行に `o1_mode` を刻むほうが強い (事後検証ができる) が、
/// それは `schema_dto.rs` → `schema/current.json` の変更を伴い、**gse-dataset の parity 更新**が要る。
/// ★ 本タスクは「schema を 1 バイトも変えない」制約下にあるので、**ファイル名で表す**。
/// (→ 研究者へ返す論点として `.steering/00000000-o1-collection-enablement/decisions.md` に記録。)
///
/// ★ **`gse_` 接頭辞は保つ。** ⚠️ 外すと `redaction::is_redactable_session_file` の
/// フィルタから外れ、**被験者の区間指定削除が O1 のファイルに効かなくなる** (削除保証の破れ)。
fn session_file_name(o1_mode: bool, ts: &str) -> String {
    if o1_mode {
        format!("{}{}.ndjson", crate::o1::SESSION_FILE_PREFIX, ts)
    } else {
        format!("gse_{}.ndjson", ts)
    }
}

/// セッションログを置くディレクトリと、決定に使った参加者 ID を返す。
///
/// ⚠️ ★ **ここでは `tracing` に何も出さない**。この関数は `applog` から
/// **subscriber を設置する前**にも呼ばれるため、ここで `info!` しても
/// どこにも出ずに消える (それが「出ている」と誤解される)。
/// 可観測性のためのログは呼び出し側 (`default_log_path`) が持つ。
pub fn session_log_dir() -> (PathBuf, String) {
    let participant_id = resolve_participant_id();
    let dir = log_dir_for(std::env::var("GSE_DATASET").ok(), &participant_id);
    (dir, participant_id)
}

/// 保存先ディレクトリを決める**唯一の式**。★ env を読まないので並列テストで安全。
///
/// ⚠️ ★ `session_log_dir()` (NDJSON) と `app_log_path()` (診断ログ) の**両方がここを通る**。
/// 2 つの場所に同じ分岐を書くと、片方だけ直して静かにフォルダが割れる。
fn log_dir_for(dataset: Option<String>, participant_id: &str) -> PathBuf {
    match dataset {
        Some(d) => PathBuf::from(d).join("raw").join(participant_id),
        None => fallback_log_dir(),
    }
}

/// 診断ログのファイル名。
const APP_LOG_FILE_NAME: &str = "gse-app.log";

/// アプリ本体の診断ログ (`tracing`) を書き出すファイル。
///
/// ★ **セッション NDJSON と同じフォルダ**に置く。理由:
/// 1. 研究者が NDJSON を見に行く場所と同じなので、探す場所が増えない。
///    ⚠️ ★ **被験者向けの `README_先に読む.txt` はこのフォルダに触れていない**
///    (2026-08-08 に `dist-readme-macos.txt` を grep して確認)。
///    → 研究者がログを取り寄せるときは**場所を伝える必要がある**。
/// 2. `quit_app` (アプリ内の終了ボタン) がこのフォルダをファイルマネージャで開く
///    (`lib.rs`)。⚠️ ★ ただし **× で閉じた場合はこの経路を通らない**
///    (`windows-verification.md §4-1`)。
/// 3. ⚠️ 収束器 (`reconcile.rs:189`) は `*.ndjson` しか拾わないので、
///    `.log` を同居させても**提出物には混ざらない** (実装で確認済み)。
///
/// # ⚠️ ★ なぜ `session_log_dir()` をそのまま呼ばないのか
///
/// この関数は **`tracing` の購読者を設置する前**に呼ばれる。`resolve_participant_id()` には
/// 「新しい ID を生成して `~/.gse/participant_id` に永続化し、それを `info!` で記録する」
/// という副作用があり、⚠️ ★ **ここで先に呼ぶとその 1 行がどこにも出ないまま消える**。
/// `GSE_DATASET` が無いとき (= 被験者の実機) は保存先が参加者 ID に依存しないので、
/// ★ **ID を解決しない**。副作用は後続の `default_log_path()` に任せる (そこは購読者の設置後)。
pub fn app_log_path() -> PathBuf {
    let dataset = std::env::var("GSE_DATASET").ok();
    let dir = match dataset {
        // ★ ID を解決しない (上記)。保存先が ID に依存しない経路なので、
        //   副作用 (生成 + 永続化 + その `info!`) を購読者の設置前に先取りしない。
        None => fallback_log_dir(),
        Some(d) => log_dir_for(Some(d), &resolve_participant_id()),
    };
    dir.join(APP_LOG_FILE_NAME)
}

/// 既存ファイルを踏まない次のセッションパスを返す (G1 のローテート用)。
///
/// ⚠️ ★ **`chrono_like_filename()` は秒粒度**である。同じ秒に 2 回ローテートすると
/// `create_file_at` の `truncate(true)` が **前のブロックを丸ごと消す**。
/// ブロック間隔は 5 分なので通常は起きないが、「開始する」を連打すれば起こせる。
/// ★ 静かな全損 (気づけない失敗) になるので、運用の注意ではなく**構造で防ぐ**。
///
/// 衝突時は `gse_YYYYMMDD_HHMMSS_2.ndjson`, `_3` … と後置する。
pub fn next_session_path() -> PathBuf {
    unique_path_from(default_log_path())
}

/// `next_session_path` の本体。★ **base を引数に取る**ので env に依存せず単体テストできる
/// (`default_log_path()` は `GSE_DATASET` / `HOME` を読むため、そのままだと
/// 並列テストで env を触ることになり検証が不安定になる)。
fn unique_path_from(base: PathBuf) -> PathBuf {
    if !base.exists() {
        return base;
    }
    let dir = base.parent().map(|p| p.to_path_buf()).unwrap_or_default();
    let stem = base
        .file_stem()
        .map(|s| s.to_string_lossy().to_string())
        .unwrap_or_else(|| "gse_session".to_string());
    for n in 2..1000u32 {
        let candidate = dir.join(format!("{}_{}.ndjson", stem, n));
        if !candidate.exists() {
            return candidate;
        }
    }
    // ★ 1000 本ぶつかるのは異常事態。pid を混ぜて必ず別名にする (黙って上書きしない)。
    dir.join(format!("{}_{}.ndjson", stem, std::process::id()))
}

/// フォールバック: ~/Documents/GSE-sessions/
fn fallback_log_dir() -> PathBuf {
    let base = std::env::var("USERPROFILE")
        .or_else(|_| std::env::var("HOME"))
        .unwrap_or_else(|_| ".".to_string());
    PathBuf::from(base).join("Documents").join("GSE-sessions")
}

/// ⚠️★★★ **クラウド同期フォルダの名前**（研究者判断 R-10・2026-08-26）。
///
/// ★ 同意文書 §5 は逐語で「⚠️ **クラウド同期フォルダ（OneDrive 等）には置きません**」と
/// 約束しているが、⚠️ **実装上の担保が 1 つも無かった**（security-checker MEDIUM-6）——
/// `fallback_log_dir()` は `Documents` を**文字列で組み立てるだけ**で、
/// ★ Windows の「ドキュメントを OneDrive にリダイレクト」やジャンクションを検査していない。
/// → ⚠️ **O1 は数日〜数週間ぶんの平文 NDJSON が残る**ので、同期対象になると影響が大きい。
/// ⚠️★★★ **実際のパスの形に合わせること。** ★ 2026-08-26 にテストで実際に踏んだ:
/// macOS の iCloud Drive は逐語 `Library/Mobile Documents/com~apple~CloudDocs` であり、
/// ⚠️ **`icloud` という語はパスに 1 度も現れない**。Google Drive も **空白入り**である。
/// → ★ 「それらしい語」ではなく **実在するディレクトリ名**を並べる。
const CLOUD_SYNC_MARKERS: [&str; 7] = [
    "onedrive",
    // ⚠️ macOS の iCloud Drive (★ `icloud` ではない)
    "com~apple~clouddocs",
    "mobile documents",
    "dropbox",
    // ⚠️ 空白入り (★ `googledrive` では当たらない)
    "google drive",
    "box sync",
    "creative cloud files",
];

/// ★ 解決済みの保存先が**クラウド同期の下にあるか**（純関数）。
///
/// ⚠️ ★ 判定は**小文字化した実パスの部分一致**である。★ 完全ではないが、
/// **無検査よりはるかに良く、誤検知しても失うのは警告 1 行だけ**である
/// （⚠️ 記録は止めない —— 止めると「気づいたら何も取れていない」を作る）。
pub fn looks_cloud_synced(path: &Path) -> Option<&'static str> {
    let lower = path.to_string_lossy().to_lowercase();
    CLOUD_SYNC_MARKERS.into_iter().find(|m| lower.contains(m))
}

/// ⚠️★★★ 保存先がクラウド同期の下なら **fail-loud で警告する**（起動時 1 回）。
///
/// ★ **止めない。** ⚠️ 記録を止めると「気づいたら何も取れていなかった」になり、
/// ★ ADR-012 D-4 が「被験者側の停止スイッチ」を却下したのと同じ失敗様式に落ちる。
/// → ★ **`tracing::error!` で残し、判断は人に返す**（`g1::other_instance_running` と同じ流儀）。
///
/// ⚠️ **実パスで見る**（`canonicalize`）—— ★ リダイレクトやジャンクションは
/// 組み立てた文字列には現れない。取れなければ元のパスで見る（★ 検査できないことを
/// 理由に「安全」と言わない）。
pub fn warn_if_cloud_synced(dir: &Path) {
    let resolved = std::fs::canonicalize(dir).unwrap_or_else(|_| dir.to_path_buf());
    if let Some(marker) = looks_cloud_synced(&resolved) {
        tracing::error!(
            resolved_log_dir = %resolved.display(),
            marker = marker,
            "SESSION LOGS ARE INSIDE A CLOUD-SYNCED FOLDER.              The consent form promises they are not (O1 keeps weeks of plaintext NDJSON).              Move the folder out of the sync root, or set GSE_DATASET to a local path."
        );
    }
}

/// chrono 非依存のタイムスタンプ文字列生成 (標準ライブラリのみ)
fn chrono_like_filename() -> String {
    // UNIX時刻から YYYYMMDD_HHMMSS を近似生成
    // 完全な精度は不要 (セッション識別に使うだけ)
    let secs = SystemTime::now()
        .duration_since(UNIX_EPOCH)
        .unwrap_or_default()
        .as_secs();

    // 2000-01-01 00:00:00 UTC からの秒数ベースで日時を概算
    // 注: 簡易実装のためタイムゾーンはUTC
    let days_since_epoch = secs / 86400;
    let time_of_day = secs % 86400;
    let h = time_of_day / 3600;
    let m = (time_of_day % 3600) / 60;
    let s = time_of_day % 60;

    // グレゴリオ暦変換 (ユリウス通算日から)
    let jd = days_since_epoch + 2440588; // UNIX epoch = JD 2440588
    let a = jd + 32044;
    let b = (4 * a + 3) / 146097;
    let c = a - (146097 * b) / 4;
    let d = (4 * c + 3) / 1461;
    let e = c - (1461 * d) / 4;
    let m_cal = (5 * e + 2) / 153;
    let day = e - (153 * m_cal + 2) / 5 + 1;
    let month = m_cal + 3 - 12 * (m_cal / 10);
    let year = 100 * b + d - 4800 + m_cal / 10;

    format!("{:04}{:02}{:02}_{:02}{:02}{:02}", year, month, day, h, m, s)
}

#[cfg(test)]
mod tests {
    use super::*;

    // --- O1 の meta 断片 (o1_mode / o1_install_id) ---

    #[test]
    fn o1_meta_fragment_is_empty_outside_o1() {
        // ★ 通常運用 / G1 の meta 行は 1 バイトも変わらない（識別子があっても出さない）。
        assert_eq!(o1_meta_fragment(None, None), "");
        assert_eq!(o1_meta_fragment(None, Some("0123456789abcdef")), "");
    }

    #[test]
    fn o1_meta_fragment_puts_install_id_right_after_o1_mode() {
        let f = o1_meta_fragment(Some(crate::o1::O1Source::Marker), Some("0123456789abcdef"));
        assert_eq!(
            f,
            r#","o1_mode":"marker","o1_install_id":"0123456789abcdef""#
        );
    }

    #[test]
    fn o1_meta_fragment_drops_an_invalid_install_id() {
        // ⚠️ JSON を壊しうる値・桁違いは刻まない（o1_mode だけ残る）。
        for bad in ["", "ZZ", "0123456789abcde\"\"", "0123456789ABCDEF"] {
            let f = o1_meta_fragment(Some(crate::o1::O1Source::Env), Some(bad));
            assert_eq!(f, r#","o1_mode":"env""#, "bad={bad}");
        }
        assert_eq!(
            o1_meta_fragment(Some(crate::o1::O1Source::Env), None),
            r#","o1_mode":"env""#
        );
    }

    /// writer が書く EH3 の 2 行種のキー集合を固定する（content-free・欄を増やすには要件の見直しが要る）。
    #[test]
    fn eh3_lines_are_content_free() {
        use std::collections::BTreeSet;
        let keys = |line: &str| -> BTreeSet<String> {
            let v: serde_json::Value = serde_json::from_str(line).expect("json");
            v.as_object().expect("object").keys().cloned().collect()
        };
        for c in [
            crate::eh3::Condition::Blank,
            crate::eh3::Condition::Decor,
            crate::eh3::Condition::PortraitNone,
            crate::eh3::Condition::PortraitSeed,
        ] {
            let line = format_eh3_day_line(1_700_000_000_000, 15, c);
            assert_eq!(
                keys(&line),
                ["condition", "day", "t", "type"].map(String::from).into(),
                "{line}"
            );
        }
        let line = format_invitation_present_line(1_700_000_000_000);
        assert_eq!(keys(&line), ["t", "type"].map(String::from).into());
    }

    #[test]
    fn invitation_condition_line_carries_only_the_condition() {
        use crate::analysis::invitation::{Trigger, TriggerKind};
        let line = |k: TriggerKind| {
            format_invitation_condition_line(1_700_000_000_000, k, 1_699_999_999_000, "9.9.9")
        };
        let obj = |l: &str| -> serde_json::Map<String, serde_json::Value> {
            serde_json::from_str::<serde_json::Value>(l)
                .unwrap()
                .as_object()
                .unwrap()
                .clone()
        };
        let keys = |m: &serde_json::Map<String, serde_json::Value>| -> Vec<String> {
            let mut k: Vec<String> = m.keys().cloned().collect();
            k.sort();
            k
        };
        let m = obj(&line(Trigger::MAIN.into()));
        assert_eq!(
            keys(&m),
            [
                "condition",
                "hmm_version",
                "hold_ms",
                "p_stuck",
                "t",
                "type"
            ]
        );
        assert_eq!(m["condition"], "estimator");
        assert_eq!(m["type"], "invitation_condition");
        assert_eq!(m["hmm_version"], "9.9.9");
        assert_eq!(m["hold_ms"], 30_000);
        let m = obj(&line(TriggerKind::Rising {
            delta: 0.3,
            window_ms: 10_000,
        }));
        assert_eq!(
            keys(&m),
            [
                "condition",
                "delta",
                "hmm_version",
                "t",
                "type",
                "window_ms"
            ]
        );
        let m = obj(&line(TriggerKind::Random {
            per_active_hour: 6.0,
            seed: 42,
        }));
        assert_eq!(
            keys(&m),
            [
                "condition",
                "hmm_version",
                "per_active_hour",
                "seed",
                "seed_effective",
                "t",
                "type"
            ]
        );
        assert_eq!(m["seed"], 42);
        // 導いた seed は u64 全体なので文字列で書く(JS で丸めない)
        assert_eq!(
            m["seed_effective"],
            crate::analysis::invitation::effective_seed(42, 1_699_999_999_000).to_string()
        );
        let m = obj(&line(TriggerKind::Off {}));
        assert_eq!(keys(&m), ["condition", "hmm_version", "t", "type"]);
        assert_eq!(m["condition"], "none");
    }

    /// ⚠️★★★ 印 `s1.mode` が無い O1 の `meta` の断片は、段 1 を足す前と 1 バイトも変わらない。
    #[test]
    fn o1_meta_unchanged_without_s1_marker() {
        use crate::eh3::{Eh3Source, TriggerStage};
        use crate::o1::O1Source;
        let id = Some("0123456789abcdef");
        // 段 1 を足す前の組み立て（o1 → eh3）と同じ文字列になること
        for o1 in [None, Some(O1Source::Marker), Some(O1Source::Env)] {
            for eh3 in [None, Some((Eh3Source::Marker, TriggerStage::Main))] {
                let before = format!("{}{}", o1_meta_fragment(o1, id), eh3_meta_fragment(eh3));
                assert_eq!(mode_meta_fragments(o1, id, None, eh3), before);
            }
        }
        assert_eq!(s1_meta_fragment(None), "");
    }

    /// 段 1 の断片は `o1_install_id` の直後・`eh3_*` の前に入り、`meta` 行が JSON として読める。
    #[test]
    fn s1_meta_fragment_order() {
        use crate::eh3::{Eh3Source, TriggerStage};
        use crate::o1::O1Source;
        use crate::s1::S1Source;
        assert_eq!(
            mode_meta_fragments(
                Some(O1Source::Marker),
                Some("0123456789abcdef"),
                Some(S1Source::Marker),
                None
            ),
            r#","o1_mode":"marker","o1_install_id":"0123456789abcdef","s1_mode":"marker""#
        );
        // 実際には同時に立たないが、順は固定しておく
        let both = mode_meta_fragments(
            Some(O1Source::Env),
            None,
            Some(S1Source::Env),
            Some((Eh3Source::Env, TriggerStage::Proto)),
        );
        assert!(both.starts_with(r#","o1_mode":"env","s1_mode":"env","eh3_mode""#));
        let line = format!(r#"{{"type":"meta","session_start":1{both}}}"#);
        let v: serde_json::Value = serde_json::from_str(&line).expect("valid json");
        assert_eq!(v["s1_mode"], "env");
    }

    /// 鏡の課題の再生の元の判定（`mirror_task_source::is_s1_meta_line`）が、この書き手の実際の meta 行を
    /// 段 1 だけ通す（判定の側のリテラルが書き手と drift しないための対のテスト・/cross-review の指摘）。
    #[test]
    fn mirror_source_head_check_accepts_only_s1_meta_from_this_writer() {
        use crate::o1::O1Source;
        use crate::s1::S1Source;
        let line = |frag: String| {
            format!(
                r#"{{"type":"meta","session_start":1800000000000,"hmm_version":"{}"{frag},"app_version":"x","capabilities":{{}}}}"#,
                crate::analysis::engine::HMM_VERSION
            )
        };
        for s1 in [S1Source::Marker, S1Source::Env] {
            let frag = mode_meta_fragments(
                Some(O1Source::Marker),
                Some("0123456789abcdef"),
                Some(s1),
                None,
            );
            assert!(crate::mirror_task_source::is_s1_meta_line(&line(frag)));
        }
        let o1_only =
            mode_meta_fragments(Some(O1Source::Marker), Some("0123456789abcdef"), None, None);
        assert!(!crate::mirror_task_source::is_s1_meta_line(&line(o1_only)));
        assert!(!crate::mirror_task_source::is_s1_meta_line(&line(
            String::new()
        )));
    }

    /// 手跡の描き方の断片は段 1 のときだけ出て、`meta` 行が JSON として読める（判断 19）。
    #[test]
    fn handmark_stage_fragment_only_in_s1() {
        use crate::analysis::handmark::mirror::symbol::MirrorParams;
        use crate::handmark_driver::StageMode;
        use crate::s1::S1Source;
        let mirror = StageMode::Mirror(MirrorParams::ALWAYS_ON);
        assert_eq!(handmark_stage_fragment(None, mirror), "");
        let frag = handmark_stage_fragment(Some(S1Source::Marker), mirror);
        let line = format!(
            r#"{{"type":"meta","session_start":1{}{frag}}}"#,
            s1_meta_fragment(Some(S1Source::Marker))
        );
        let v: serde_json::Value = serde_json::from_str(&line).expect("valid json");
        assert_eq!(v["handmark_stage"], "mirror");
        assert_eq!(v["handmark_bits"], 2);
        assert_eq!(v["handmark_window_ms"], 2000);
        let cont = handmark_stage_fragment(Some(S1Source::Env), StageMode::Continuous);
        assert_eq!(cont, r#","handmark_stage":"continuous""#);
    }

    #[test]
    fn eh3_meta_fragment_is_empty_outside_eh3() {
        // ★ 通常運用 / G1 / O1 の meta 行は 1 バイトも変わらない（R-L6）。
        assert_eq!(eh3_meta_fragment(None), "");
    }

    #[test]
    fn eh3_meta_fragment_carries_the_invitation_condition() {
        use crate::eh3::{Eh3Source, TriggerStage};
        assert_eq!(
            eh3_meta_fragment(Some((Eh3Source::Marker, TriggerStage::Main))),
            r#","eh3_mode":"marker","invitation_enabled":true,"invitation_trigger":"main""#
        );
        // ★ 断片を足した meta 行が JSON として読めること（手書き JSON の壊れを検出する）
        let line = format!(
            r#"{{"type":"meta","session_start":1{}{}}}"#,
            o1_meta_fragment(Some(crate::o1::O1Source::Marker), Some("0123456789abcdef")),
            eh3_meta_fragment(Some((Eh3Source::Env, TriggerStage::Proto)))
        );
        let v: serde_json::Value = serde_json::from_str(&line).expect("valid json");
        assert_eq!(v["eh3_mode"], "env");
        assert_eq!(v["invitation_enabled"], true);
        assert_eq!(v["invitation_trigger"], "proto");
    }

    // --- 診断ログ (gse-app.log) の置き場 ---

    /// ★ 診断ログは **セッション NDJSON と同じフォルダ**に置く、が唯一の要件である。
    ///
    /// ⚠️★★★ **同意文書 §5「クラウド同期フォルダには置きません」の実装上の担保** (R-10)。
    ///
    /// ★ O1 は数日〜数週間ぶんの**平文 NDJSON** が残るので、同期対象になると影響が大きい。
    ///
    /// ⚠️★ **ここは `\` で書いてよい**（★ `o1.rs` の階層テストとは事情が違う）——
    /// `looks_cloud_synced` は `to_string_lossy().to_lowercase().contains(..)` の
    /// **文字列包含**であって、⚠️ **パスのコンポーネント演算をしていない**。
    /// → ★ 実際の Windows パスの見た目のまま書くほうが**検査として正しい**。
    /// ⚠️ スラッシュに「直す」と、実環境の形を検査しなくなる。
    #[test]
    fn cloud_synced_paths_are_recognised() {
        use std::path::Path;
        // ⚠️ Windows の「ドキュメントを OneDrive にリダイレクト」の実際の形
        assert_eq!(
            looks_cloud_synced(Path::new(r"C:\Users\x\OneDrive\Documents\GSE-sessions")),
            Some("onedrive")
        );
        // ⚠️★★★ macOS の iCloud Drive —— ★ **逐語で `com~apple~CloudDocs`**。
        //   ⚠️ 「icloud」という語はパスに 1 度も現れない (★ ここを実際に踏んだ)。
        assert_eq!(
            looks_cloud_synced(Path::new(
                "/Users/x/Library/Mobile Documents/com~apple~CloudDocs/GSE-sessions"
            )),
            Some("com~apple~clouddocs")
        );
        // ⚠️ Google Drive は**空白入り** (★ `googledrive` では当たらない)
        assert_eq!(
            looks_cloud_synced(Path::new(r"G:\My Drive\GSE-sessions")),
            None,
            "★ マウントドライブは名前から判別できない (⚠️ 既知の限界)"
        );
        assert_eq!(
            looks_cloud_synced(Path::new("/Users/x/Google Drive/GSE-sessions")),
            Some("google drive")
        );
        assert_eq!(
            looks_cloud_synced(Path::new("/Users/x/Dropbox/GSE-sessions")),
            Some("dropbox")
        );
        // ★ 大文字小文字を問わない
        assert_eq!(
            looks_cloud_synced(Path::new(r"C:\Users\x\onedrive - contoso\GSE-sessions")),
            Some("onedrive")
        );
        // ★ ふつうのローカル保存先は通す (⚠️ 誤検知で毎回警告を出さない)
        assert_eq!(
            looks_cloud_synced(Path::new(r"C:\Users\x\Documents\GSE-sessions")),
            None
        );
        assert_eq!(
            looks_cloud_synced(Path::new("/Users/x/Documents/GSE-sessions")),
            None
        );
    }

    /// ⚠️★★★ O1 (R3-a): **ファイル名だけが O1 の目印である** (schema を変えないため)。
    ///
    /// ★ ここが崩れると 2 つ同時に壊れる:
    /// 1. `reconcile::closed_o1_sessions` が O1 の記録を拾えない (= **提出されない**)
    /// 2. `redaction::is_redactable_session_file` が外れる (= **被験者が消せない**)
    #[test]
    fn o1_sessions_are_named_apart_but_keep_the_gse_prefix() {
        let o1 = session_file_name(true, "00000000_101112");
        let normal = session_file_name(false, "00000000_101112");
        assert_eq!(o1, "gse_o1_00000000_101112.ndjson");
        assert_eq!(normal, "gse_00000000_101112.ndjson");
        assert_ne!(o1, normal);
        // ★ `reconcile` / `redaction` の共通フィルタを通り抜けること
        for name in [o1.as_str(), normal.as_str()] {
            assert!(name.starts_with("gse_"), "{name}");
            assert!(name.ends_with(".ndjson"), "{name}");
            assert!(!name.ends_with(".anon.ndjson"), "{name}");
        }
        // ★ O1 だけが O1 判定を通ること
        assert!(crate::o1::is_o1_session_file_name(&o1));
        assert!(!crate::o1::is_o1_session_file_name(&normal));
    }

    /// ⚠️ ★ `log_dir_for` を 2 か所から呼んでいるので、片方だけ直すと静かにフォルダが割れる。
    /// ここで両分岐を突き合わせておく (env を触らないので並列テストで安全)。
    #[test]
    fn app_log_and_session_log_share_a_directory() {
        // GSE_DATASET 無し (= 被験者の実機): 参加者 ID に依存しない
        assert_eq!(log_dir_for(None, "P007"), fallback_log_dir());
        assert_eq!(log_dir_for(None, "P999"), log_dir_for(None, "P007"));

        // GSE_DATASET 有り (= 開発機): <dataset>/raw/<PID>
        assert_eq!(
            log_dir_for(Some("/tmp/ds".to_string()), "P007"),
            PathBuf::from("/tmp/ds").join("raw").join("P007")
        );
    }

    /// ⚠️ ★ 提出物に混ざらないこと。収束器 (`reconcile.rs`) は `*.ndjson` だけを拾うので、
    /// 診断ログの名前が `.ndjson` で終わってはならない。
    #[test]
    fn app_log_is_not_picked_up_as_a_session_file() {
        assert!(!APP_LOG_FILE_NAME.ends_with(".ndjson"));
        assert!(APP_LOG_FILE_NAME.ends_with(".log"));
    }

    // --- #1 層2: consumer 耐障害化 (open_log_target フォールバック) ---

    #[test]
    fn open_log_target_ok_for_writable_primary() {
        let dir = std::env::temp_dir().join(format!("gse_ok_{}", std::process::id()));
        let primary = dir.join("gse_oktest.ndjson");
        let (_writer, actual, status) = open_log_target(&primary);
        assert_eq!(status, LogStatus::Ok);
        assert_eq!(actual, primary);
        assert!(primary.exists());
        let _ = fs::remove_file(&actual);
        let _ = fs::remove_dir_all(&dir);
    }

    // --- follow-up F-3: LogChannel は start() までファイルを作らない ---

    /// ⚠️★★ **`LogChannel::new()` は NDJSON を作ってはならない。**
    ///
    /// これが F-3 の本体である。single-instance プラグインに止められる 2 個目のプロセスは
    /// `.setup()` に到達せずに `exit(0)` するので、`new()` が作らないかぎり
    /// **空ファイルは残らない** (decisions R-8 結果 4 の退行の恒久修正)。
    #[test]
    fn log_channel_new_does_not_create_file_until_start() {
        let dir = std::env::temp_dir().join(format!("gse_f3_{}", std::process::id()));
        let path = dir.join("gse_f3test.ndjson");
        let _ = fs::remove_file(&path);

        let channel = LogChannel::new();
        assert!(
            !path.exists(),
            "LogChannel::new() must NOT create the NDJSON: {:?}",
            path
        );

        // ★ start() 前の状態は Ok であってはならない (偽の緑を出さない)。
        {
            let t = channel.target.lock().unwrap();
            assert!(
                matches!(&t.status, LogStatus::Disabled { error } if error == LOGGER_NOT_STARTED),
                "before start(), status must be Disabled(not started), got {:?}",
                t.status
            );
        }

        // ★ 共有ハンドルは start() で**同じ Arc のまま**上書きされること
        //   (`.manage()` に渡した後から差し替えるため。ここが崩れると UI が
        //    「まだ開いていない」状態を握り続ける)。
        let shared = channel.target.clone();
        let (logger, status) = channel.start(path.clone(), None);
        assert_eq!(status, LogStatus::Ok);
        assert!(path.exists(), "start() must create the NDJSON: {:?}", path);
        {
            let t = shared.lock().unwrap();
            assert_eq!(t.path, path, "start() must overwrite the SHARED target");
            assert_eq!(t.status, LogStatus::Ok);
        }

        drop(logger);
        let _ = fs::remove_file(&path);
        let _ = fs::remove_dir_all(&dir);
    }

    /// ★ `start()` の前に送った行を取りこぼさない (channel は先に配られている)。
    #[test]
    fn log_channel_buffers_entries_sent_before_start() {
        let dir = std::env::temp_dir().join(format!("gse_f3buf_{}", std::process::id()));
        let path = dir.join("gse_f3buf.ndjson");
        let _ = fs::remove_file(&path);

        let channel = LogChannel::new();
        let tx = channel.tx.clone();
        // ★ スレッドはまだ走っていない。bounded(512) に溜まる。
        tx.try_send(LogEntry::SessionStart {
            timestamp: 1_700_000_000_000,
        })
        .expect("send before start must succeed (channel exists)");

        let shutdown_rx = channel.shutdown_rx.clone();
        let (logger, _status) = channel.start(path.clone(), None);
        tx.try_send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger should finish");

        let body = fs::read_to_string(&path).unwrap();
        assert!(
            body.contains(r#""type":"session_start""#),
            "entry sent before start() must still be written: {}",
            body
        );
        // ⚠️★ **`meta` は必ず 1 行目**でなければならない。start() 前に溜まった行が
        //   先に書かれると `validate_blocks.py` の `g1_mode` 検査 (`§5.4-6`) と
        //   `analyze.py` の meta 読み取りが壊れる。
        let first = body.lines().next().unwrap_or_default();
        assert!(
            first.contains(r#""type":"meta""#),
            "meta must be the FIRST line even when entries were buffered: {}",
            first
        );

        drop(logger);
        let _ = fs::remove_file(&path);
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn open_log_target_falls_back_to_temp_when_primary_unwritable() {
        // primary の祖先を「ファイル」にして create_dir_all を失敗させる
        // (File::create が親ディレクトリを作れない状況を再現)。
        let blocker = std::env::temp_dir().join(format!("gse_blocker_{}.tmp", std::process::id()));
        {
            let mut f = File::create(&blocker).unwrap();
            writeln!(f, "x").unwrap();
        }
        // blocker(ファイル) の配下に dir を掘ろうとするので create_dir_all が失敗する。
        let unique = format!("gse_fbtest_{}.ndjson", std::process::id());
        let primary = blocker.join("sub").join(&unique);

        let (mut writer, actual, status) = open_log_target(&primary);
        // primary は書けず temp へ Fallback する (consumer は死なない = channel 維持)。
        assert!(
            matches!(status, LogStatus::Fallback { .. }),
            "expected Fallback, got {:?}",
            status
        );
        // actual は temp フォールバック先で、実際に書ける。
        assert_eq!(actual, temp_fallback_path(&primary));
        writeln!(writer, "hello").unwrap();
        writer.flush().unwrap();
        assert!(actual.exists(), "fallback file should exist: {:?}", actual);

        // 後始末
        let _ = fs::remove_file(&actual);
        let _ = fs::remove_file(&blocker);
    }

    #[test]
    fn start_falls_back_keeps_channel_alive_and_writes_entries() {
        // #1 層2 回帰: primary が書けなくても (a) channel が Disconnected にならず send が成功し続け
        // (= カードが閉じる)、(b) fallback ファイルに実エントリが書かれること。
        let blocker =
            std::env::temp_dir().join(format!("gse_start_blocker_{}.tmp", std::process::id()));
        {
            let mut f = File::create(&blocker).unwrap();
            writeln!(f, "x").unwrap();
        }
        // blocker(ファイル) 配下を primary にして File::create を失敗させる。
        let primary = blocker
            .join("sub")
            .join(format!("gse_start_fb_{}.ndjson", std::process::id()));

        let (logger, tx, shutdown_rx, status) = SessionLogger::start(primary.clone(), None);
        assert!(
            matches!(status, LogStatus::Fallback { .. }),
            "expected Fallback, got {:?}",
            status
        );
        // channel は生存 → send は成功する (Disconnected にならない = #1 解消)。
        tx.send(LogEntry::SessionStart { timestamp: 4242 })
            .expect("channel must stay connected on fallback");
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        // 実際の書込先 (= fallback) に SessionStart 行が残る。
        let actual = logger.log_path.clone();
        assert_eq!(actual, temp_fallback_path(&primary));
        let contents = fs::read_to_string(&actual).expect("read back fallback log");
        assert!(
            contents.contains(r#"{"type":"session_start","t":4242}"#),
            "fallback file missing entry:\n{contents}"
        );

        let _ = fs::remove_file(&actual);
        let _ = fs::remove_file(&blocker);
    }

    // -----------------------------------------------------------------------
    // G1: ブロックごとのローテート (protocol.md §1 「1 ブロック = NDJSON 1 ファイル」)
    // -----------------------------------------------------------------------

    /// テスト用の一意なログパス (同時実行しても衝突しない)。
    /// `session_end` を数えるときの目印。
    /// ★ テスト間で共有する (リテラルを複製しない)。
    const SESSION_END_NEEDLE: &str = r#""type":"meta","session_end""#;

    fn rot_test_path(tag: &str, n: u32) -> PathBuf {
        std::env::temp_dir().join("GSE-rot-test").join(format!(
            "gse_{}_{}_{}.ndjson",
            tag,
            std::process::id(),
            n
        ))
    }

    /// ⚠️★★★ **ADR-014 判断 6 の核心の回帰**: `key` 行に **生 VK が 1 つも出ない**。
    ///
    /// `consent.md` の記録項目表は「キーの**種類**（文字キー / バックスペース / 空白 / 改行 など）」と
    /// 約束している。量子化は従来 transfer 境界 (`gse-package`) でのみ効いており、
    /// **ローカル NDJSON には生 VK (キー個体) が残っていた**。2026-08-23 に書き出し境界へ前倒しした。
    ///
    /// ★ 併せて **カテゴリの弁別が生きている**ことも見る (全部 `other` に潰れていないか)。
    #[test]
    fn key_line_records_category_and_never_raw_vk() {
        let p = rot_test_path("keycat", 1);
        let (logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);

        tx.send(LogEntry::SessionStart { timestamp: 1000 }).unwrap();
        // 弁別が要る 4 種を送る: 英字 / バックスペース / 文末句読点 / 語内記号。
        for (i, vk) in [0x41u32, 0x08, 0xBE, 0xDB].iter().enumerate() {
            tx.send(LogEntry::Key {
                vk_code: *vk,
                timestamp: 1100 + i as u64,
                is_press: true,
            })
            .unwrap();
        }
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c = fs::read_to_string(&p).unwrap();
        drop(logger);
        let _ = fs::remove_file(&p);

        // ⚠️★★★ 文字列 `contains` ではなく **フィールド集合** で検査する
        //   (cross-review 2026-08-23 の指摘: `!contains("\"vk\"")` は
        //    「他フィールド名が `vk` を部分文字列に持たない」という暗黙の前提に依存する)。
        let mut cats: Vec<String> = Vec::new();
        for line in c.lines().filter(|l| !l.trim().is_empty()) {
            let v: serde_json::Value =
                serde_json::from_str(line).unwrap_or_else(|e| panic!("bad json {line}: {e}"));
            let obj = v.as_object().expect("each line is an object");
            if obj.get("type").and_then(|t| t.as_str()) != Some("key") {
                continue;
            }
            // ⚠️★★★ `key` 行のキー集合は {type, t, category, press} ちょうど。
            let keys: std::collections::BTreeSet<&str> = obj.keys().map(|k| k.as_str()).collect();
            let want: std::collections::BTreeSet<&str> =
                ["type", "t", "category", "press"].into_iter().collect();
            assert_eq!(keys, want, "key line field set changed: {line}");
            cats.push(
                obj["category"]
                    .as_str()
                    .expect("category is a string")
                    .to_string(),
            );
        }

        // ★ 4 種が別々に弁別されている (全部 `other` に潰れていない)。
        assert_eq!(
            cats,
            vec![
                "alphabetic".to_string(),
                "backspace".to_string(),
                "sentence_punctuation".to_string(),
                "punctuation".to_string(),
            ],
            "categories were not discriminated as expected"
        );
    }

    /// ⚠️★★★ `line_type()` が `capabilities::KNOWN_LINE_TYPES` と食い違わないこと。
    ///
    /// ★ 一時停止 (`recording::is_writable_while_paused`) の判断は `line_type()` の
    /// 文字列に乗っているので、⚠️ **綴りがずれると止めたはずの行が黙って書かれる。**
    #[test]
    fn line_type_matches_known_line_types() {
        use std::collections::BTreeSet;
        let known: BTreeSet<&str> = crate::capabilities::KNOWN_LINE_TYPES
            .iter()
            .copied()
            .collect();
        // ★ 代表を 1 つずつ作って `line_type()` を通す (⚠️ 全 variant を列挙する)。
        let entries = sample_entries_for_line_type();
        let mut seen: BTreeSet<&str> = BTreeSet::new();
        for e in &entries {
            if let Some(t) = e.line_type() {
                assert!(known.contains(t), "{t:?} が KNOWN_LINE_TYPES に無い");
                seen.insert(t);
            }
        }
        // ⚠️★★★ **新しい行種を足したら KNOWN にも足す**、を機械的に固定する。
        //   ★ 逆方向 (KNOWN の全部に variant があるか) は `capabilities` 側の
        //   「logger.rs が書く行種リテラルと突き合わせる網羅テスト」が既に見ている。
        assert!(
            seen.contains("recording_pause"),
            "recording_pause が漏れている"
        );
        assert!(seen.contains("key"));
        // ⚠️★★★ ADR-031 D4: 監査 criterion の行種が宣言から漏れていないこと。
        assert!(
            seen.contains("activity_label"),
            "activity_label が漏れている (★ 漏れると capabilities に現れず、             『計器が無い』と『答えなかった』が分離できない)"
        );
    }

    /// ⚠️★★★ **`activity_label` の 1 行に content-free 以外のものが入らない** (ADR-031 D3)。
    ///
    /// ## ⚠️★★★ 2026-09-14: **denylist をやめて allowlist にした** (code-reviewer MEDIUM)
    ///
    /// ★ 旧版は禁止語 8 個 (`reason` / `note` / `text` / …) を当てていたが、
    /// ⚠️ `partner` / `detail` / `memo` のような**新しいフィールドは素通り**した。
    /// ★ プライバシー保証の要 (ADR-031 **D5 保証 1** = 第三者を識別可能にしない) を
    /// 支える検査としては弱すぎる。
    /// → ★ **キー集合の完全一致**にする。⚠️ **1 つでも増えたら赤になる。**
    #[test]
    fn activity_label_line_is_content_free() {
        use std::collections::BTreeSet;
        // ★ 出してよいキーは**これだけ**である。⚠️ 増やすには ADR が要る。
        let allowed: BTreeSet<&str> = [
            "type",
            "t",
            "probe_id",
            "category",
            "answered",
            "latency_ms",
            // ⚠️★★★ **この回答が指している区間**（ADR-031 D6・区間指定削除がこれを見る）。
            //   ★ 数値 2 つだけで、内容は 1 バイトも含まない。
            "recall_window_start_ms",
            "recall_window_end_ms",
        ]
        .into_iter()
        .collect();
        for cat in ActivityCategory::ALL {
            let line = format_activity_label_line(
                1_700_000_000_000,
                Some("p-1"),
                cat,
                true,
                120,
                1_699_999_970_000,
                1_700_000_000_000,
            );
            let v: serde_json::Value =
                serde_json::from_str(&line).expect("activity_label は JSON でなければならない");
            let obj = v.as_object().expect("object");
            let got: BTreeSet<&str> = obj.keys().map(String::as_str).collect();
            assert_eq!(
                got, allowed,
                "★ activity_label のキー集合が変わった (ADR-031 D3 / data-privacy ルール 7)。
                 ⚠️ 自由記述・相手の識別子・アプリ名・URL・理由を持たせてはならない。
                 line = {line}"
            );
            // ★ 6 択の値そのものは出てよい (⚠️ それが唯一の意味情報である)。
            assert_eq!(obj["category"], serde_json::json!(cat.as_str()));
            assert_eq!(obj["t"], serde_json::json!(1_700_000_000_000u64));
        }
        // ⚠️★★★ **自発の記録 (probe_id なし) でもキー集合は変わらない。**
        let line = format_activity_label_line(1, None, ActivityCategory::Away, true, 0, 0, 1);
        let v: serde_json::Value = serde_json::from_str(&line).unwrap();
        let got: BTreeSet<&str> = v.as_object().unwrap().keys().map(String::as_str).collect();
        assert_eq!(
            got, allowed,
            "probe_id が null でもキーは落とさない: {line}"
        );
    }

    /// ⚠️★★★ **release でも「答えていない会話」を書けないこと**（2026-09-14・`/cross-review` MEDIUM）。
    ///
    /// ★ `LogEntry::ActivityLabel` は pub variant なので**直接構築できる**。
    /// ⚠️ `debug_assert!` は release で無効なので、**正規化で守る**。
    #[test]
    fn unanswered_activity_label_is_normalised_even_when_built_directly() {
        // ★ コンストラクタを通さずに「未回答なのに会話」を作る（＝ 攻撃面そのもの）。
        let line = format_activity_label_line(
            10,
            Some("p-1"),
            ActivityCategory::Conversation,
            false, // ⚠️ answered=false
            0,
            1,
            9,
        );
        let v: serde_json::Value = serde_json::from_str(&line).unwrap();
        assert_eq!(
            v["category"],
            serde_json::json!("cannot_answer"),
            "⚠️★★★ 答えていないのに第三者の在席が残った: {line}"
        );
        assert_eq!(v["answered"], serde_json::json!(false));
        // ⚠️★★★ **対照**: `answered=true` なら正規化しない（★ 常に潰す実装ではないこと）。
        let ok_line = format_activity_label_line(
            10,
            Some("p-1"),
            ActivityCategory::Conversation,
            true,
            0,
            1,
            9,
        );
        let v2: serde_json::Value = serde_json::from_str(&ok_line).unwrap();
        assert_eq!(v2["category"], serde_json::json!("conversation"));
    }

    /// ★ `ProbeStratum` / `ActivityCategory` の `as_str` ⇄ `parse` が往復すること。
    ///
    /// ⚠️ 既存 5 enum には往復テストがあるのに、新 enum 2 つだけ無かった
    /// (2026-09-14・code-reviewer MEDIUM)。★ 綴り誤りを誰も止められない状態だった。
    #[test]
    fn probe_stratum_and_activity_category_round_trip() {
        for c in ActivityCategory::ALL {
            assert_eq!(ActivityCategory::parse(c.as_str()), Some(c), "{c:?}");
        }
        assert_eq!(ActivityCategory::parse("bogus"), None);
        assert_eq!(ActivityCategory::parse(""), None);
        // 7 択であることそのものを固定する（増やすには ADR-031 D3 条件 i を改める別 ADR が要る・ADR-055）。
        assert_eq!(ActivityCategory::ALL.len(), 7);
        // 本人の段 1 の 6 択の記録と並べるため、既存の 6 つの綴りは変えない（ADR-055 D4）。
        for (c, s) in [
            (ActivityCategory::Deliberating, "deliberating"),
            (ActivityCategory::Stuck, "stuck"),
            (ActivityCategory::ExternalMaterial, "external_material"),
            (ActivityCategory::Conversation, "conversation"),
            (ActivityCategory::Away, "away"),
            (ActivityCategory::Working, "working"),
            (ActivityCategory::CannotAnswer, "cannot_answer"),
        ] {
            assert_eq!(c.as_str(), s);
        }
        // ⚠️★★★ **`ALL` が全 variant を覆っていること** (2026-09-14・security-checker LOW)。
        //   ★ `exhaustive_marker` は網羅 `match` なので、variant を足すと**コンパイルが落ちる**。
        //   ★ ここで印が 0..7 を過不足なく埋めることを見て、`ALL` 側の抜けも捕まえる。
        let mut marks: Vec<usize> = ActivityCategory::ALL
            .iter()
            .map(|c| c.exhaustive_marker())
            .collect();
        marks.sort_unstable();
        assert_eq!(
            marks,
            (0..7).collect::<Vec<_>>(),
            "ALL が全 variant を覆っていない"
        );

        for st in [
            ProbeStratum::Random,
            ProbeStratum::LowOperationEnd,
            ProbeStratum::Resumption,
        ] {
            assert_eq!(ProbeStratum::parse(st.as_str()), Some(st), "{st:?}");
        }
        assert_eq!(ProbeStratum::parse("p_stuck"), None);
        assert_eq!(ProbeStratum::parse(""), None);
    }

    /// 画面の選択肢（`src/probeTypes.ts` の `ACTIVITY_CHOICES`）が `ActivityCategory::ALL` と
    /// 値と並びで一致すること（ADR-055 D3・/cross-review C2）。
    ///
    /// ずれると画面から送った値が `answer_s1_probe` の `parse` で拒まれ、回答が落ちる（キーで答えると別の選択肢になる）。
    /// 並び（既存 5 つの位置と、回答不能が最後）は研究者が決めた計器の一部なので並びも見る。
    #[test]
    fn frontend_activity_choices_match_all_in_order() {
        let ts = include_str!("../../src/probeTypes.ts");
        let start = ts
            .find("export const ACTIVITY_CHOICES")
            .expect("probeTypes.ts に ACTIVITY_CHOICES が無い");
        let body = &ts[start..];
        let end = body.find("];").expect("ACTIVITY_CHOICES の終わりが無い");
        let values: Vec<&str> = body[..end]
            .split("value: \"")
            .skip(1)
            .filter_map(|rest| rest.split('"').next())
            .collect();
        let expected: Vec<&str> = ActivityCategory::ALL.iter().map(|c| c.as_str()).collect();
        assert_eq!(
            values, expected,
            "画面の選択肢と ActivityCategory::ALL が食い違う"
        );
    }

    #[test]
    fn progress_label_line_has_t_window_and_one_of_four_values() {
        // 段 1 の手応えのカード（2026-11-28 の判断 23）: 時刻キーは t、窓を持ち、値は 4 つのどれか
        for p in ProgressFeel::ALL {
            let line = format_progress_label_line(5000, Some("p-1"), p, 120, 4700, 4990);
            let v: serde_json::Value = serde_json::from_str(&line).expect("json");
            assert_eq!(v["type"], "progress_label");
            assert_eq!(v["t"], 5000);
            assert_eq!(v["probe_id"], "p-1");
            assert_eq!(v["progress"], p.as_str());
            assert_eq!(ProgressFeel::parse(p.as_str()), Some(p));
            assert_eq!(v["recall_window_start_ms"], 4700);
            assert_eq!(v["recall_window_end_ms"], 4990);
            assert!(v.get("ts").is_none(), "ts にすると区間指定削除で消えない");
        }
        assert_eq!(ProgressFeel::parse("stuck"), None);
        // 答えた realtime_label は q が null（答えは対の progress_label）
        let probe = ProbeRef::RandomProbe {
            probe_id: "p-1".to_string(),
        };
        match LogEntry::realtime_label_s1_answered(1, &probe, None, None, 9, 0, 0) {
            LogEntry::RealtimeLabel {
                q1_friction,
                q2_progress,
                answered,
                skip_reason,
                ..
            } => {
                assert!(answered);
                assert!(q1_friction.is_none() && q2_progress.is_none());
                assert_eq!(skip_reason, SkipReason::None);
            }
            other => panic!("{other:?}"),
        }
    }

    /// ⚠️★★★ **未回答は行を書かないのではなく `cannot_answer` で残す** (ADR-031 D7)。
    ///
    /// ★ 書かないと「**問いが出たのに答えなかった**」と「**問いが出なかった**」が
    /// 区別できず、`.idea` §16 が O1 で測れと言っている **回答率 / MNAR** が出せない。
    #[test]
    fn activity_label_skipped_is_recorded_as_cannot_answer() {
        // ★ 門を通した証拠が無いと**コンパイルできない**（ADR-031 / `/cross-review` HIGH-2）。
        let consent = crate::o1::activity_label_allowed(true, true).expect("門を通る");
        let e = LogEntry::activity_label_skipped(&consent, 5, None, 0, 0, 5);
        match &e {
            LogEntry::ActivityLabel {
                category,
                answered,
                probe_id,
                ..
            } => {
                assert_eq!(*category, ActivityCategory::CannotAnswer);
                assert!(!*answered);
                assert!(probe_id.is_none());
            }
            other => panic!("想定外の variant: {other:?}"),
        }
        assert_eq!(e.line_type(), Some("activity_label"));
    }

    /// ★ `probe_assignment` が**層化理由を必ず書く** (ADR-031 D2 / D4)。
    ///
    /// ⚠️★★★ `Option` にしていないので、**キーの不在 = 本フィールドを持たない古いビルド**である。
    #[test]
    fn probe_assignment_line_always_carries_the_stratum() {
        for (st, want) in [
            (ProbeStratum::Random, "random"),
            (ProbeStratum::LowOperationEnd, "low_operation_end"),
            (ProbeStratum::Resumption, "resumption"),
        ] {
            let line = format_probe_assignment_line("p-1", 2000, 1000, st);
            assert!(line.contains(&format!(r#""stratum":"{want}""#)), "{line}");
        }
    }

    /// ⚠️★★★ **一時停止中はデータ行が 1 行も書かれない** (ADR-014 D7-ii)。
    ///
    /// ★ 被験者への約束「すぐ止める」の実体を、**実際に logger を走らせて**固定する。
    /// ⚠️ 通ってよいのは `recording_pause` と `meta` だけである。
    #[test]
    fn paused_logger_writes_no_data_rows() {
        let p = rot_test_path("paused", 1);
        let (logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);

        // ★ 「止める」の遷移行 → その後のデータ行 → 「再開する」→ データ行。
        tx.send(LogEntry::RecordingPause {
            timestamp: 1_700_000_000_000,
            paused: true,
        })
        .unwrap();
        // ⚠️ ここで `recording::set_paused` を呼ばない —— ★ ロガーの判断は
        //   **ストリーム内の `RecordingPause` 行**だけで決まる（グローバル Atomic は UI 用）。
        tx.send(LogEntry::Key {
            vk_code: 0x41,
            timestamp: 1_700_000_000_100,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::SessionStart {
            timestamp: 1_700_000_000_150,
        })
        .unwrap();
        tx.send(LogEntry::RecordingPause {
            timestamp: 1_700_000_000_200,
            paused: false,
        })
        .unwrap();
        tx.send(LogEntry::Key {
            vk_code: 0x42,
            timestamp: 1_700_000_000_300,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c = fs::read_to_string(&p).unwrap();
        drop(logger);
        let _ = fs::remove_file(&p);

        let types: Vec<String> = c
            .lines()
            .filter(|l| !l.trim().is_empty())
            .map(|l| {
                let v: serde_json::Value = serde_json::from_str(l).expect("valid json");
                v["type"].as_str().unwrap().to_string()
            })
            .collect();

        // ⚠️ 停止中に送った `key` / `session_start` が 1 行も無いこと。
        assert_eq!(
            types.iter().filter(|t| *t == "session_start").count(),
            0,
            "一時停止中の session_start が書かれている: {types:?}"
        );
        assert_eq!(
            types.iter().filter(|t| *t == "key").count(),
            1,
            "書かれてよい key は再開後の 1 行だけ: {types:?}"
        );
        // ★ 遷移は 2 行とも残る (⚠️ 「止めた」も「再開した」も記録できなければ意味が無い)。
        assert_eq!(
            types.iter().filter(|t| *t == "recording_pause").count(),
            2,
            "遷移行が欠けている: {types:?}"
        );
    }

    /// ★ `line_type_matches_known_line_types` 用の代表エントリ (全 variant)。
    fn sample_day_question_row() -> DayQuestionRow {
        use crate::analysis::probe_arbiter::{DayClosedBy, DayTrigger};
        DayQuestionRow {
            timestamp: 1_800_000_060_000,
            shown_ts: 1_800_000_000_000,
            in_eod_window: true,
            target_day: 20_833,
            trigger: DayTrigger::EveningIdle,
            delayed: false,
            answered: true,
            closed_by: DayClosedBy::Answer,
            items_version: DAY_QUESTION_ITEMS_VERSION,
            motivation: Some(4),
            return_asked: true,
            return_feel: Some(2),
            latency_ms: Some(2_500),
            duration_ms: Some(1_200),
            debug: false,
        }
    }

    fn sample_handmark_day_row() -> HandmarkDayRow {
        HandmarkDayRow {
            timestamp: 1_800_000_000_000,
            day: 20_411,
            assigned: "on",
            late_start_day: Some(20_410),
            first_shown_day: Some(20_410),
            shown_ms: 3_600_000,
            visible_ms: None,
            reveal_count: Some(3),
            toggles: vec![(1_799_999_000_000, false), (1_799_999_500_000, true)],
            input_toggles: vec![(1_799_999_200_000, "cursor", false)],
            stage_starts: vec![1_799_990_000_000],
            overflow: false,
            table_sha256: Some("ab".repeat(32)),
            draw_seed: Some(0x0123_4567_89ab_cdef),
            reason: None,
        }
    }

    fn sample_probe_arm_row() -> ProbeArmRow {
        ProbeArmRow {
            timestamp: 1_800_000_002_000,
            scheduled_ts: 1_800_000_000_000,
            stratum: ProbeStratum::Random,
            arm: crate::analysis::probe_arbiter::Arm::Ask,
            p_ask: 1.0 / 3.0,
            p_invite: 1.0 / 3.0,
            p_none: 1.0 / 3.0,
            probe_id: Some("p-1".to_string()),
            since_press_ms: Some(1_500),
            since_focus_ms: None,
        }
    }

    /// `probe_arm`・`probe_invite` の書き出しを byte-equal で固定する（★ 時刻・層・腕・確率・経過だけ・ADR-060 D2）。
    #[test]
    fn probe_arm_and_invite_lines_are_fixed_and_valid_json() {
        use crate::analysis::probe_arbiter::Arm;
        use crate::s1_driver::InviteBy;
        let ask = format_probe_arm_line(&sample_probe_arm_row());
        assert_eq!(
            ask,
            concat!(
                r#"{"type":"probe_arm","t":1800000002000,"scheduled_ts":1800000000000,"stratum":"random","#,
                r#""arm":"ask","p_ask":0.3333333333333333,"p_invite":0.3333333333333333,"#,
                r#""p_none":0.3333333333333333,"probe_id":"p-1","since_press_ms":1500,"since_focus_ms":null}"#
            )
        );
        let none = format_probe_arm_line(&ProbeArmRow {
            arm: Arm::None,
            stratum: ProbeStratum::LowOperationEnd,
            probe_id: None,
            since_focus_ms: Some(600_000),
            ..sample_probe_arm_row()
        });
        assert!(none.contains(r#""stratum":"low_operation_end","arm":"none""#));
        assert!(none.contains(r#""probe_id":null"#));
        let open =
            format_probe_invite_line(1_800_000_002_000, true, 1_800_000_000_000, InviteBy::Arm);
        assert_eq!(
            open,
            r#"{"type":"probe_invite","t":1800000002000,"on":true,"scheduled_ts":1800000000000,"by":"arm"}"#
        );
        let close = format_probe_invite_line(
            1_800_000_182_000,
            false,
            1_800_000_000_000,
            InviteBy::Window,
        );
        for (l, n) in [(ask, 11), (none, 11), (open, 5), (close, 5)] {
            let v: serde_json::Value = serde_json::from_str(&l).expect("JSON");
            assert_eq!(v.as_object().map(|o| o.len()), Some(n), "欄が増えた: {l}");
        }
        for by in InviteBy::ALL {
            let l = format_probe_invite_line(1, false, 1, by);
            assert!(serde_json::from_str::<serde_json::Value>(&l).is_ok());
        }
    }

    /// `shiori_memo` の書き出しを byte-equal で固定する（★ 区間と閉じ方だけ・メモの文字の欄は無い・条件 16）。
    #[test]
    fn shiori_memo_line_is_fixed_and_has_no_text_field() {
        use crate::s1_memo::{ClosedBy, MemoRow, WindowClose};
        let l = format_shiori_memo_line(&MemoRow {
            t: 1_800_000_030_000,
            open_ts: 1_800_000_000_000,
            closed_by: ClosedBy::Window(WindowClose::Enter),
        });
        assert_eq!(
            l,
            r#"{"type":"shiori_memo","t":1800000030000,"open_ts":1800000000000,"closed_by":"enter"}"#
        );
        let v: serde_json::Value = serde_json::from_str(&l).expect("JSON");
        let keys: Vec<&str> = v.as_object().unwrap().keys().map(String::as_str).collect();
        assert_eq!(keys.len(), 4, "欄が増えた: {keys:?}");
        for k in ["type", "t", "open_ts", "closed_by"] {
            assert!(keys.contains(&k));
        }
    }

    /// `shiori` の書き出しを byte-equal で固定する（★ 時刻と向きと `by` だけ・ADR-059）。
    #[test]
    fn shiori_line_is_fixed_and_valid_json() {
        use crate::shiori::ShioriBy;
        let on = format_shiori_line(1_800_000_000_000, true, ShioriBy::Person);
        assert_eq!(
            on,
            r#"{"type":"shiori","t":1800000000000,"on":true,"by":"person"}"#
        );
        let off = format_shiori_line(1_800_000_060_000, false, ShioriBy::Quit);
        assert_eq!(
            off,
            r#"{"type":"shiori","t":1800000060000,"on":false,"by":"quit"}"#
        );
        let tab = format_shiori_line(1_800_000_000_500, true, ShioriBy::Tab);
        assert_eq!(
            tab,
            r#"{"type":"shiori","t":1800000000500,"on":true,"by":"tab"}"#
        );
        for l in [on, off, tab] {
            let v: serde_json::Value = serde_json::from_str(&l).expect("JSON");
            assert_eq!(v.as_object().map(|o| o.len()), Some(4), "欄が増えた");
        }
    }

    /// `mirror_trial` の書き出しを byte-equal で固定する（★ 条件・側・正誤・秒数・時刻だけ・本文を持たない）。
    #[test]
    fn mirror_trial_line_is_fixed_and_valid_json() {
        use crate::analysis::handmark::mirror::task::{Side, TrialRow};
        let answered = format_mirror_trial_line(&TrialRow {
            t: 1_800_000_012_345,
            task_seed: 42,
            trial: 2,
            bits: 3,
            window_ms: 500,
            live_side: Side::Right,
            chose: Some(Side::Left),
            correct: Some(false),
            rt_ms: Some(1_234),
            skipped: false,
            restarts: 1,
            trial_t0: Some(1_800_000_000_000),
            source_t0: 1_799_900_000_000,
        });
        assert_eq!(
            answered,
            r#"{"type":"mirror_trial","t":1800000012345,"task_seed":42,"trial":2,"bits":3,"window_ms":500,"live_side":"right","chose":"left","correct":false,"rt_ms":1234,"skipped":false,"restarts":1,"trial_t0":1800000000000,"source_t0":1799900000000}"#
        );
        let skipped = format_mirror_trial_line(&TrialRow {
            t: 1_800_000_090_000,
            task_seed: u64::MAX,
            trial: 5,
            bits: 0,
            window_ms: 2_000,
            live_side: Side::Left,
            chose: None,
            correct: None,
            rt_ms: None,
            skipped: true,
            restarts: 0,
            trial_t0: None,
            source_t0: 1,
        });
        assert_eq!(
            skipped,
            r#"{"type":"mirror_trial","t":1800000090000,"task_seed":18446744073709551615,"trial":5,"bits":0,"window_ms":2000,"live_side":"left","chose":null,"correct":null,"rt_ms":null,"skipped":true,"restarts":0,"trial_t0":null,"source_t0":1}"#
        );
        for l in [answered, skipped] {
            let v: serde_json::Value = serde_json::from_str(&l).expect("JSON");
            assert_eq!(v.as_object().map(|o| o.len()), Some(14), "欄が増えた");
        }
    }

    /// `s1_tab` の書き出しを byte-equal で固定する（★ 時刻・向き・見えていたか・2 つの長さだけ・判断 2）。
    #[test]
    fn s1_tab_line_is_fixed_and_valid_json() {
        use crate::s1_tab::TabRow;
        let on = format_s1_tab_line(&TabRow {
            t: 1_800_000_000_000,
            on: true,
            seen: true,
            shown_ms: 0,
            seen_ms: 0,
        });
        assert_eq!(
            on,
            r#"{"type":"s1_tab","t":1800000000000,"on":true,"seen":true,"shown_ms":0,"seen_ms":0}"#
        );
        let off = format_s1_tab_line(&TabRow {
            t: 1_800_000_180_000,
            on: false,
            seen: false,
            shown_ms: 180_000,
            seen_ms: 42_250,
        });
        assert_eq!(
            off,
            r#"{"type":"s1_tab","t":1800000180000,"on":false,"seen":false,"shown_ms":180000,"seen_ms":42250}"#
        );
        for l in [on, off] {
            let v: serde_json::Value = serde_json::from_str(&l).expect("JSON");
            assert_eq!(v.as_object().map(|o| o.len()), Some(6), "欄が増えた");
        }
    }

    /// `handmark_day` の書き出しを byte-equal で固定する（欄を増やすには要件の見直しが要る。
    /// `input_toggles` は handmark-pr3 の判断 3 で見直し済み）。
    #[test]
    fn handmark_day_line_is_fixed_and_valid_json() {
        let line = format_handmark_day_line(&sample_handmark_day_row());
        assert_eq!(
            line,
            format!(
                concat!(
                    r#"{{"type":"handmark_day","t":1800000000000,"day":20411,"assigned":"on","late_start_day":20410,"#,
                    r#""first_shown_day":20410,"shown_ms":3600000,"visible_ms":null,"reveal_count":3,"#,
                    r#""toggles":[{{"t":1799999000000,"on":false}},{{"t":1799999500000,"on":true}}],"#,
                    r#""input_toggles":[{{"t":1799999200000,"input":"cursor","on":false}}],"#,
                    r#""stage_starts":[1799990000000],"overflow":false,"table_sha256":"{}","#,
                    r#""draw_seed":"0123456789abcdef","reason":null}}"#
                ),
                "ab".repeat(32)
            )
        );
        let v: serde_json::Value = serde_json::from_str(&line).expect("valid json");
        assert_eq!(v["draw_seed"], "0123456789abcdef");
        // 閉じた日: 出せなかった理由・空の配列・null
        let mut r = sample_handmark_day_row();
        r.assigned = "unknown";
        r.late_start_day = None;
        r.first_shown_day = None;
        r.shown_ms = 0;
        r.reveal_count = None;
        r.toggles.clear();
        r.input_toggles.clear();
        r.stage_starts.clear();
        r.table_sha256 = None;
        r.draw_seed = None;
        r.reason = Some("table_missing");
        let v: serde_json::Value =
            serde_json::from_str(&format_handmark_day_line(&r)).expect("valid json");
        assert_eq!(v["reason"], "table_missing");
        assert!(v["reveal_count"].is_null(), "記録の無い日は null");
        assert_eq!(v["toggles"], serde_json::json!([]));
        assert_eq!(v["input_toggles"], serde_json::json!([]));
        assert!(v["table_sha256"].is_null() && v["draw_seed"].is_null());
    }

    /// 外部由来の文字列は書けない（固定の語・64 桁の小文字の 16 進以外は落とす）。
    #[test]
    fn handmark_day_line_refuses_free_strings() {
        let mut r = sample_handmark_day_row();
        r.input_toggles = vec![(1, "cursor", true), (2, "x\"y", false), (3, "click", false)];
        let v: serde_json::Value =
            serde_json::from_str(&format_handmark_day_line(&r)).expect("valid json");
        assert_eq!(v["input_toggles"].as_array().map(Vec::len), Some(2));
        r.assigned = "x\"y";
        r.table_sha256 = Some("AB".repeat(32));
        let v: serde_json::Value =
            serde_json::from_str(&format_handmark_day_line(&r)).expect("valid json");
        assert_eq!(v["assigned"], "unknown");
        assert!(v["table_sha256"].is_null());
        r.table_sha256 = Some("a".repeat(63));
        let v: serde_json::Value =
            serde_json::from_str(&format_handmark_day_line(&r)).expect("valid json");
        assert!(v["table_sha256"].is_null());
    }

    /// 不正な理由は本番では null に落とし、開発中（debug）は `debug_assert` で止まる。
    #[cfg(debug_assertions)]
    #[test]
    #[should_panic(expected = "invalid reason string")]
    fn handmark_day_invalid_reason_trips_the_debug_assert() {
        let mut r = sample_handmark_day_row();
        r.reason = Some("bad\"reason");
        let _ = format_handmark_day_line(&r);
    }

    #[cfg(not(debug_assertions))]
    #[test]
    fn handmark_day_invalid_reason_is_null_in_release() {
        let mut r = sample_handmark_day_row();
        r.reason = Some("bad\"reason");
        let v: serde_json::Value =
            serde_json::from_str(&format_handmark_day_line(&r)).expect("valid json");
        assert!(v["reason"].is_null());
    }

    /// 段 1 の 3 行種の書き出しを byte-equal で固定する（欄を増やすには要件の見直しが要る）。
    /// M5 の 3 本目の判断 3: 印は真のときだけ末尾に足し、偽なら 1 バイトも変えない。
    #[test]
    fn mark_debug_appends_only_when_true() {
        let line = format_probe_assignment_line("p-1", 2000, 1000, ProbeStratum::Random);
        assert_eq!(mark_debug(line.clone(), false), line);
        assert_eq!(
            mark_debug(line, true),
            r#"{"type":"probe_assignment","probe_id":"p-1","scheduled_ts":2000,"session_elapsed_ms":1000,"stratum":"random","debug":true}"#
        );
        let day = format_day_question_line(&sample_day_question_row());
        let marked = mark_debug(day.clone(), true);
        assert!(marked.ends_with(r#","debug":true}"#));
        let v: serde_json::Value = serde_json::from_str(&marked).expect("JSON のまま");
        assert_eq!(v["debug"], serde_json::Value::Bool(true));
        assert_eq!(mark_debug("not json".to_string(), true), "not json");
    }

    /// 段 1 の 3 名の版: answered でも q は答えた分だけ（ADR-057 D3）。較正の書き手は今どおり。
    #[test]
    fn s1_answered_realtime_label_keeps_only_what_was_answered() {
        let probe = ProbeRef::RandomProbe {
            probe_id: "p-1".to_string(),
        };
        let line = |q1: Option<u8>, q2: Option<u8>| {
            let e = LogEntry::realtime_label_s1_answered(10, &probe, q1, q2, 7, 0, 1);
            let LogEntry::RealtimeLabel {
                timestamp,
                probe_id,
                source,
                q1_friction,
                q2_progress,
                answered,
                skip_reason,
                latency_ms,
                analysis_window_start_ms,
                analysis_window_end_ms,
                ..
            } = e
            else {
                panic!("not a realtime_label");
            };
            let v: serde_json::Value = serde_json::from_str(&format_realtime_label_line(
                timestamp,
                probe_id.as_deref(),
                source,
                q1_friction,
                q2_progress,
                answered,
                skip_reason,
                latency_ms,
                analysis_window_start_ms,
                analysis_window_end_ms,
            ))
            .unwrap();
            v
        };
        let none = line(None, None);
        assert_eq!(none["answered"], true);
        assert!(none["q1_friction"].is_null() && none["q2_progress"].is_null());
        assert_eq!(none["skip_reason"], "none");
        let part = line(Some(4), None);
        assert_eq!(part["q1_friction"], 4);
        assert!(part["q2_progress"].is_null());
        let full = line(Some(4), Some(2));
        assert_eq!(
            (full["q1_friction"].clone(), full["q2_progress"].clone()),
            (4.into(), 2.into())
        );
        // 安全網: 範囲外は落とす（q2 は残る）
        assert!(line(Some(9), Some(2))["q1_friction"].is_null());
        assert_eq!(line(Some(9), Some(2))["q2_progress"], 2);
        // ★ 作業は Q2 → Q1 の順なので、q2 だけの行を残す（ADR-057 補訂 2）
        let q2_only = line(None, Some(3));
        assert!(q2_only["q1_friction"].is_null());
        assert_eq!(q2_only["q2_progress"], 3);
        assert!(line(None, Some(6))["q2_progress"].is_null());
    }

    #[test]
    fn only_stuck_deliberating_and_working_ask_scales() {
        let asked: Vec<_> = ActivityCategory::ALL
            .into_iter()
            .filter(|c| c.asks_scales())
            .map(ActivityCategory::as_str)
            .collect();
        assert_eq!(asked, ["deliberating", "stuck", "working"]);
    }

    /// `with_s1_debug` は印を持つ 5 行種だけに立て、偽なら何も変えない。
    #[test]
    fn with_s1_debug_marks_only_the_five_row_types() {
        let probe = ProbeRef::RandomProbe {
            probe_id: "p-1".to_string(),
        };
        let rt = || LogEntry::realtime_label_skipped(1, &probe, SkipReason::Dismissed, 0, 0, 1);
        assert!(matches!(
            rt().with_s1_debug(true),
            LogEntry::RealtimeLabel { debug: true, .. }
        ));
        assert!(matches!(
            rt().with_s1_debug(false),
            LogEntry::RealtimeLabel { debug: false, .. }
        ));
        let gate = crate::o1::activity_label_allowed(true, true).expect("門を通る");
        let act = LogEntry::activity_label_skipped(&gate, 1, Some("p-1"), 0, 0, 1);
        assert!(matches!(
            act.with_s1_debug(true),
            LogEntry::ActivityLabel { debug: true, .. }
        ));
        // 段 1 の手応えのカード（2026-11-28 の判断 23）: 確かめ用のカードの答えが本物に混ざらない
        let prog = || {
            LogEntry::progress_label_answered(
                &gate,
                1,
                Some("p-1"),
                ProgressFeel::Slightly,
                0,
                0,
                1,
            )
        };
        assert!(matches!(
            prog().with_s1_debug(true),
            LogEntry::ProgressLabel { debug: true, .. }
        ));
        assert!(matches!(
            prog().with_s1_debug(false),
            LogEntry::ProgressLabel { debug: false, .. }
        ));
        let LogEntry::DayQuestion(row) =
            LogEntry::DayQuestion(sample_day_question_row()).with_s1_debug(true)
        else {
            panic!("行種が変わった");
        };
        assert!(row.debug);
        assert!(matches!(
            LogEntry::SessionStart { timestamp: 1 }.with_s1_debug(true),
            LogEntry::SessionStart { timestamp: 1 }
        ));
    }

    #[test]
    fn s1_rows_format_byte_equal() {
        use crate::analysis::probe_arbiter::{ArbiterConfig, SuppressReason};
        assert_eq!(
            format_probe_suppressed_line(10, 9, ProbeStratum::Resumption, SuppressReason::Yielded),
            r#"{"type":"probe_suppressed","t":10,"candidate_ts":9,"stratum":"resumption","reason":"yielded"}"#
        );
        assert_eq!(
            format_day_question_line(&sample_day_question_row()),
            concat!(
                r#"{"type":"day_question","t":1800000060000,"shown_ts":1800000000000,"#,
                r#""in_eod_window":true,"target_day":20833,"trigger":"evening_idle","#,
                r#""delayed":false,"answered":true,"closed_by":"answer","items_version":"dq-draft-2","#,
                r#""motivation":4,"return_asked":true,"return_feel":2,"latency_ms":2500,"duration_ms":1200}"#
            )
        );
        assert_eq!(
            format_probe_frame_line(5, 42, 3, &ArbiterConfig::default()),
            concat!(
                r#"{"type":"probe_frame","t":5,"frame_seed":42,"anchor_ms":3,"arbiter_version":"s1-arbiter-2","#,
                r#""lambda_per_ms":1.111111111111111e-6,"gap_min_ms":360000,"cap_window_ms":1200000,"#,
                r#""cap_count":2,"max_gap_ms":1320000,"away_idle_ms":180000,"warmup_ms":31000,"#,
                r#""strata_enabled":true,"strat_low_op_min_gap_ms":90000,"strat_resume_min_gap_ms":15000,"#,
                r#""strat_guard_after_any_ms":360000,"strat_cap_count":1,"strat_cap_window_ms":1200000,"#,
                r#""strat_yield_before_random_ms":120000,"#,
                r#""no_ask_enabled":false,"no_ask_block_ms":3600000,"no_ask_fraction":0.2,"#,
                r#""eod_window_start_min":1020,"eod_window_end_min":1380,"eod_idle_ms":1200000,"#,
                r#""eod_yield_before_random_ms":120000,"#,
                r#""arms_enabled":true,"arm_p_ask":0.3333333333333333,"arm_p_invite":0.3333333333333333,"#,
                r#""arm_p_none":0.3333333333333333,"invite_window_ms":180000}"#
            )
        );
    }

    /// 戻る時の感じ（条件 17）: 出して 1 つ目に答えた行だけに数を書く。範囲外・出していない・答えていないは null。
    #[test]
    fn day_question_return_feel_is_written_only_when_asked_and_answered() {
        let feel = |f: &dyn Fn(&mut DayQuestionRow)| {
            let mut r = sample_day_question_row();
            f(&mut r);
            let v: serde_json::Value =
                serde_json::from_str(&format_day_question_line(&r)).expect("valid json");
            (v["return_asked"].clone(), v["return_feel"].clone())
        };
        let null = serde_json::Value::Null;
        assert_eq!(
            feel(&|_| {}),
            (serde_json::json!(true), serde_json::json!(2))
        );
        assert_eq!(
            feel(&|r| r.return_feel = Some(6)),
            (serde_json::json!(true), null.clone())
        );
        assert_eq!(
            feel(&|r| r.return_feel = None),
            (serde_json::json!(true), null.clone())
        );
        assert_eq!(
            feel(&|r| r.return_asked = false),
            (serde_json::json!(false), null.clone()),
            "出していない行に数を書かない"
        );
        assert_eq!(
            feel(&|r| r.answered = false),
            (serde_json::json!(true), null),
            "答えていない行に数を書かない"
        );
    }

    /// 段 1 の行は content-free: 数値・真偽・固定の文字列だけ。範囲外の回答・不正な版は書かない。
    #[test]
    fn s1_rows_are_content_free_and_bounded() {
        let mut r = sample_day_question_row();
        r.motivation = Some(9);
        r.items_version = "x\",\"evil";
        r.latency_ms = None;
        let line = format_day_question_line(&r);
        let v: serde_json::Value = serde_json::from_str(&line).expect("valid json");
        assert_eq!(v["motivation"], serde_json::Value::Null, "範囲外は書かない");
        assert!(v.get("shown_local_minute").is_none(), "現地の分を書かない");
        assert_eq!(v["items_version"], "invalid");
        assert_eq!(v["latency_ms"], serde_json::Value::Null);
        assert!(v.get("evil").is_none());
        let mut unanswered = sample_day_question_row();
        unanswered.answered = false;
        let v: serde_json::Value =
            serde_json::from_str(&format_day_question_line(&unanswered)).expect("valid json");
        assert_eq!(
            v["motivation"],
            serde_json::Value::Null,
            "答えていない行に回答を書かない"
        );
        // seed は 2^53 − 1 を超えて書かない
        let f = format_probe_frame_line(
            1,
            u64::MAX,
            1,
            &crate::analysis::probe_arbiter::ArbiterConfig::default(),
        );
        let v: serde_json::Value = serde_json::from_str(&f).expect("valid json");
        assert_eq!(
            v["frame_seed"].as_u64(),
            Some(crate::analysis::probe_arbiter::FRAME_SEED_MAX)
        );
    }

    /// `SkipReason::ALL` は、網羅の印の順に値を 1 回ずつ持つ。
    ///
    /// ⚠️ 保証の範囲（2026-11-06 /cross-review 3 巡目 Codex P2）: 値を足すと `exhaustive_marker` の
    /// `match` がコンパイルで止まる。そこで `ALL` を直し忘れると、新しい値の印が `ALL` の長さと
    /// 食い違うので、この検査で新しい値を 1 つ書いて確かめる必要がある。マクロなしに列挙型の値を
    /// 数え上げる方法が無いので、`ActivityCategory::ALL` と同じ水準にとどめる。
    #[test]
    fn skip_reason_all_is_exhaustive() {
        for (i, r) in SkipReason::ALL.iter().enumerate() {
            assert_eq!(r.exhaustive_marker(), i, "{r:?}");
        }
    }

    /// 差し替えは `superseded` で書かれ、`dismissed` に正規化されない。
    #[test]
    fn realtime_label_skip_superseded() {
        let probe = ProbeRef::RandomProbe {
            probe_id: "abcdefghijkl".to_string(),
        };
        let e = LogEntry::realtime_label_skipped(1, &probe, SkipReason::Superseded, 0, 0, 0);
        match e {
            LogEntry::RealtimeLabel {
                skip_reason,
                answered,
                ..
            } => {
                assert_eq!(skip_reason, SkipReason::Superseded);
                assert!(!answered);
            }
            _ => panic!("realtime_label ではない"),
        }
    }

    fn sample_entries_for_line_type() -> Vec<LogEntry> {
        vec![
            LogEntry::Eh3Day {
                timestamp: 1,
                day: 1,
                condition: crate::eh3::Condition::PortraitSeed,
            },
            LogEntry::InvitationPresent { timestamp: 1 },
            LogEntry::InvitationCondition {
                timestamp: 1,
                kind: crate::analysis::invitation::TriggerKind::default(),
                session_start_ms: 1,
            },
            LogEntry::ProbeFrame {
                timestamp: 1,
                frame_seed: 1,
                anchor_ms: 1,
                config: crate::analysis::probe_arbiter::ArbiterConfig::default(),
            },
            LogEntry::ProbeSuppressed {
                timestamp: 1,
                candidate_ts: 1,
                stratum: ProbeStratum::Random,
                reason: crate::analysis::probe_arbiter::SuppressReason::Away,
            },
            LogEntry::DayQuestion(sample_day_question_row()),
            LogEntry::HandmarkDay(sample_handmark_day_row()),
            LogEntry::Shiori {
                timestamp: 1,
                on: true,
                by: crate::shiori::ShioriBy::Person,
            },
            LogEntry::ShioriMemo(crate::s1_memo::MemoRow {
                t: 2,
                open_ts: 1,
                closed_by: crate::s1_memo::ClosedBy::Return,
            }),
            LogEntry::ProbeArm(sample_probe_arm_row()),
            LogEntry::ProbeInvite {
                timestamp: 1,
                on: true,
                scheduled_ts: 1,
                by: crate::s1_driver::InviteBy::Arm,
            },
            LogEntry::S1Tab(crate::s1_tab::TabRow {
                t: 1,
                on: true,
                seen: true,
                shown_ms: 0,
                seen_ms: 0,
            }),
            LogEntry::MirrorTrial(crate::analysis::handmark::mirror::task::TrialRow {
                t: 1,
                task_seed: 1,
                trial: 0,
                bits: 0,
                window_ms: 500,
                live_side: crate::analysis::handmark::mirror::task::Side::Left,
                chose: None,
                correct: None,
                rt_ms: None,
                skipped: true,
                restarts: 0,
                trial_t0: None,
                source_t0: 1,
            }),
            LogEntry::Key {
                vk_code: 0x41,
                timestamp: 1,
                is_press: true,
            },
            LogEntry::Paste {
                timestamp: 1,
                external_paste_chars: None,
            },
            LogEntry::Feat {
                timestamp: 1,
                f1: 0.0,
                f3: 0.0,
                f4: 0.0,
                f5: 0.0,
                f6: 0.0,
                p_flow: 0.0,
                p_inc: 0.0,
                p_stuck: 0.0,
                raw_x: 0.0,
                raw_y: 0.0,
                ewma_x: 0.0,
                ewma_y: 0.0,
                obs: 0,
                alpha: 0.0,
                keys: 0,
                bs_keys: 0,
            },
            LogEntry::ImeState {
                timestamp: 1,
                on: false,
                active: false,
            },
            LogEntry::SessionStart { timestamp: 1 },
            LogEntry::ReviewMarker { timestamp: 1 },
            LogEntry::RecordingPause {
                timestamp: 1,
                paused: true,
            },
            // ⚠️★★★ ADR-031 D4: 新行種 `activity_label`。
            LogEntry::activity_label_answered(
                &crate::o1::activity_label_allowed(true, true).expect("門を通る"),
                1,
                Some("p-1"),
                ActivityCategory::Conversation,
                10,
                0,
                1,
            ),
            // 段 1 の手応えのカード（2026-11-28 の判断 23）。
            LogEntry::progress_label_answered(
                &crate::o1::activity_label_allowed(true, true).expect("門を通る"),
                1,
                Some("p-1"),
                ProgressFeel::Slightly,
                10,
                0,
                1,
            ),
            LogEntry::BlockEnd,
            LogEntry::Rotate {
                new_path: PathBuf::from("x"),
            },
            LogEntry::End,
        ]
    }

    /// ⚠️★★★ **logger → replay の形式契約**を往復で固定する。
    ///
    /// ★ 既存の category 経路は `anonymize_ndjson` を通るため **時刻が相対化された形**
    /// しか検査していなかった。⚠️ **logger が今書く形（category ＋ *絶対* 時刻）** は
    /// どのフィクスチャにも無く、形式ドリフトを検知できなかった
    /// (`.steering/20260823-r3-accept-and-role-category/` D-18)。
    ///
    /// ★ 静的フィクスチャではなく **実際に logger を走らせて書いたログ** を検査するので、
    /// 書き出し側が変わればここが落ちる。
    #[test]
    fn logger_output_keeps_absolute_time_and_all_categories() {
        use crate::analysis::anonymize::KeyCategory;

        let p = rot_test_path("roundtrip", 1);
        let (logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);

        // ★ 全 14 カテゴリの代表 VK を 1 つずつ送る。
        let vks: [u32; 14] = [
            0x41, 0x30, 0xBA, 0xBE, 0x09, 0x08, 0x2E, 0x20, 0x0D, 0x25, 0x10, 0x70, 0x1B, 0x07,
        ];
        tx.send(LogEntry::SessionStart {
            timestamp: 1_700_000_000_000,
        })
        .unwrap();
        for (i, vk) in vks.iter().enumerate() {
            tx.send(LogEntry::Key {
                vk_code: *vk,
                timestamp: 1_700_000_000_000 + i as u64 * 100,
                is_press: true,
            })
            .unwrap();
        }
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c = fs::read_to_string(&p).unwrap();
        drop(logger);
        let _ = fs::remove_file(&p);

        let mut seen: Vec<String> = Vec::new();
        for line in c.lines().filter(|l| !l.trim().is_empty()) {
            let v: serde_json::Value = serde_json::from_str(line).expect("valid json");
            if v.get("type").and_then(|t| t.as_str()) != Some("key") {
                continue;
            }
            // ⚠️ 時刻が **絶対のまま** であること (logger は相対化しない)。
            let t = v["t"].as_u64().expect("t is u64");
            assert!(
                t >= 1_700_000_000_000,
                "logger must keep absolute time: {t}"
            );
            seen.push(v["category"].as_str().unwrap().to_string());
        }

        // ★ 送った VK の category 列と、書かれた category 列が完全一致する。
        let want: Vec<String> = vks
            .iter()
            .map(|vk| KeyCategory::from_vk(*vk).as_str().to_string())
            .collect();
        assert_eq!(
            seen, want,
            "logger category output drifted from KeyCategory"
        );
        // ★ 14 カテゴリすべてが 1 度ずつ現れている (代表 VK の取り違え検出)。
        let distinct: std::collections::BTreeSet<&String> = seen.iter().collect();
        assert_eq!(distinct.len(), 14, "representative vks collided: {seen:?}");
    }

    /// ⚠️★★★ **O1 の宣言変更 1 回が、replay できる形の 2 本に割れる** (ADR-016 判断 4b-1 / 4b-3)。
    ///
    /// ★ `lib.rs::o1_rotate` が送る順序 (**`Rotate` → `SessionMeta`**) をそのまま再現し、
    /// 次の 3 つを固定する:
    ///
    /// 1. ⚠️ **未宣言の区間には `session_meta` 行が 1 本も無い** (判断 4b-3: 行の*不在*で表す)
    /// 2. ★ **宣言は新しいファイルの側に入る** —— ⚠️ 逆順に送ると宣言が旧ファイルへ落ち、
    ///    「大半がその宣言ではないファイル」と「宣言の無いファイル」ができて意味が反転する
    /// 3. ⚠️★★★ **どちらのファイルにも相異なる `task_kind` が 2 つ入らない**
    ///    (★ 入ると `gse-replay` が `Err` で落ちる —— ローテートが要る理由そのもの)
    #[test]
    fn o1_declaration_puts_the_meta_in_the_new_file_and_leaves_the_old_one_undeclared() {
        let p1 = rot_test_path("o1decl", 1);
        let p2 = rot_test_path("o1decl", 2);
        let (logger, tx, shutdown_rx, status) = SessionLogger::start(p1.clone(), None);
        assert_eq!(status, LogStatus::Ok);

        // ── 未宣言の区間 (★ O1 は `session_start` を積まない: 押下が無い) ──
        tx.send(LogEntry::Key {
            vk_code: 65,
            timestamp: 1100,
            is_press: true,
        })
        .unwrap();

        // ── 宣言 1 回 = `o1_rotate` と同じ順序で 2 通 ──
        thread::sleep(Duration::from_millis(5));
        tx.send(LogEntry::Rotate {
            new_path: p2.clone(),
        })
        .unwrap();
        tx.send(LogEntry::SessionMeta {
            timestamp: 2000,
            track: Track::Main,
            task_kind: TaskKind::VibeCoding,
            // ⚠️★ O1 では常に false (判断 O1-5)。
            intervention_enabled: false,
            condition: None,
            label_pool: None,
            head_id: TaskDomain::from(TaskKind::VibeCoding).head_id(),
        })
        .unwrap();
        tx.send(LogEntry::Key {
            vk_code: 66,
            timestamp: 2100,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c1 = fs::read_to_string(&p1).expect("file 1");
        let c2 = fs::read_to_string(&p2).expect("file 2");

        // ① 未宣言の区間は `session_meta` を 1 行も持たない
        assert_eq!(
            c1.matches(r#""type":"session_meta""#).count(),
            0,
            "⚠️ 未宣言の区間に宣言が書かれている (判断 4b-3 の破れ):\n{c1}"
        );
        // ★ それでも「いつ・どの版で取ったか」は残る (ADR-013 D1)
        assert_eq!(c1.matches(r#""type":"meta","session_start""#).count(), 1);
        assert_eq!(c1.matches(r#""type":"meta","session_end""#).count(), 1);

        // ② 宣言は**新しい**ファイルに 1 本だけ入る
        assert_eq!(
            c2.matches(r#""type":"session_meta""#).count(),
            1,
            "⚠️ 宣言が新しいファイルに入っていない:\n{c2}"
        );
        assert!(c2.contains(r#""task_kind":"vibe_coding""#), "{c2}");
        assert!(c2.contains(r#""head_id":"coding_v0""#), "{c2}");
        assert!(
            c2.contains(r#""intervention_enabled":false"#),
            "⚠️ O1 で介入が有効のまま記録されている (判断 O1-5):\n{c2}"
        );

        // ③ ⚠️★★★ どちらのファイルにも `task_kind` は高々 1 種類
        //    (★ 2 種類あると `gse-replay` が Err で落ちる = ローテートが要る理由)
        for (name, c) in [("file1", &c1), ("file2", &c2)] {
            let kinds: std::collections::BTreeSet<&str> = [
                "argumentative",
                "correspondence",
                "creative",
                "vibe_coding",
                "other",
            ]
            .into_iter()
            .filter(|k| c.contains(&format!(r#""task_kind":"{k}""#)))
            .collect();
            assert!(
                kinds.len() <= 1,
                "⚠️ {name} に相異なる task_kind が {} 種類ある: {kinds:?}",
                kinds.len()
            );
        }

        drop(logger);
        let _ = fs::remove_file(&p1);
        let _ = fs::remove_file(&p2);
    }

    /// ★★ 本タスクの核心の回帰: `Rotate` で **2 本のファイルに分かれ**、
    /// **それぞれが自分の `meta`(session_start) と `session_end` を 1 行ずつ持つ**。
    ///
    /// ⚠️ ★ 2 本目の `session_start` が 1 本目と別の実時刻であることも見る。
    /// `analysis::anonymize::find_session_start` がこの行を `t` の基点にするため、
    /// 引き継いでしまうと**匿名化後の時刻が全部ずれる** (静かに間違う)。
    #[test]
    fn rotate_splits_log_into_two_files_each_with_own_meta() {
        let p1 = rot_test_path("rot", 1);
        let p2 = rot_test_path("rot", 2);
        let (logger, tx, shutdown_rx, status) = SessionLogger::start(p1.clone(), None);
        assert_eq!(status, LogStatus::Ok);

        tx.send(LogEntry::SessionStart { timestamp: 1000 }).unwrap();
        tx.send(LogEntry::Key {
            vk_code: 65,
            timestamp: 1100,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::BlockEnd).unwrap();
        // ★ 2 本目の session_start が別時刻になるよう now_ms の粒度 (ms) 以上待つ。
        thread::sleep(Duration::from_millis(5));
        tx.send(LogEntry::Rotate {
            new_path: p2.clone(),
        })
        .unwrap();
        tx.send(LogEntry::SessionStart { timestamp: 2000 }).unwrap();
        tx.send(LogEntry::Key {
            vk_code: 0x08, // VK_BACK -> category "backspace"
            timestamp: 2100,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c1 = fs::read_to_string(&p1).expect("block 1 file");
        let c2 = fs::read_to_string(&p2).expect("block 2 file");

        // 1 本目: 自分の meta / 自分の key / session_end を 1 行ずつ。
        // ⚠️ ★ `"session_start"` だけで数えると `{"type":"session_start","t":..}` エントリにも
        // 当たる。**meta 行**を数えたいので `"type":"meta","session_start"` で絞る。
        assert_eq!(
            c1.matches(r#""type":"meta","session_start""#).count(),
            1,
            "b1:\n{c1}"
        );
        assert_eq!(c1.matches(r#""type":"meta","session_end""#).count(), 1);
        assert!(
            c1.contains(r#""category":"alphabetic""#),
            "b1 missing its key:\n{c1}"
        );
        // ★ 2 本目の打鍵が 1 本目に混ざっていないこと (= ブロックが本当に分かれた)。
        assert!(
            !c1.contains(r#""category":"backspace""#),
            "b1 leaked b2 key:\n{c1}"
        );

        // 2 本目: 自分の meta / 自分の key / session_end。
        assert_eq!(
            c2.matches(r#""type":"meta","session_start""#).count(),
            1,
            "b2:\n{c2}"
        );
        assert_eq!(c2.matches(r#""type":"meta","session_end""#).count(), 1);
        assert!(
            c2.contains(r#""category":"backspace""#),
            "b2 missing its key:\n{c2}"
        );
        assert!(
            !c2.contains(r#""category":"alphabetic""#),
            "b2 leaked b1 key:\n{c2}"
        );

        // ★ 2 本目の meta が **新ファイルの実時刻** で書かれている (引き継ぎでない)。
        let meta_ts = |c: &str| -> u64 {
            let line = c.lines().next().unwrap();
            let v: serde_json::Value = serde_json::from_str(line).unwrap();
            v["session_start"].as_u64().unwrap()
        };
        assert!(
            meta_ts(&c2) > meta_ts(&c1),
            "block 2 meta must use its own wall clock: {} vs {}",
            meta_ts(&c2),
            meta_ts(&c1)
        );

        // 共有ハンドルがローテート後のパスを指している (UI / quit_app が読む値)。
        assert_eq!(logger.target.lock().unwrap().path, p2);

        let _ = fs::remove_file(&p1);
        let _ = fs::remove_file(&p2);
    }

    /// ⚠️★★ **同じパスへの `Rotate` が来ても、前のブロックを壊さず・混ぜない。**
    ///
    /// 呼び出し側 (UI スレッド) の一意化と実作成 (logger スレッド) の間には窓があり、
    /// ファイル名は秒粒度なので**同じパスが来うる**。守るべき性質は 2 つある:
    /// - 書きかけのブロックを **truncate しない**（code-review MEDIUM）
    /// - ⚠️ 2 つの論理ブロックを **1 ファイルに黙って混ぜない**（cross-review: Codex 指摘）
    ///
    /// ★ logger スレッド側で**先に一意化**するので、同一パス要求は
    /// 「無視」ではなく **別名への正しいローテート**になる（両方の性質を同時に満たす）。
    #[test]
    fn rotate_to_current_path_neither_truncates_nor_merges_blocks() {
        let p = rot_test_path("same", 0);
        let (logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);
        tx.send(LogEntry::Key {
            vk_code: 65,
            timestamp: 1,
            is_press: true,
        })
        .unwrap();
        // ★ いま書いている先と同じパスへローテートを要求する。
        let current = logger.target.lock().unwrap().path.clone();
        tx.send(LogEntry::Rotate { new_path: current }).unwrap();
        tx.send(LogEntry::Key {
            vk_code: 0x08, // VK_BACK -> category "backspace"
            timestamp: 2,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c1 = fs::read_to_string(&p).unwrap();
        // ★ 前半の打鍵が生きている = **truncate されていない**。
        assert!(
            c1.contains(r#""category":"alphabetic""#),
            "rotate truncated the block:\n{c1}"
        );
        // ★ 後半の打鍵が混ざっていない = **マージされていない**。
        assert!(
            !c1.contains(r#""category":"backspace""#),
            "blocks were merged:\n{c1}"
        );
        assert_eq!(
            c1.matches(r#""type":"meta","session_end""#).count(),
            1,
            "{c1}"
        );

        // ★ 後半は別名のファイルへ行っている。
        let rotated = logger.target.lock().unwrap().path.clone();
        assert_ne!(rotated, p, "rotation must land on a different path");
        let c2 = fs::read_to_string(&rotated).unwrap();
        assert!(c2.contains(r#""category":"backspace""#), "{c2}");
        assert!(!c2.contains(r#""category":"alphabetic""#), "{c2}");

        let _ = fs::remove_file(&p);
        let _ = fs::remove_file(&rotated);
    }

    /// ★★ **ブロック終了の合図が届き、その時点で `session_end` が読める。**
    ///
    /// ⚠️ G1 の自動提出 (収束器) は「`session_end` を持つファイル」しか触らないので、
    /// 中身が揃う前に合図が来ると **そのブロックを毎回 1 周遅れて拾う**ことになる。
    /// ★ とくに最後のブロックは、`lib.rs` が `overlay` 窓を持つためプロセスが
    /// × では終了せず、⚠️ **次の起動が来ないまま送られない**。
    ///
    /// ## ⚠️★ この検査が **押さえていないこと** (わざと壊して実測した)
    ///
    /// | 壊し方 | 結果 |
    /// |---|---|
    /// | `BlockEnd` の `flush()` を外す | ★ **赤** (3 回とも) |
    /// | `try_send` を送らない | ★ **赤** (5 秒でタイムアウト) |
    /// | ⚠️ `try_send` を `flush()` の **前**に動かす | **緑のまま** (3 回とも) |
    ///
    /// ★ 3 つ目が緑なのは、2 つの操作が同じスレッドで**隣り合っている**ため、
    /// 読み手が「flush 前」の窓を掴めないからである。
    /// → ⚠️ **順序そのものはこの検査では守られていない。** 守っているのは実装側のコメントである。
    /// ★ ここに「順序を検査している」と書かないのは、**発火しない検査を持っているつもり**に
    /// ならないためである。実際に守れているのは
    /// **「合図が来る」「その時点で `session_end` が読める」** の 2 点である。
    #[test]
    fn block_end_ack_arrives_and_session_end_is_readable() {
        let p = rot_test_path("ack", 0);
        let channel = LogChannel::new();
        let tx = channel.tx.clone();
        let block_end_rx = channel.block_end_rx.clone();
        let (logger, _status) = channel.start(p.clone(), None);

        tx.send(LogEntry::Key {
            vk_code: 65,
            timestamp: 1,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::BlockEnd).unwrap();
        block_end_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("BlockEnd ack did not arrive");

        // ★ 合図を受け取った直後に読む。sleep を挟まない (挟んだら何も検査していない)。
        let c = fs::read_to_string(&p).unwrap();
        assert!(
            c.contains(r#""type":"meta","session_end""#),
            "合図の時点で session_end が読めなければならない:\n{c}"
        );
        assert!(
            c.contains(r#""category":"alphabetic""#),
            "直前の行も flush されていること:\n{c}"
        );
        drop(logger);
        let _ = fs::remove_file(&p);
    }

    /// ⚠️ 誰も合図を待っていなくても logger は止まらない (容量 1 の channel を埋めても進む)。
    /// ★ ここが詰まると打鍵の記録が遅れる = ブロックが壊れる。
    #[test]
    fn block_end_ack_never_blocks_the_logger() {
        let p = rot_test_path("ack_nb", 0);
        // ★ 受信端を **捨てる**。以後 try_send は必ず失敗する経路になる。
        let (_logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);
        for _ in 0..5 {
            tx.send(LogEntry::BlockEnd).unwrap();
        }
        tx.send(LogEntry::Key {
            vk_code: 0x08, // VK_BACK -> category "backspace"
            timestamp: 2,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger stalled on the block-end ack");
        let c = fs::read_to_string(&p).unwrap();
        assert!(c.contains(r#""category":"backspace""#), "{c}");
        let _ = fs::remove_file(&p);
    }

    /// ⚠️★★★ **G-1 の回帰テスト**: セッション実行中の「開始する」再押下 (＝ `RotateForRestart`)。
    ///
    /// ## ★ 何を再現しているか (P010 block07・実発生)
    ///
    /// 従来はローテートせずに `SessionStart` だけを積んでいたため、
    /// **1 ファイルに 2 セッション**が入った (`protocol.md §1`「1 ブロック = 1 ファイル」の破れ)。
    /// → ★ いまは `Rotate` が送られるので、`BlockEnd` が来ていなくても
    /// **前のファイルが `session_end` で閉じ、新しいファイルが開く**。
    ///
    /// ⚠️ ここが本命: **1 本目に `session_start` エントリが 2 本入らないこと**。
    /// ★ 同じ性質を解析側の `validate_blocks.py` も独立に検査している。
    #[test]
    fn double_start_rotates_and_closes_previous() {
        let p1 = rot_test_path("restart", 1);
        let p2 = rot_test_path("restart", 2);
        let (_logger, tx, shutdown_rx, status) = SessionLogger::start(p1.clone(), None);
        assert_eq!(status, LogStatus::Ok);

        // ① ブロック開始 → 打鍵。
        tx.send(LogEntry::SessionStart { timestamp: 1000 }).unwrap();
        tx.send(LogEntry::Key {
            vk_code: 65,
            timestamp: 1100,
            is_press: true,
        })
        .unwrap();

        // ② ⚠️ **`BlockEnd` を送らない** (＝ ブロックは実行中のまま)。ここで再押下が起きる。
        thread::sleep(Duration::from_millis(5));
        tx.send(LogEntry::Rotate {
            new_path: p2.clone(),
        })
        .unwrap();
        tx.send(LogEntry::SessionStart { timestamp: 2000 }).unwrap();
        tx.send(LogEntry::Key {
            vk_code: 0x08, // VK_BACK -> category "backspace"
            timestamp: 2100,
            is_press: true,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c1 = fs::read_to_string(&p1).expect("1 本目");
        let c2 = fs::read_to_string(&p2).expect("2 本目");

        // ★★★ 本命: 1 本目の `session_start` エントリは **1 本だけ**。
        assert_eq!(
            c1.matches(r#"{"type":"session_start""#).count(),
            1,
            "★ 1 ファイルに 2 セッションが入っている (P010 block07 の再発):\n{c1}"
        );
        // ★ `BlockEnd` を送っていなくても `Rotate` が閉じる。
        assert_eq!(
            c1.matches(r#""type":"meta","session_end""#).count(),
            1,
            "前のセッションが閉じられていない:\n{c1}"
        );
        assert!(
            c1.contains(r#""category":"alphabetic""#),
            "1 本目の打鍵が無い:\n{c1}"
        );
        assert!(
            !c1.contains(r#""category":"backspace""#),
            "再押下後の打鍵が 1 本目に混ざった:\n{c1}"
        );

        // ★ 2 本目は自分の meta と自分の打鍵を持つ。
        assert_eq!(c2.matches(r#""type":"meta","session_start""#).count(), 1);
        assert_eq!(c2.matches(r#"{"type":"session_start""#).count(), 1);
        assert!(
            c2.contains(r#""category":"backspace""#),
            "2 本目の打鍵が無い:\n{c2}"
        );

        let _ = fs::remove_file(&p1);
        let _ = fs::remove_file(&p2);
    }

    /// ★ ADR-013 D4 (穴 B): `dropped_delta` は **前回行からの差分**として書かれる。
    ///
    /// ⚠️ `dropped` (累積) は**そのまま残る** (非破壊)。
    /// ★ 差分の計算は `lib.rs` の監視スレッドが行うので、ここでは
    /// 「合成した値がそのままの意味で 1 行に並ぶ」ことを固定する。
    #[test]
    fn dropped_delta_is_written_alongside_cumulative_dropped() {
        let p = rot_test_path("dropdelta", 0);
        let (_logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);

        // 1 行目: 累積 3 / 増分 3 (プロセス開始からの増分)。
        tx.send(LogEntry::HookHealth {
            timestamp: 1000,
            alive: true,
            starved_ms: 0,
            rehook: false,
            dropped: 3,
            dropped_delta: 3,
        })
        .unwrap();
        // 2 行目: 累積 10 / 増分 7。⚠️ ここを累積で読むと「10 個落ちた区間」と誤読される。
        tx.send(LogEntry::HookHealth {
            timestamp: 2000,
            alive: true,
            starved_ms: 0,
            rehook: false,
            dropped: 10,
            dropped_delta: 7,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c = fs::read_to_string(&p).unwrap();
        assert!(c.contains(r#""dropped":3,"dropped_delta":3"#), "{c}");
        assert!(c.contains(r#""dropped":10,"dropped_delta":7"#), "{c}");
        // ★ 手書き書式なのでパースを確かめる。
        for line in c.lines().filter(|l| l.contains(r#""type":"hook_health""#)) {
            let v: serde_json::Value = serde_json::from_str(line).unwrap();
            assert!(v["dropped_delta"].is_u64(), "{line}");
        }
        let _ = fs::remove_file(&p);
    }

    /// ★ ADR-013 D4 (穴 A): `starve_window` 行の形を固定する。
    #[test]
    fn starve_window_line_shape_is_stable() {
        let p = rot_test_path("starvewin", 0);
        let (_logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);
        tx.send(LogEntry::StarveWindow {
            timestamp: 1_700_000_060_000,
            win_ms: 60_000,
            n_lt30: 7,
            sum_lt30_ms: 4_200,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c = fs::read_to_string(&p).unwrap();
        assert!(
            c.contains(
                r#"{"type":"starve_window","t":1700000060000,"win_ms":60000,"n_lt30":7,"sum_lt30_ms":4200}"#
            ),
            "{c}"
        );
        let _ = fs::remove_file(&p);
    }

    /// ⚠️ `BlockEnd` の直後に `End` (アプリ終了) が来ても `session_end` は **1 行だけ**。
    /// 二重に書くと解析側がブロック終端を取り違える。
    #[test]
    fn block_end_then_quit_writes_session_end_once() {
        let p = rot_test_path("once", 0);
        let (_logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);
        tx.send(LogEntry::BlockEnd).unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let c = fs::read_to_string(&p).unwrap();
        assert_eq!(
            c.matches(r#""type":"meta","session_end""#).count(),
            1,
            "session_end must appear exactly once:\n{c}"
        );
        let _ = fs::remove_file(&p);
    }

    /// ⚠️★★★ **D-1 が守っている順序の「意味」をここで固定する** (2026-08-21・Codex 指摘 4)。
    ///
    /// ★ `lib.rs` の `BLOCK_TRANSITION` が保証するのは
    /// 「**`BlockEnd` は次のブロックの `Rotate` より前に channel へ入る**」だけである。
    /// ⚠️ **なぜそれが要るのか**は logger 側の挙動で決まっているので、**ここでテストする**。
    ///
    /// ★ 本テストが赤くなるのは、`Rotate` 処理の `block_closed = false` を消したときである。
    /// ⚠️ そのとき `lib.rs` の排他は**要らなくなるのではなく意味が変わる** —— 気づけるようにしておく。
    ///
    /// ⚠️ ★ 純関数テスト (`g1::decide_block_end`) は「押下が**先**」しか閉じられない。
    /// **「押下が**後**」の帰結**——順序が逆転したときに何が壊れるか——は本テストが持つ。
    #[test]
    fn a_rotate_before_block_end_moves_session_end_into_the_new_file() {
        let first = rot_test_path("order", 10);
        let second = rot_test_path("order", 11);
        let _ = fs::remove_file(&first);
        let _ = fs::remove_file(&second);

        let (_logger, tx, shutdown_rx, _status) = SessionLogger::start(first.clone(), None);
        // ⚠️★★★ **順序が逆転した場合**を再現する: 先に `Rotate`、後から `BlockEnd`。
        tx.send(LogEntry::Rotate {
            new_path: second.clone(),
        })
        .unwrap();
        tx.send(LogEntry::BlockEnd).unwrap();
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let old_file = fs::read_to_string(&first).unwrap();
        // ⚠️ `Rotate` は衝突回避で別名へ振りうる (`unique_path_from`) ので、
        //   ★ 実際に開かれたファイルを**名前で決め打ちしない**。
        let new_file = fs::read_to_string(&second)
            .unwrap_or_else(|_| panic!("rotate 先が開かれていない: {second:?}"));

        // ★ 旧ファイルは `Rotate` の時点で 1 回だけ閉じられている (ここは正しい)。
        assert_eq!(
            old_file.matches(SESSION_END_NEEDLE).count(),
            1,
            "旧ファイルの session_end が 1 本でない:\n{old_file}"
        );
        // ⚠️★★★ **これが壊れ方である**: 後から来た `BlockEnd` が
        //   **始まったばかりの新しいファイル**へ `session_end` を書く。
        //   ★ `protocol.md §1`「1 ブロック = 1 ファイル」の破れであり、
        //     以後の `key` / `feat` は `session_end` の**後ろ**に積まれる。
        assert_eq!(
            new_file.matches(SESSION_END_NEEDLE).count(),
            1,
            "★ Rotate が block_closed を false に戻すので、後続の BlockEnd は\n\
             新ファイルへ session_end を書く。⚠️ ここが 0 になったなら logger の挙動が\n\
             変わっている (lib.rs の BLOCK_TRANSITION の前提も見直すこと):\n{new_file}"
        );

        let _ = fs::remove_file(&first);
        let _ = fs::remove_file(&second);
    }

    /// ★★ 非回帰の要: `g1_mode` が `None` のとき `meta` 行に **`g1_mode` キーが出ない**。
    ///
    /// ## ⚠️★★★ 2026-08-19 に期待値を更新した (ADR-013 D1)
    ///
    /// 本テストは元々「**従来と 1 バイトも変わらない**」を固定していた。
    /// ★ ADR-013 D1 が `app_version` / `capabilities` の追記を決めたので、
    /// **その主張はもう成り立たない**。→ 主張を弱めるのではなく、**何が守られているかを書き直す**:
    ///
    /// 1. ★ `g1_mode` は G1 のときにしか出ない (**元々の意図**。ここは不変)
    /// 2. ★ **キーの順序**が固定されている (追記は必ず末尾)
    /// 3. ★ 手書き JSON が**パースできる**
    ///
    /// ⚠️ 更新の根拠 (2026-08-19 実測): ゴールデン (`tests/snapshots/*.json`) は
    /// `FeatSnapshot` の配列で **`meta` を含まない**ため、この行の変更では壊れない。
    /// 読み手 (`anonymize.rs` / `validate_blocks.py`) も **JSON パース**である。
    #[test]
    fn meta_line_is_byte_identical_when_not_g1() {
        let mut buf: Vec<u8> = Vec::new();
        write_meta_start(&mut buf, 1234, None);
        let s = String::from_utf8(buf).unwrap();

        // ★ キー順まで含めて固定する (追記は必ず末尾であること)。
        let expected = format!(
            "{{\"type\":\"meta\",\"session_start\":1234,\"hmm_version\":\"{}\",\
             \"app_version\":\"{}\",\"capabilities\":{}}}\n",
            crate::analysis::engine::HMM_VERSION,
            crate::capabilities::app_version(),
            crate::capabilities::capabilities_json(),
        );
        assert_eq!(s, expected);

        // ⚠️★ **元々の意図**: G1 でないログに `g1_mode` を混ぜない。
        assert!(
            !s.contains("g1_mode"),
            "G1 でないのに g1_mode が出ている: {s}"
        );

        // ★ 手書き書式なので毎回パースを確かめる。
        let v: serde_json::Value = serde_json::from_str(s.trim()).unwrap();
        assert_eq!(v["type"], "meta");
        assert!(v.get("g1_mode").is_none());
        assert!(v["capabilities"]["unconditional"].is_array());
        assert!(v["capabilities"]["threshold_gated"].is_array());
    }

    /// ★ G1 のときだけ引き金を刻む (マーカーが外れたことを事後に検出できるようにする)。
    #[test]
    fn meta_line_records_g1_source_when_g1() {
        let mut buf: Vec<u8> = Vec::new();
        write_meta_start(&mut buf, 1234, Some(crate::g1::G1Source::Marker));
        let s = String::from_utf8(buf).unwrap();
        assert!(s.contains(r#""g1_mode":"marker""#), "{s}");
        // JSON として妥当であること (手書き書式なので毎回確かめる)。
        let v: serde_json::Value = serde_json::from_str(s.trim()).unwrap();
        assert_eq!(v["g1_mode"], "marker");
        assert_eq!(v["session_start"], 1234);
    }

    /// ⚠️★ ファイル名は**秒粒度**。同じ秒に 2 回ローテートしても
    /// **前のブロックを truncate で消さない**こと。
    #[test]
    fn next_session_path_does_not_reuse_existing_file() {
        let dir = std::env::temp_dir().join(format!("gse_nsp_{}", std::process::id()));
        fs::create_dir_all(&dir).unwrap();
        let base = dir.join("gse_20260805_223000.ndjson");

        // 未使用なら base をそのまま返す (通常経路を変えない)。
        assert_eq!(unique_path_from(base.clone()), base);

        // ★ 既に在るなら別名を返す (= truncate で前のブロックを消さない)。
        File::create(&base).unwrap();
        let second = unique_path_from(base.clone());
        assert_ne!(second, base, "rotation must not reuse an existing path");
        assert_eq!(second, dir.join("gse_20260805_223000_2.ndjson"));

        // ★ 3 本目もぶつからない。
        File::create(&second).unwrap();
        assert_eq!(
            unique_path_from(base.clone()),
            dir.join("gse_20260805_223000_3.ndjson")
        );

        let _ = fs::remove_file(&base);
        let _ = fs::remove_file(&second);
        let _ = fs::remove_dir_all(&dir);
    }

    #[test]
    fn user_label_kind_parse_valid() {
        assert_eq!(UserLabelKind::parse("flow"), Some(UserLabelKind::Flow));
        assert_eq!(
            UserLabelKind::parse("incubation"),
            Some(UserLabelKind::Incubation)
        );
        assert_eq!(UserLabelKind::parse("stuck"), Some(UserLabelKind::Stuck));
    }

    #[test]
    fn user_label_kind_parse_rejects_unknown() {
        assert_eq!(UserLabelKind::parse(""), None);
        assert_eq!(UserLabelKind::parse("Flow"), None); // case-sensitive
        assert_eq!(UserLabelKind::parse("focused"), None);
        assert_eq!(UserLabelKind::parse("flow "), None); // trailing space
    }

    #[test]
    fn user_label_kind_as_str_roundtrip() {
        for k in [
            UserLabelKind::Flow,
            UserLabelKind::Incubation,
            UserLabelKind::Stuck,
        ] {
            assert_eq!(UserLabelKind::parse(k.as_str()), Some(k));
        }
    }

    #[test]
    fn user_label_line_flow_without_recovered() {
        let line = format_user_label_line(1_700_000_000_000, UserLabelKind::Flow, None);
        assert_eq!(
            line,
            r#"{"type":"user_label","t":1700000000000,"label":"flow","recovered_at":null}"#
        );
    }

    #[test]
    fn user_label_line_incubation_without_recovered() {
        let line = format_user_label_line(42, UserLabelKind::Incubation, None);
        assert_eq!(
            line,
            r#"{"type":"user_label","t":42,"label":"incubation","recovered_at":null}"#
        );
    }

    #[test]
    fn user_label_line_stuck_with_recovered() {
        let line = format_user_label_line(1000, UserLabelKind::Stuck, Some(1500));
        assert_eq!(
            line,
            r#"{"type":"user_label","t":1000,"label":"stuck","recovered_at":1500}"#
        );
    }

    #[test]
    fn user_label_line_stuck_without_recovered() {
        let line = format_user_label_line(1000, UserLabelKind::Stuck, None);
        assert_eq!(
            line,
            r#"{"type":"user_label","t":1000,"label":"stuck","recovered_at":null}"#
        );
    }

    #[test]
    fn ime_shadow_line_normal_completion() {
        let line = format_ime_shadow_line(1_700_000_000_000, 1234, 3, false);
        assert_eq!(
            line,
            r#"{"type":"ime_shadow","t":1700000000000,"dwell_ms":1234,"nav":3,"abandon":false}"#
        );
    }

    #[test]
    fn ime_shadow_line_abandoned() {
        let line = format_ime_shadow_line(42, 500, 0, true);
        assert_eq!(
            line,
            r#"{"type":"ime_shadow","t":42,"dwell_ms":500,"nav":0,"abandon":true}"#
        );
    }

    #[test]
    fn ime_shadow_line_zero_dwell_and_nav() {
        let line = format_ime_shadow_line(1000, 0, 0, false);
        assert_eq!(
            line,
            r#"{"type":"ime_shadow","t":1000,"dwell_ms":0,"nav":0,"abandon":false}"#
        );
    }

    #[test]
    fn intervention_decision_line_defer_with_suppression() {
        let line = format_intervention_decision_line(
            1_700_000_000_000,
            "defer",
            0.78,
            0.32,
            0.78,
            4200,
            "high_need_but_low_opportunity",
            &["recent_dismiss".to_string()],
        );
        assert_eq!(
            line,
            r#"{"type":"intervention_decision","t":1700000000000,"action":"defer","need_score":0.7800,"opportunity_score":0.3200,"p_stuck":0.7800,"idle_ms":4200,"reason":"high_need_but_low_opportunity","suppressed_by":["recent_dismiss"]}"#
        );
    }

    #[test]
    fn user_label_line_flow_with_recovered_is_accepted_but_unusual() {
        // `gse-replay --metrics` は Stuck にしか recovered_at を埋めないが、
        // フォーマッタ自体は label の種類に関係なく数値を受け入れる設計。
        let line = format_user_label_line(1, UserLabelKind::Flow, Some(2));
        assert_eq!(
            line,
            r#"{"type":"user_label","t":1,"label":"flow","recovered_at":2}"#
        );
    }

    // ---- v0.3 較正スモーク: 付随 enum の round-trip ----

    #[test]
    fn new_enums_as_str_roundtrip() {
        for t in [Track::Main, Track::Exploratory] {
            assert_eq!(Track::parse(t.as_str()), Some(t));
        }
        for k in [
            TaskKind::Argumentative,
            TaskKind::Correspondence,
            TaskKind::Creative,
            TaskKind::VibeCoding,
            TaskKind::Other,
        ] {
            assert_eq!(TaskKind::parse(k.as_str()), Some(k));
        }
        for s in [ProbeSource::RandomProbe, ProbeSource::SelfMarker] {
            assert_eq!(ProbeSource::parse(s.as_str()), Some(s));
        }
        for r in [
            SkipReason::None,
            SkipReason::DontRemember,
            SkipReason::Dismissed,
            SkipReason::Superseded,
        ] {
            assert_eq!(SkipReason::parse(r.as_str()), Some(r));
        }
        for q in [
            ExpectedQuadrant::Flow,
            ExpectedQuadrant::Stuck,
            ExpectedQuadrant::Incubation,
            ExpectedQuadrant::Idle,
        ] {
            assert_eq!(ExpectedQuadrant::parse(q.as_str()), Some(q));
        }
    }

    #[test]
    fn new_enums_parse_rejects_unknown() {
        assert_eq!(Track::parse("Main"), None); // case-sensitive
        assert_eq!(TaskKind::parse("coding"), None);
        // ★ ADR-037 D1: 値名は `other`。画面の語や却下した `free_task` は通さない。
        assert_eq!(TaskKind::parse("free_task"), None);
        assert_eq!(TaskKind::parse("Other"), None);
        assert_eq!(ProbeSource::parse(""), None);
        assert_eq!(SkipReason::parse("skip"), None);
        assert_eq!(ExpectedQuadrant::parse("focused"), None);
    }

    // ---- ADR-006 Phase 2b: task_kind -> domain head のルーティング表 ----

    /// ★ 2b のルーティング表そのものを固定する。
    ///
    /// この表が変わるということは「同じ task_kind が別の推論器で採点される」という
    /// **挙動変更**であり、`HMM_VERSION` の bump とゴールデン再生成を伴う。
    /// ⚠️ ただし `Other` の行 (ADR-037) は **既存の行を変えず、既存の fallback 経路に新しい値を
    /// 載せただけ**で分岐は増えていない → bump しない (ADR-037 D4)。
    #[test]
    fn task_kind_routes_to_expected_domain() {
        assert_eq!(
            TaskDomain::from(TaskKind::Argumentative),
            TaskDomain::Writing
        );
        assert_eq!(
            TaskDomain::from(TaskKind::Correspondence),
            TaskDomain::Writing
        );
        assert_eq!(
            TaskDomain::from(TaskKind::Creative),
            TaskDomain::WritingFallback
        );
        assert_eq!(TaskDomain::from(TaskKind::VibeCoding), TaskDomain::Coding);
        assert_eq!(
            TaskDomain::from(TaskKind::Other),
            TaskDomain::WritingFallback
        );
    }

    /// Creative / Correspondence は Writing head で走る (ADR-006 #3 からの逸脱・D-6)。
    /// Creative は識別子だけ `writing_fallback` に分かれる。
    #[test]
    fn creative_and_correspondence_route_to_writing_head() {
        use crate::analysis::heads::head_for;

        assert_eq!(
            head_for(TaskDomain::from(TaskKind::Correspondence))
                .head_id()
                .as_str(),
            "writing"
        );
        assert_eq!(
            head_for(TaskDomain::from(TaskKind::Creative))
                .head_id()
                .as_str(),
            "writing_fallback"
        );
        // ★ ADR-037 D2: Other も Writing head の fallback 識別子で走る。
        assert_eq!(
            head_for(TaskDomain::from(TaskKind::Other))
                .head_id()
                .as_str(),
            "writing_fallback"
        );
    }

    /// Creative は **数値挙動が Writing と完全に同一**である。
    /// 分かれているのは head_id だけ = ゴールデンへの影響はゼロ。
    #[test]
    fn creative_latent_axes_match_writing_head() {
        use crate::analysis::features::Features;
        use crate::analysis::heads::head_for;

        let f = Features {
            f1_flight_time_median: 200.0,
            f3_correction_rate: 0.12,
            f4_burst_length: 6.0,
            f5_pause_count: 3.0,
            f6_pause_after_del_rate: 0.15,
            keys: 0,
            bs_keys: 0,
        };
        let writing = head_for(TaskDomain::Writing);
        let creative = head_for(TaskDomain::WritingFallback);

        for ime_open in [true, false] {
            assert_eq!(
                writing.latent_axes(&f, ime_open),
                creative.latent_axes(&f, ime_open),
                "Creative は Writing head へ流すので数値は一致するはず (ime_open={ime_open})"
            );
        }
        // ★ ADR-037 D2: Other も同じ経路。宣言から通して数値が Writing と一致する。
        let other = head_for(TaskDomain::from(TaskKind::Other));
        for ime_open in [true, false] {
            assert_eq!(
                writing.latent_axes(&f, ime_open),
                other.latent_axes(&f, ime_open),
                "Other は Writing head へ流すので数値は一致するはず (ime_open={ime_open})"
            );
        }
    }

    /// `task_kind` が未知の文字列なら `TaskKind::parse` が None を返し、
    /// 呼び出し側 (`lib.rs` / `bin/replay.rs`) が Writing へフォールバックする。
    /// ★ 既存 Phase1 ログはそもそも `session_meta` を持たないため、この経路が
    ///   ゴールデン 4 本の byte-equal を支えている。
    #[test]
    fn unknown_task_kind_falls_back_to_writing() {
        use crate::analysis::heads::head_for;

        let domain = match TaskKind::parse("hand_writing_on_paper") {
            Some(kind) => TaskDomain::from(kind),
            None => TaskDomain::Writing,
        };
        assert_eq!(domain, TaskDomain::Writing);
        assert_eq!(head_for(domain).head_id().as_str(), "writing");
    }

    // ---- session_meta ----

    #[test]
    fn session_meta_line_main_vibe_coding() {
        // condition / label_pool 省略時は null を出す (旧フィクスチャ互換)。
        let line = format_session_meta_line(
            1_700_000_000_000,
            Track::Main,
            TaskKind::VibeCoding,
            true,
            None,
            None,
            HeadId::CodingV0,
        );
        assert_eq!(
            line,
            r#"{"type":"session_meta","track":"main","task_kind":"vibe_coding","intervention_enabled":true,"condition":null,"label_pool":null,"head_id":"coding_v0","ts":1700000000000}"#
        );
    }

    #[test]
    fn session_meta_line_exploratory_track() {
        let line = format_session_meta_line(
            42,
            Track::Exploratory,
            TaskKind::Argumentative,
            false,
            None,
            None,
            HeadId::Writing,
        );
        assert_eq!(
            line,
            r#"{"type":"session_meta","track":"exploratory","task_kind":"argumentative","intervention_enabled":false,"condition":null,"label_pool":null,"head_id":"writing","ts":42}"#
        );
    }

    /// ★ ADR-037: O1 で `other` を宣言したときの `session_meta` 行。
    /// `task_kind` が `other`、`head_id` が `writing_fallback` で刻まれる。
    #[test]
    fn session_meta_line_other_uses_writing_fallback() {
        let kind = TaskKind::Other;
        let line = format_session_meta_line(
            9,
            Track::Main,
            kind,
            false,
            None,
            None,
            crate::analysis::heads::head_for(TaskDomain::from(kind)).head_id(),
        );
        assert_eq!(
            line,
            r#"{"type":"session_meta","track":"main","task_kind":"other","intervention_enabled":false,"condition":null,"label_pool":null,"head_id":"writing_fallback","ts":9}"#
        );
    }

    #[test]
    fn session_meta_line_with_condition_and_label_pool() {
        let line = format_session_meta_line(
            7,
            Track::Main,
            TaskKind::Creative,
            true,
            Some(Condition::BlindCalibration),
            Some(LabelPool::CalibrationBlind),
            HeadId::WritingFallback,
        );
        assert_eq!(
            line,
            r#"{"type":"session_meta","track":"main","task_kind":"creative","intervention_enabled":true,"condition":"blind_calibration","label_pool":"calibration_blind","head_id":"writing_fallback","ts":7}"#
        );
    }

    // ---- feat ----

    #[test]
    fn feat_line_fixes_field_order_and_precision() {
        // ⚠️★★★ 既存フィールドの位置と小数桁数はゴールデンの byte-equal 契約。
        // Tier 0 の keys / bs_keys は **行末に append** され、既存部分を 1 文字も動かさない。
        // ★ 全フィールドに異なる値を入れて、取り違え (p_inc↔p_stuck 等) も検出できるようにする。
        let line = format_feat_line(&FeatLine {
            timestamp: 1_700_000_001_000,
            f1: 104.567,   // {:.2} → 104.57
            f3: 0.333_333, // {:.4} → 0.3333
            f4: 4.25,      // {:.2} → 4.25
            f5: 2.0,       // {:.1} → 2.0
            f6: 0.5,       // {:.4} → 0.5000
            p_flow: 0.6,
            p_inc: 0.3,
            p_stuck: 0.1,
            raw_x: 0.123_456, // {:.4} → 0.1235 (四捨五入)
            raw_y: 0.7,
            ewma_x: 0.25,
            ewma_y: 0.8,
            obs: 13,
            alpha: 0.3, // {:.2} → 0.30
            keys: 9,
            bs_keys: 3,
        });
        assert_eq!(
            line,
            r#"{"type":"feat","t":1700000001000,"f1":104.57,"f3":0.3333,"f4":4.25,"f5":2.0,"f6":0.5000,"p_flow":0.6000,"p_inc":0.3000,"p_stuck":0.1000,"raw_x":0.1235,"raw_y":0.7000,"ewma_x":0.2500,"ewma_y":0.8000,"obs":13,"alpha":0.30,"keys":9,"bs_keys":3}"#
        );
    }

    #[test]
    fn feat_line_records_key_counts_as_integers_only() {
        // ★ Tier 0 は「打鍵の数」のみ。文字内容・VK 生値は 1 バイトも入らない (data-privacy)。
        // 0 打のウィンドウでも null ではなく 0 を書く (書くときは常に値を書く)。
        let line = format_feat_line(&FeatLine {
            timestamp: 1,
            f1: 0.0,
            f3: 0.0,
            f4: 0.0,
            f5: 0.0,
            f6: 0.0,
            p_flow: 0.34,
            p_inc: 0.33,
            p_stuck: 0.33,
            raw_x: 0.0,
            raw_y: 0.0,
            ewma_x: 0.0,
            ewma_y: 0.0,
            obs: 0,
            alpha: 0.0,
            keys: 0,
            bs_keys: 0,
        });
        assert!(line.ends_with(r#""keys":0,"bs_keys":0}"#));
    }

    // ---- paste / intervention_response ----

    #[test]
    fn paste_line_with_and_without_chars() {
        assert_eq!(
            format_paste_line(1234, Some(42)),
            r#"{"type":"paste","t":1234,"external_paste_chars":42}"#
        );
        assert_eq!(
            format_paste_line(5678, None),
            r#"{"type":"paste","t":5678,"external_paste_chars":null}"#
        );
    }

    #[test]
    fn intervention_response_line_basic() {
        // Nudge dismiss (elapsed_ms=None) は従来出力と byte 同一 (後方互換)。
        assert_eq!(
            format_intervention_response_line(99, "nudge", DismissReason::WantToStruggle, None),
            r#"{"type":"intervention_response","t":99,"action":"nudge","reason":"want_to_struggle"}"#
        );
    }

    /// ⚠️★★★ **旧 `intervention_response_line_wall_with_elapsed` を置き換えた**
    /// (Wall 削除・2026-08-23)。★ 旧テストは Wall の早期解除/通常解除で `elapsed_ms` を
    /// 検査していた。
    ///
    /// ⚠️ **`elapsed_ms` を書く経路は Wall だけだった**ので、現状 **production では常に `None`** である。
    /// ★ フォーマット自体は additive に残す（NDJSON schema で `elapsed_ms` は optional）ので、
    /// **書式の契約だけをここで固定する**。⚠️ 使う経路が復活しないなら次の整理で落とす候補。
    #[test]
    fn intervention_response_line_can_still_carry_elapsed_ms() {
        assert_eq!(
            format_intervention_response_line(
                12345,
                "nudge",
                DismissReason::JustClose,
                Some(45_000)
            ),
            r#"{"type":"intervention_response","t":12345,"action":"nudge","reason":"just_close","elapsed_ms":45000}"#
        );
    }

    #[test]
    fn new_enums_roundtrip() {
        for r in [
            DismissReason::NotStuck,
            DismissReason::WantToStruggle,
            DismissReason::JustClose,
            DismissReason::Silent,
        ] {
            assert_eq!(DismissReason::parse(r.as_str()), Some(r));
        }
        for c in [
            Condition::BlindCalibration,
            Condition::A,
            Condition::B,
            Condition::Nudge,
            Condition::Defer,
            Condition::Baseline,
        ] {
            assert_eq!(Condition::parse(c.as_str()), Some(c));
        }
        for p in [LabelPool::CalibrationBlind, LabelPool::PostIntervention] {
            assert_eq!(LabelPool::parse(p.as_str()), Some(p));
        }
        assert_eq!(DismissReason::parse("nope"), None);
        assert_eq!(Condition::parse(""), None);
        assert_eq!(LabelPool::parse("pool"), None);
    }

    // ---- probe_assignment ----

    #[test]
    fn probe_assignment_line_basic() {
        let line =
            format_probe_assignment_line("p-001", 1_700_000_000_000, 95_000, ProbeStratum::Random);
        assert_eq!(
            line,
            r#"{"type":"probe_assignment","probe_id":"p-001","scheduled_ts":1700000000000,"session_elapsed_ms":95000,"stratum":"random"}"#
        );
    }

    #[test]
    fn probe_assignment_line_escapes_probe_id() {
        // probe_id は生成済み不透明 ID の想定だが、escape で JSON injection を防ぐ。
        let line = format_probe_assignment_line("a\"b", 1, 2, ProbeStratum::Resumption);
        assert_eq!(
            line,
            r#"{"type":"probe_assignment","probe_id":"a\"b","scheduled_ts":1,"session_elapsed_ms":2,"stratum":"resumption"}"#
        );
    }

    // ---- realtime_label ----

    #[test]
    fn realtime_label_line_answered_random_probe() {
        let entry = LogEntry::realtime_label_answered(
            1_700_000_000_000,
            &ProbeRef::RandomProbe {
                probe_id: "p-001".to_string(),
            },
            3,
            4,
            2500,
            1_699_999_969_000,
            1_699_999_999_000,
        );
        let LogEntry::RealtimeLabel {
            timestamp,
            probe_id,
            source,
            q1_friction,
            q2_progress,
            answered,
            skip_reason,
            latency_ms,
            analysis_window_start_ms,
            analysis_window_end_ms,
            debug: _,
        } = entry
        else {
            panic!("expected RealtimeLabel");
        };
        let line = format_realtime_label_line(
            timestamp,
            probe_id.as_deref(),
            source,
            q1_friction,
            q2_progress,
            answered,
            skip_reason,
            latency_ms,
            analysis_window_start_ms,
            analysis_window_end_ms,
        );
        assert_eq!(
            line,
            r#"{"type":"realtime_label","probe_id":"p-001","source":"random_probe","q1_friction":3,"q2_progress":4,"answered":true,"skip_reason":"none","latency_ms":2500,"analysis_window_start_ms":1699999969000,"analysis_window_end_ms":1699999999000,"ts":1700000000000}"#
        );
    }

    #[test]
    fn realtime_label_answered_clamps_q_to_1_5() {
        let entry = LogEntry::realtime_label_answered(
            1,
            &ProbeRef::SelfMarker,
            0, // → 1
            9, // → 5
            0,
            0,
            0,
        );
        let LogEntry::RealtimeLabel {
            q1_friction,
            q2_progress,
            ..
        } = entry
        else {
            panic!("expected RealtimeLabel");
        };
        assert_eq!(q1_friction, Some(1));
        assert_eq!(q2_progress, Some(5));
    }

    #[test]
    fn realtime_label_self_marker_has_null_probe_id() {
        let entry = LogEntry::realtime_label_answered(1, &ProbeRef::SelfMarker, 2, 2, 0, 0, 0);
        let LogEntry::RealtimeLabel {
            probe_id, source, ..
        } = entry
        else {
            panic!("expected RealtimeLabel");
        };
        assert_eq!(probe_id, None);
        assert_eq!(source, ProbeSource::SelfMarker);
        // フォーマット時に probe_id が null になる。
        let line = format_realtime_label_line(
            1,
            None,
            ProbeSource::SelfMarker,
            Some(2),
            Some(2),
            true,
            SkipReason::None,
            0,
            0,
            0,
        );
        assert!(line.contains(r#""probe_id":null"#));
        assert!(line.contains(r#""source":"self_marker""#));
    }

    #[test]
    fn realtime_label_skipped_has_null_q_and_reason() {
        let entry = LogEntry::realtime_label_skipped(
            7,
            &ProbeRef::RandomProbe {
                probe_id: "p-9".to_string(),
            },
            SkipReason::DontRemember,
            800,
            0,
            0,
        );
        let LogEntry::RealtimeLabel {
            probe_id,
            q1_friction,
            q2_progress,
            answered,
            skip_reason,
            ..
        } = entry
        else {
            panic!("expected RealtimeLabel");
        };
        assert_eq!(probe_id.as_deref(), Some("p-9"));
        assert_eq!(q1_friction, None);
        assert_eq!(q2_progress, None);
        assert!(!answered);
        assert_eq!(skip_reason, SkipReason::DontRemember);

        let line = format_realtime_label_line(
            7,
            Some("p-9"),
            ProbeSource::RandomProbe,
            None,
            None,
            false,
            SkipReason::DontRemember,
            800,
            0,
            0,
        );
        assert_eq!(
            line,
            r#"{"type":"realtime_label","probe_id":"p-9","source":"random_probe","q1_friction":null,"q2_progress":null,"answered":false,"skip_reason":"dont_remember","latency_ms":800,"analysis_window_start_ms":0,"analysis_window_end_ms":0,"ts":7}"#
        );
    }

    #[test]
    fn realtime_label_skipped_rejects_reason_none() {
        // skip なのに skip_reason=None は不整合 → Dismissed に正規化する。
        let entry =
            LogEntry::realtime_label_skipped(1, &ProbeRef::SelfMarker, SkipReason::None, 0, 0, 0);
        let LogEntry::RealtimeLabel { skip_reason, .. } = entry else {
            panic!("expected RealtimeLabel");
        };
        assert_eq!(skip_reason, SkipReason::Dismissed);
    }

    // ---- vignette_response ----

    #[test]
    fn vignette_response_line_basic() {
        let line = format_vignette_response_line(
            1_700_000_000_000,
            "v2f1",
            ExpectedQuadrant::Flow,
            2,
            5,
            8_400,
            3,
        );
        assert_eq!(
            line,
            r#"{"type":"vignette_response","vignette_id":"v2f1","expected_quadrant":"flow","q1_friction":2,"q2_progress":5,"elapsed_ms":8400,"changes":3,"ts":1700000000000}"#
        );
    }

    #[test]
    fn vignette_response_line_idle_quadrant() {
        let line = format_vignette_response_line(99, "v2d2", ExpectedQuadrant::Idle, 1, 1, 0, 2);
        assert_eq!(
            line,
            r#"{"type":"vignette_response","vignette_id":"v2d2","expected_quadrant":"idle","q1_friction":1,"q2_progress":1,"elapsed_ms":0,"changes":2,"ts":99}"#
        );
    }

    #[test]
    fn vignette_response_constructor_clamps_q_to_1_5() {
        // DC-4: 構築子経由で q1/q2 が 1..=5 に clamp される (0→1, 9→5)。
        let entry = LogEntry::vignette_response(
            7,
            "v2s1".to_string(),
            ExpectedQuadrant::Stuck,
            0,
            9,
            1_200,
            4,
        );
        let LogEntry::VignetteResponse {
            q1_friction,
            q2_progress,
            ..
        } = entry
        else {
            panic!("expected VignetteResponse");
        };
        assert_eq!(q1_friction, 1);
        assert_eq!(q2_progress, 5);
    }

    /// 付随 enum の `as_str()` 値を **リテラルで固定**する。`schema_dto.rs` の DTO enum は
    /// `#[serde(rename_all = "snake_case")]` で同じ文字列を生成するが、両側は手書きのため
    /// CI の schema drift check (= DTO 側 emit_schema vs current.json) では logger 側 `as_str`
    /// のタイポ (例 "vibecoding") を検知できない。NDJSON 実出力と schema の整合を守る砦。
    #[test]
    fn new_enum_as_str_matches_schema_snake_case() {
        assert_eq!(Track::Main.as_str(), "main");
        assert_eq!(Track::Exploratory.as_str(), "exploratory");
        assert_eq!(TaskKind::Argumentative.as_str(), "argumentative");
        assert_eq!(TaskKind::Correspondence.as_str(), "correspondence");
        assert_eq!(TaskKind::Creative.as_str(), "creative");
        assert_eq!(TaskKind::VibeCoding.as_str(), "vibe_coding");
        assert_eq!(TaskKind::Other.as_str(), "other");
        assert_eq!(ProbeSource::RandomProbe.as_str(), "random_probe");
        assert_eq!(ProbeSource::SelfMarker.as_str(), "self_marker");
        assert_eq!(SkipReason::None.as_str(), "none");
        assert_eq!(SkipReason::DontRemember.as_str(), "dont_remember");
        assert_eq!(SkipReason::Dismissed.as_str(), "dismissed");
        assert_eq!(SkipReason::Superseded.as_str(), "superseded");
        assert_eq!(ExpectedQuadrant::Flow.as_str(), "flow");
        assert_eq!(ExpectedQuadrant::Stuck.as_str(), "stuck");
        assert_eq!(ExpectedQuadrant::Incubation.as_str(), "incubation");
        assert_eq!(ExpectedQuadrant::Idle.as_str(), "idle");
    }

    /// writer ループの match アーム経由 (LogEntry → 実ファイル) の end-to-end テスト。
    /// format 関数の単体テストでは捕捉できない **アーム内の引数取り違え** (例: フラグ同士の
    /// intervention_enabled の入れ替え) を read-back で守る。
    #[test]
    fn writer_loop_emits_new_variants_to_file() {
        let mut path = std::env::temp_dir();
        path.push(format!(
            "gse_probe_schema_test_{}.ndjson",
            std::process::id()
        ));
        let (_logger, tx, shutdown_rx, _status) = SessionLogger::start(path.clone(), None);

        tx.send(LogEntry::SessionMeta {
            timestamp: 1000,
            track: Track::Main,
            task_kind: TaskKind::VibeCoding,
            intervention_enabled: true,
            condition: Some(Condition::BlindCalibration),
            label_pool: Some(LabelPool::CalibrationBlind),
            head_id: HeadId::CodingV0,
        })
        .unwrap();
        tx.send(LogEntry::InterventionResponse {
            timestamp: 1500,
            action: "nudge".to_string(),
            reason: DismissReason::NotStuck,
            elapsed_ms: None,
        })
        .unwrap();
        tx.send(LogEntry::ProbeAssignment {
            probe_id: "p-1".to_string(),
            scheduled_ts: 2000,
            session_elapsed_ms: 1000,
            stratum: ProbeStratum::Random,
            debug: false,
        })
        .unwrap();
        tx.send(LogEntry::activity_label_answered(
            &crate::o1::activity_label_allowed(true, true).expect("門を通る"),
            4500,
            Some("p-1"),
            ActivityCategory::Conversation,
            120,
            4200,
            4500,
        ))
        .unwrap();
        tx.send(LogEntry::realtime_label_answered(
            3000,
            &ProbeRef::RandomProbe {
                probe_id: "p-1".to_string(),
            },
            3,
            4,
            500,
            2969,
            2999,
        ))
        .unwrap();
        tx.send(LogEntry::VignetteResponse {
            timestamp: 4000,
            vignette_id: "v2s1".to_string(),
            expected_quadrant: ExpectedQuadrant::Stuck,
            q1_friction: 5,
            q2_progress: 1,
            elapsed_ms: 6_500,
            changes: 5,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();

        // End 処理 (flush + close) 完了を待つ。
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let contents = fs::read_to_string(&path).expect("read back log file");
        let _ = fs::remove_file(&path);

        assert!(contents.contains(
            r#"{"type":"session_meta","track":"main","task_kind":"vibe_coding","intervention_enabled":true,"condition":"blind_calibration","label_pool":"calibration_blind","head_id":"coding_v0","ts":1000}"#
        ), "session_meta 行が不正 (引数取り違えの可能性):\n{contents}");
        assert!(
            contents.contains(
                r#"{"type":"intervention_response","t":1500,"action":"nudge","reason":"not_stuck"}"#
            ),
            "intervention_response (nudge) 行が不正:\n{contents}"
        );
        assert!(contents.contains(
            r#"{"type":"probe_assignment","probe_id":"p-1","scheduled_ts":2000,"session_elapsed_ms":1000,"stratum":"random"}"#
        ), "probe_assignment 行が不正:\n{contents}");
        assert!(contents.contains(
            r#"{"type":"realtime_label","probe_id":"p-1","source":"random_probe","q1_friction":3,"q2_progress":4,"answered":true,"skip_reason":"none","latency_ms":500,"analysis_window_start_ms":2969,"analysis_window_end_ms":2999,"ts":3000}"#
        ), "realtime_label 行が不正:\n{contents}");
        assert!(contents.contains(
            r#"{"type":"vignette_response","vignette_id":"v2s1","expected_quadrant":"stuck","q1_friction":5,"q2_progress":1,"elapsed_ms":6500,"changes":5,"ts":4000}"#
        ), "vignette_response 行が不正:\n{contents}");
        // ⚠️★★★ ADR-031 D6: **時刻キーは `"t"`**。★ `"ts"` にすると区間指定削除で消えない。
        assert!(contents.contains(
            r#"{"type":"activity_label","t":4500,"probe_id":"p-1","category":"conversation","answered":true,"latency_ms":120,"recall_window_start_ms":4200,"recall_window_end_ms":4500}"#
        ), "activity_label 行が不正 (★ 時刻キーが t でないと区間指定削除で消えない):
{contents}");
    }

    /// ペーストイベントが NDJSON に「時刻のみ」で記録され、クリップボードの中身に
    /// 相当するフィールド (text/content/data 等) が一切出力されないことを read-back で保証する
    /// (data-privacy: 回数のみ・中身禁止)。
    #[test]
    fn writer_loop_emits_paste_event_count_only() {
        let mut path = std::env::temp_dir();
        path.push(format!(
            "gse_paste_schema_test_{}.ndjson",
            std::process::id()
        ));
        let (_logger, tx, shutdown_rx, _status) = SessionLogger::start(path.clone(), None);

        tx.send(LogEntry::Paste {
            timestamp: 1234,
            external_paste_chars: Some(42),
        })
        .unwrap();
        tx.send(LogEntry::Paste {
            timestamp: 5678,
            external_paste_chars: None,
        })
        .unwrap();
        tx.send(LogEntry::End).unwrap();

        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");

        let contents = fs::read_to_string(&path).expect("read back log file");
        let _ = fs::remove_file(&path);

        // 1 ペースト = 1 行・時刻 + 文字数のみ。回数は行数で算出できる。
        assert!(
            contents.contains(r#"{"type":"paste","t":1234,"external_paste_chars":42}"#),
            "paste 行が不正:\n{contents}"
        );
        assert!(
            contents.contains(r#"{"type":"paste","t":5678,"external_paste_chars":null}"#),
            "paste 行が不正:\n{contents}"
        );
        let paste_lines = contents
            .lines()
            .filter(|l| l.contains(r#""type":"paste""#))
            .count();
        assert_eq!(paste_lines, 2, "ペースト回数=行数が一致しない:\n{contents}");

        // クリップボードの中身に相当するキーが NDJSON に存在しないこと (中身記録禁止)。
        // external_paste_chars は文字数 (整数) のみで中身ではない (どの forbidden 部分文字列も含まない)。
        for forbidden in ["text", "content", "data", "clipboard", "payload"] {
            assert!(
                !contents.contains(forbidden),
                "paste ログに中身相当フィールド '{forbidden}' が混入:\n{contents}"
            );
        }
    }

    // --- 参加者 ID 解決 / バリデーション ---

    #[test]
    fn participant_id_accepts_canonical_and_extended() {
        // 参加者 ID 規約 (P000/P003 等) と allowlist 内の拡張形を許可
        assert!(is_valid_participant_id("P000"));
        assert!(is_valid_participant_id("P003"));
        assert!(is_valid_participant_id("P123"));
        assert!(is_valid_participant_id("pilot_01"));
        assert!(is_valid_participant_id("a-b_C9"));
    }

    #[test]
    fn participant_id_rejects_empty() {
        assert!(!is_valid_participant_id(""));
    }

    #[test]
    fn participant_id_rejects_path_traversal() {
        // パストラバーサル / パス区切りは構造的に拒否
        assert!(!is_valid_participant_id("."));
        assert!(!is_valid_participant_id(".."));
        assert!(!is_valid_participant_id("../secret"));
        assert!(!is_valid_participant_id("..\\secret"));
        assert!(!is_valid_participant_id("a/b"));
        assert!(!is_valid_participant_id("a\\b"));
        assert!(!is_valid_participant_id("P000/../P001"));
    }

    #[test]
    fn participant_id_rejects_special_chars() {
        assert!(!is_valid_participant_id("P 000")); // 空白
        assert!(!is_valid_participant_id("P\0")); // null
        assert!(!is_valid_participant_id("P000\n")); // 改行
        assert!(!is_valid_participant_id("P:000")); // ドライブ/コロン
        assert!(!is_valid_participant_id("~")); // ホーム展開記号
        assert!(!is_valid_participant_id("$HOME")); // 変数展開記号
    }

    #[test]
    fn participant_id_length_boundary() {
        let max = "P".repeat(MAX_PARTICIPANT_ID_LEN);
        assert!(is_valid_participant_id(&max)); // 64 は OK
        let over = "P".repeat(MAX_PARTICIPANT_ID_LEN + 1);
        assert!(!is_valid_participant_id(&over)); // 65 は NG
    }

    #[test]
    fn participant_id_rejects_windows_reserved_names() {
        // 大文字小文字を問わず予約デバイス名は拒否
        for name in ["CON", "con", "Nul", "PRN", "aux", "COM1", "lpt9"] {
            assert!(!is_valid_participant_id(name), "{name} は拒否されるべき");
        }
        // 予約名を部分に含むだけ (完全一致でない) なら許可
        assert!(is_valid_participant_id("CON1"));
        assert!(is_valid_participant_id("CONSOLE"));
        assert!(is_valid_participant_id("P_CON"));
        assert!(is_valid_participant_id("COM10")); // 予約は COM1..=COM9 のみ
    }

    #[test]
    fn first_valid_id_prefers_first() {
        assert_eq!(
            first_valid_id(&[Some("P001"), Some("P002")]).as_deref(),
            Some("P001")
        );
    }

    #[test]
    fn first_valid_id_skips_invalid_to_next() {
        // 先頭が未設定 / 不正なら後続へ
        assert_eq!(
            first_valid_id(&[None, Some("P002")]).as_deref(),
            Some("P002")
        );
        assert_eq!(
            first_valid_id(&[Some("../bad"), Some("P002")]).as_deref(),
            Some("P002")
        );
    }

    #[test]
    fn first_valid_id_none_when_all_absent_or_invalid() {
        // すべて未設定 / 不正なら None (呼び出し側が自動生成 / P000 に委ねる)
        assert_eq!(first_valid_id(&[None, None]), None);
        assert_eq!(first_valid_id(&[Some(""), Some("..")]), None);
    }

    #[test]
    fn first_valid_id_trims_whitespace() {
        // 前後空白は trim してから検証
        assert_eq!(first_valid_id(&[Some("  P005  ")]).as_deref(), Some("P005"));
    }

    // --- 自動生成 (Part 2 / D4) ---

    #[test]
    fn generated_id_has_expected_format() {
        let id = generate_participant_id();
        // `P` + 12 桁 hex = 13 文字。allowlist を必ず通過する。
        assert_eq!(id.len(), 13, "P + 12 hex = 13 文字: {id}");
        assert!(id.starts_with('P'), "先頭は P: {id}");
        assert!(
            id[1..].bytes().all(|b| b.is_ascii_hexdigit()),
            "P 以降は hex のみ: {id}"
        );
        assert!(
            is_valid_participant_id(&id),
            "生成 ID は is_valid_participant_id を通過する: {id}"
        );
    }

    #[test]
    fn generated_id_is_not_constant() {
        // 乱数由来であること (定数フォールバックの退行検知)。48bit から複数引いて
        // 全て同一になる確率は無視できる。
        let ids: std::collections::HashSet<String> =
            (0..50).map(|_| generate_participant_id()).collect();
        assert!(ids.len() > 1, "生成 ID が乱数化されていない: {ids:?}");
    }

    // --- 解決順 (Part 2 / D4): 永続化値 → env → 自動生成 ---

    #[test]
    fn resolve_with_store_prefers_persisted_over_env_and_generated() {
        let r = resolve_with_store(Some("Pstored"), Some("P001"), Some("P002"), "Pgenerated");
        assert_eq!(r, Resolution::Existing("Pstored".to_string()));
    }

    #[test]
    fn resolve_with_store_env_primary_over_secondary_and_generated() {
        // 永続化値が無ければ GSE_PARTICIPANT_ID → GSE_PID の順。
        let r = resolve_with_store(None, Some("P001"), Some("P002"), "Pgenerated");
        assert_eq!(r, Resolution::Existing("P001".to_string()));
        let r = resolve_with_store(None, Some("../bad"), Some("P002"), "Pgenerated");
        assert_eq!(r, Resolution::Existing("P002".to_string()));
    }

    #[test]
    fn resolve_with_store_env_is_not_persisted() {
        // env 由来の値は `Existing` で返る = 呼び出し側は永続化しない (D4 ③)。
        // `Generated` でないことを型レベルで保証する。
        let r = resolve_with_store(None, Some("P003"), None, "Pgenerated");
        assert_eq!(r, Resolution::Existing("P003".to_string()));
        assert!(
            !matches!(r, Resolution::Generated(_)),
            "env 値は Generated にならない (永続化対象でない)"
        );
    }

    #[test]
    fn resolve_with_store_generates_when_all_absent_or_invalid() {
        // 永続化値も env も無い / 不正 → 自動生成 ID を Generated で返す (永続化対象)。
        let r = resolve_with_store(None, None, None, "Pgenerated");
        assert_eq!(r, Resolution::Generated("Pgenerated".to_string()));
        let r = resolve_with_store(Some("  "), Some("../x"), Some(""), "Pgenerated");
        assert_eq!(r, Resolution::Generated("Pgenerated".to_string()));
    }

    #[test]
    fn resolve_with_store_skips_invalid_persisted_to_env() {
        // 永続化値が壊れていても env が妥当ならそちらを採用 (再永続化はしない)。
        let r = resolve_with_store(Some("../evil"), Some("P007"), None, "Pgenerated");
        assert_eq!(r, Resolution::Existing("P007".to_string()));
    }

    // --- 永続化 I/O 往復 (Part 2 / D4): env を触らず一時ファイルで結線を検証 ---

    #[test]
    fn persist_and_load_roundtrip_without_env() {
        // env / home を汚さないため、明示パス経由の `persist_id_to`/`load_id_from` で
        // 「生成 → 永続 → 再読込で同一 ID」「不在 → None」「不正値 → reject」「上書き」を検証する。
        let mut dir = std::env::temp_dir();
        dir.push(format!("gse_pid_roundtrip_{}", std::process::id()));
        let path = dir.join("participant_id");

        // 生成 ID を永続化し、再読込で同一値が返る (= D4「再起動でも不変」の核)。
        let id = generate_participant_id();
        persist_id_to(&path, &id).expect("persist should succeed");
        assert_eq!(load_id_from(&path).as_deref(), Some(id.as_str()));

        // 上書き (atomic rename) で値が更新される。
        persist_id_to(&path, "P000").expect("overwrite should succeed");
        assert_eq!(load_id_from(&path).as_deref(), Some("P000"));

        // 手編集で不正値が混入しても trim 後に reject → None (path injection 防御の往復確認)。
        fs::write(&path, "../evil").expect("write bad value");
        assert_eq!(load_id_from(&path), None);

        // ファイル不在は None。
        fs::remove_file(&path).expect("remove");
        assert_eq!(load_id_from(&path), None);

        let _ = fs::remove_dir_all(&dir);
    }

    /// 書いた行が無いまま期限を過ぎても、次の待ちが 0 にならない（2026-10-30）。
    ///
    /// 0 になると記録のスレッドが `recv_timeout(0)` で回り続け、1 コアを使い切る
    /// （何も届かない間と、一時停止中に届いた行を全部落とす間に起きた）。
    #[test]
    fn flush_clock_idle_past_deadline_does_not_spin() {
        let t0 = Instant::now();
        let interval = Duration::from_secs(5);
        let mut c = FlushClock::new(interval, t0);
        let t1 = t0 + Duration::from_secs(6);
        assert!(!c.on_tick(t1, false), "書いた行が無いのに flush しない");
        assert!(
            c.wait(t1) > Duration::ZERO,
            "期限を過ぎた後の待ちが 0 のまま: {:?}",
            c.wait(t1)
        );
        assert_eq!(c.wait(t1), interval);
    }

    /// 書いた行は期限で flush し、期限の前は flush しない（従来の約束）。
    #[test]
    fn flush_clock_flushes_dirty_at_deadline_only() {
        let t0 = Instant::now();
        let interval = Duration::from_secs(5);
        let mut c = FlushClock::new(interval, t0);
        assert!(!c.on_tick(t0 + Duration::from_secs(4), true));
        assert_eq!(c.wait(t0 + Duration::from_secs(4)), Duration::from_secs(1));
        let t5 = t0 + interval;
        assert!(c.on_tick(t5, true));
        assert_eq!(c.wait(t5), interval);
    }

    /// 期限を待たずに flush した箇所（`recording_pause` など）は時計を合わせる。
    #[test]
    fn flush_clock_reset_restarts_interval() {
        let t0 = Instant::now();
        let interval = Duration::from_secs(5);
        let mut c = FlushClock::new(interval, t0);
        let t3 = t0 + Duration::from_secs(3);
        c.reset(t3);
        assert_eq!(c.wait(t3), interval);
        assert!(
            !c.on_tick(t0 + interval, true),
            "reset の後 5 秒たつまで flush しない"
        );
    }

    /// 一時停止中に届いた行を落とし続けても、記録のスレッドが空回りしない（2026-10-30）。
    ///
    /// `FlushClock` 単体のテストはループからの呼び方の回帰を捕まえないので、実際のループの
    /// 周回数を数える。期限（5 秒）を越えるまで動かすので 6 秒あまりかかる。
    /// 直す前は 5 秒を過ぎたところで 1 コアを使い切っていた（周回数は桁違いに増える）。
    #[test]
    fn paused_logger_does_not_spin_past_flush_deadline() {
        let p = rot_test_path("paused_spin", 1);
        let (logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);
        tx.send(LogEntry::RecordingPause {
            timestamp: 1_700_000_000_000,
            paused: true,
        })
        .unwrap();
        // 一時停止の行を処理し終えた時刻を取る（2 周目に入っている）。時計はそれより前に作られて
        // いるので、ここから 5.5 秒たてば期限は必ず過ぎている（スレッドの起動が遅れても）。
        let paused_at = wait_for_iters(&logger, 2);
        // 500ms ごとに 13 行。どれも一時停止のゲートで落とされる。
        for i in 0..13u64 {
            std::thread::sleep(Duration::from_millis(500));
            tx.send(LogEntry::FocusTransition {
                timestamp: 1_700_000_000_001 + i,
            })
            .unwrap();
        }
        let rest = Duration::from_millis(5_500).saturating_sub(paused_at.elapsed());
        std::thread::sleep(rest);
        // 届いた 14 行を処理し終えている（1 周目 + 14 行）。
        wait_for_iters(&logger, 15);
        let iters = logger.loop_iters.load(Ordering::Relaxed);
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");
        drop(logger);
        let _ = fs::remove_file(&p);

        // 届いた行 14 本と、期限ごとの数回だけ回ればよい。
        assert!(iters < 200, "記録のスレッドが空回りしている: {iters} 周");
    }

    /// 書いた行は、終了・一時停止・ローテートを待たずに期限（5 秒）で書き出される（2026-10-30）。
    ///
    /// `FlushClock` 単体のテストは「flush せよ」の戻り値しか見ないので、実際のループで
    /// ファイルに出ることを確かめる。6 秒あまりかかる。
    #[test]
    fn logger_flushes_written_line_at_deadline() {
        let p = rot_test_path("deadline_flush", 1);
        let (logger, tx, shutdown_rx, _status) = SessionLogger::start(p.clone(), None);
        tx.send(LogEntry::Key {
            vk_code: 0x41,
            timestamp: 1_700_000_000_000,
            is_press: true,
        })
        .unwrap();
        let sent_at = Instant::now();
        let mut flushed = false;
        while sent_at.elapsed() < Duration::from_secs(8) {
            let c = fs::read_to_string(&p).unwrap_or_default();
            if c.contains(r#""type":"key""#) {
                flushed = true;
                break;
            }
            std::thread::sleep(Duration::from_millis(100));
        }
        tx.send(LogEntry::End).unwrap();
        shutdown_rx
            .recv_timeout(Duration::from_secs(5))
            .expect("logger did not shut down in time");
        drop(logger);
        let _ = fs::remove_file(&p);

        assert!(flushed, "書いた行が 8 秒たってもファイルに出ていない");
    }

    /// 記録のスレッドの周回数が `n` に届くまで待ち、届いた時刻を返す（5 秒で諦める）。
    fn wait_for_iters(logger: &SessionLogger, n: u64) -> Instant {
        let start = Instant::now();
        while logger.loop_iters.load(Ordering::Relaxed) < n {
            assert!(
                start.elapsed() < Duration::from_secs(5),
                "記録のスレッドが {n} 周に届かない"
            );
            std::thread::sleep(Duration::from_millis(1));
        }
        Instant::now()
    }
}
