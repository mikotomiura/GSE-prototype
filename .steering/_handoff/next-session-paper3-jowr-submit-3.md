# 引き継ぎ: 論文 3 を JoWR に投稿する（2026-12-25 夜に書いた）

`next-session-paper3-jowr-submit-2.md` の後を継ぐ。あちらの手順 1〜4（研究者への 4 つの問い・公開リポジトリ v1.3.0・題の頁・添え状・匿名の写し）は終わった。

作業の場所: worktree `C:/wt/gse-paper3`（枝 `docs/gse-paper3-per-person-learning`・PR なし・push 済み・最後の commit 20ad66c8）。main の checkout `C:\GSE-prototype` には無い。
記録の主: `.steering/20261125-paper3-next-venue/`（decisions.md の判断 30〜50・paper-write/）。投稿の規程の一次の要約は `paper-write/jowr-format.md`。

## 今の状態

- 投稿の材料は `C:\jowr-submission\` にそろっている（SHA-256 は `paper-write/jowr-submission-files.md`）:
  - `1_article-blind.pdf`: 53 頁・匿名（commit 541d8351 の jowr.tex）・本文 7,717 語・抄録 200 語
  - `2_title-page.pdf`: 1 頁（題・所属 "Independent researcher, Hiroshima, Japan"・メール・抄録・キーワード 5・running head "Per-writer sequence models"・住所なし）
  - `3_figures.zip`: Figure1〜4 の PDF と 600 dpi の PNG
  - `4_cover-letter.txt`: 添え状の本文（プレプリント 10.5281/zenodo.24402361 の開示・UB は再配布不可で集計だけ・公開リポジトリ release 1.3.0 と DOI 10.5281/zenodo.25628972・匿名の写しの同封）
  - `5_code-anonymized.zip`: タグ v1.3.0 から作った匿名のコード（1,357 ファイル・16.4 MB）
- 公開リポジトリ v1.3.0 は公開済み（GitHub の release・Zenodo の記録 25628972・判断 50）。
- JoWR へのプレプリントの問い合わせ（Gmail スレッド `1a2a3fc3e9ef1ccf`・12-24 送信）: 12-25 夜の時点で返事なし。
- 研究者の決定（12-25）「具体的に投稿作業に移ろう」: 返事を待たずに投稿へ進む。分野の人間の読み手の一読（判断 32 の (4)）を待たずに出すかは、まだはっきりした答えがない。手順 1 で確かめる。

## 次のセッションですること（上から）

1. Gmail で `1a2a3fc3e9ef1ccf` に返事が来ていないかを確かめる。来ていれば逐語を decisions.md の新しい判断に書く。プレプリントを認めないという返事なら投稿を止め、研究者に次の手を問う（次点は Reading and Writing）。あわせて、分野の人間の読み手による一読を待たずに出すことを研究者に一言で確かめる（推奨: 出す。理由は判断 50）。
2. 投稿の前に、材料が記録と同じかを確かめる: `sha256sum C:/jowr-submission/*` を `jowr-submission-files.md` と照らす。違うファイルがあれば投稿しない。
3. 投稿の画面を一次で確かめる。JoWR は OJS（jowr.org・`/pkp/ojs/index.php/jowr/`）を使う。Chrome を使う前に `browser-verification` Skill を読む。研究者がアカウントを持っているかは分かっていない。登録・ログイン・CAPTCHA は研究者が行い、Claude はパスワードに触れない。画面の段（OJS では多くの場合、開始の確認項目 → ファイル → メタデータ → 確認）と、ファイルの種類の選び方（本文・題の頁・図・添え状・補足）は、実物の画面で確かめてから決める。記憶や他の誌の経験で決めない。EMSE と MBR での実測（memory の Springer Editorial Manager・判断 28）は別のシステムなので、当てにしない。
4. 画面で埋めるもの（材料からそのまま写す。新しい文は作らない）:
   - 題・抄録・キーワード 5 つ: `2_title-page.pdf` の元の `papers/per-person-learning/manuscript/jowr-titlepage.tex` から写す。題は sentence case にする（規程）。
   - 著者: Mikoto Miura・独立研究者・メールと ORCID（https://orcid.org/0009-0000-4196-0508・CITATION.cff にある公開の値）。
   - 編集者への添え状: 欄があれば `4_cover-letter.txt` を貼る。ファイルで出すなら .txt のまま上げるか、PDF にするかを画面に合わせて決める。
   - AI の利用・利益相反・資金・データの欄があれば、MBR の時の申告（判断 28 の (b)）と同じ中身で、JoWR の欄の問いに合わせて答える。欄の文言は逐語で研究者に見せる。
   - 匿名の写しは補足のファイルとして上げる。査読者に渡るかを画面の説明で確かめる。
5. Submit の前に、入力の全部（各欄の値・上げたファイルの名前と種類）を研究者に見せる。同意のチェックと Submit は研究者が押すか、研究者がはっきり許した時だけ代わりに押す（判断 28 の先例）。
6. 投稿の後: 確認の画面と確認のメールの投稿 ID を decisions.md の新しい判断（51）に書く。commit して push する（`.steering` だけなので PR は出さない）。memory の `feedback_venue_no_talk_zero_cost.md` に、論文 3 を JoWR に投稿したことと ID を足す（MBR の desk reject の後に JoWR）。問い合わせのスレッドに、投稿したことを伝える 1 行の返信を下書きする。送るのは研究者の OK の後で、宛先は Mark Torrance 教授（jowr-preprint-inquiry.md）。

## してはいけないこと

- 凍結した条件・格子・読みの規則と、論文 3 の主の結果と主張を変えない。投稿の画面の都合で原稿を直す必要が出たら、to_jowr.py で生成し直し（jowr.tex を手で直さない）、前の版と数の集合を照らし、PDF を作り直して SHA-256 を記録してから上げる。
- 取り置いた書き手のファイルを記号化しない・読まない。
- 書き手ごとの値・書き手の番号・範囲の端を、repo・補足資料・Zenodo・投稿の画面に置かない（UB の合意書・判断 33）。公開するのは集計だけ。自由記述は引用しない。打鍵の並び・記号の列・書き手ごとの値・研究者の氏名とメールを含む差分を、外部の LLM（Codex を含む）に送らない。
- 論文の成果物は学術的な英語で書き、GSE に触れない。公開物に投稿先や状態を書かない（公開リポジトリと Zenodo に JoWR の名と投稿の状態を書かない）。
- 有料の DB を使わない。投稿の費用は 0 であることを確かめる（JoWR はダイヤモンド OA。もし画面に料金が出たら止めて研究者に問う）。
- メールの送信・同意・Submit は、中身を研究者に見せて OK をもらってから。
- `git add -A`・`git add <dir>` を使わない。`.codex/budget.json`・`venue-c/*_view.txt`・`jowr.bcf`・`jowr.run.xml` をコミットしない。
- Zenodo の token は表示しない・委譲しない（今回は使わない見込み）。
- 応答は日本語。★・⚠️ を多用しない。
