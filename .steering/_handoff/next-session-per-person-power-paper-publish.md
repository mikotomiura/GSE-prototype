# 次のセッション: 段 1 の論文の公開物を出し、投稿の前の残りを片づける

> 作成: 2026-12-15（G-GEAR）。枝 `docs/per-person-power-paper`（worktree `C:/wt/per-person-power-paper`）。前の引き継ぎは `next-session-per-person-power-paper-submission.md`（投稿の準備。このセッションでほぼ済んだ）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-publish.md を読んで、段 1 の論文の投稿の前の残りを進めて。
```

## 12-19 の追記: 論文 3 の投稿が済んだので、ここから再開する

この論文は 12-16 以降、論文 3（per-person sequence models）の MBR 投稿の準備の間止まっていた。論文 3 は 12-19 に MBR へ投稿した（投稿 ID 267050179・枝 `docs/gse-paper3-per-person-learning` の decisions.md 判断 28）。この論文に効くことは次の 4 つ。

- 項目 2（`Miura2026seq` の `\tbd`）: 「識別の検定を含む新しい版」は、論文 3 の MBR 版として存在するが、公開のプレプリントの新しい版はまだ無い（Zenodo のプレプリントは 10.5281/zenodo.24402361 のまま）。公開物に投稿先や投稿の状態は書けないので、引く手は 2 つ: (a) 論文 3 のプレプリントの新しい版を Zenodo に出して（MBR の規程はプレプリントを認める・"anonymity cannot be guaranteed" の注つき）その DOI を引く、(b) 今のプレプリント 24402361 のまま `\tbd` を消し、識別の検定はコードの archive（下）を引く。◆ どちらにするかは研究者。論文 3 の題は MBR 版で "Per-person sequence models of keystroke behavior: what remains of the gain against stronger comparisons"（綴りは behavior）に変わった。
- `Miura2026seqcode` は 10.5281/zenodo.24817852（v1.1.0）を引いている。論文 3 のコードの最新は v1.2.0（10.5281/zenodo.25333608・全版 24395568・12-18 公開）。この論文が SHA-256 で固定して使ったのが v1.1.0 のコードなら、引くのは v1.1.0 のままが正しい（版を変えるなら、使ったファイルが v1.2.0 で同じかを確かめてから）。
- 項目 5（投稿先の重なり）: 論文 3 は BRM ではなく MBR なので、BRM での重なりは IME の論文（BR-Org-26-1306・10-10 投稿・12-16 の時点で判定なし）だけ。研究者の受信箱は Chrome で見る（コネクタの Gmail は別のアカウント）。
- OpenAlex の残り（項目 1）: 12-16 未明の枠切れ以降、日が変わっているので無料の枠は戻っている（鍵は `C:/openalex/key.txt.txt`・表示しない・memory）。

## ここまでの状態（一次は下のファイル）

- 原稿: 著者・所属・ORCID・資金・Availability・Code availability・Open Practices を埋めた。`build.sh --submission` で二重行送りの版（main-submission.pdf）。title-page.tex の住所と電話は repo の外で埋める。ビルドは 3 本ともエラー・未定義・overfull 0。
- 判断 13〜15（`.steering/20261215-per-person-power-paper/decisions.md`）: 置き場は新しい repo `mikotomiura/keystroke-two-tests-power`＋Zenodo。事前登録は英訳＋原本（凍結の conditions.md と run.sh をバイト単位で）＋SHA-256。書き換えは 2 ファイル（out_R.json の実際の書き手ごとのセッションの数・notes.md のローカルのパス）。
- 公開物の組み立て: `public-repo/assemble.sh <この worktree> <出力先>`（約 2 分）→ 出力先で `git init`・`git config core.autocrlf false`・add・commit → `bash tools/verify.sh` が exit 0 になることを確かめる（git の形とアーカイブの形の両方で確かめ済み・12-15）。
- Zenodo: 下書き 25239061・DOI 10.5281/zenodo.25239061 を予約済み（unsubmitted・ファイルなし・説明は "Draft."）。

## 残っていること（研究者の判断が要るものに ◆）

1. **（12-19 に済み・判断 16 の追記）** OpenAlex の残りも回し、PENDING を埋めた（新しい先行 0 件・verify.sh は exit 0）。以下は元の文。（12-16 に一部済み・判断 16）検索の全記録 `docs/search-record.md` を公開物に入れ、S1 を埋めた。arXiv と Google Scholar の引き直しは済み（新しい先行 0 件）。**残り: OpenAlex の Q3〜Q8・Q15〜Q19**（12-16 未明に無料の枠を使い切った）。`python -I .steering/20261215-per-person-power-paper/search-rerun/rerun.py <out> Q3,Q4,Q5,Q6,Q7,Q8,Q15,Q16,Q17,Q18,Q19` → 新しい件の題を読む → search-record.md の PENDING の行を埋める → 組み直して verify.sh。
2. **（12-19 に済み・判断 17）** `Miura2026seq` を論文 3 のプレプリント v2（10.5281/zenodo.25390474・公開済み）に替え、`\tbd` を消した。Zenodo の 3 件に DOI の url も足した。
5 の補足（12-19）: IME の論文 BR-Org-26-1306 は 12-19 の時点でも判定の知らせなし（判断 17）。論文 3 の枝の記録にプレプリント v2 の公開はまだ書いていない。
3. **（12-19 に済み・判断 19）** 公開の時期: 投稿の直前。GitHub の repo を作って push するのは研究者が `!` で打つ（自動モードは新しい repo への push を止める・memory）。組み直した写しのコミットは 1 つにまとめ、メッセージは "Version 1.0.0"。タグ v1.0.0。
4. **（12-19 に済み・判断 19）** Zenodo の publish: .zenodo.json のメタデータを下書きに入れ、v1.0.0 の git archive の zip を上げ、unsubmitted・題・版・ファイル 1 つと md5 を assert してから、研究者に確かめて publish（memory の Zenodo の注・出力はファイルに保存して 1 回だけ）。
5. **（12-19 に済み・判断 19・BR-Org-26-1787）** 投稿の前に IME の論文（BR-Org-26-1306）の状態を見て最終の投稿先を決める（判断 3 の追記）。カバーレターに BR-Org-26-1306 が査読中であることと、問いとデータが別であることを書く。
6. ◆ 開発の repo（公開）の notes.md と redact.py の前の版（5ac8907b）に、HP Z2 の利用者名を含むパスが残る（判断 15）。機械の利用者名だけ。気になるなら研究者が決める。

## してはいけないこと

- 論文の成果物は学術的な英語で書き、GSE に触れない（公開物の中の日本語の記録とコードは、SHA-256 で固定されているので原文のまま・判断 13 の追記）。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を外部の LLM（Codex を含む）に送らない。未公開の結果の数を含む原稿と outline も Codex に送らない。
- 凍結した条件の本文とコードを書き換えない。公開物の書き換えは redact.py の 2 つだけ。
- LaTeX や正規表現のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で。
- `git add -A` や `git add <dir>` を開発の repo で使わない（公開物の写しの中の `git add -A` はよい）。応答は日本語。★ や ⚠️ を多用しない。
