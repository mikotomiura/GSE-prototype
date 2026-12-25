# 引き継ぎ: 論文 3 の JoWR 投稿の仕上げ 2（2026-12-25 夜に書いた）

`next-session-paper3-jowr-submit.md`（12-24）の後を継ぐ。あちらの手順 1 の UB の本計算と attack-me は済んだ。

作業の場所: worktree `C:/wt/gse-paper3`（枝 `docs/gse-paper3-per-person-learning`・PR なし・push 済み・最後の commit 3f43f03f）。main の checkout `C:\GSE-prototype` には無い。
記録の主: `.steering/20261125-paper3-next-venue/`（decisions.md の判断 30〜48・paper-write/・attack-me/revision-jowr/）。UB の計算の記録は `experiments/20261223-paper3-ub-cross-day/`（conditions.md・notes.md の追記 1〜3・results/tables.md）。

## 今の状態

- 原稿: `papers/per-person-learning/manuscript/jowr.tex` と `jowr-titlepage.tex`（`paper-write/to_jowr.py` が生成する。手で直さない。直すときは to_jowr.py に once() の置換を足して生成し直す）。commit 541d8351。本文 7,717 語（`paper-write/count_jowr.py`・上限 8,000）・抄録 200 語（上限 200）・53 頁（付録 S1〜S18 は 26〜53 頁）・エラー 0・未定義の参照 0。
- UB: 凍結した条件どおりに本計算を回し、本文の 4.5・表 5・付録 S18 に入れた（判断 36・42〜46）。足す結果で、主の主張は変えていない。
- attack-me revision-jowr: round 1 major → 2 minor → 3 major（UB を足した版）→ 4 minor で閉じた（判断 47・48）。tmp/ は消した。
- 投稿の材料（`C:\jowr-submission\`・SHA-256 は `paper-write/jowr-submission-files.md`）: `1_article-blind.pdf`（541d8351）・`3_figures.zip`。
- 添え状の下書き `paper-write/jowr-cover-letter.md`: UB と判断 48 に合わせて直した。`@@AFFILIATION`・`@@MAILING-ADDRESS`・`@@ANON-COPY` が残る。題の頁は `@@MAILING-ADDRESS` が残る（to_jowr.py の TITLEPAGE）。
- JoWR へのプレプリントの問い合わせ（Gmail スレッド `1a2a3fc3e9ef1ccf`・12-24 送信）: 12-25 夜の時点で返事なし。
- 未決（研究者に問うてある・答えはまだ）: 著者注は「UB から計算した集計は公開リポジトリにある」と書くが、公開版 v1.2.0（GitHub `per-person-keystroke-models`・Zenodo 25333608）に UB の集計もコードも入っていない。メインの推奨は「UB のコードと集計を入れた新しい版を出す」。

## 次のセッションですること（上から）

1. Gmail で `1a2a3fc3e9ef1ccf`（JoWR）の返事を確かめる。来ていれば逐語を decisions.md の新しい判断に書き、添え状のプレプリントの段落を合わせる。受けないなら研究者に次の手を問う。
2. 研究者に 4 つを問う（AskUserQuestion・推奨と理由つき。住所などの自由記述は「その他」で受ける）:
   - 公開リポジトリの新しい版（UB のコードと集計を入れる）を出すか（推奨: 出す。著者注を変えずに済み、合意書が認める集計だけを出す形になる）。出さないなら著者注を「集計は求めがあれば送る」などに直す（to_jowr.py）。
   - `@@AFFILIATION`（名前の載ったページのリンク）・`@@MAILING-ADDRESS`・`@@ANON-COPY`（推奨: 投稿の画面が補足のファイルを受けるなら匿名の写しを同封）。
3. 新しい版を出すなら: 公開リポジトリの写しの作り方は判断 27 と `public-repo/` の手順に従う（どこにあるかを先に確かめる・GSE に触れない・学術的な英語）。入れるのは UB の adapter と解析のコード・`results/tables.md` 相当の集計・条件文だけ。書き手ごとの値・書き手の番号・取り置きの名簿・記号の列・UB の生のファイルは入れない（判断 33）。Zenodo は下書きと DOI の予約まで自動で可、公開は研究者に都度確かめる（token は表示しない・`C:\zenodo\` は読めない設定なのでスクリプト経由のみ）。GitHub への push は自動モードで止まることがある（その時は研究者に `!` で push してもらう）。版が出たら著者注・添え状の版と DOI を直し、PDF と図の zip を作り直して SHA-256 を `jowr-submission-files.md` に足す。
4. `@@` を埋め、題の頁の PDF と添え状をそろえる。匿名の写しを同封するなら `public-repo/make_anon_zip.py` で新しい版から作る（判断 27）。`C:\jowr-submission\` に置いて SHA-256 を記録する。
5. 分野の人間の読み手の一読は研究者が手配する（attack-me で代えない）。投稿は研究者が行う（同意と Submit は研究者の明示の許可）。

## してはいけないこと

- 凍結した条件・格子・読みの規則と、論文 3 の主の結果と主張を変えない（書き直すのは見せ方だけ）。直したら前の版と数の集合を照合する（scratchpad の numset.py は消えうるので、無ければ同じものを書き直す）。
- 取り置いた書き手のファイルを記号化しない・読まない。
- 書き手ごとの値・書き手の番号・範囲の端を repo・補足資料・Zenodo に置かない（UB の合意書・判断 33）。公開するのは集計だけ。自由記述は引用しない。打鍵の並び・記号の列・書き手ごとの値・研究者の氏名とメールを含む差分を外部の LLM（Codex を含む）に送らない。
- 論文の成果物は学術的な英語で書き、GSE に触れない。公開物に投稿先や状態を書かない。生成した .tex に `.steering/` のパスを書かない（判断 48 で消した）。
- 有料の DB を使わない。
- メールの送信・投稿・公開リポジトリの公開は、中身を研究者に見せて OK をもらってから。
- `git add -A`・`git add <dir>` を使わない。`.codex/budget.json`・`venue-c/*_view.txt`・`jowr.bcf`・`jowr.run.xml` をコミットしない。`.steering` だけの変更は push だけ（PR は出さない）。
- 応答は日本語。★・⚠️ を多用しない。
