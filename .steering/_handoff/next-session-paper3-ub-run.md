# 次のセッション: 論文 3 の UB の別の日の試験を実装して回す（判断 36 の後）

> 作成: 2026-12-23（G-GEAR）。更新: 2026-12-25（提供元の可・データの置き場所・ハッシュの書き損じ・JoWR 版への入れ方）。
> 枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。main の checkout `C:\GSE-prototype` には無い。
> 投稿の仕上げの引き継ぎは `next-session-paper3-jowr-submit.md`。UB を先に済ませ、その後で投稿の仕上げへ戻る（2026-12-25 研究者の言: JoWR の返事がまだなので UB を先に）。

## 入口の文

```
.steering/_handoff/next-session-paper3-ub-run.md を読んで、UB の別の日の試験を実装して回して。
```

## いまの状態（一次は下のファイル）

- 提供元の可は取れている（判断 37 の 2026-12-25 の追記）。Upadhyaya 教授が 2026-12-24 19:06 UTC に、論文 3 での使用（集計だけ公開）に "Absolutely. Thanks for letting us know." と答えた（Gmail のスレッド id `1a289b6a922067d7`・メッセージ id `1a2a972e8ae5c9f5`）。本計算（下の 5）に進んでよい。
- 条件は凍結済み: `experiments/20261223-paper3-ub-cross-day/conditions.md`（コミット fd54cee5・SEED 2026122301）。記号もコードもまだ無い。条件を読まずに書き始めない。
- 判断 33（合意書の縛り）・34（中身の一次・出来の点数の有無）・35（(3) は限界として書く）・36（条件の分かれ目の理由）・37（提供元の確かめ）は `.steering/20261125-paper3-next-venue/decisions.md`。
- データ: `G:/マイドライブ/Doe_Systems/Reserch_production/affective-tactility-keystroke/UB-keystroke-dynamics-dataset/UB_keystroke_dataset.zip`（127,011,038 B・更新 2026-12-23 11:10 JST）。`C:/gse-public-data/ub/` はまだ無い。そこへ展開する。repo には入れない。G: に写しがあるので Dropbox のリンクの期限は関係ない。
- ハッシュの書き損じ（2026-12-25 に見つけた）: 条件 U1 の SHA-256 は `afce922ad45488b3…`、実物の sha256sum は `afce922af45488b32c183c829286f712e40801ee342b47400c13233a1d794ef0`。違うのは 9 文字目（d と f）の 1 文字だけ。サイズは判断 34 の記録（127,011,038 B）と一致し、ファイルの更新時刻は凍結（12-23 22:31）より前。条件に写したときの書き損じと読む。
- 手本のコード: `experiments/20261106-tau-mode-candidate/scripts/`（`hmm2.py`・`ml.py`・`data.py`・`selftest.py`）、`experiments/20261104-timeseries-tau-extend/`（行の定義）、`experiments/20261112-selection-split-and-smoothing/scripts/sym.py`（対称の当て直し）。記号化は `papers/per-person-learning/kit/symbols/symbolizer.py` を変えずに使う。adapter は `kit/symbols/adapters/cs1_2021.py` の形。
- 原稿: JoWR 版の `papers/per-person-learning/manuscript/jowr.tex` は `.steering/20261125-paper3-next-venue/paper-write/to_jowr.py` が生成する（手で直さない）。UB の枠は `% @@UB-SLOT` の 2 か所（序論の貢献の 4 つ目・結果の小節）。本文 7,267 語（`count_jowr.py`）で、上限 8,000 語まで約 730 語。

## すること（この順）

0. ハッシュの書き損じを条件の末尾に訂正として足す（実物の値・サイズ・更新時刻・違う 1 文字・中身の条件は変えないこと）。判断 42 として decisions.md にも書く。展開の前に実物の SHA-256 を測り直して、訂正の値と合うことを確かめる。
1. `scripts/holdout.py` で取り置きの名簿を作る（条件 U1・群ごとに 22 人）。SHA-256 を notes に書く。これより前に記号を作らない。
2. adapter（`scripts/ub_adapter.py`）と selftest（P-UBMAP・P-UBSPLIT・P-UBHOLD と名指しの変異 m-ub1〜4）を書く。
3. 手本から写したコード（読み込みだけ UB に替える）と、引き継ぐ対照・変異を合成で通す。変えた所を notes に書く。合成の 3 人で時間を測り、見積もりを notes に書く。
4. ここまでを code-reviewer に見せる（範囲と禁止事項と締切を書く・subagent-delegation・model を明示）。実データの前の直しは判断として decisions.md に書き、条件の末尾に足す。
5. 門 P-UB を通してから本計算。`summary.json`・`tables.md`・`provenance.json` を出す（集計だけ）。
6. `notes.md` に結果と読み（条件 U4 の規則どおり・言葉を後から変えない）。
7. `/cross-review`（コードと集計だけ・記号の列と書き手ごとの値は送らない。Codex にはパス限定で `scripts/run-codex-review.sh <range> -- <paths>`。cross-reviewer は入れ子になるので使わず、Codex と code-reviewer を並べる）。
8. 結果を JoWR 版に入れる: `to_jowr.py` に節を足して `@@UB-SLOT` の 2 か所を埋め、抄録・結論・限界の該当の文を合わせる。生成 → latexmk でビルド（エラー 0・未定義の参照 0）→ `count_jowr.py` で語数（8,000 語以下・抄録 200 語以下）→ 前の版との数の集合の照合（加わった数が UB の集計だけ）→ `length-log.md` に記録。
9. 主張に触れる直しなので、attack-me（revision-jowr round 3）を回すかを研究者に問う（推奨と理由を添える）。そのあと `next-session-paper3-jowr-submit.md` の投稿の仕上げへ戻る（図の zip と原稿の PDF は作り直す）。

## してはいけないこと

- 凍結した条件・格子・読みの規則を、記号を作った後に変えない（変えるなら止めて研究者に聞く）。0 のハッシュの訂正は書き損じの記録で、条件の中身ではない。
- 取り置いた書き手のファイルを記号化しない・読まない。
- 書き手ごとの値・書き手の番号・範囲の端を repo・補足資料・Zenodo に置かない（合意書・判断 33）。公開するのは集計だけ。自由記述は引用しない。打鍵の並び・記号の列・自由記述の本文・書き手ごとの値を外部の LLM（Codex を含む）に送らない。研究者の氏名・メールを含む差分も Codex に送らない。
- 論文の成果物は学術的な英語で書き、GSE に触れない。公開物に投稿先や状態を書かない。凍結した論文 3 の主の結果と主張は変えない（UB は足す結果）。
- 有料の DB を使わない。
- `git add -A`・`git add <dir>` を使わない。`.codex/budget.json` をコミットしない。`.steering` だけの変更は push だけ（PR は出さない）。
- 応答は日本語。★・⚠️ を多用しない。
