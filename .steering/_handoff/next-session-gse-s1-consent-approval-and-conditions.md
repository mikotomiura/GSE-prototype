# 次のセッション（Mac）: 段 1 の同意文書の改訂案（s1-n3-2）の承認と、配る前の条件 16〜27 の実装

書いた日: 2026-12-04（Mac）。研究者が選んだ次のタスク（候補 3 つのうち 1。ほかは「値の枝を main へ入れる」「12-08 の入れ替えの準備」）。
枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-consent-approval-and-conditions.md を読んで、/start-task から進めて。
```

## 0. 状態

- 同意文書の改訂案は書いてある（495e62e3）: `.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md`。未承認。
- 配る前の条件 16〜27 は未実装。中身は同じ改訂案のタスクの記録と、前の引き継ぎ `.steering/_handoff/next-session-gse-s1-main-window-and-consent.md` の §B にある（メモの欄・戻る時の感じ・同意の版 s1-n3-2・課題の再生の元を段 1 に絞る・送ったあとの削除 など）。
- 前のタスク（2026-12-04・`.steering/20261204-s1-freeze-tools/`）で、凍結の道具 2 つを作った（push 済み・4cb9e5df）。
  - 道具 1: `gse-replay --probes --arm-seed`。
  - 道具 2: `experiments/20261204-stage1-arms-analysis/`。
  - 道具 2 の notes.md に「しおりのメモの欄の行種が未実装（条件 16）」と書いた。メモの欄を実装したら、解析の介入の区間（`analysis.py` の `intervention_spans`）にその行種を足す。

## 1. やること

1. /start-task。
2. 改訂案を読み、研究者に承認を求める（承認は研究者・AskUserQuestion で 1 件 1 問）。
3. 承認の後、条件 16〜27 をコードで実装する（Rust・TS。implementation-workflow に従う）。
4. メモの欄の行種ができたら、道具 2 の `intervention_spans` と自己検査を更新する。
5. /cross-review（Codex を加える）。

## 2. 守ること

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49）を止めない。メインの窓を閉じない。12-08 の入れ替えはこのタスクでしない（手順書 `.steering/20261202-stage1-v050-overlay-focus/swap-runbook.md`）。
- 承認の印を勝手に入れない。今の 3 名の同意の版 `s1-n3-1` を書き換えない。
- 同意の印は版をまたいで 1 つ（memory: s1-consent-mark-single-file）。版を上げるときは本人の問いが止まらないか確かめる。
- NDJSON の生ログ・打鍵の時刻列を Codex に送らない（diff だけ）。
- push は研究者に確かめてから。PR は作らない（配布の枝）。
