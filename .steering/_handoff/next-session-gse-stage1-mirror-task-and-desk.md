# 次のセッション（Mac）: 段 1 の鏡の続き —— 本人の課題（縦切り 2）と机上の道具（縦切り 3）

書いた日: 2026-12-02（Mac）。枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-stage1-mirror-task-and-desk.md を読んで、§2 の順で進めて。
```

## 0. ここまで（2026-12-02）

- 縦切り 1a（9865caf8）: `src-tauri/src/analysis/handmark/mirror/`（symbol・render・replay・bound）。記号は窓の打鍵の数の 2^b 段で、描画の状態は記号・窓の番号・種だけの関数（記憶なし）。照合の上限の証明は `.steering/20261202-stage1-mirror/proof.md`。
- 縦切り 1b（cd504608）: 本番の手跡を鏡で描く（`handmark_driver::LIVE_MODE` = b=2・窓 2 秒）。状態は窓につき 1 回。しおりの止めは最後に出した窓の 1 枚。カーソルとクリックの経路は閉じる。TS は前の目標から窓の長さ − 250 ms で寄せる（payload の `span_ms`）。
- 研究者の決定（判断 1〜5・`decisions.md`）: カーソルとクリックは外す。b ∈ {0..4}・窓 ∈ {0.5, 2} 秒の 10 通り。1 日 6 回の試行。課題は全日で行い、日の種類を層にする。設計は /reimagine の v2。常時の手跡は b=2・2 秒。
- push はまだ。v0.1.51 のタグは、鏡と G-GEAR の Windows の直しを一緒に出す（研究者の決定）。

## 1. まず読むもの

- `.steering/20261202-stage1-mirror/` の requirement・design（v2）・decisions・proof・tasklist
- ADR-060 D6・D8: `/Users/johnd/GSE-prototype-adr060/docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md`
- 日の終わりの問いの今の作り（`s1_*.rs` と、その窓）。課題はその直後に置く。

## 2. やること

1. **縦切り 2（本人の課題）**。`/start-task` は済んでいるので、同じ `.steering/20261202-stage1-mirror/` に積む。
   - 純粋な部分 `mirror_task.rs`: 試行のくじ（10 通りから 6 回・種から）、左右の割り当て、再生の元の日の選び方。2 枚の面は、どちらも試行ごとの新しい `MirrorStage`（起点 = 試行の始まり → |D| = w）。今の面は駆動役の打鍵、再生の面は本人の別の日の打鍵の時刻列（端末の中だけで読む）を、同じ `replay_mirror` に通す。
   - 行種 `mirror_trial`: 押した側・正誤・秒数・b・窓の長さ（本文なし）。`schema_dto.rs` に足し、`emit_schema` で `current.json` を作り直す（gse-dataset の同期は main へ移すとき）。正誤は本人に見せない。
   - 課題の窓: 打ち込み欄の文字は保存しない（data-privacy の Skill を読む）。帯は出さない（proof.md §5）。
   - 決めていないこと（研究者に AskUserQuestion で聞く）: 再生の元の日の選び方（直前の日か無作為か）、1 回の試行の長さ（約 10 秒の目安の確定）、課題を飛ばせるか。
2. **縦切り 3（机上の道具）**: 理想の観測者（時刻を持ち相関から当てる・同じ 500 ms の遅れを持つ模型）、攻撃者（時刻を持たず照合・誰か・系の判断・経過）、量だけの予測器。公開データ（KLiCKe・CS1）と本人の記録で、端末の中だけで回す。段の切り方 `R_MAX_MILLI_PER_S`（仮の値 14 打/秒）を、公開データから決め直す（凍結の前・上限には響かない）。
3. **机上のコマ（`analysis/handmark/desk.rs`）**: 今は連続の `state::replay` で描き直す。鏡の版の日の記録を描き直せるようにする（版で分けるか、`handmark_day` の行に印を足すか）。
4. 仕上げ: `/cross-review`（Codex を含む）・code-reviewer・security-checker。

## 3. 残っている確かめ

- 一時停止の間に打鍵が駆動役へ届くか（上限には響かない。判断 2 との整合だけ）。
- 背景の窓は撮影できない（could not create image from window）。打鍵で揺れが変わる様子は画面で見ていない。研究者に見てもらうか、開発版で別の手で確かめる。
- `HandmarkStage.tsx` の寄せの規則は、帯と違って純関数のテストが無い（読んで確かめただけ）。

## 4. 守ること（前のタスクから）

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49・12-08 まで）を止めない。開発版は identifier を変え（`com.johnd.gse-next.devmirror` を使った）、HOME を一時フォルダにする。窓は pid で読む（`CGWindowListCopyWindowInfo`）。AX で押さない。開発版は研究者の打鍵も拾うので、確かめが済んだら pid で止め、一時の HOME を消す。
- 2026-12-02 は `screencapture` が使えた（`-l <窓の番号>` で窓だけ撮れる）。撮ったら必要な所だけ見てすぐ消す。
- `CARGO_TARGET_DIR=$HOME/.cache/gse-target`。空きが 8 GiB 未満なら push の前に `cargo clean`。
- 本人の版で段 1 の同意を押さない。`S1_PROBE_CONSENT_VERSION` を変えない。
- NDJSON の生ログ・打鍵の時刻列を外部の LLM に送らない。
- push は研究者に確かめてから。PR は作らない。決めごとは AskUserQuestion（日本語・推奨つき）。
