# 引き継ぎ: 論文 3 の JoWR 投稿の仕上げ（2026-12-24 夜に書いた）

作業の場所: worktree `C:/wt/gse-paper3`（枝 `docs/gse-paper3-per-person-learning`）。main の checkout `C:\GSE-prototype` には無い。
記録の主: `.steering/20261125-paper3-next-venue/`（decisions.md の判断 30〜41・paper-write/・attack-me/revision-jowr/）。

## 今の状態

- 原稿: `papers/per-person-learning/manuscript/jowr.tex` と `jowr-titlepage.tex`（to_jowr.py が生成する。手で直さない）。最後の commit 50ec1481。本文 7,267 語（count_jowr.py）・抄録 199 語・50 頁（付録は 24〜50 頁）・ビルドのエラー 0。凍結した数は変えていない（e4767740 と比べて加わった数は Conijn 2025 の公表値 31 だけ）。
- attack-me revision-jowr: round 1 major → round 2 minor で閉じた（判断 41。round 3 は回さない）。tmp/ は消した。
- /cross-review: 済み（判断 41 の追記。Codex 5 件・Claude 14 件、17 件を直した）。
- 投稿の材料:
  - 添え状の下書き `paper-write/jowr-cover-letter.md`（`@@` が 3 つ残る）
  - 図の zip `C:\jowr-submission\3_figures.zip`（`paper-write/make_jowr_figures.py <出力先>` で作り直せる）
  - 原稿の PDF `C:\jowr-submission\1_article-blind.pdf`（scratchpad のビルドの写し。scratchpad は消えうるので、作り直すときは latexmk で組む）
- 編集室への問い合わせ: 2026-12-24 に mark.torrance@ntu.ac.uk（JoWR の Contact の頁の連絡先）へ送った。短い版で、プレプリント（doi:10.5281/zenodo.24402361）を審査に回せるかを問う内容。Gmail のスレッド id `1a2a3fc3e9ef1ccf`。記録は `paper-write/jowr-preprint-inquiry.md`。
- UB の提供元: 返事はまだない（スレッド id `1a289b6a922067d7`。最後は研究者の 12-23 の送信）。

## 次のセッションですること（上から）

1. Gmail で 2 つのスレッドの返事を確かめる（`1a2a3fc3e9ef1ccf` の JoWR、`1a289b6a922067d7` の UB）。
   - JoWR がプレプリントを受けるなら、添え状のプレプリントの段落を返事に合わせて直す。受けないなら、研究者に次の手（投稿先を替えるなど）を問う。返事の逐語を decisions.md に新しい判断として書く。
   - UB の返事が来ていれば判断 37 に追記する。可なら、凍結した条件（判断 36・`experiments/20261223-paper3-ub-cross-day/conditions.md`）どおりに本計算を回し、`% @@UB-SLOT` の 2 か所を埋める（数字は計算の後にだけ書く・公開は集計だけ・判断 33）。UB を入れたら本文の語数を測り直し（8,000 語の上限まで約 730 語）、主張に触れる直しなので attack-me をもう 1 回回すかを研究者に問う。
2. 研究者に 3 つを聞いて埋める（AskUserQuestion・推奨つき）: `@@MAILING-ADDRESS`（題の頁と添え状）、`@@AFFILIATION`（JoWR は所属を確かめられる形で求める。今は "Independent researcher, Hiroshima, Japan" だけで、リンクがない）、`@@ANON-COPY`（匿名のコードの写しを同封するか、「求めがあれば送る」と書くか）。題の頁は to_jowr.py の TITLEPAGE で直し、生成し直す。
3. 投稿の材料をそろえる: 題の頁の PDF・添え状の PDF か本文・原稿の PDF・図の zip。匿名の写しを同封するなら `public-repo/make_anon_zip.py` で v1.2.0 から作る（判断 27 の手順）。そろえたら `C:\jowr-submission\` に置き、各ファイルの SHA-256 を記録する。
4. 分野の人間の読み手の一読は研究者が手配する（attack-me で代えない）。その結果の採否は研究者が決める。
5. 投稿は研究者が行う（投稿システムの同意と Submit は研究者の明示の許可が要る）。

## してはいけないこと

- 論文の成果物は学術的な英語で書き、GSE に触れない。公開物に投稿先や状態を書かない。
- 凍結した結果と主張を変えない（書き直すのは見せ方だけ）。直したら数の集合を前の版と照合する。
- 打鍵の中身・NDJSON・書き手ごとの値を外部の LLM（Codex を含む）に送らない。研究者の氏名・メールを含む差分も Codex に送らない。有料の DB を使わない。
- UB（判断 33）: 公開するのは集計だけ。UB 由来の書き手ごとのファイルは公開物に置かない。自由記述は引用しない。提供元の返事が来るまで本計算をしない。
- メールの送信・投稿は、文面を研究者に全文で見せて OK をもらってから（Gmail のコネクタで下書き → 全文を見せる → OK の後に送る）。
- `git add -A` と `git add <dir>` を使わない。`.steering` だけの変更は push だけ（PR は出さない）。`.codex/budget.json` をコミットしない。
- 応答は日本語。★・⚠️ を多用しない。
