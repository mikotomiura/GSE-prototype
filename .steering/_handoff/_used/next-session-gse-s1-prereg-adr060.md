# 次のセッション（Mac）: 段 1 の事前登録を ADR-060 に合わせて書き換える（草案・凍結しない）

書いた日: 2026-12-04（Mac）。研究者が選んだ次のタスク（候補 3 つのうち 1）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-prereg-adr060.md を読んで、§0 から進めて。
```

## 0. はじめに（小さな直し・5 分）

- 同意文書の改訂案 `/Users/johnd/GSE-prototype-s1-arms/.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md` の「配る前の条件 26」（送ったあとの研究者側の削除で新しい行種の区間を扱う）を、手跡の累計と同じ扱い（`docs/o1-deletion-ledger.md` の段 1 の節「求めが来たら `redaction.rs` の関数を使う道具を作る」）に書き直す。配る前に要る条件から外し、ledger の段 1 の節に一行足す形にする。研究者の了解済み（2026-12-04「ok」）。
- 枝 `feature/s1-v050` でコミット。push は研究者に確かめてから。

## 1. 背景

- ADR-060（main・PR #450・Proposed）は、段 1 の主の問いを推定器と申告の関係（ADR-043 H1〜H3）から、腕のくじによる 2 つの比べ（D3 の 1 問いの代価・2 誘いの近い効果）と鏡（D6）に置き換えた。Migration 3 は「事前登録の書き換えと同意文書の改訂案を並行して作る」。同意文書の改訂案は 12-03 に書いた（未承認）。
- 事前登録 `docs/preregistration-stage1.md` は 11-03 の草案（値は空欄・凍結していない）で、ADR-060 は入っていない。
- 3 名を始めるまでの順: 本人の段（12-08 に v0.1.52 へ入れ替え・値を決める）→ 事前登録の凍結（attack-me の後）→ 同意文書の承認 → 承認に合わせた実装 → 3 名。凍結は全体の直しが済むまで待つ方針（memory `project-stage1-freeze-held-for-concept`）。

## 2. やること

1. 作業の場所を決める。事前登録の最新は main（f8f963bc・11-25）で、枝 `feature/s1-v050` の写しは古い（11-16 まで）。main から新しい枝（例 `docs/s1-prereg-adr060`）を worktree で切る。本線のチェックアウト `/Users/johnd/GSE-prototype` は別の枝で未コミットが多いので使わない（memory `parallel-sessions-share-checkout`）。どこで書くかを AskUserQuestion で確かめてもよい。
2. `/start-task` で作業記録を作る。
3. 読む: `docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md`（全文。D2・D3・D6・D8・上書きの範囲・決めずに残すもの）、`docs/preregistration-stage1.md`（全文）、ADR-047 D4・D5（1 人ごとの推論）、ADR-043。実装の行種と欄は枝 `feature/s1-v050` の `logger.rs`（`probe_arm`・`probe_invite`・`shiori`・`s1_tab`・`mirror_trial`）と `.steering/20261201-stage1-arms-lottery/design.md`（介入の操作の区間）・`.steering/20261202-stage1-mirror/design.md`（鏡の課題）。
4. 書き換えの草案（凍結しない・値は空欄のまま）:
   - 主の問いを D3 の 1・2 に置き換える。結果の変数（窓の中の止まりの総長・最初の打鍵までの時間（打ち切りあり）・しおりが挟まれたか）、比べ（(a) 対 (c)・(b) 対 (c)）、1 人ごとの推論（MRT の excursion effect を 1 人に当てる・無作為化検定は種から引き直して調停器ごと再生）。
   - 層（無作為の機会と層化の機会を分ける・手跡の on／off・区切りか最中か）と、介入の操作の区間の除き方（カード・メモの欄の区間）。
   - 鏡の判定の規則（本人の曲線・理想の観測者・攻撃者・上限の証明との対）。
   - ADR-043 の H1〜H3 を副か記述へ下げる。ADR-060 の「上書きの範囲」に沿う。
   - 空欄にする値（窓の長さ・タブの値・鏡の b の範囲と試行数・機会の上限など）を一覧にし、本人の段で決める・凍結の前に埋める、と書く。
5. 同意文書の改訂案と突き合わせる（記録の項目・頻度・課題の数）。食い違いがあれば改訂案のほうに印を付けて研究者に聞く。
6. 引用は citation-ssot（ADR-060 が引く [V58]・[V303]〜[V305]・[P643]〜[P650] は登録済み）。
7. attack-me は凍結の前に回すもので、この草案の段階では回さない（回すかは研究者に聞く）。

## 3. 守ること

- 凍結しない。値を推測で埋めない。
- 未決を報告の箇条書きに並べず、AskUserQuestion で 1 件ずつ、推奨と理由を添えて聞く。
- 引き継ぎの範囲を超えて次の作業へ進めない（2026-12-03 に、security-checker の指摘から次々とコードの直しへ進み、研究者に「暴走していないか」と止められた）。区切りで止めて報告する。
- push は研究者に確かめてから。PR は作らない。NDJSON の生ログを外部の LLM に送らない。
