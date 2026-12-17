# 次のセッション: 論文 3（MBR 版）— attack-me round 4 を回す → 判定 → 直すか投稿の準備か

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。前の引き継ぎ `next-session-paper3-mbr-round3-fixes.md` の直しは済んだ（562a081d・判断 22）。研究者は round 4 を回すと決めた（2026-12-17）。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-round4.md を読んで、論文 3 の MBR 版の attack-me round 4 を回して。
```

## 済んだこと（一次はリンク先）

- round 3 の直し: 562a081d（to_mbr.py の置き換え・判断 22）。本文 36 頁＋図 4 頁＝40 頁（本文は 25 頁まで・末尾の宣言が 26 頁）・抄録 199 語（to_mbr.py の数え方）・本文 7,560 語。記録は `.steering/20261125-paper3-next-venue/decisions.md` 判断 22・`paper-write/length-log.md`・`papers/per-person-learning/manuscript/outline.md` の MBR revision 3。
- R1 m-3 は研究者に確かめて「限界の文にとどめる」（判断 22 に記録）。

## やること: round 4（attack-me Skill を Read してから。round 3 と同じ作り）

1. `attack-me/revision-mbr/round-4/` を作り、`round-3/make_briefs.py` を写して round-3 → round-4 に直す。
   - 古い語の検査を更新: "vanishes"・"equal smoothing"・"Shrinkage of the gain"・"recovered about 1%"・"Most of the gain vanishes" を依頼文に残さない。
   - R の stage 文（重く見るもの）を今回の直し箇所に替える: 題と抄録（主の残り 5e-4 を戻し対称の値を post hoc に・合成の比は数を外した論理の形）・貢献 (1) と考察の第 1 段落（根拠の順: 本人の連鎖への負け → 強い比べが取り戻さない・比は記述）・4.4 の倍率の留保と区間の読み・3.3 と 4.3 の経験ベイズの縮め（S17 へ）・S17 の精度の式・4.7 と推奨 (3) の「対照に比べて約 1%」・考察の多層の HMM の仮説・補足 S8〜S10 の体裁と記法。
   - 監査役の「とくに見てほしいこと」を書き直す（round 2 で古い節が写った逸脱がある）。
2. context-B を round 4 用に作る: 持ち帰り 1 の比の重みを下げ、根拠の順を上のとおりに（outline.md の MBR revision 3 の訂正の行）。持ち帰り 6・7 の round 2 以降の訂正も引き継ぐ。context-A（規程の抜粋）は round 3 の Chrome で照合した版を使い、日付を書く。
3. 引き継ぎ（carryover-*.md）は round 3 の各役の指摘と判断 22 の対応を 1 件ずつ。既知の未解決（own chain の次数・推奨 (3)・実務の数値例・序論の第 1 段落の読者・順位の検査の数・配備の文）は「承知の上」と書く。
4. 起動: `paper-reviewer` を 5 本並列（Opus・model を明示・依頼文はファイルに置き「このファイルを読んで従え」で渡す・範囲と禁止と締切を書く。Skill subagent-delegation）。Codex は preview を研究者に見せて OK を取ってから 1 回（`run-codex-review.sh -- <paths>` でパス限定）。
5. 裏取り → verdict.md（round 3 と同じ節立て）→ 判断 23 → 研究者に問う（直す一覧・round 5 を回すか投稿の準備へ進むか）。

## 注意（このセッションまでに踏んだもの）

- 査読者役が走っている間に対象物を書き換えない。
- サブエージェントの応答は tasks の output に残らない。届いた本文を tmp/*.raw.md に Write で書き、secrets-filter と絶対パスの検査を通してから review-*.md へ写す。
- Codex は worktree から回すと worktree の `.codex/budget.json` に記帳される。予算ガードは C:/GSE-prototype の台帳を読むので、同じ量をそちらにも足し注記を残す。台帳を `git checkout --` で戻さない。回す前に origin/main の台帳も見る。
- 英文を python の heredoc で書き換えない（`\t`・`\\` が化ける。このセッションでも 1 回 assert で止まった）。Edit で直す。
- 組みは scratchpad で: `pdflatex mbr` → `biber mbr` → `pdflatex` ×2（出力を `mbr.out` にリダイレクトしない。hyperref の栞のファイルを壊す）、補足は bibtex。
- 7 語の並びの検査は `python paper-write/ngram7.py <mbr.tex のパス>`（引数が要る）。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物に書かない。実在の個人を査読者として名乗らせない。
- 12-03 の版の数は変えない（新しい計算は事後の分析として足す）。補足へ移したものを消さない。main.tex は変えない（MBR 版だけの変更）。
- 打鍵の中身・NDJSON・書き手ごとの値・未公開の結果の数を外部の LLM（Codex を含む）に送らない。
- 有料の DB・本文は使わない。
- `git add -A`・`git add <dir>` を使わない。`.steering` と原稿の変更は push だけ（この枝は PR を出していない）。応答は日本語。★ や ⚠️ を多用しない。
