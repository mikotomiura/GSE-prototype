//! **このビルドが何を記録できるか**を宣言するための単一情報源 (ADR-013 D1 / D2)。
//!
//! ## なぜ要るか
//!
//! ⚠️★★★ 「計器がコホートを跨げなかった」失敗が **2 件**起きている (ADR-013 §Context-1):
//!
//! 1. `keys` / `bs_keys` の配線は 2026-08-16。Phase1 ログはそれ以前なので**存在しない**。
//! 2. `hook_health` / `starved_ms` は Phase1 コホート (63 ファイル) に **1 行も無い**
//!    (記録期間 2026-07-04〜07-24 に対し `liveness.rs` の追加は 2026-08-09 = **収集の 16 日後**)。
//!
//! → ★ 教訓の逐語: **「既存ログにある」は *現行コードが出す* の意味であって、
//! *対象コホートにある* の意味ではない。**
//!
//! ⚠️ これは「規約が無かった」失敗ではない。★ **規約は書いてあったのに適用しなかった**のである。
//! → 人が適用し忘れられる形のままでは 3 件目が起きるので、**ログ自身に刻む**。
//!
//! ## 解析側の機械判定 (ADR-013 D1)
//!
//! | `capabilities` | 該当行の数 | 結論 |
//! |---|---|---|
//! | `unconditional` に有 | 0 行 | ★ **信号が無かった** (測れて、無かった) |
//! | `threshold_gated` に有 | 0 行 | ⚠️★★★ **判定不能** (閾値未達と区別できない) |
//! | 無 | 0 行 | ⚠️ **計器が無かった** (測っていない) ← ★ 2 件の失敗はここ |
//! | 無 | ≥1 行 | ⚠️ **宣言のバグ** → `app_version` で追跡する |
//!
//! ⚠️ **`hmm_version` では代用できない** —— HMM の版であって「何を記録できるか」ではない。
//!
//! ## ⚠️★★★ 導出元は「送出元があるか」であって writer ではない (D2)
//!
//! `LogEntry` の variant / `logger.rs` が書ける行種から導出すると、
//! **送出元を持たない OS で過大申告する** —— variant は両 OS でコンパイルされるからである。
//!
//! ⚠️★★★ **2026-09-11 (issue 008) に例が変わった。** 長らくこの節の実例は
//! 「`ime_shadow` の送出元は Windows 限定」だったが、★ macOS 側にも送出元ができた
//! (`input/ime_compose.rs::drive` → `lib.rs::emit_ime_shadow`) ので **もう実例ではない**。
//! ★ 現在の実例は `secure_input` である —— macOS にしか送出元が無い
//! (`observe_windows.rs::SECURE_INPUT_AVAILABLE = false`)。
//!
//! ⚠️ **過大申告は「計器が無い」を「信号が無い」に化けさせる** ——
//! 本 ADR が防ごうとしている取り違えの、ちょうど裏返しである。
//! → ★ 本モジュールは `#[cfg]` を**反映した**表を持ち、腐りを [`tests`] が機械的に止める。
//!
//! ## ⚠️ 名前が紛らわしいので注意 (★ 2 つの「capabilities」がある)
//!
//! | 何 | 場所 | 意味 |
//! |---|---|---|
//! | **本モジュール** | `src-tauri/src/capabilities.rs` | ★ **収集仕様の自己記述** (`meta.capabilities`)。ADR-013 |
//! | Tauri の権限定義 | `src-tauri/capabilities/` (**ディレクトリ**) | ⚠️ Tauri 2.0 の permission 設定。**無関係** |
//!
//! ★ JSON のフィールド名 `capabilities` は **ADR-013 D1 が凍結している**ので変えない。
//! ⚠️ grep するときは**パスまで見る**こと (`src/capabilities.rs` か `capabilities/` か)。
//!
//! ## ★ OS API は呼ばない
//!
//! `#[cfg]` を見るだけの純粋な宣言表である (先例: `g1.rs`)。
//! `architecture-rules` の「OS 依存は `input/` に閉じる」に抵触しない。

/// NDJSON に現れうる**全**行種 (OS を問わない候補集合)。
///
/// ⚠️ ★ **これは宣言ではない。** 「宣言し忘れ」を検出するための参照点である
/// (実際に宣言するのは [`unconditional`] と [`THRESHOLD_GATED`])。
///
/// ★ `logger.rs` の `"type":"<x>"` リテラルと突き合わせる網羅テストがあるので、
/// 新しい行種を足して**ここへの追加を忘れると赤くなる**。
pub const KNOWN_LINE_TYPES: &[&str] = &[
    "meta",
    "session_start",
    "key",
    "paste",
    "feat",
    "ime_state",
    "ime_shadow",
    "hook_health",
    "starve_window",
    "user_label",
    "review_marker",
    "session_meta",
    "probe_assignment",
    "realtime_label",
    "vignette_response",
    // ⚠️★★★ O1 の**監査 criterion** (ADR-031 D1 / D4)。★ 自己申告の行動カテゴリ 6 択。
    //   ★ `realtime_label` (主データ) とは**別の行種**にしてある —— ⚠️ フィールドとして足すと
    //   `capabilities` に現れず、**「計器が無い」と「答えなかった」が分離できない**。
    "activity_label",
    // 段 1 の問いのカードの進みの手応え（2026-11-28 の判断 23）。`activity_label` と同じ理由で別の行種。
    "progress_label",
    "intervention_decision",
    "intervention_response",
    // ⚠️★★★ O1 (R3): 被験者が記録を止めた / 再開した遷移 (ADR-014 D7-ii)。
    "recording_pause",
    // ⚠️★★★ O1 (R3-a): 非打鍵チャネル (ADR-014 D4 の段 1)。
    //   ★ `secure_input` は **macOS 専用**。⚠️★★★ **2026-09-03 訂正: 旧コメント
    //   「まだ送出元が無い (`observe_macos.rs` はスタブ)」は失効している。**
    //   ★ 送出元は 2026-08-24 に実装済み (`observe_macos.rs` の 1Hz ポーリング。下記
    //   `SECURE_INPUT_AVAILABLE` 分岐と同ファイル L211 のコメントが正)。
    //   ⚠️ Windows は相当 API が無く計器を持てない (`observe_windows.rs` の
    //   `SECURE_INPUT_AVAILABLE = false`)。→ ★ **0 行の意味が OS で違う**。
    //   ⚠️ 陳腐化したまま残ると、提出文書の「macOS は実装済み」と食い違って見える
    //   (★ security-checker L-3 で顕在化した)。
    "focus_transition",
    "pointer_bin",
    "secure_input",
    // EH3（肖像と招待の参加者内比較）: その日の条件と、招待を出した時刻。
    //   EH3 のときだけ `config_gated` に入る（EH3 でない記録の `meta` は 1 byte も変えない・R-L6）。
    "eh3_day",
    "invitation_present",
    // 通常のモード（EH3・O1・G1 でない走行）で招待を許すセッションの条件（ADR-040 D4・タスク B）。
    //   EH3 の条件は `eh3_day` が持つので、EH3 では出さない。
    "invitation_condition",
    // 段 1（ADR-043・M5）: 問いの枠・出さなかった候補・日の終わりの問い。
    //   ★ 2026-11-07（M5 の 2 本目）に送出元（段 1 の駆動役）ができた → 段 1 のときだけ `config_gated`。
    "probe_frame",
    "probe_suppressed",
    "day_question",
    // 段 1 の後期（ADR-051・手跡 PR 1）: 手跡の日ごとの累計の写し。段 1 のときだけ `config_gated`。
    "handmark_day",
    // 段 1 の後期（ADR-059）: しおりを挟んだ・戻した時刻。段 1 のときだけ `config_gated`。
    "shiori",
    // 段 1（ADR-060 D5・条件 16）: しおりのメモの欄を開いていた区間。段 1 のときだけ `config_gated`。
    "shiori_memo",
    // 段 1（ADR-060 D2）: 機会の腕のくじと、誘い（腕 b）の開閉。段 1 のときだけ `config_gated`。
    "probe_arm",
    "probe_invite",
    // 段 1（ADR-060 D4・PC-12）: 右の縁のタブが誘いで実際に伸びた・戻った。段 1 かつタブの窓のある OS のときだけ。
    "s1_tab",
    // 段 1（ADR-060 D6）: 鏡の本人の課題の 1 回の試行。段 1 かつ課題を出す OS（今は macOS）のときだけ。
    "mirror_trial",
];

