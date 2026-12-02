# 次のセッション（Mac）: 段 1 の鏡の続き —— overlay の確かめ・課題の行の配線

書いた日: 2026-12-02（Mac）。枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）。push はしていない。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-stage1-mirror-overlay-and-trials.md を読んで、§2 の順で進めて。
```

## 0. ここまで（2026-12-02）

- session_end の件（判断 21〜23）: 原因は logger ではなく起動時の回収（`o1::close_orphaned_sessions`）。読み手（s1_replay・desk.rs・`scripts/check_collection_continuity.py`）を `ndjson_scan::ended_by_sweep` にそろえた。調停器は 30 日を超える時計の飛びで抑制の行を書かない。コミットは 236d6a09・a68f20f6・97a74c7e・e5090290。
- 鏡の机上の版 3 を新しい道具で回し直した（ccaa6737・notes.md）。読みは変わらない。
- 背景の層の寄せの規則を純関数に切り出した（09be5615）。一時停止の間の打鍵は駆動役へ届かないことを確かめた（tasklist）。
- レビュー: code-reviewer・security-checker・/cross-review（Claude と Codex）の指摘は直した。残した限界は判断 22〜23。

## 1. まず読むもの

- `.steering/20261202-stage1-mirror/decisions.md` 判断 21〜23・tasklist

## 2. やること

1. **本物の overlay で課題と背景の層を見てもらう（研究者）**: 開発版は `GSE_DEBUG=1 GSE_DEBUG_MIRROR_TASK=1`（一時の HOME・identifier `com.johnd.gse-next.devmirror`）。確かめること: 打ち込み欄に打てるか（非アクティブの NSPanel）・今の面が打鍵で動くか・背景の層の寄せが前と同じに見えるか（09be5615 の切り出し）。
2. **`trial_stimulus` を机上の道具へ配線する**: 課題の行（`mirror_trial`）が溜まってから（12-08 の後の本人の段）。
3. 12-08 の後に鏡の版の記録で M7・M8 を回し直すかは研究者が決める（回すなら conditions.md に新しい版として書く）。

## 3. 残っている確かめ

- gse-dataset の schema の同期は main へ移すとき（`mirror_trial` と meta の `handmark_*`）。
- 同意文書の記録の項目の表に `mirror_trial` が無い（3 名の段の前に改訂する）。
- 手跡の漏れの机上（`experiments/20261115-handmark-leak-desk`）の回 1 は、desk.rs の新しい終わりの規則で重なりが減る（版 2 の条件の切りはそのまま使える）。

## 4. 守ること

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49・12-08 まで）を止めない。開発版は identifier を変え、HOME を一時フォルダにする。確かめが済んだら pid で止め、一時の HOME を消す。
- `CARGO_TARGET_DIR=$HOME/.cache/gse-target`。空きが 8 GiB 未満なら push の前に `cargo clean`（2026-12-02 の終わりで 13 GiB）。
- 本人の版で段 1 の同意を押さない。`S1_PROBE_CONSENT_VERSION` を変えない。
- NDJSON の生ログ・打鍵の時刻列を外部の LLM に送らない。
- push は研究者に確かめてから。PR は作らない。v0.1.51 のタグは鏡・判断 22〜23・G-GEAR の Windows の直しを一緒に出す。
