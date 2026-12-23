# 次のセッション: 論文 3 の UB の別の日の試験を実装して回す（判断 36 の後）

> 作成: 2026-12-23（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。
> 親の引き継ぎは `next-session-paper3-jowr-conversion.md`（JoWR への組み替え）。この引き継ぎはその中の UB の部分だけを進める。

## 入口の文

```
.steering/_handoff/next-session-paper3-ub-run.md を読んで、UB の別の日の試験を実装して回して。
```

## いまの状態（一次は下のファイル）

- 条件は凍結済み: `experiments/20261223-paper3-ub-cross-day/conditions.md`（コミット fd54cee5・SEED 2026122301）。記号もコードもまだ無い。条件を読まずに書き始めない。
- 判断 33（合意書の縛り）・34（中身の一次・出来の点数の有無）・35（(3) は限界として書く）・36（条件の分かれ目の理由）は `.steering/20261125-paper3-next-venue/decisions.md`。
- データ: マイドライブの `affective-tactility-keystroke/UB-keystroke-dynamics-dataset/UB_keystroke_dataset.zip`（G: ドライブ・SHA-256 は条件の U1）。前のセッションの展開は scratchpad で消えうる。`$DATA_DIR/ub/`（`C:/gse-public-data/ub/`）へ展開し直す。repo には入れない。
- 手本のコード: `experiments/20261106-tau-mode-candidate/scripts/`（`hmm2.py`・`ml.py`・`data.py`・`selftest.py`）、`experiments/20261104-timeseries-tau-extend/`（行の定義）、`experiments/20261112-selection-split-and-smoothing/scripts/sym.py`（対称の当て直し）。記号化は `papers/per-person-learning/kit/symbols/symbolizer.py` を変えずに使う。adapter は `kit/symbols/adapters/cs1_2021.py` の形。

## すること（この順）

先に: 判断 37。提供元に論文 3 の目的を伝えたか（研究者が送ったか・返事）を研究者に確かめる。返事が無いうちは 1〜4（実データの記号を作らない所）まで。名簿づくり（1）はファイル名だけを使うので進めてよい。

1. `scripts/holdout.py` で取り置きの名簿を作る（条件 U1・群ごとに 22 人）。SHA-256 を notes に書く。これより前に記号を作らない。
2. adapter（`scripts/ub_adapter.py`）と selftest（P-UBMAP・P-UBSPLIT・P-UBHOLD と名指しの変異 m-ub1〜4）を書く。
3. 手本から写したコード（読み込みだけ UB に替える）と、引き継ぐ対照・変異を合成で通す。変えた所を notes に書く。合成の 3 人で時間を測り、見積もりを notes に書く。
4. ここまでを code-reviewer に見せる（範囲と禁止事項と締切を書く・subagent-delegation）。実データの前の直しは判断として decisions.md に書き、条件の末尾に足す。
5. 門 P-UB を通してから本計算。`summary.json`・`tables.md`・`provenance.json` を出す。
6. `notes.md` に結果と読み（条件 U4 の規則どおり・言葉を後から変えない）。
7. `/cross-review`（コードと集計だけ・記号の列と書き手ごとの値は送らない）。

## してはいけないこと

- 凍結した条件・格子・読みの規則を、記号を作った後に変えない（変えるなら止めて研究者に聞く）。
- 取り置いた書き手のファイルを記号化しない・読まない。
- 書き手ごとの値・書き手の番号・範囲の端を repo・補足資料・Zenodo に置かない（合意書・判断 33）。打鍵の並び・記号の列・自由記述の本文を外部の LLM（Codex を含む）に送らない。
- 論文の本文（main.tex）はこの引き継ぎでは触らない。結果を論文に入れるのは JoWR の組み替えの引き継ぎの側。
- `git add -A`・`git add <dir>` を使わない。`.codex/budget.json` をコミットしない。
- 応答は日本語。★・⚠️ を多用しない。