/// **閾値ゲート付き**の行種 (ADR-013 D1)。
///
/// ⚠️★★★ この群では **0 行は「信号が無かった」を意味しない**。
/// `hook_health` は状態変化時にしか出ず (`lib.rs`)、`starve_window` は
/// `n_lt30 == 0` の窓を出さないので、★ **閾値未達と信号皆無を区別できない**。
///
/// ⚠️ `unconditional` と同じ集合に混ぜてはならない ——
/// **本 ADR が防ごうとした取り違えを、判定表が再導入する** (code-reviewer HIGH)。
pub const THRESHOLD_GATED: &[&str] = &["hook_health", "starve_window"];

/// **設定で丸ごと止まる**行種 (⚠️ 2026-08-19 追加・code-reviewer HIGH)。
///
/// ⚠️★★★ **これを `unconditional` に入れてはならない。**
/// `unconditional` は「0 行 ＝ **信号が無かった**（測れて、無かった）」と読まれる群である。
/// ★ ところが次の 2 つは**設定で送出元ごと止まる**:
///
/// | 行種 | 止まる条件 | 実測 |
/// |---|---|---|
/// | `probe_assignment` / `realtime_label` | ⚠️ **G1 実施中と EH3 では常に止まる**（段 1 では今のスレッドの代わりに段 1 の駆動役が書き、問いへの同意が無ければ止まる） | `lib.rs`: `probes_disabled = disabled_by_env \|\| disabled_by_g1.is_some() \|\| disabled_by_eh3 \|\| disabled_by_s1` |
/// | `intervention_decision` / `intervention_response` | ⚠️ **`intervention_enabled=false` では常に止まる**（盲検較正・O1・EH3、★ ADR-040 D1 で既定も false） | `lib.rs`: `if !INTERVENTION_ENABLED { return safe_default(); }` |
///
/// → ⚠️★★★ **G1 ログを D1 の判定表に掛けると `probe_assignment` 0 行が
/// 「信号が無かった」という *偽の結論* になる。** ★ しかもこれは「計器が無い」より質が悪い
/// —— **測ったふりをする**からである。
///
/// ★ `threshold_gated` を分けた理屈（「0 行は判定不能」）は、閾値だけでなく
/// **設定ゲート**にもそのまま当てはまる。→ **第 3 群として分ける。**
///
/// ⚠️★★★ **2026-08-22 追加: `ime_shadow` もここに入る**（★ 実測で判明）。
///
/// ★ `ime_shadow` は `IME_ACTIVE` が `true` になったときにだけ出る。
/// ⚠️★★★ **以下は Windows 経路の記述である** (2026-09-11 に限定を明記)。
/// ★ macOS は `IME_ACTIVE` ではなく**打鍵の状態機械**が行を出すので、
/// **Space を一度も押さなくても行が出る** (`input/ime_compose.rs` のモジュール doc)。
/// ⚠️★ **2026-08-23 訂正**: 旧文は「その `true` を書くのは
/// **`hook_windows.rs` の WinEvent コールバック 1 か所だけ**である」と書いていたが、
/// ★ 現在は **2 か所**ある —— 文書化された `EVENT_OBJECT_IME_*` 経路と、
/// **cloak/uncloak 経路** (`input/ime_cloak.rs` + `ime_windows.rs::spawn_cloak_resolver_thread`)。
/// ⚠️ 2 つは `hook.rs::LEGACY_IME_EVENT_MS` で**排他**にしてある (同時には駆動しない)。
/// ⚠️★★★ ところが実機計測（2026-08-22・`examples/ime_winevent_probe.rs`）で
/// **`EVENT_OBJECT_IME_SHOW/HIDE/CHANGE`(0x8027-0x8029) が 60 秒間 1 件も飛ばない**ことが分かった
/// —— 同じ時間に `TEXTSELECTIONCHANGED` 298 件・`VALUECHANGE` 246 件・
/// `CREATE`/`DESTROY` 各 680 件が飛んでおり、**日本語入力は確かに行われていた**。
/// ★ この Windows 11 の IME は候補 UI を**汎用イベント**で表現し、MSAA の IME イベントを上げない。
///
/// → ⚠️ **`ime_shadow` は「環境（IME / アプリ）によって丸ごと出ない」**。
/// ★ `unconditional`（0 行 ＝ 信号が無かった）に置くと **「測れて、無かった」という偽の結論**になる。
/// ⚠️ これは ADR-013 が防ごうとした**過大申告**そのものである。
///
/// ⚠️ **「原理的に不可能」ではない**（別の IME / アプリなら上がりうる）ので、
/// ★ `config_gated`（**0 行は判定不能**）が正しい群である。
///
/// ⚠️★★★ **2026-08-22 追試: 「WinEvent の代わりに EnumWindows で駆動する」案は潰れた。**
/// ★ `ime_windows.rs` には検出の第 2 経路 (`is_ime_candidate_window_visible`) があり、
/// これは生きているので **`IME_ACTIVE` の駆動源をそちらへ移せば `ime_shadow` が復活する**
/// ように見える。⚠️ **実機で測ったら 0 だった。**
///
/// ★ **実測 (60 秒 × 2 回・2 回目の値)**:
/// **検出 0 / 2400 回 (0.0%)・立ち上がり 0**、本番相当の 100ms 間引きでも **0 / 600**。
/// ★ 同時に取った可視トップレベル窓のセンサスに **`Candidate` を含むクラス名は 1 件も無い**。
///
/// ⚠️★★★ **「候補 UI がトップレベル窓に無い」とまでは実測できていない。**
/// ★ 対立仮説がある —— `Windows.UI.Core.CoreWindow` が **600/600 で常時可視**かつ
/// 窓レベル `SHOW` 20 件 / `HIDE` 0 件であり、これは
/// 「候補 UI は**常駐トップレベル窓**で、表示/非表示ではなく **DWM の cloak/uncloak** で
/// 出入りしている」とも整合する（⚠️ `IsWindowVisible` は cloaked な窓に **TRUE** を返す）。
///
/// ★ **ただし結論は対立仮説のどちらでも変わらない**:
/// - 仮説 A（トップレベル窓に無い）→ `EnumWindows` は列挙対象外なので**見えない**。
/// - 仮説 B（常駐窓を cloak している）→ **常時可視なので可視性が信号を運ばない。**
///   ⚠️ そのクラス名を網に入れると**常時 true** になり、
///   `excludes_language_bar_and_imm32_system_window` が固定した
///   **「分析が永久停止する」事故を再発させる。**
///
/// → ★ **どちらにせよ `IsWindowVisible` ＋ クラス名では変換中と非変換中を分離できない。**
/// ★ つまり第 2 経路は「まだ試していない当て」ではなく、**試して外れた当て**である。
///
/// # ⚠️★★★ 2026-08-23: cloak 経路を入れた。**それでも `config_gated` は据え置く**
///
/// ★ 上の「仮説 B（常駐窓を cloak している）」が **実測で確定した**
/// (`findings-enumwindows-probe.md` §15-16)。→ ★ `IME_ACTIVE` を
/// `EVENT_OBJECT_CLOAKED`/`UNCLOAKED` ＋ クラス完全一致 `IME` で駆動し直し、
/// **`ime_shadow` は実際に出るようになった**。
///
/// ⚠️★★★ **それでも `unconditional` へは戻さない。** 理由:
///
/// | # | ⚠️ 未解決 |
/// |---|---|
/// | 1 | ★ **1 台・1 アプリでしか確認していない。** 被験者環境で再現するかは未検証 |
/// | 2 | ⚠️ cloak が飛ぶのは**候補ウィンドウが出るとき**であって、ローマ字入力中ではない —— ★ 「変換しない打ち方」の被験者では 0 行になりうる |
/// | 3 | ⚠️~~macOS には送出元が構造的に無い~~ → ★ **2026-09-11 (issue 008) に解消**。ただし `dwell_ms` は**打鍵推論**である |
///
/// ⚠️★★★ **0 行の意味は OS で違う** (2026-09-11・security-checker MEDIUM):
///
/// | OS | 0 行が意味しうること |
/// |---|---|
/// | Windows | ★ 候補ウィンドウが出る変換をしなかった (⚠️ 上の 2 —— 「変換しない打ち方」) / 計器が上がらない環境だった (上の 1) |
/// | macOS | ⚠️ **`IME_OPEN` が一度も立たなかった** (日本語入力をしなかった / ANSI 環境で TIS ポーリングが取りこぼした)。★ **「変換しない打ち方」では 0 行にならない** —— かな入力を確定するたびに 1 行出るため |
///
/// → ★ **0 行は依然「判定不能」であって「信号が無かった」ではない。**
/// ⚠️ 複数台で再現を確認するまで `config_gated` のまま据え置く。
///
/// ★ 詳細: `.steering/20260821-workspace-behavior-triage/findings-instrument-defects.md`
/// ★ EnumWindows 追試: `.steering/20260822-ime-active-rewiring/findings-enumwindows-probe.md`
/// ★ cloak 経路の復旧: `.steering/20260823-ime-active-cloak-rewiring/`
pub fn config_gated() -> Vec<&'static str> {
    let mut v = vec![
        "probe_assignment",
        "realtime_label",
        "intervention_decision",
        "intervention_response",
    ];
    // ⚠️★★★ **2026-09-11 (issue 008): `#[cfg(target_os = "windows")]` を外した。**
    //   ★ macOS 側に送出元ができた (`input/ime_compose.rs::drive` → `lib.rs::emit_ime_shadow`)。
    //   ⚠️ **`config_gated` のままである** —— 上の表 3 項目のうち
    //   「3 = macOS には送出元が構造的に無い」は解消したが、1 (1 台でしか確認していない) と
    //   2 (変換しない打ち方では 0 行) は残っている。★ 0 行は依然「判定不能」。
    //
    // ⚠️★★★ **由来は OS で違う** (★ 解析時に必ず知っている必要がある):
    //   Windows = 窓イベント (`EVENT_OBJECT_IME_*` / DWM cloak) から `dwell_ms` を取る。
    //   macOS   = **打鍵の状態機械**から取る (`ime_compose`)。`nav` / `abandon` は両 OS とも打鍵。
    //
    // ⚠️★★★ **由来だけでなく「母数」も違う** (2026-09-11・security-checker MEDIUM):
    //   | | Windows | macOS |
    //   |---|---|---|
    //   | 1 行になる変換 | 候補ウィンドウが出たもの | ★ かな入力の一区切り**すべて** (Space 不要) |
    //   | `nav` を数える区間 | `IME_ACTIVE` 中 | ★ 変換セッション全体 |
    //   | `abandon` に入るもの | 候補表示中の ESC | ★ **候補を出さずに捨てた ESC も入る** |
    //   → ⚠️ **`abandon` 率を OS 間で直接比べてはならない。**
    //   → ★ 行型は両 OS 共通のまま、由来は **この宣言と `meta` 行の OS** で判別する
    //     (2026-09-11 研究者判断。⚠️ 行に由来フィールドは足さない)。
    //   ⚠️ `survey-input-channels.md §3.2` 逐語「**同じ `IME_ACTIVE` フィールドでも
    //   Win=観測値 / mac=推定値であり、両 OS のデータを混ぜて学習・評価してはならない。**」
    v.push("ime_shadow");

    // ⚠️★★★ **O1 (R3-a) の非打鍵チャネルは `config_gated` に置く。**
    //
    // ★ なぜ `unconditional` ではないのか:
    // - ⚠️ 計器の設置は**実行時に失敗しうる** (`SetWinEventHook` / `RegisterRawInputDevices`)。
    //   → ★ `unconditional` に置くと、設置に失敗した端末の 0 行が
    //   **「測れて、無かった」という偽の結論**になる (`ime_shadow` を移した理由と同型)。
    // - ⚠️ `pointer_bin` は**ゼロ抑制**されるので、そもそも「無活動 = 0 行」である。
    // → ★ **0 行は判定不能**、が正しい読みである。
    //
    // ⚠️ 宣言は **`observe` 側の実装有無と 1 対 1** にする (★ 過大申告を作らない)。
    if crate::input::observe::FOCUS_AVAILABLE {
        v.push("focus_transition");
    }
    if crate::input::observe::POINTER_AVAILABLE {
        v.push("pointer_bin");
    }
    // ⚠️★★★ 2026-08-24: macOS 側の送出元を実装したので `SECURE_INPUT_AVAILABLE` を見て push する。
    if crate::input::observe::SECURE_INPUT_AVAILABLE {
        v.push("secure_input");
    }
    v.extend(eh3_line_types(crate::eh3::is_eh3()));
    v.extend(s1_line_types(crate::s1::is_s1()));
    v.extend(s1_tab_line_types(crate::s1::is_s1(), HAS_S1_TAB_WINDOW));
    v.extend(mirror_trial_line_types(crate::s1::is_s1(), HAS_MIRROR_TASK));
    v.extend(normal_invitation_line_types(
        crate::eh3::is_eh3(),
        crate::o1::is_o1(),
        crate::g1_mode().is_some(),
    ));

    v.sort_unstable();
    v
}

