# 次のセッション: IME の論文（BR-Org-26-1306）の縮めた版に、探索の分析 2 つの結果を入れる

> 作成: 2026-12-22（G-GEAR）。枝 `docs/ime-brm-shorten`（worktree `C:/wt/ime-brm-shorten`）。記録は `.steering/20260927-ime-observation-paper-eval-design/decisions.md`（最後は判断 245・次は 246）。前の引き継ぎ `next-session-ime-paper-exploratory-analyses.md` の手順 3 の後半〜7。

## 入口の文

```
.steering/_handoff/next-session-ime-paper-exploratory-manuscript.md を読んで、IME の論文の縮めた版に探索の分析 2 つの結果を入れる作業を始めて。
```

## 今の状態（12-22）

- 分析は走らせ終えた。手順と判定は判断 244（走らせる前に commit `74a848f2`）、結果は判断 245。原稿の repo の commit `9adb89c3`:
  - `papers/ime-observation/kit/analysis/explore_alt_rules.py` → `experiment/results/exploratory/alt_rules_<cell>.json`（macOS 2 セル）
  - `papers/ime-observation/kit/e2/explore_length_matched.py` → `experiment/results/exploratory/closed_set_length_matched_<cell>.json`（macOS 2 セルと Windows）
  - 実行の記録は `experiment/data.md`（"Exploratory session rules…"・"Exploratory closed set with length-matched decoys…"）と `data.windows.md`。
- 結果の要点（値は判断 245 の表。原稿では必ず生成した値を `\rv{}` で読む）:
  1. 規則を替えると一致が変わる。3 つを入れた規則 R_all で、主の範囲の pooled の recall が 0.896→0.992（off）・0.916→0.994（on）、precision が 0.910→0.999・0.917→0.999。単独の規則も対象の場面を上げた。R_punct の off の recall だけ差の区間が 0 を含む。
  2. 長さをそろえると、`no_time` の正答率は K=10 で 0.90→0.14（近い偶然）、K=100（最も近い長さ・|ΔL| の中央値 1）で 0.42→0.056（近い偶然でない）。登録の規則（両方の K）では近い偶然でない。
- 原稿はまだ触っていない（本文 11,854 語・40 頁・抄録 248 語のまま、commit `71d0d8f1`）。PR もまだ（原稿の変更は `fdaa6419`・`f2abb0bf`・`71d0d8f1`・`9adb89c3`）。
- この機械の scratchpad に展開した run は残らない可能性がある。作り直すときは `C:/ime-deposit/` のアーカイブから（SHA-256 は `data.md`・`data.windows.md` の表）。

## 手順

1. **始める前に**: Skill `paper-write`（本体は `C:/GSE-prototype/.claude/skills/paper-write/SKILL.md`。worktree の `.claude/skills/` には無い）・`verify-before-claiming`・`citation-ssot`（新しい文献は要らない見込み）を読む。判断 244・245 を全部読む。
2. **値の道具**（`manuscript/tools/results_tables.py`）: D13 の `read_posthoc`・`posthoc_values`・`posthoc_supplement`（617 行付近）と同じ作法で足す。
   - 読み込みの検査（format・`registered_check`・規則と集合の名・K）。
   - 新しいキー（既存のキーと表は変えない）。例: `<cell>.altrules.<rule>.pooled.recall`・`.precision`・`.diff.recall`（差と区間）・対象の値、`<cell>.lenmatch.10.no_time.acc`（区間つき）・`.100.…`・近い偶然の判定（K ごとと両方）・`n_left_out_short`・`max_dl`。
   - 本文の表 1 つ（例: 規則ごとの pooled の recall と precision と R0 との差、2 セル）。補遺の表（層ごと・対象・all_trials、長さをそろえた攻撃の 4 集合と 3 セル）。
   - selftest を足し、変異で確かめる（memory「Acceptance self-test」）。`--check` で既存の生成ファイルが新しいキーの追加のほかは変わらないことを確かめる（`values.tex` は行が増えるだけのはず）。
