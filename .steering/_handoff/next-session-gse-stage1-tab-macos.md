# 次のセッション（Mac）: 段 1 の右の縁のしおりのタブを macOS で作る（ADR-060 D4・D5）

書いた日: 2026-12-01（Mac）。前のタスクで 3 つの腕のくじを実装し、枝 `feature/s1-arms`（コミット ad8a9243）を push した。このメモは入口で、一次は下の「まず読むもの」。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-stage1-tab-macos.md を読んで、§2 の順で進めて。
```

## 1. なぜ今これか

本人の版は 12-08 まで v0.1.49（しおりだけ）。その後に、腕・タブを入れた版へ入れ替える（ADR-060 D8）。腕 (b) 誘う は、今は記録と信号（`s1_invite_state`）しか無く、画面に何も出ない。タブが無いまま入れ替えると (b) は実質 (c) になり、誘いの比べのデータが取れない。12-08 の入れ替えの道筋で残っているのはタブだけ。

## まず読むもの

1. ADR-060 の D4（タブ）・D5（しおりを前期から全日）: `/Users/johnd/GSE-prototype-adr060/docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md`（枝 `docs/adr-060-stage1-redo`・ローカルだけで push していない）
2. ADR-026（招待を差し出す PC 面の要件 PC-1〜PC-12・M11）: `docs/adr/ADR-026-pc-invitation-surface-requirements.md`
3. ADR-059（しおり）: `docs/adr/ADR-059-shiori-in-stage1-late-period.md`
4. 腕のくじの作業記録: `.steering/20261201-stage1-arms-lottery/`（design.md・decisions.md の判断 1〜10）。誘いの開閉は駆動役 `src-tauri/src/s1_driver.rs`（`InviteOpen`・`invite_tick`・`close_invite`）、信号は `src-tauri/src/lib.rs` の `s1_invite_state { open }`
5. 土台になる既存の窓（どれも macOS）:
   - `src-tauri/src/handmark_edge_strip.rs` と `src/components/HandmarkEdgeStrip.tsx`: 主画面の下の縁の透明な NSPanel。非アクティブ・浮く層・全 Space・全画面の補助・クリック透過・焦点を取らない・見えているかの見張り
   - `src-tauri/src/handmark_stage.rs` 189 行あたり: `sharingType = None` を設定し、読み返して確かめる（fail-closed）
   - しおりの状態と使える日: `src-tauri/src/shiori.rs`（`set_context(available, paused)`）と `lib.rs` の `shiori_set_context`（今は手跡の駆動スレッドが後期の日だけ `available` にする）
6. コンセプトの判断 34〜37（4 段の階層・名前「縁側」）: `/Users/johnd/GSE-prototype/.steering/20261126-gse-concept-field-companion/decisions.md`。タブは「縁側」の名前と画面の縁で重なる（判断 37）

## 2. やること（/start-task から始める）

- 枝: `feature/s1-arms` から `feature/s1-tab` を切る（worktree を新しく作るか、`/Users/johnd/GSE-prototype-s1-arms` で枝を切り替える）。
- **タブの窓（macOS）**: 画面の右の縁の中ほどに、本のしおりのような細いタブを常に置く。
  - 普段は少し出ている。押すと挟む（しおりの `on`）。挟んでいる間は垂れた形と色になり、押すと戻る。
  - 誘い（`s1_invite_state` の `open: true`）の間はゆっくり少し伸び、閉じれば静かに戻る。文字も数も出さない（PC-8・ADR-025 D1）。
  - フォーカスを奪わない。**タブの外のクリックは後ろへ通す**。透明な余白がクリックを奪う型を 2 回踏んでいる（memory `macos-overlay-clickthrough-bug`）。窓はタブの大きさだけにし、伸びるときは窓も伸ばす。
  - 画面共有から外す（`sharingType = None`）。**読み返しだけで「外せた」としない**。macOS の新しい画面収録（ScreenCaptureKit）が `sharingType` を無視する場合がありうるので、実際の画面共有（Chrome の Meet か Zoom）と QuickTime の画面収録で写らないかを研究者と確かめる（ADR-060 決めずに残すもの 1）。
  - 大きさ・伸びる量・伸びる速さは仮の値を design.md に書き、研究者に画面で見てもらって決める（本人の段で凍結）。
- **しおりを前期から全日にする（D5）**: しおりの使える日を、手跡の駆動スレッド（後期だけ）から切り離し、段 1 の問いの同意がある間は全日で使えるようにする。OS に依らない口にする（Windows のタスクがこの口を使う・ADR-059 の決めずに残すもの 2）。手跡の on の日の 1 枚・off の日の印は今のまま（ADR-059 D4・D5）。トレイの項目は予備の入口として残す。
- **押す経路**: タブを押す → しおりの `press`（トレイと同じ経路・ロックの順は `lib.rs` のしおりの節の注釈を守る）。押した入口を記録で分けるか（`shiori.by` の値を足すか）を決める（足すなら schema と再生も）。
- **提示の記録（PC-12）**: 誘いでタブが実際に伸びたことを記録で確かめられるようにする（例: 窓が伸びた・見えていたかを `probe_invite` に足すか別の行）。見えているかの見張りは `handmark_edge_strip.rs` の `occlusionState` の読み方を写す。
- **ADR-026 M11 の検査**: 招待面の最初のコードと同じコミットで入れる。①タブに文字・量を出さない静的検査、②共有状態を読む API を呼ばない、③誘いが開いている間はタブが空でない（PC-12）。
- 記録の行種を足すなら: `logger.rs`・`schema_dto.rs`・`schema/current.json`・`capabilities.rs`・`redaction.rs`・`bin/replay.rs` の読み飛ばし・`s1_replay.rs`（腕のくじのコミット ad8a9243 が手本）。
- 完了時: `/cross-review`（Codex を含む）と security-checker。Codex には「diff の外を読むな・見る箇所」を明記する（1 巡目に 26 万トークン使った・memory `codex-budget-ledger-main-repo`）。

## 3. 守ること

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`）を止めない。本人の試行は 12-08 まで v0.1.49。
- 開発版を動かすとき、同じ名前のプロセスの pid を取り違えて本人の O1 を止めたことがある（memory `jxa-same-name-process-ax-crosstalk`）。AX で押す前に pid を確かめる。
- 本人のアカウントで段 1 の同意を押さない。`S1_PROBE_CONSENT_VERSION` を変えない。
- UI を変えたら、画面を見るまで完了にしない（memory `ui-changes-need-eyes`・`macos-app-visual-check-workflow`）。トレイの後足しの項目は AX で押せないので研究者に押してもらう。
- cargo は `CARGO_TARGET_DIR=$HOME/.cache/gse-target`。空きが 8 GiB 未満なら push の前に `cargo clean`（この Mac は CI の自前ランナー）。
- NDJSON の生ログ・打鍵の内容を外部 LLM に送らない。
- push は研究者に確かめる。PR は作らない。凍結を勧めない。
- 決めてほしいことは、推奨と理由を付けて AskUserQuestion で、日本語で聞く。

## 4. Windows

Windows 版のタブは G-GEAR の別のタスク: `.steering/_handoff/next-session-gse-stage1-tab-windows.md`。この Mac のタスクで、OS に依らない部分（React の部品・押す経路・しおりの全日の口・信号・記録）を先に作って push する。Windows はその後に窓の作りだけを足す。

## 5. 並行で残っているもの（このタスクではしない）

- 事前登録の書き換え（主の問いを ADR-060 D3 に・判断 35 の 3 つの記述）と attack-me。
- 同意文書の改訂案（3 つの腕・タブ・鏡の課題・しおりのメモ・戻る時の感じ）。
- 古い説明の文書の書き換え（縁側・4 段の階層を `docs/agent-shared.md`・研究の位置づけ・ADR-060 D1・デッキに）。
- 縁側の商標の確かめ（J-PlatPat の第 9 類・第 42 類）と、OpenAlex・Semantic Scholar の引き直し（判断 37）。
- gse-dataset の schema の同期（main へ移すとき・腕のくじの判断 6）。
- 鏡（b ビットの描画・課題・Windows 版の手跡）。
