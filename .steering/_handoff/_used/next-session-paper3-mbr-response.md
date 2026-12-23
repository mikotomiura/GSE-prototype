# 次のセッション: MBR から論文 3 の返事が来たら（受付・desk・査読の結果）

> 作成: 2026-12-19（Surface・Windows）。12-21 に更新（12-20 の差し戻しと出し直し・40 頁の未決を足した）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。
> 前の引き継ぎ `next-session-paper3-mbr-submit-prep.md` は済んだ（_used へ）。投稿の経過は `.steering/20261125-paper3-next-venue/decisions.md` の判断 27・28。

## 入口の文

```
.steering/_handoff/next-session-paper3-mbr-response.md を読んで、MBR から来た論文 3 の返事（メールを貼る／受信箱の件名）に対応して。
```

## いまの状態（一次は下のファイル）

- 投稿: MBR（Multivariate Behavioral Research・Taylor & Francis・Routledge Submission Portal `rp.tandfonline.com`）、**投稿 ID 267050179**、Research Article、2026-12-19 に投稿。確認は mmiura.network@gmail.com に届く（コネクタの Gmail は別のアカウント。受信箱は Chrome で見る・memory）。問い合わせ先は journalshelpdesk@taylorandfrancis.com（件名に投稿 ID）。
- 題（ポータルの 20 語の上限のため、判断 28）: "Per-person sequence models of keystroke behavior: what remains of the gain against stronger comparisons"。main.tex の題は round 5 の長い題のまま。MBR 用の組みは `to_mbr.py` の置き換えだけで作る（main.tex は変えない）。
- 出したもの: `C:/mbr-submission/portal/`（ポータルに上げた形そのまま 9 ファイル＋README.txt＋figures.pdf）。Drive の `1kunxto8iRsKYUIwmqnWaeDr7tcN-y0_P` に書類の zip（`mbr-submission-267050179-documents.zip`）と README。コードの zip は 16 MB で Claude からは上げられない（1 回 10 MB まで）→ 研究者が手で入れる。
- ソース: `papers/per-person-learning/manuscript/mbr.tex`・`mbr-titlepage.tex`・`mbr-supplement.tex`・`mbr-figures.tex`（`to_mbr.py` の出力）。組みは scratchpad に写して `pdflatex → biber → pdflatex ×2`（補足は bibtex）。12-20 の出し直しの後は 43・3・27・4 頁（著者情報つき 46 頁）。⚠ 組みのログを `mbr.out` に書かない（hyperref のしおりのファイルと同名で壊れる）。
- 行間（判断 29）: 12-19 に編集室から「double space your manuscript」で差し戻し → to_mbr.py で本文と title page を `\linespread{2}`・`\def\@@spacing{2}` に（apa7 の man の既定 1.655 は 1 頁 28 行で、ダブルに見えない）。表は単行間のまま。12-20 に出し直した（同じ投稿 ID）。前の版は `C:/mbr-submission/portal/v1-submitted-2026-12-19/`。
- 未決の 40 頁（判断 29）: 規程は 40 頁まで（抄録・表・文献・キャプションを含む。図は列挙に無い）。今は本文 43 頁で超えている。研究者は「このまま出す」を選んだ。編集室から頁の指摘が来たら、約 3 頁（800〜900 語）を減らす: 匿名版の題だけの 1 頁目をなくす（形式だけで −1 頁）＋本文の一部を補足へ移す（候補は 4.7 節の後付けの確かめなど）→ to_mbr.py の置き換え → 短い attack-me → 出し直し。凍結した結果と主張は変えない。
- 公開物: GitHub `mikotomiura/per-person-keystroke-models` の v1.2.0、Zenodo 10.5281/zenodo.25333608（全版 24395568）。匿名の zip は `public-repo/make_anon_zip.py` でタグから作る。
- 査読は single anonymous だが、本文は blind で出してある（規程）。プレプリントは Zenodo 10.5281/zenodo.24402361（カバーレターで開示済み）。

## 返事の種類ごとにすること