3. **原稿**: 本文は各 1 段落と表か図 1 つまで（本文 11,854 語から大きく増やさない・足したら削った所を `length-log.md` に書く）。
   - 分析 1: 結果の「Where the disagreement arises on macOS」（`sections/results-agreement.tex`）に 1 段落と表。考察の軸「Validity is bounded by what can be observed」の言い方を、規則が一致を決めることを実証として書けるように直す。ただし判断 245 の「読みの限界」（規則はこの設計の不一致に合わせて同じデータで選んだ・自然な打鍵での一致は言えない・R_bs は文字のキーの種類をメモリで読む）を限界の節に 1 か所で。
   - 分析 2: 復元の節（`sections/recoverability.tex`）に 1 段落。K=10 で近い偶然、K=100 で近い偶然でない、K=100 は長さを完全にはそろえられない、の 3 つを並べる。正答率の大部分は読みの長さによる。考察の「Privacy is not implied by the absence of text」と示唆（公開の粒度）を結果に合わせて直す（長さを伏せる・まとめる意味が強まる）。登録の推奨（`no_time` 等の判定）は変えない。
   - 詳細は補遺の新しい節（方法と全部の表）。分析の地位は方法の §Status の 1 文と、Open Practices の「結果を見た後に足したもの」に開示（12 月に結果を見た後で足した・手順は走らせる前に記録・再現の照合を浮動小数の許容に改めたこと）。AI の宣言に 12 月の追加の分析を書く。
   - 抄録に入れるかは、主張の軸との関係で決める（入れるなら 250 語以内）。
4. **build と測定**: `bash build.sh C:/ppm-submission/tpl <out> --submission`（エラー・未定義・`\rv` の未生成 0）。本文の語数と抄録を `paper-write/brm-shorten/length-log.md` に追記（測り方は同じファイルの定義・`abstract_words.py`）。
5. **attack-me round 4**（stage `manuscript`・`round-3/panel.md` の立場と接地の文献・役ごとの引き継ぎは `round-3/verdict.md` の Z 番号から）。Codex を加えるかは研究者に問う（round ごとに問う規則）。接地の本文は round 3 の `tmp/sources/`（残っていれば SHA-256 を照らして使う）。
6. **記録と出荷**: 判断 246 以降。原稿の変更は PR にする（git-workflow ルール 6）。完了時は `/finish-task` の手順（code-reviewer ∥ security-checker ∥ `/cross-review`。`/cross-review` はパスを限って回す）。

## 研究者に確かめること

- 縮めた版の全文をまだ読んでいない。AI の宣言の "the author checked and approved it" は、研究者が読んで承認するまで事実ではない。
- 分析 1 の結果で、考察の軸を「規則が一致を決める」へ強めてよいか（推奨と理由を添えて問う）。
- 比例誤差の図は保留のまま（判断 241）。

## してはいけないこと（CLAUDE.md・memory から）

- 事前登録の記述・逸脱の記録・データ・生成済みの値（`generated/values.tex` の既存のキーと既存の `generated/*.tex`）を書き換えない。新しい値は新しいキーで足す。事前登録の主の推定は主のまま。
- 探索の結果を見てから比べる量や規則を足さない（足すなら開示する）。
- 打鍵の中身・生ログ（NDJSON・セッションの jsonl・合成入力の `obs.jsonl`・`plan.jsonl` を含む）を外部の LLM（Codex を含む）に送らない。
- 論文の成果物は学術的な英語で、GSE に触れない。評価の語（good など）を推定に使わない。
- LaTeX のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で行う。
- 開発の repo で `git add -A`・`git add <dir>` を使わない。.steering だけの commit は push だけ。応答は日本語で、★ や ⚠️ を多用しない。
- BRM・編集部への連絡は研究者の承認なしにしない（今は送るものは無い）。
