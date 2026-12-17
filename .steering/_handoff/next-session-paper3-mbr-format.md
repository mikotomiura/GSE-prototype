# 次のセッション: 論文 3 を MBR の様式へ移す（40 頁・APA・新しさを序論の前に）

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。
> 前のセッションで投稿先の厳密な判定を終え、研究者が MBR（Multivariate Behavioral Research）を選んだ（判断 13）。次点は Psychological Methods。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-format.md を読んで、論文 3 を MBR の様式へ移す作業を進めて。
```

## 先に読むもの（一次）

- 決定と根拠: `.steering/20261125-paper3-next-venue/decisions.md` の判断 13。`paper-write/venue-fit-v2.md` の第 5.2 節（MBR の規程の逐語）・第 6 節（表と推奨）・第 7 節（段 1 への波及）。
- 作業の残り: `.steering/20261125-paper3-next-venue/tasklist.md` の「投稿先の厳密な判定 v2」の最後の未完の項目。
- 原稿: `papers/per-person-learning/manuscript/main.tex`（Springer の様式・語の元・12-03 の版で本文 8,177 語・付録 22 頁）・`supplement.tex`・`outline.md`・`references.bib`。`tmlr.tex` は TMLR 用（判断 11）で、もう使わないが消さない。
- Skill: `paper-write`（Step 1〜5 と 7。Step 0 は venue-fit-v2 で済んだ）・`citation-ssot`・`attack-me`（改訂の後に stage `revision`）。

## MBR の規程（原文の逐語は venue-fit-v2 第 5.2 節。12-17 に Chrome で取った）

- 種類は Regular contribution（"research articles that advance or evaluate current quantitative methods"）。判定の基準は "accessibility to a wide audience, potential to change the field, and innovativeness"。
- "no more than 40 pages, inclusive of: Abstract Tables References Figure or table captions"・"double-spaced, with one-inch margins"・APA 第 7 版（LaTeX は "apa6" の package を案内している。apa7 で通るかは確かめる）。
- 抄録は "unstructured abstract of 200 words"。並びは title page; abstract; keywords; main text (introduction, methods, results, discussion); acknowledgments; declaration of interest statement; references; appendices; tables; figures; figure captions。
- "Additional materials may be submitted as supplementary materials"。"must include a numerical example and software code to replicate the results reported"（公開 repo v1.1.0・Zenodo がある）。
- 査読は "single anonymous peer reviewed by one independent, anonymous expert"。匿名化は要らない（TMLR 用の匿名化は MBR には不要）。
- 費用: 購読の経路で 0。"Open Select"（APC）は選ばない。
- 投稿の画面（T&F の Submission portal か ScholarOne か）は未確認。投稿の直前に確かめる。

## 進め方（案）

1. 外枠を MBR 向けに直す（`paper-write` Step 1）。持ち帰りの 1 文は変えない。"potential to change the field" と "innovativeness" に答える段落を序論の前の方に置く。新しい手法は無いので、新しさは「比べの相手の選び方を変えると、本人ごとの模型の利得がこの分野の結論ごと変わる」という評価の新しさとして書く。盛らない（`verify-before-claiming`）。
2. 読者を MBR に合わせる。C1 で当たった MBR の 3 本（個人・下位群・群の VAR を比べる subgrouping。題は `paper-write/venue-c/count_c.json` の MBR の行。2023 年の 2 本と 2024 年の 1 本）を無料の版で本文まで読む。関連研究（idiographic と nomothetic の比べの系譜）に入れるかを決め、入れるなら `docs/references.md` と `references.bib` に登録する。
3. 分量の予算を立てる（`paper-write` Step 5）。40 頁は二重の行間で参考文献・表・キャプションを含む。まず今の main.tex を MBR の様式（二重の行間・12pt・1 インチの余白）で組んで頁を測る。その後、Step 2 の問いで本文から補足資料へ移すものを決める（縮めるより先に移す）。測った値は `paper-write/length-log.md` に書く。
4. 様式のファイルを作る（例 `mbr.tex`。main.tex は残す）。抄録は 200 語。Declaration of interest は必須。
5. 版を commit してから attack-me（stage `revision`）にかける。MBR の編集者の役が、本文だけを読んで査読に回すかを判定する。
6. 投稿は研究者がする。Claude は様式と確かめの表までを用意する。

## 決めていないこと（研究者に聞くか、研究として強い方を選んで decisions.md に書く）

- プレプリントの新しい版（S14 を含む）を出す時期。段 1 の論文が待っているのはこれで、論文 3 の投稿先ではない。今の決まりは「投稿と同じ時期に」（判断 11 の (2)）。
- MBR で不採択になったら Psychological Methods へ進む。その場合は「単一の下位分野」の文（venue-fit-v2 第 5.2 節）に当たらないよう、打鍵の研究ではなく行動の記録一般の評価の問題として書き直す。
- 段 1 の論文の次点（MBR）との重なり。段 1 が次点に回るときに、段 1 の側で見直す（venue-fit-v2 第 7 節）。

## 道具の注意

- OpenAlex は研究者の無料の鍵を `C:/openalex/key.txt.txt` に置いてある（`count_c.py` は `key.txt` と `key.txt.txt` の両方を読む）。鍵の中身は表示しない・人に渡さない・記録に書かない。鍵なしの IP の共有の枠は SoftBank の回線で他人と共有され、すぐ使い切られる（memory「OpenAlex budget」）。
- 出版社のページは curl で UA を装うと止められる。Chrome で開き、`javascript_tool` で本文を切り出す（1 回の出力は約 1,000 字で切れる。URL を含む出力は止められる）。
- 未照合のまま残した誌: IMWUT・IEEE TAC・TOCHI（C1 の当たりが MBR より少なく推奨を変えないため）。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物（README・Zenodo・プレプリント）に書かない。
- 数値は 12-03 の版から変えない（変えるなら逸脱として記録する）。補足資料へ移したものを消さない。
- 打鍵の中身・NDJSON・書き手ごとの値・未公開の結果の数を外部の LLM（Codex を含む）に送らない。
- 有料の DB・有料の本文は使わない。CAPTCHA は研究者に通してもらう。
- 規程は 1 節だけで代表させない。「明言なし」と書くのは全文を検索してから。
- `git add -A`・`git add <dir>` を使わない。`.steering` だけの変更は push だけ（PR なし）。応答は日本語。★ や ⚠️ を多用しない。
