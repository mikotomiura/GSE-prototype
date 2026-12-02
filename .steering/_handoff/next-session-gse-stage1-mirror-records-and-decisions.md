# 次のセッション（Mac）: 段 1 の鏡の続き —— 研究者の決めごと・本人の記録での机上の道具・机上のコマ

書いた日: 2026-12-02（Mac）。枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-stage1-mirror-records-and-decisions.md を読んで、§2 の順で進めて。
```

## 0. ここまで（2026-12-02）

- 縦切り 2（81cf0705）: 本人の課題。`analysis/handmark/mirror/task.rs`（純粋）・`mirror_task_source.rs`（端末の記録の key 行の時刻だけを読む）・行種 `mirror_trial`・`MirrorTaskCard.tsx`・段 1 の駆動役のカードの種類 `mirror`。研究者の決定は判断 6〜9。
- 縦切り 3（d697993e 条件・5789dc8b 本体）: 段の境を公開データから決めた（`mirror/levels.rs`・エントロピー最大の連続の組・逸脱 1）。描画の速さは段の順位に比例（逸脱 2）。`experiments/20261202-mirror-desk/` で M3〜M6（公開データ）。判断 10〜13。
- 仕上げのレビュー（code-reviewer・security-checker・Codex 2 回）の指摘は直した（tasklist の仕上げ）。提出物では `mirror_trial.source_t0` が `source_back_ms`（選んだ時刻から何 ms 前か）に置き換わる（`analysis/anonymize.rs`）。端末の生の行は絶対時刻のまま。

## 1. まず読むもの

- `.steering/20261202-stage1-mirror/` の decisions（判断 1〜13）・design §7・proof・tasklist
- `experiments/20261202-mirror-desk/notes.md`（結果と逸脱・読み方）と conditions.md

## 2. やること

1. **研究者に決めてもらう（AskUserQuestion・日本語・推奨つき）**: 机上の道具の発見 2 つ。
   - 窓 2 秒・b = 1 が b = 0 の重複になる（再生の区間の条件「2 秒の小区間 5 つがどれも 1 打以上」と窓が重なる）。案: 区間の条件を緩める（例: 5 つのうち 4 つ）・小区間を窓とずらす・条件をそのままにして 10 通りを見直す。
   - b ≥ 2 では天井がほぼ 1（模型でも 0.9 前後）。曲線の中間を取る条件が少ない。案: 試行を短くする（例: 4 秒）・b を {0, 1, 2} に絞り窓を増やす・そのまま。
   - 常時の手跡を 60 秒見ると、候補 1 万の照合で 0.86 当たる（上限は空）。ADR-060 D6 の主張の書き方に響く。
2. **本人の記録での M7（系の判断）・M8（止まってからの経過）**: 記録を開く前に conditions.md に M7・M8 を足してコミットする（`experiments/20261115-handmark-leak-desk/` の C1〜C4 が手本）。記録は repo と gse-dataset に置かない。外部の LLM に送らない。
3. **机上のコマ（`analysis/handmark/desk.rs`）**: 今は連続の `state::replay` で描き直す。鏡の版の日の記録を描き直せるようにする（版で分けるか、`handmark_day` の行に印を足すか）。課題の行（`task_seed`・`trial_t0`・`source_t0`）から実の刺激を作り直す道具も（判断 13）。
4. 本物の overlay で課題を見てもらう（研究者）。overlay は画面の取り込みから外されている（`set_content_protected`）ので撮れない。開発版は `GSE_DEBUG=1 GSE_DEBUG_MIRROR_TASK=1`（一時の HOME・合成の過去の記録・行は書かない）。確かめること: 打ち込み欄に打てるか（非アクティブの NSPanel）・今の面が打鍵で動くか。

## 3. 残っている確かめ

- 一時停止の間に打鍵が駆動役へ届くか（前のタスクから）。
- `HandmarkStage.tsx` の寄せの規則は純関数のテストが無い（前のタスクから）。
- 課題は macOS だけ（`capabilities::HAS_MIRROR_TASK`）。Windows は G-GEAR の別のタスク。
- gse-dataset の schema の同期は main へ移すとき（`mirror_trial` を足した）。
- 同意文書の記録の項目の表に `mirror_trial` が無い（3 名の段の前に改訂する）。

## 4. 守ること（前のタスクから）

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49・12-08 まで）を止めない。開発版は identifier を変え（`com.johnd.gse-next.devmirror`）、HOME を一時フォルダにする。確かめが済んだら pid で止め、一時の HOME を消す。
- `CARGO_TARGET_DIR=$HOME/.cache/gse-target`。空きが 8 GiB 未満なら push の前に `cargo clean`。
- 本人の版で段 1 の同意を押さない。`S1_PROBE_CONSENT_VERSION` を変えない。
- NDJSON の生ログ・打鍵の時刻列を外部の LLM に送らない。
- push は研究者に確かめてから。PR は作らない。v0.1.51 のタグは鏡と G-GEAR の Windows の直しを一緒に出す。
