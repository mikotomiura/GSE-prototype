# 引き継ぎ: JoWR から論文 3 の結果が来たとき（2026-12-25 夜に書いた）

`next-session-paper3-jowr-submit-3.md` の後を継ぐ。投稿は終わっている（判断 51）。

## 今の状態

- 投稿: Journal of Writing Research（OJS・jowr.org）、**Submission ID 2534**、Methods 部門、2026-12-25 投稿。確認のメールは Gmail の件名 "Journal of Writing Research: Submission Acknowledgement (Submission ID: 2534)"（info@jowr.org）。
- 投稿したもの（8 つ・SHA-256 は `.steering/20261125-paper3-next-venue/paper-write/jowr-submission-files.md`）: 1_article-blind.pdf（Article text）・2_title-page.pdf（Title page）・3_figures.zip（Figures）・4_cover-letter.txt（Cover letter・同封の文を 4 つの zip の旨に直した版）・5_code-anonymized-part1〜4of4.zip（Other）。元は `C:\jowr-submission\`。写しは研究者の Google Drive の非公開フォルダ "paper-3"（id 1E36urZWCPorWbzNZf2RqEi42YMfS2qS9）。
- 原稿の元: worktree `C:/wt/gse-paper3`（枝 `docs/gse-paper3-per-person-learning`・PR なし）の `papers/per-person-learning/manuscript/jowr.tex`（commit 541d8351 の版を組んだもの。to_jowr.py が生成する。手で直さない）。
- 記録の主: `.steering/20261125-paper3-next-venue/`（decisions.md の判断 30〜51・paper-write/）。規程の一次の要約は `paper-write/jowr-format.md`。
- プレプリントの問い合わせ: Gmail スレッド `1a2a3fc3e9ef1ccf`（Mark Torrance 教授宛て）。12-24 に送り、12-25 に投稿した旨の 1 行を同じスレッドに返した。それまで返事はなかった。
- 投稿の画面の癖（判断 51）: References の欄（1 行 1 件）が必須・1 ファイル 5 MiB まで・コード向けのファイルの種類は無く Other。

## 次のセッションの入口

1. Gmail で `from:jowr.org OR from:ntu.ac.uk OR "Submission ID: 2534" OR jowr` を新しい順に見て、届いたメールを全部読む（返事が 2 系統ある: 問い合わせのスレッドと、投稿システムのメール）。決定の文・編集者の名・査読のコメントは逐語で decisions.md の新しい判断（52 から）に写す。査読のコメントは 1 つずつ番号を振って別のファイル（例 `paper-write/jowr-reviews-r1.md`）に写す。
2. JoWR の投稿の頁（Chrome・`browser-verification` Skill を先に読む・ログインは研究者）で投稿 2534 の状態と、査読者のファイルが添付されていればそれを確かめる。メールの要約で代表させない。

## 結果ごとにすること

### A. desk reject（査読に回らずに不採択）
- 理由を逐語で記録する。範囲（scope）・プレプリント・長さ・英語のどれが理由かを分ける。
- 次点は **Reading and Writing**（判断 32 の候補・Springer）。投稿の前に、その誌の規程（費用 0 か・プレプリント・語数・匿名化・ファイルの上限）を一次で取り直す（paper-write Step 0）。研究者の条件は登壇なし・費用 0（memory `feedback_venue_no_talk_zero_cost.md`）。購読型で出せるか・APC が無いかを公式の頁で確かめる。
- 理由が JoWR に固有でなければ（例: 長すぎる・方法の寄与が見えない）、次の誌に出す前に `paper-write` で直し、`attack-me` をかける。直しは足すより移す。
- 次の誌を決めるのは研究者。推奨と理由を添えて問う。

### B. 査読の後の改訂（minor / major revision）
- 期限を記録する。コメントを 1 件ずつ「直す・説明する・断る（理由つき）」に分け、対応表を作る（`paper-write` の改訂の手順）。凍結した条件・格子・読みの規則と主の結果は変えない。新しい解析を求められたら、事後のものとして台帳（付録の決定の台帳）に足し、主の結果と分ける。
- 原稿の直しは to_jowr.py と元の tex で行い、生成し直してから、前の版と数の集合を照らす。PDF を組み直して SHA-256 を記録してから上げる。返答の文（Response to reviewers）は匿名のまま。
- 再投稿の前に `attack-me` をかける（改訂の後のプレ査読）。
- 再投稿の Submit は、中身を研究者に見せて OK をもらってから。

### C. 採択（accept / accept with minor changes）
- JoWR の規程: 採択されたら、解析に使ったデータを公開し、著者注にそのリンクを入れる（`jowr-format.md` の「データ」）。CoAuthor と CS1 は公開データ、UB は再配布不可なので集計だけ（公開リポジトリ v1.3.0・DOI 10.5281/zenodo.25628972）。この扱いを著者注に書き、編集者が求める形に合わせる。
- 匿名を解く: 著者注に公開リポジトリと Zenodo の DOI を入れる（投稿時は添え状にだけ書いた）。プレプリント（10.5281/zenodo.24402361）に採択後の版を足すかは研究者に問う。
- 校正の段の確認・ライセンス（JoWR は著者が著作権を持つ）を研究者に見せる。

## してはいけないこと

- 凍結した条件・格子・読みの規則と、論文 3 の主の結果と主張を変えない。jowr.tex を手で直さない。
- 取り置いた書き手のファイルを記号化しない・読まない。
- 書き手ごとの値・書き手の番号・範囲の端を、repo・補足資料・Zenodo・投稿の画面・返答の文に置かない（UB の合意書・判断 33）。公開するのは集計だけ。自由記述は引用しない。打鍵の並び・記号の列・書き手ごとの値・研究者の氏名とメール・査読のコメントの全文を、外部の LLM（Codex を含む）に送らない。
- 論文の成果物は学術的な英語で書き、GSE に触れない。公開リポジトリと Zenodo に JoWR の名と投稿の状態を書かない。
- 有料の DB・有料の本文を使わない。費用が出る話になったら止めて研究者に問う。
- メールの送信・同意・Submit は、中身を研究者に見せて OK をもらってから。返信は元のスレッドに返す（研究者の指示・12-25）。
- `git add -A`・`git add <dir>` を使わない。`.codex/budget.json`・`venue-c/*_view.txt`・`jowr.bcf`・`jowr.run.xml` をコミットしない。
- 応答は日本語。記号（★・⚠️）を多用しない。研究者の氏名は 三浦 尊統（Mikoto Miura）。