/// EH3 のときだけ宣言する行種 (純関数)。
///
/// `config_gated` に置く: EH3 でない走行では送出元が丸ごと止まるので、0 行は「判定不能」である。
/// EH3 でないときは何も足さない（O1 / G1 / 通常運用の `meta.capabilities` は従来と同じ文字列・R-L6）。
///
/// 送出元: `eh3_day` は分析スレッドの稼働日の台帳、`invitation_present` は招待の状態機械
/// （`lib.rs` の `InvitationRunner`）。
fn eh3_line_types(eh3: bool) -> Vec<&'static str> {
    if eh3 {
        vec!["eh3_day", "invitation_present"]
    } else {
        Vec::new()
    }
}

/// 段 1 のときだけ宣言する行種 (純関数・ADR-043・M5 の 2 本目)。
///
/// `config_gated` に置く: 問いへの本人の同意が無い・取り消した走行では送出元（段 1 の駆動役と
/// `lib.rs` の段 1 のコマンド）が止まるので、0 行は「判定不能」である。
/// 段 1 でないときは何も足さない（印の無い O1 の `meta.capabilities` は従来と同じ文字列）。
/// ⚠️ 6 択（`activity_label`）は段 1 だけで書く（O1 だけでは同意の門が `None`・ADR-043 D8）。
fn s1_line_types(s1: bool) -> Vec<&'static str> {
    if s1 {
        vec![
            "activity_label",
            "day_question",
            "handmark_day",
            "probe_arm",
            "probe_frame",
            "probe_invite",
            "probe_suppressed",
            "progress_label",
            "shiori",
            "shiori_memo",
        ]
    } else {
        Vec::new()
    }
}

