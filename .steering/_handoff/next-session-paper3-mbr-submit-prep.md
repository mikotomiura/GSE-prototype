# 次のセッション: 論文 3（MBR 版）— 投稿の準備

> 作成: 2026-12-17（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。attack-me（revision-mbr）は round 5 で閉じた（判断 25・26。round 6 は回さない・研究者の選択）。原稿は a5caebdf。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-submit-prep.md を読んで、論文 3 の MBR 版の投稿の準備から進めて。
```

## 済んだこと（一次はリンク先）

- round 4 の直し（判断 24）・round 5（判断 25）とその直し（判断 26）。記録は `.steering/20261125-paper3-next-venue/attack-me/revision-mbr/round-5/verdict.md`（第 7 節が研究者の選択、第 8 節が直しの確かめ）。
- 題: "Per-person sequence models of keystroke behavior: a per-person three-state HMM loses to each writer's own Markov chain, and a stronger shared model leaves a far smaller per-person advantage"。
- 測った値: 本文 7,656 語・mbr.pdf 36 頁＋図 4 頁＝40 頁・抄録 200 語（to_mbr.py の数え方）・補足 27 頁・title page 3 頁（length-log）。

## やること

1. 投稿先の規程を Chrome で取り直す（12-17 の抜粋は日が変わったので使わない）。とくに未照合の 2 点: 40 頁に図を含むか・綴り（本文は米国式・補足の引用した凍結の文は英国式）。図を含むなら今は 40 頁ちょうど。
2. 投稿の前に研究者が決めること・確かめること（verdict と判断 25 の保留）: 抄録の数の量（E5-2）・4.7 の大きさ（E5-4）・用語の数（E5-7）・推奨 (1) の括弧。どれも保留のまま投稿してよいかを問う（推奨と理由を添える）。
3. 投稿の材料をそろえる: mbr.pdf（blind）・mbr-figures.pdf・mbr-supplement.pdf・mbr-titlepage.pdf・匿名のコードの写し（本文の Supplementary material の節が "an anonymized copy of it is supplied for review" と約束している）・カバーレター。前の投稿先の作業（`handoff-tmlr-submit.md`・`handoff-public-repo-and-anon-zip.md`）が手順の先例。
4. 投稿の操作（ScholarOne など）は研究者が行う。外部へ出すものは出す前に研究者の OK を取る。

## 注意

- 原稿は to_mbr.py が main.tex から生成する。直しは to_mbr.py の置き換えとして Edit で入れ、生成物を grep で確かめてから記録に書く。英文を python の heredoc で書き換えない。
- 組みは scratchpad で `pdflatex mbr` → `biber mbr` → `pdflatex` ×2、補足は bibtex。
- Codex の記帳: worktree の台帳（本日 249,687 / 3 回・未コミット）と C:/GSE-prototype の台帳（329,976 / 4 回・注記あり）。台帳を `git checkout --` で戻さない。
- `round-*/tmp/` は投稿が済んだら消す（接地の本文の写し。panel.md の URL と SHA-256 から取り直せる）。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない。投稿先と状態を公開物に書かない。main.tex は変えない（MBR 版だけの変更）。12-03 の版の数は変えない。
- 打鍵の中身・NDJSON・書き手ごとの値を外部の LLM に送らない。有料の DB・本文は使わない。
- `git add -A`・`git add <dir>` を使わない。`.steering` と原稿の変更は push だけ（この枝は PR を出していない）。応答は日本語。★ や ⚠️ を多用しない。
