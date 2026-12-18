# 次のセッション: 段 1 の論文を BRM に投稿する（Claude in Chrome で ScholarOne を段ごとに）

> **12-19 に済み（判断 19）**: BR-Org-26-1787 で投稿し、補足を Contact Journal で送った。残りは項目 7（研究者の判断・急がない）だけ。

> 作成: 2026-12-19（G-GEAR）。枝 `docs/per-person-power-paper`（worktree `C:/wt/per-person-power-paper`）。前の引き継ぎは `next-session-per-person-power-paper-publish.md`（項目 1・2・5 は済み）。投稿先の確定と材料は判断 18（`.steering/20261215-per-person-power-paper/decisions.md`）。

## 入口の文

```
.steering/_handoff/next-session-per-person-power-paper-brm-submit.md を読んで、段 1 の論文を BRM に投稿して。
```

## 始める前に

- Skill `browser-verification` を読む（最初の Chrome の操作の前に）。Chrome とターミナルを左右に並べてもらう（`visibilityState` が hidden だと入力が黙って落ちる）。
- 雛形は IME の論文の投稿の記録: 枝 `docs/ime-release-1.0.2-published` の `.steering/20260927-ime-observation-paper-eval-design/decisions.md` 判断 236（2440 行あたり・`MSYS_NO_PATHCONV=1 git show "origin/docs/ime-release-1.0.2-published:<path>"` で読む）と `C:/ime-submission/`（step1・step5・カバーレター・タイトル頁の実物）。
- ログイン・入力欄への入力・アップロード・Submit・メールの送信は研究者が行う。Claude は画面を読み、手元の値と照らし（SHA-256 か文字数）、選び漏れを指摘する（IME のときと同じ分担）。

## 手順（この順で）

0. **投稿先の最後の確かめ**: Chrome で研究者の受信箱（mmiura.network・コネクタの Gmail は別アカウント）を `BR-Org-26-1306` で探す。範囲の理由の不採択が来ていたら止める（判断 3 の追記の条件。次点の MBR には論文 3 が出ているので選び直し・判断 18）。それ以外は BRM で進む。
1. **公開物を出す（投稿より前・研究者の確認つき）**。原稿は DOI 10.5281/zenodo.25239061 と GitHub の URL を引くので、投稿の前に両方を生かす。
   - 組み直し: `bash .steering/20261215-per-person-power-paper/public-repo/assemble.sh C:/wt/per-person-power-paper <出力先>`（約 2 分）→ 出力先で `git init`・`git config core.autocrlf false`・`git add -A`・作者 "Mikoto Miura <mmiura.network@gmail.com>" でコミット "Version 1.0.0"（1 つにまとめる）→ `bash tools/verify.sh` が exit 0（12-19 に確かめ済み・コミット 92da0a23 の後で原稿に変更があれば組み直す）。
   - GitHub: `mikotomiura/keystroke-two-tests-power` の作成と push とタグ v1.0.0（注釈つき）は研究者が `!` で打つ（自動モードは新しい repo への push を止める）。release v1.0.0 も（説明は「the archive equals this tag, file for file」の形・論文 3 の先例）。
   - Zenodo: 下書き 25239061（予約 DOI・unsubmitted・ファイルなし・説明は "Draft."）に `.zenodo.json` のメタデータを入れ、`git -c core.autocrlf=false archive --format=zip --prefix=keystroke-two-tests-power-1.0.0/ v1.0.0` の zip を上げ、unsubmitted・題・版・ファイル 1 つ・md5 を assert してから publish。token を読むスクリプトは自動モードに止められるので、scratchpad に書いて研究者に `!` で流してもらう（12-19 の論文 3 のプレプリント v2 と同じ形: 下書きのスクリプトと publish のスクリプトを分け、応答はファイルに保存して 1 回だけ）。publish の前に研究者に内容を見せて確かめる。後で token なしで record・md5・doi.org の 302 を確かめる。