/// このビルドに右の縁のタブの窓（`s1_tab` の送出元）があるか。macOS と Windows（2026-12-02 に Windows の窓を足した）。
const HAS_S1_TAB_WINDOW: bool = cfg!(any(target_os = "macos", windows));

/// 段 1 のタブの提示の行種 (純関数・ADR-060 D4・本タスクの判断 4)。
///
/// 段 1 で、かつタブの窓のある OS のときだけ宣言する。送出元の無い OS で宣言すると、
/// 0 行が「提示されなかった」と読まれる（ADR-013 D2）。`config_gated` に置く（同意が無い走行では出ない）。
fn s1_tab_line_types(s1: bool, has_window: bool) -> Vec<&'static str> {
    if s1 && has_window {
        vec!["s1_tab"]
    } else {
        Vec::new()
    }
}

/// このビルドが鏡の本人の課題（`mirror_trial` の送出元）を出すか。今は macOS だけ（Windows の手跡は別のタスク）。
const HAS_MIRROR_TASK: bool = cfg!(target_os = "macos");

/// 鏡の本人の課題の行種 (純関数・ADR-060 D6・`.steering/20261202-stage1-mirror/` 判断 6〜9)。
///
/// 段 1 で、かつ課題を出す OS のときだけ宣言する。`config_gated` に置く（同意が無い走行・過去の日の記録が
/// 無い日・日の問いが閉じなかった日は出ない）。
fn mirror_trial_line_types(s1: bool, has_task: bool) -> Vec<&'static str> {
    if s1 && has_task {
        vec!["mirror_trial"]
    } else {
        Vec::new()
    }
}

/// 通常のモード（EH3・O1・G1 でない走行）で招待を出せるビルドが宣言する行種 (純関数)。
///
/// `config_gated` に置く: セッションが招待を宣言しない（第 1 週）・契機の設定が読めない走行では送出元が
/// 止まるので、0 行は「判定不能」である。EH3 は `eh3_line_types` が `invitation_present` を宣言するので、
/// ここでは何も足さない（重複させない）。O1・G1 は招待を出さないので何も足さない。
///
/// 送出元: `invitation_present` は招待の状態機械（`lib.rs` の `InvitationRunner`）、
/// `invitation_condition` は `lib.rs` の `record_session_meta`。
fn normal_invitation_line_types(eh3: bool, o1: bool, g1: bool) -> Vec<&'static str> {
    if eh3 || o1 || g1 {
        Vec::new()
    } else {
        vec!["invitation_present", "invitation_condition"]
    }
}

/// ⚠️ ★ **`meta` 行自身**。[`unconditional`] に載せない (その行がこの `meta` なので)。
/// ★ production では参照しない (載せない、という**不在**の宣言なので) — テストだけが使う。
#[cfg(test)]
const SELF_LINE_TYPE: &str = "meta";