1. **受付・編集室の事務連絡**（ファイルの形式・不足の求め）: 求めを原文で読み、ポータルの癖（下）に照らして直す。直しはすべて `to_mbr.py` の置き換え → 組み直し → `C:/mbr-submission/portal/` に同じ名前で写し → 研究者がポータルで差し替え（Submit 相当の操作は研究者の明示の許可を取る）。decisions.md に 1 項。
2. **desk reject**: 理由を原文で記録（decisions.md）。次の投稿先は研究者が決める（memory の投稿先の条件: 登壇なし・費用ゼロ・購読型）。MBR 用の組み（to_mbr.py）は残し、次の誌の規程を一次で読んでから別の変換を作る（paper-write の Step 0）。公開物（GitHub・Zenodo）は誌に依らないので触らない。
3. **査読の結果（major / minor / reject）**: 
   - 指摘を 1 件ずつ表にし（`.steering/20261125-paper3-next-venue/mbr-review-r1/` を作る）、一次（原稿・補足・記録・計算）で裏取りしてから対応を決める（attack-me の Step 3 と同じ作法）。対応の採否は研究者。
   - 新しい計算が要るなら、計算の置き場と機械を先に決め、凍結した既存の結果は書き換えない（足すだけ）。
   - 直しは `to_mbr.py` の置き換えで入れる。英語は Edit で書く（python の heredoc で英語を書き換えない）。
   - 改訂版の前に attack-me（`revision` の型）をかける。回答書（response to reviewers）は英語で、指摘ごとに「何を・どこで（頁と行）」を書く。
   - 公開物の新しい版が要るとき（コードや結果が変わる）は、GitHub の新しいタグ → Zenodo の新しい版（DOI 予約は自動で可、publish は研究者に確かめる）→ 題の頁の DOI を to_mbr.py の `code_title` で差し替え。
4. **accept**: 版権・OA は費用ゼロを守る（OA は選ばない・カラー印刷は白黒のまま）。校正の前に main.tex 側へ戻すかを研究者に確かめる。

## ポータルの癖（12-18〜19 に実測・判断 28）

- 原稿は 2 本必須（著者情報つき・匿名）。著者情報つきは title page＋匿名の本文を pypdf でつないだもの。
- ファイル名は英数字と `_` だけ（ハイフン不可）。図の分類は EPS を受けない（600 dpi の PNG を図の PDF から pdftoppm で作り、余白を切った）。zip は "Supplementary Material - not for review" しか受けない。
- 題は 20 語まで、抄録は 200 語まで、キーワードは 5 つまで、分類は 5 つまで。
- Claude in Chrome の file_upload は 1 回 10.4 MB まで。それを超えるファイルは研究者がドラッグするか、`!` で `pick_file.ps1`（scratchpad・ネイティブのファイル選択の窓に Alt+N でパスを打つ）を走らせる。自動モードはこのスクリプトを Claude が走らせるのを止めた。
- ページの並べ替えは cdk の drag で、JS で mousedown → mousemove を 20 歩 → mouseup を送ると動いた。12-20 のファイルの並べ替えは JS の合成イベントでは動かず、computer の left_click_drag で動いた（画面の外の行は先に scroll して両端を画面に入れる）。
- 差し戻しの後の出し直し（12-20 に実測）: ダッシュボードの RESUME → File Upload で、行ごとの delete file で旧いファイルを消し、hidden の file-input に file_upload → 出る窓で種類を選ぶ（独自のドロップダウン・select ではない）→ UPLOAD → 前と同じ順に並べ直す。他の段は前の入力が残っている。著者の段の Next で「全員の著者を入れたか」の確認が出る（単著なので Yes, I have）。Preview で PDF の proof を 2 つとも開くまで Submit は押せない（proof は blob のタブで、拡張からは読めない）。Submit → Accept の後に "Thank you for your submission" と同じ投稿 ID。
- 夜をまたぐと接続が切れて Submit がエラー画面になる。そのときは先に My submissions で状態（Submission Incomplete か）を見て、二重に出さない。
- 同意・宣言のチェックと Submit／Accept は研究者の明示の許可を取ってから押す（今回は「代わりに押してよい」「Submit押して」）。

## 投稿の後に残っていること（返事を待たずにできる）

- `/cross-review`（タスク完了時に必須）: 範囲は判断 27・28 の差分（to_mbr.py・make_anon_zip.py・mbr*.tex・decisions.md）。tex の本文は Codex に送ってよいが、未公開の値を含む記録は送らない。予算の台帳（`.codex/budget.json`）は `git checkout --` で戻さない・コミットしない。
- `round-*/tmp/` を消す（投稿が済んだので）。
- tasklist.md の更新。

## してはいけないこと

- 論文の成果物は学術的な英語で書き、GSE に触れない。公開物に投稿先や投稿の状態を書かない。
- main.tex を変えない（MBR 用の変更は to_mbr.py の置き換えだけ）。
- 打鍵の中身・NDJSON・書き手ごとの値を外部の LLM（Codex を含む）に送らない。有料の DB を使わない。
- `git add -A`・`git add <dir>` を使わない。`.steering` だけの変更は push だけ（PR なし）。`.codex/budget.json` をコミットしない。
- Zenodo の token（`C:\zenodo\zenodo_token.txt`）は表示・ログ・委譲しない。publish は研究者に確かめる。
- 応答は日本語。★・⚠️ を多用しない。
