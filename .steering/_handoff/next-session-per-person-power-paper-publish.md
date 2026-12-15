# 次のセッション: 段 1 の論文の公開物を出し、投稿の前の残りを片づける

> 作成: 2026-12-15（G-GEAR）。枝 `docs/per-person-power-paper`（worktree `C:/wt/per-person-power-paper`）。前の引き継ぎは `next-session-per-person-power-paper-submission.md`（投稿の準備。このセッションでほぼ済んだ）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-publish.md を読んで、段 1 の論文の投稿の前の残りを進めて。
```

## ここまでの状態（一次は下のファイル）

- 原稿: 著者・所属・ORCID・資金・Availability・Code availability・Open Practices を埋めた。`build.sh --submission` で二重行送りの版（main-submission.pdf）。title-page.tex の住所と電話は repo の外で埋める。ビルドは 3 本ともエラー・未定義・overfull 0。
- 判断 13〜15（`.steering/20261215-per-person-power-paper/decisions.md`）: 置き場は新しい repo `mikotomiura/keystroke-two-tests-power`＋Zenodo。事前登録は英訳＋原本（凍結の conditions.md と run.sh をバイト単位で）＋SHA-256。書き換えは 2 ファイル（out_R.json の実際の書き手ごとのセッションの数・notes.md のローカルのパス）。
- 公開物の組み立て: `public-repo/assemble.sh <この worktree> <出力先>`（約 2 分）→ 出力先で `git init`・`git config core.autocrlf false`・add・commit → `bash tools/verify.sh` が exit 0 になることを確かめる（git の形とアーカイブの形の両方で確かめ済み・12-15）。
- Zenodo: 下書き 25239061・DOI 10.5281/zenodo.25239061 を予約済み（unsubmitted・ファイルなし・説明は "Draft."）。

## 残っていること（研究者の判断が要るものに ◆）

1. （12-16 に一部済み・判断 16）検索の全記録 `docs/search-record.md` を公開物に入れ、S1 を埋めた。arXiv と Google Scholar の引き直しは済み（新しい先行 0 件）。**残り: OpenAlex の Q3〜Q8・Q15〜Q19**（12-16 未明に無料の枠を使い切った）。`python -I .steering/20261215-per-person-power-paper/search-rerun/rerun.py <out> Q3,Q4,Q5,Q6,Q7,Q8,Q15,Q16,Q17,Q18,Q19` → 新しい件の題を読む → search-record.md の PENDING の行を埋める → 組み直して verify.sh。
2. references.bib の `Miura2026seq` を論文 3 の新しい版（年明け）に替える（`\tbd` が残っている）。
3. ◆ 公開の時期: 投稿の直前。GitHub の repo を作って push するのは研究者が `!` で打つ（自動モードは新しい repo への push を止める・memory）。組み直した写しのコミットは 1 つにまとめ、メッセージは "Version 1.0.0"。タグ v1.0.0。
4. ◆ Zenodo の publish: .zenodo.json のメタデータを下書きに入れ、v1.0.0 の git archive の zip を上げ、unsubmitted・題・版・ファイル 1 つと md5 を assert してから、研究者に確かめて publish（memory の Zenodo の注・出力はファイルに保存して 1 回だけ）。
5. 投稿の前に IME の論文（BR-Org-26-1306）の状態を見て最終の投稿先を決める（判断 3 の追記）。カバーレターに BR-Org-26-1306 が査読中であることと、問いとデータが別であることを書く。
6. ◆ 開発の repo（公開）の notes.md と redact.py の前の版（5ac8907b）に、HP Z2 の利用者名を含むパスが残る（判断 15）。機械の利用者名だけ。気になるなら研究者が決める。

## してはいけないこと

- 論文の成果物は学術的な英語で書き、GSE に触れない（公開物の中の日本語の記録とコードは、SHA-256 で固定されているので原文のまま・判断 13 の追記）。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を外部の LLM（Codex を含む）に送らない。未公開の結果の数を含む原稿と outline も Codex に送らない。
- 凍結した条件の本文とコードを書き換えない。公開物の書き換えは redact.py の 2 つだけ。
- LaTeX や正規表現のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で。
- `git add -A` や `git add <dir>` を開発の repo で使わない（公開物の写しの中の `git add -A` はよい）。応答は日本語。★ や ⚠️ を多用しない。