2. **タイトル頁**: 研究者が住所と電話を repo の外のファイルに置き、Claude がそれを `C:/ppm-submission/title-page.tex`（`papers/per-person-power-map/manuscript/submission/title-page.tex` の写し）に英語の表記で入れて `pdflatex` で組む。値はチャットにも記録にも書かない（電話は +81 の形）。
3. **本文と補足**: `bash build.sh C:/ppm-submission/tpl C:/ppm-submission/build --submission`（`papers/per-person-power-map/manuscript` で実行）。3 本ともエラー・未定義・overfull 0 を確かめる。上げるのは `main-submission.pdf` と `supplement.pdf`。12-19 の版は `C:/ppm-submission/build-20261219/`（コミット 92da0a23）。
4. **カバーレター**: `.steering/20261215-per-person-power-paper/paper-write/cover-letter.md`（草案・英語が正・日本語訳つき）。研究者が文を確かめ、`[date]` を投稿の日にして 1 頁の PDF にする（IME の `C:/ime-submission/cover-letter.pdf` の形）。DOI 25239061 が生きていることを 1 の後に確かめてから。
5. **ScholarOne**（`https://mc.manuscriptcentral.com/brmic`・アカウントは IME の論文で作ったもの）:
   - Step 1: Original Manuscript。題・running head・要旨は `paper-write/scholarone-step1.txt`（題 158 字・running head 57 字・要旨 245 語）。入った値を SHA-256 で照らす（title ea445ea1…・running 9c36fd26…・abstract dfef0c0e…）。キーワードの欄があれば main.tex の 6 語（Keystroke logging; Person-specific models; Statistical power; Simulation study; Identifiability; Preregistration）。
   - Step 2: タイトル頁 → main-submission.pdf → カバーレター（Cover Letter）の順。補足の扱いは画面の指示に従う（IME のときは原稿 ID の後に Contact Journal から添付で送った・宛先は固定の psychonomicjournals@paeditorial.co.uk、CC に journals@psychonomic.org）。上げた大きさを手元と照らす。
   - Step 3: Miura, Mikoto（Corresponding）・ORCID 0009-0000-4196-0508・Independent Researcher, Hiroshima, JP。
   - Step 4: 推薦する査読者と希望の編集者。候補はこのセッションで作る: 本文が最も近いと書いた先行研究（`paper-write/citation-map.md`・Revol ら 2024 [V636] など）の著者と、シミュレーションの計画の方法（Morris 2019・Siepe 2024）の側から、所属とメールを大学の頁と論文の連絡先で一次で確かめる。論文 3 とこの論文に利害のある人は外す。選ぶのは研究者（推奨と理由を添える）。IME のときの action editor の希望は de Leeuw・Kuperman・Preferred Editor は Buchanan（同じにするかは研究者）。
   - Step 5: `paper-write/scholarone-step5.txt`。[author] の 3 問（事前登録の時刻のリンク・Reliability・Topic）は研究者に推奨つきで聞く。コメント 3 つは貼った後に SHA-256 で照らす。画面の問いが雛形と違えば画面を正とする。
   - Step 6: 生成された PDF を読み（タイトル頁が先・頁数・図表）、研究者が Submit。原稿 ID を記録する。
6. **投稿の後**: 原稿 ID・上げたファイルの SHA-256（先頭 16 桁）・補足の送付を判断 19 に書く。引き継ぎ `next-session-per-person-power-paper-publish.md` の項目 3・4・5 を済みに。memory の投稿先の行（feedback_venue_no_talk_zero_cost）に段 1 の論文の BRM の投稿を足す。
7. ◆ 項目 6（開発の repo の notes.md と redact.py の古い版 5ac8907b に残る、機械の利用者名を含むパス）は研究者が決める（急がない）。

## してはいけないこと

- 認証情報・住所・電話をチャットや記録に書かない。ログインと Submit と送信を Claude が押さない。
- 論文の成果物は学術的な英語で書き、GSE に触れない。公開物に投稿先と状態を書かない（README・Zenodo・カバーレター以外）。
- 打鍵の中身・NDJSON の生ログ・袋の中身・R の書き手ごとの値・取り置きの一覧を外部の LLM（Codex を含む）に送らない。
- 凍結した条件の本文とコードを書き換えない。公開物の書き換えは redact.py の 2 つだけ。
- LaTeX や正規表現のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で。
- `git add -A` や `git add <dir>` を開発の repo で使わない（公開物の写しの中ではよい）。応答は日本語。★ や ⚠️ を多用しない。