/// このビルドで**送出元が実在し、閾値ゲートが無い**行種。
///
/// ⚠️★★★ **`ime_shadow` はここに入らない** —— [`config_gated`] へ移した (2026-08-22)。
pub fn unconditional() -> Vec<&'static str> {
    let mut v = vec![
        "key",
        "feat",
        "paste",
        "ime_state",
        "session_start",
        "session_meta",
        "user_label",
        "review_marker",
        "vignette_response",
        // ⚠️★★★ O1 (R3): `recording_pause` は **`unconditional`** である。
        //   ★ 0 行 = 「**一度も止めなかった**」と読んでよい (`paste` と同じ形)。
        //   ⚠️ `config_gated` に置くと「止めたかどうか判定不能」になり、
        //   ★ **被験者が消した区間と信号が無い区間の区別**という本行の存在理由が消える。
        "recording_pause",
    ];
    // ⚠️★★★ **2026-08-22: `ime_shadow` はここから [`config_gated`] へ移した。**
    //   ★ 実機計測で「環境によって丸ごと出ない」ことが分かったため
    //   (0 行を「信号が無かった」と読ませてはならない)。
    v.sort_unstable();
    v
}

/// アプリの版。
///
/// ⚠️★★★ **粗い semver のみ**を刻む (ADR-013 D6 / security-checker LOW)。
/// ★ git SHA / ビルドホスト名 / ビルド時刻 / マシン GUID / OS ビルド番号は
/// **フィンガープリントになる**ので入れない。
///
/// ## ★ なぜ要るか (本 ADR の発案ではない)
///
/// `experiments/20260801-controlled-friction-task/notes.md:1865` 逐語:
/// 「`hook_health` 行の存在は **v0.1.25 以降**を意味するだけで、v0.1.25 と v0.1.26 を分けない
/// (`liveness.rs` の導入コミットは**両方のタグに含まれる**)。…
/// **アプリ版を `meta` に刻んでいれば機械的に答えが出た。**」
/// → ★ G1 では「版の特定はできなかった」という**回復不能な情報損失**として現れた。
pub fn app_version() -> &'static str {
    env!("CARGO_PKG_VERSION")
}

