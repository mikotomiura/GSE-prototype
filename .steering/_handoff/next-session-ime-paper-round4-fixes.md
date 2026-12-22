# 次のセッション: IME の論文（BR-Org-26-1306）の縮めた版に attack-me round 4 の直しを入れ、探索の分析 3（差対平均）を走らせる

> 作成: 2026-12-22（G-GEAR）。枝 `docs/ime-brm-shorten`（worktree `C:/wt/ime-brm-shorten`）。記録は `.steering/20260927-ime-observation-paper-eval-design/decisions.md`（最後は判断 247・次は 248）。前の引き継ぎ `next-session-ime-paper-exploratory-manuscript.md` の手順 1〜5 は終わった（判断 246・247）。

## 入口の文

```
.steering/_handoff/next-session-ime-paper-round4-fixes.md を読んで、IME の論文の縮めた版に attack-me round 4 の直しを入れる作業を始めて。
```

## 今の状態（12-22）

- 原稿: commit `c0a60606`（探索の分析 2 つを入れた版・本文 12,350 語・抄録 248 語・雑誌の体裁 41 頁・本文の表 8・図 4）。値の道具は `8e0e5373`（selftest 298 本・変異 14 個すべて赤）。長さの目標は 12,500 語以下（判断 246）。
- attack-me round 4: `attack-me/manuscript-ime-observation/round-4/verdict.md`（commit `d9689263`）。判定 major。直す一覧 Y1〜Y23 は研究者が全部承認（判断 247）。
- 研究者の決定（判断 247）: 抄録に長さの句を足してほかを詰める・release 1.0.3 は次に誌に出す時・比例誤差は探索の分析 3 として足す（手順は判断 247 に走らせる前に固めた）。
- まだ PR を出していない（原稿の変更は `fdaa6419`・`f2abb0bf`・`71d0d8f1`・`9adb89c3`・`8e0e5373`・`c0a60606`）。枝は push 済みか確かめる。
- 研究者は縮めた版の全文をまだ読んでいない。AI の宣言の "the author checked and approved it" は今も事実ではない。

## 手順

1. **始める前に**: Skill `paper-write`（本体は `C:/GSE-prototype/.claude/skills/paper-write/SKILL.md`）・`verify-before-claiming`・`reproducibility-discipline` を読む。判断 244〜247 と round 4 の `verdict.md` を全部読む。
2. **直す一覧 Y1〜Y23**（`verdict.md` の表の「直す案」）。とくに:
   - Y1: 考察の macOS の段落を「主の範囲で、主に規則が決めた。規則を選んだのと同じデータでの探索はこれと整合する: 主の範囲の検出の不一致の大部分が消えた」に。"shows this directly"・"a property of the rules that infer them"・"closely" をやめる。序論の貢献 2 と結論に "on the same data for which the changes were chosen"。
   - Y2: §6.3 の "rose from" の主語を「the specified rows (R0) against the reference」に。表 5 の見出しに R0 がロガーの値でないこと・同じ試行と参照のセッションで比べたこと（`results_tables.py` の見出しの文。新しい表なので変えてよい）。
   - Y3: 判断 247 の「Y3 の直し方」のとおり、記録した読み方に戻す。考察と結論も同じ。抄録に句を足す（250 語以内・§6.1 の項目は残す・`abstract_words.py` で測る）。
   - Y4: 示唆 (c) を R2 の案に置き換える。
   - Y5: Code availability と Open Practices を、生成の道具も 1.0.2 の後で未アーカイブ、に直す（リリースはしない）。
   - Y16: `table_cost` の見出しの "(section 6.10)" を "(section 6.10 of the registration)" に（研究者が例外として承認。値は変えない。`--check` で `table-cost.tex` だけが変わることを確かめる）。
   - Y20: 同じ値の列を文の側でまとめる（表の体裁は変えない）。
3. **探索の分析 3**（判断 247 の手順のとおり）: 走らせる前に、公開のアーカイブ（`C:/ime-deposit/`）の SHA-256・組の再現・ブロックの識別子を確かめ、手順に変更があれば判断 248 として走らせる前に記録する。スクリプト → selftest と変異 → 実行 → `data.md`・`data.windows.md` に記録 → `results_tables.py` に新しいキーと補遺の図 → 本文の §6.4 に 1 文・限界を直す・§Status と Open Practices と AI の宣言に足す。
4. **build と測定**: `bash build.sh C:/ppm-submission/tpl <out> --submission`（エラー・未定義・`\rv` の未生成・頁のはみ出し 0）。本文の語数（`paper-write/brm-shorten/measure_pdf.py`・12,500 語以下）・抄録・表と図の数（`main.aux` の番号から数える）を `length-log.md` に。
5. **round 5 を回すか**（attack-me Step 5）: major の後なので基準では回す。ただし round 4 の推奨は「直しの確かめはメインが行い、round 5 は研究者が全文を読んで直しを入れた後に回す」。研究者に問う（判定の推移 major → major、1 回の費用 Opus 5 本・Codex 約 57,000 token）。
6. **記録と出荷**: 判断 248 以降。原稿の変更は PR にする（git-workflow ルール 6）。完了時は `/finish-task` の手順（code-reviewer ∥ security-checker ∥ `/cross-review`。`/cross-review` はパスを限って回す）。

## してはいけないこと（CLAUDE.md・memory から）

- 事前登録の記述・逸脱の記録・データ・生成済みの値（`generated/values.tex` の既存のキーと既存の `generated/*.tex`）を書き換えない（例外は Y16 の見出しの語だけ・研究者が承認）。新しい値は新しいキーで足す。事前登録の主の推定は主のまま。
- 探索の結果を見てから比べる量や規則を足さない（足すなら開示する）。分析 3 の手順は判断 247 のとおり。
- 打鍵の中身・生ログ（NDJSON・セッションの jsonl・合成入力の `obs.jsonl`・`plan.jsonl` を含む）を外部の LLM（Codex を含む）に送らない。
- 論文の成果物は学術的な英語で、GSE に触れない。評価の語（good・closely など）を推定に使わない。
- LaTeX のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で行う。
- 開発の repo で `git add -A`・`git add <dir>` を使わない。.steering だけの commit は push だけ。応答は日本語で、★ や ⚠️ を多用しない。
- BRM・編集部への連絡と Zenodo の publish は研究者の承認なしにしない。