/// `meta`(session_start) 行に埋め込む `capabilities` オブジェクトの JSON 断片。
///
/// ★ `logger.rs` は float 桁固定のため手書き `writeln!` で NDJSON を組む。
/// ここも同じ流儀で文字列を返す (serde を通さない)。
///
/// ⚠️ 要素は `&'static str` の固定語彙だけなので、**エスケープが要る文字は入りえない**
/// (外部由来の文字列がここへ来る経路を作らないこと)。
pub fn capabilities_json() -> String {
    let quoted = |xs: &[&str]| {
        xs.iter()
            .map(|s| format!("\"{s}\""))
            .collect::<Vec<_>>()
            .join(",")
    };
    format!(
        r#"{{"unconditional":[{}],"threshold_gated":[{}],"config_gated":[{}]}}"#,
        quoted(&unconditional()),
        quoted(THRESHOLD_GATED),
        quoted(&config_gated())
    )
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::BTreeSet;

    /// `logger.rs` のソースに現れる `"type":"<x>"` リテラルを全部拾う。
    ///
    /// ⚠️ ★ **既知の限界**: テスト用フィクスチャ内のリテラルも拾うため**過大側に振れる**。
    /// ★ それは「落ちすぎる」方向であり、**見落とす方向ではない**ので受け入れる (ADR-013 D3-1)。
    fn line_types_in_logger_source() -> BTreeSet<String> {
        const NEEDLE: &str = r#""type":""#;
        // ⚠️★★ **NDJSON の行を書くのは `logger.rs` だけ**という不変条件に依存している
        //   (code-reviewer LOW・2026-08-19)。★ 他のファイルが行を書き始めると
        //   本テストの網から**素通り**するので、その不変条件を下の
        //   [`ndjson_rows_are_written_only_by_logger`] で明示的に固定してある。
        let src = include_str!("logger.rs");
        let mut found = BTreeSet::new();
        let mut rest = src;
        while let Some(i) = rest.find(NEEDLE) {
            rest = &rest[i + NEEDLE.len()..];
            if let Some(end) = rest.find('"') {
                found.insert(rest[..end].to_string());
            }
        }
        found
    }

    fn declared() -> BTreeSet<&'static str> {
        unconditional()
            .into_iter()
            .chain(THRESHOLD_GATED.iter().copied())
            .chain(config_gated())
            .collect()
    }

    /// ★ ADR-013 D3-1 (網羅): `logger.rs` が書ける行種が `KNOWN_LINE_TYPES` から漏れていたら落ちる。
    ///
    /// ⚠️ **これが今回の失敗 (「新しい行種を足したのに宣言を更新し忘れる」) を止める仕掛けである。**
    #[test]
    fn capabilities_covers_every_line_type() {
        let known: BTreeSet<&str> = KNOWN_LINE_TYPES.iter().copied().collect();
        let missing: Vec<_> = line_types_in_logger_source()
            .into_iter()
            .filter(|t| !known.contains(t.as_str()))
            .collect();
        assert!(
            missing.is_empty(),
            "logger.rs が書く行種が KNOWN_LINE_TYPES に無い: {missing:?}\n\
             ★ 行種を足したら capabilities.rs の表も更新すること (ADR-013 D3-1)。"
        );
    }

    /// ⚠️★★★ **NDJSON の行を組み立てるのは `logger.rs` だけ**であることを固定する
    /// (code-reviewer LOW・2026-08-19)。
    ///
    /// ★ [`capabilities_covers_every_line_type`] は `logger.rs` しか走査しない。
    /// → ⚠️ 他のファイルが `{"type":"…"}` を書き始めると、**網羅テストの網から素通り**し、
    /// 「宣言し忘れ」を止められなくなる (＝ 本 ADR の失敗様式が戻る)。
    /// ★ そこで**不変条件そのものをテストにする**。
    ///
    /// ⚠️ 破るときは、走査対象を配列にして両方を見るように直してから破ること。
    #[test]
    fn ndjson_rows_are_written_only_by_logger() {
        // ★ **書き手**の目印は `format!` のエスケープ `{{` である
        //   (`writeln!(w, r#"{{"type":"key",…"#)`)。
        //   ⚠️ **読み手**と混同しないこと —— `packaging.rs` / `reconcile.rs` は
        //   `contains(r#""type":"meta""#)` のように**単一の `{`** で照合しており、
        //   それは行を書いていない (★ 一度これで誤検出した)。
        const NEEDLE: &str = r#"{{"type":""#;
        for (name, src) in [
            ("lib.rs", include_str!("lib.rs")),
            ("submission.rs", include_str!("submission.rs")),
            ("reconcile.rs", include_str!("reconcile.rs")),
            ("packaging.rs", include_str!("packaging.rs")),
        ] {
            assert!(
                !src.contains(NEEDLE),
                "{name} が NDJSON の行種リテラルを持っている。\
                 ★ 行を書くのは logger.rs だけ、という前提が壊れた \
                 (capabilities の網羅テストが素通りする)。"
            );
        }
    }

    /// ★ ADR-013 D3-3b (過大申告の逆アサート): 宣言した行種には**必ず writer がある**。
    ///
    /// ⚠️ **既知の限界**: これは「writer がある」ことしか言わない。
    /// ★ **OS ごとの送出元の有無**は下の対のテスト
    /// ([`ime_shadow_is_declared_only_where_its_emitter_is_compiled`]) が固定する。
    /// ⚠️ さらに「送出元が実在してもバグで一度も呼ばれない」可能性は残る
    /// (ADR-013 Consequences 逐語) → ★ だから `app_version` を併記する。
    #[test]
    fn every_capability_has_a_reachable_emitter() {
        let in_source = line_types_in_logger_source();
        for t in declared() {
            assert!(
                in_source.contains(t),
                "capabilities に {t:?} を宣言しているが logger.rs に writer が無い \
                 (＝過大申告・ADR-013 D3-3b)"
            );
        }
    }

    /// ⚠️★★★ 宣言集合が `KNOWN_LINE_TYPES` を**過不足なく**割ることを固定する。
    ///
    /// ★ `KNOWN = unconditional ∪ threshold_gated ∪ {meta} ∪ (このビルドで送出元が無いもの)`。
    /// ⚠️ 右辺の最後の集合を `#[cfg]` で書き下すので、**OS ごとの過大/過小申告が両方向で落ちる**。
    #[test]
    fn declaration_partitions_known_line_types() {
        // ⚠️★★★ `secure_input` は **Windows には送出元が無い** (Windows に
        //   `EnableSecureEventInput` 相当の API が存在しない・`observe_windows.rs` は常に `None`)。
        // ★ 2026-11-07（M5 の 2 本目）: `activity_label` と段 1 の 3 行種は送出元ができたので
        //   `emitterless` から外し、段 1 のときだけ宣言する（`s1_line_types`・下の `mode_gated`）。
        //   旧検査 `activity_label_has_no_emitter_until_it_is_wired` は ADR-031 D4 の手順どおり消した。
        #[cfg(target_os = "windows")]
        let emitterless: &[&str] = &["secure_input"];
        // ★ 2026-08-24: O1 の非打鍵チャネル (`focus_transition`/`pointer_bin`/`secure_input`) は
        //   macOS 側の送出元を実装したので、この行から外した (`observe_macos.rs`)。
        // ⚠️★★★ 2026-09-11 (issue 008): `ime_shadow` も外した ——
        //   macOS 側の送出元ができた (`ime_compose::drive` → `lib.rs::emit_ime_shadow`)。
        //   → ★ 非 Windows で「送出元が無い行種」は**無くなった**。
        #[cfg(not(target_os = "windows"))]
        let emitterless: &[&str] = &[];
        // EH3・段 1・通常のモードの走行でだけ宣言する行種（送出元はある・テストはどのモードでもない）。
        let mode_gated: &[&str] = &[
            "eh3_day",
            "invitation_present",
            "invitation_condition",
            "activity_label",
            "day_question",
            "handmark_day",
            "probe_arm",
            "probe_frame",
            "probe_invite",
            "probe_suppressed",
            "progress_label",
            "shiori",
            "shiori_memo",
            "s1_tab",
            "mirror_trial",
        ];

        let mut lhs: BTreeSet<&str> = declared();
        lhs.insert(SELF_LINE_TYPE);
        lhs.extend(emitterless.iter().copied());
        lhs.extend(mode_gated.iter().copied());

        let known: BTreeSet<&str> = KNOWN_LINE_TYPES.iter().copied().collect();
        assert_eq!(lhs, known, "宣言集合が KNOWN_LINE_TYPES を割り切っていない");
    }

    /// 段 1 の行種は段 1 のときだけ宣言し、段 1 でないときは何も足さない（引き継ぎ §2 の 1）。
    ///
    /// ★ 2026-11-07: `activity_label_has_no_emitter_until_it_is_wired`（送出元が無いことを固定する検査）を
    ///   消した代わり。宣言には送出元（`lib.rs`）と writer（`logger.rs`）の両方を求める（ADR-013 D2）。
    #[test]
    fn s1_line_types_are_declared_only_in_s1() {
        assert!(s1_line_types(false).is_empty());
        assert_eq!(
            s1_line_types(true),
            vec![
                "activity_label",
                "day_question",
                "handmark_day",
                "probe_arm",
                "probe_frame",
                "probe_invite",
                "probe_suppressed",
                "progress_label",
                "shiori",
                "shiori_memo"
            ]
        );
        // 送出元が lib.rs に実在する
        let lib = include_str!("lib.rs");
        for ctor in [
            "LogEntry::ProbeFrame {",
            "LogEntry::ProbeSuppressed {",
            "LogEntry::DayQuestion(",
            "LogEntry::HandmarkDay(",
            "LogEntry::Shiori {",
            "LogEntry::ShioriMemo(",
            "LogEntry::ProbeArm(",
            "LogEntry::ProbeInvite {",
            // ★ ADR-058 から段 1 は答えた 6 択を書かない（答えは progress_label）。未回答の 6 択は書く
            "LogEntry::activity_label_skipped(",
            "LogEntry::progress_label_answered(",
        ] {
            assert!(lib.contains(ctor), "{ctor} の送出元が lib.rs に無い");
        }
        // 宣言したものには writer がある（過大申告の逆アサート）
        let in_source = line_types_in_logger_source();
        for t in s1_line_types(true) {
            assert!(in_source.contains(t), "{t:?} の writer が logger.rs に無い");
        }
        // EH3 の宣言と重ならない（両方が同時に立つことは無いが、宣言の集合としても分ける）
        for t in s1_line_types(true) {
            assert!(!eh3_line_types(true).contains(&t), "{t:?} が EH3 と重なる");
        }
    }

    /// ★ `s1_tab` は段 1 かつタブの窓のある OS でだけ宣言する（判断 4）。両 OS の対を 1 つのテストで縛る。
    #[test]
    fn s1_tab_is_declared_only_in_s1_with_a_tab_window() {
        assert!(s1_tab_line_types(false, true).is_empty());
        assert!(s1_tab_line_types(false, false).is_empty());
        assert!(
            s1_tab_line_types(true, false).is_empty(),
            "窓の無い OS で宣言しない"
        );
        assert_eq!(s1_tab_line_types(true, true), vec!["s1_tab"]);
        assert_eq!(HAS_S1_TAB_WINDOW, cfg!(any(target_os = "macos", windows)));
        // 送出元（窓の層の見張り）が両 OS にある
        // Windows の CI は CRLF で checkout するので LF にそろえて照合する（2026-12-02）
        let win = include_str!("s1_tab_window.rs").replace("\r\n", "\n");
        assert!(
            win.contains("#[cfg(target_os = \"macos\")]\npub use imp::{apply, resign_key, setup};")
        );
        assert!(win.contains("#[cfg(windows)]\npub use imp_windows::{apply, setup};"));
        assert!(include_str!("s1_tab_window_windows.rs")
            .contains("crate::s1_tab_presence_sample(applied, seen);"));
        // 送出元と writer がある
        assert!(include_str!("lib.rs").contains("LogEntry::S1Tab("));
        assert!(line_types_in_logger_source().contains("s1_tab"));
        assert!(!s1_line_types(true).contains(&"s1_tab"));
    }

    /// ★ `mirror_trial` は段 1 かつ課題を出す OS（macOS）でだけ宣言する。送出元と writer がある。
    #[test]
    fn mirror_trial_is_declared_only_in_s1_with_the_task() {
        assert!(mirror_trial_line_types(false, true).is_empty());
        assert!(mirror_trial_line_types(true, false).is_empty());
        assert_eq!(mirror_trial_line_types(true, true), vec!["mirror_trial"]);
        assert_eq!(HAS_MIRROR_TASK, cfg!(target_os = "macos"));
        assert!(include_str!("lib.rs").contains("LogEntry::MirrorTrial("));
        assert!(line_types_in_logger_source().contains("mirror_trial"));
        assert!(!s1_line_types(true).contains(&"mirror_trial"));
    }

    /// ★ ADR-013 D3-2 (OS 対): `ime_shadow` は **両 OS で**宣言される。
    ///
    /// ⚠️★★★ **2026-09-11 (issue 008) に反転した。** 旧版は
    /// 「`ime_shadow` は **Windows でのみ**宣言される」を固定し、`lib.rs` の
    /// `fn emit_ime_shadow` の直前に `#[cfg(target_os = "windows")]` が**在ること**を
    /// ソース文字列で確かめていた。★ いまは **無いこと**を確かめる。
    ///
    /// ⚠️ 根拠は `docs/agent-shared.md` 逐語「**OS ごとに規則が違うロジックは両 OS に対のテストを置く**」
    /// (★ 2026-08-10 に macOS 前提のテストが Windows CI で赤になった実績がある)。
    ///
    /// ★ 併せて **送出元が両 OS に在ること**をソースの実物で確かめる ——
    /// 宣言と実装が別々に動いて食い違う経路を塞ぐ (ADR-013 §Context-4)。
    #[test]
    fn ime_shadow_is_declared_on_both_oses_because_both_have_an_emitter() {
        assert!(
            declared().contains("ime_shadow"),
            "ime_shadow が宣言されていない (両 OS に送出元がある・ADR-013 D2/D3-2)"
        );

        // ★ 送出元が **もう Windows 限定ではない**ことを、ソースの実物で確かめる。
        let lib_src = include_str!("lib.rs");
        let at = lib_src
            .find("fn emit_ime_shadow(")
            .expect("emit_ime_shadow が lib.rs に無い");
        // ⚠️ ★ **バイト数で切らない** —— 直前は日本語コメントなので、
        //   `at - 48` が文字境界に落ちず panic する (2026-08-19 に実際に踏んだ)。
        let head = &lib_src[..at];
        let start = head
            .char_indices()
            .rev()
            .take(48)
            .last()
            .map(|(i, _)| i)
            .unwrap_or(0);
        let preceding = &head[start..];
        assert!(
            !preceding.contains(r#"#[cfg(target_os = "windows")]"#),
            "emit_ime_shadow が再び Windows 限定になった。             ★ capabilities の宣言も見直すこと (ADR-013 D2)。直前の文字列: {preceding:?}"
        );

        // ★ macOS 側の送出元 (Atomic を駆動する層) が実在することも確かめる。
        //   ⚠️ `include_str!` は `#[cfg]` と無関係に読めるので、**Windows の CI でも走る**。
        let compose_src = include_str!("input/ime_compose.rs");
        assert!(
            compose_src.contains("IME_SHADOW_READY.store(true, Ordering::Release)"),
            "ime_compose に READY を立てる送出元が無い (macOS の ime_shadow が 0 行になる)。             ⚠️ 書式変更 (rustfmt / 変数名) で落ちた場合は、送出元の実在を確かめたうえで             この assert の文字列を直すこと (ADR-013 §Context-4 の様式)"
        );
        let hook_mac_src = include_str!("input/hook_macos.rs");
        assert!(
            hook_mac_src.contains("ime_compose::drive("),
            "hook_macos が ime_compose::drive を呼んでいない (状態機械が回らない)"
        );
    }

    /// EH3 の行種は EH3 のときだけ宣言し、EH3 でないときは何も足さない（R-L6）。
    #[test]
    fn eh3_line_types_are_declared_only_in_eh3() {
        assert!(eh3_line_types(false).is_empty());
        assert_eq!(eh3_line_types(true), vec!["eh3_day", "invitation_present"]);
        // 送出元が lib.rs に実在する（writer だけで宣言しない・ADR-013 D2）
        let lib = include_str!("lib.rs");
        assert!(lib.contains("LogEntry::Eh3Day {"), "eh3_day の送出元が無い");
        assert!(
            lib.contains("LogEntry::InvitationPresent {"),
            "invitation_present の送出元が無い"
        );
        // 宣言したものには writer がある（過大申告の逆アサート）
        let in_source = line_types_in_logger_source();
        for t in eh3_line_types(true) {
            assert!(in_source.contains(t), "{t:?} の writer が logger.rs に無い");
        }
    }

    /// 通常のモードの招待の行種は、EH3・O1・G1 でない走行だけが宣言する。EH3 の宣言と重ならない。
    #[test]
    fn normal_invitation_line_types_are_declared_only_in_normal_mode() {
        assert_eq!(
            normal_invitation_line_types(false, false, false),
            vec!["invitation_present", "invitation_condition"]
        );
        assert!(normal_invitation_line_types(true, false, false).is_empty());
        assert!(normal_invitation_line_types(false, true, false).is_empty());
        assert!(normal_invitation_line_types(false, false, true).is_empty());
        // EH3 の宣言と重ならない（`meta.capabilities` に同じ行種が 2 度出ない）
        for (e, o, g) in [(true, false, false), (false, false, false)] {
            let a = eh3_line_types(e);
            let b = normal_invitation_line_types(e, o, g);
            assert!(a.iter().all(|t| !b.contains(t)));
        }
        // 送出元が lib.rs に実在する（writer だけで宣言しない・ADR-013 D2）
        let lib = include_str!("lib.rs");
        assert!(
            lib.contains("LogEntry::InvitationCondition {"),
            "invitation_condition の送出元が無い"
        );
        let in_source = line_types_in_logger_source();
        for t in normal_invitation_line_types(false, false, false) {
            assert!(in_source.contains(t), "{t:?} の writer が logger.rs に無い");
        }
    }

    /// ⚠️ 3 群は互いに素であること (混ぜると判定表が壊れる・ADR-013 D1)。
    #[test]
    fn capability_groups_are_disjoint() {
        let u: BTreeSet<&str> = unconditional().into_iter().collect();
        for t in THRESHOLD_GATED.iter().copied().chain(config_gated()) {
            assert!(!u.contains(&t), "{t:?} が unconditional と重複している");
        }
        for t in config_gated() {
            assert!(
                !THRESHOLD_GATED.contains(&t),
                "{t:?} が threshold_gated と重複している"
            );
        }
        assert_eq!(u.len(), unconditional().len(), "unconditional に重複がある");
        assert!(
            !u.contains(SELF_LINE_TYPE),
            "meta 行自身を capabilities に載せてはならない (ADR-013 D1)"
        );
    }

    /// ⚠️★★★ **設定で止まる行種を `unconditional` に置かない** (code-reviewer HIGH・2026-08-19)。
    ///
    /// ★ `unconditional` は「0 行 ＝ **信号が無かった**」と読まれる群である。
    /// ⚠️ G1 では probe 系が、盲検較正では intervention 系が **設定で丸ごと止まる**ので、
    /// そこに置くと **G1 ログが「測れて、無かった」という偽の結論**を機械的に出す。
    /// → ★ **「計器が無い」より質が悪い** (測ったふりをする)。
    #[test]
    fn config_gated_line_types_are_not_declared_unconditional() {
        let u: BTreeSet<&str> = unconditional().into_iter().collect();
        for t in [
            "probe_assignment",      // ⚠️ G1 実施中は probes_disabled で常に 0 行
            "realtime_label",        // ⚠️ 同上
            "intervention_decision", // ⚠️ intervention_enabled=false で常に 0 行
            "intervention_response", // ⚠️ 同上
        ] {
            assert!(
                !u.contains(t),
                "{t:?} は設定で止まるので unconditional に置いてはならない"
            );
            assert!(config_gated().contains(&t), "{t:?} が config_gated に無い");
        }
    }

    /// ⚠️★★★ **`ime_shadow` を `unconditional` に戻させない** (2026-08-22)。
    ///
    /// ★ 実機計測（`examples/ime_winevent_probe.rs`）で、この Windows 11 の IME が
    /// **`EVENT_OBJECT_IME_SHOW/HIDE/CHANGE` を 1 件も上げない**ことが分かった
    /// （⚠️ 同じ 60 秒に `TEXTSELECTIONCHANGED` 298 件・`VALUECHANGE` 246 件が飛んでおり、
    /// **日本語入力は確かに行われていた**）。
    /// → ⚠️ `IME_ACTIVE` が `true` にならず `ime_shadow` は **0 行**になる。
    ///
    /// ★ `unconditional` に置くと「**測れて、無かった**」という**偽の結論**を機械的に出す。
    /// ⚠️ ADR-013 が防ごうとした**過大申告**そのものである。
    ///
    /// ⚠️★★★ **2026-09-11 (issue 008): `#[cfg(target_os = "windows")]` を外した。**
    /// ★ macOS にも送出元ができたので、この不変条件は**両 OS で守る**。
    #[test]
    fn ime_shadow_is_config_gated_not_unconditional() {
        let u: BTreeSet<&str> = unconditional().into_iter().collect();
        assert!(
            !u.contains("ime_shadow"),
            "ime_shadow を unconditional に戻してはならない (0 行が「信号が無かった」と誤読される)"
        );
        assert!(
            config_gated().contains(&"ime_shadow"),
            "ime_shadow が config_gated に無い (0 行は判定不能でなければならない)"
        );
    }

    /// ⚠️★★★ **2026-09-11 (issue 008) に意味が反転したテスト。**
    ///
    /// ★ 旧版は `ime_shadow_is_not_declared_on_non_windows` ——
    /// 「macOS には `emit_ime_shadow` が無いので、どの群にも宣言しない」を固定していた。
    /// ⚠️ **いまは macOS 側にも送出元がある** (`ime_compose::drive` → `emit_ime_shadow`)ので、
    /// ★ 逆向きに固定する: **非 Windows でも宣言されていなければならない**。
    ///
    /// ⚠️ 消さずに反転させるのは、**過小申告**も過大申告と同じ事故だからである ——
    /// 宣言が落ちると、解析側は macOS の `ime_shadow` を「測っていない」と読み、
    /// ★ **実在する行を捨てる**。
    #[test]
    #[cfg(not(target_os = "windows"))]
    fn ime_shadow_is_declared_on_non_windows_too() {
        assert!(
            declared().contains("ime_shadow"),
            "macOS に送出元があるのに ime_shadow が宣言されていない (過小申告・ADR-013 D2)"
        );
    }

    /// ★ `app_version` は**粗い semver** であること (D6)。
    ///
    /// ⚠️ git SHA / ホスト名 / GUID が紛れ込む改変を落とす。
    #[test]
    fn app_version_is_a_coarse_semver() {
        let v = app_version();
        let parts: Vec<_> = v.split('.').collect();
        assert_eq!(parts.len(), 3, "app_version は x.y.z 形式であること: {v}");
        for p in parts {
            assert!(
                !p.is_empty() && p.chars().all(|c| c.is_ascii_digit()),
                "app_version に数字以外が入っている (フィンガープリント禁止・D6): {v}"
            );
        }
    }

    /// ★ JSON 断片の形を固定する (キー順を含む)。
    #[test]
    fn capabilities_json_shape_is_stable() {
        let j = capabilities_json();
        assert!(j.starts_with(r#"{"unconditional":["#), "{j}");
        assert!(
            j.contains(r#""threshold_gated":["hook_health","starve_window"],"config_gated":["#),
            "{j}"
        );
        assert!(j.contains(r#""feat""#) && j.contains(r#""key""#), "{j}");
        // ⚠️ エスケープが要る文字が語彙に入っていないこと。
        assert!(
            !j.contains('\\'),
            "capabilities に要エスケープ文字が入った: {j}"
        );
    }
}
