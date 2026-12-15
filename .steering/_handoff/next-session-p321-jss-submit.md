# 次セッション — p321: JSS への投稿（研究者が操作）と記録

> 作成: 2026-12-16（G-GEAR）。このメモを一次資料にしない。着手するときに状態を測り直す（git・論文用リポジトリ・Zenodo の記録）。
> 前のセッションで済んだこと: 照会の返事なしの確認（判断 31）・DOI の予約から Zenodo の公開まで（判断 32〜34）・投稿前の読みやすさの手直し（図 1・要旨の恒等式・判断 33）・投稿の一式（判断 34・35）。

## §0 打ち込む用

```
git fetch origin してから MSYS_NO_PATHCONV=1 git show origin/docs/p321-emse-desk-reject:.steering/_handoff/next-session-p321-jss-submit.md を読んで進めてください。
worktree は C:/GSE-wt/p321-desk-reject（ブランチ docs/p321-emse-desk-reject）。タスクは .steering/20261121-p321-paper-revision/（decisions 判断 1〜35・投稿の手順は jss-submission-steps.md・一式は jss-submission/・カバーレターは cover-letter-jss-draft.md）。
論文用リポジトリは C:/self-resolution-measure（main = 0da13db・タグ submission-jss-2026-12-16b）。原稿は変えない前提（変えるなら下の §3）。
```

## §1 いまの状態（2026-12-16 の終わり）

| もの | 状態 |
|---|---|
| 論文用リポジトリ | main = `0da13db`（push 済み）。タグ `submission-jss-2026-12-16b`（投稿する版・図 1 あり）。古いタグ `submission-jss-2026-12-16`（図の前）も公開済みで残っている（Zenodo からは参照していない） |
| 再現一式 | 公開済み `10.5281/zenodo.25247257`（Dataset・版 `submission-jss-2026-12-16b`・concept `10.5281/zenodo.23029602`） |
| プレプリント | 公開済み `10.5281/zenodo.25247276`（Preprint・CC BY 4.0） |
| 投稿の一式 | `.steering/20261121-p321-paper-revision/jss-submission/`（main.tex・refs.bib・main.bbl・highlights.docx・abstract.txt）。単独で組んで 29 頁・タグの PDF と本文の文字列が一致 |
| カバーレター | `cover-letter-jss-draft.md`。EMSE の経緯は書かない（研究者の決定）。研究者が自分の言葉に直す |
| 照会 | 11-21 送信・12-14 研究者が催促・12-16 時点で返事・不達・自動応答なし（Gmail の mmiura 側を `in:anywhere` で確かめた）。本文の RQ4 は "at the time of submission we had not received a reply" のまま |

## §2 すること（順に）

1. 着手時に測り直す: `git -C C:/self-resolution-measure log --oneline -1 main`（`0da13db`）・タグの存在・`curl -sL -o /dev/null -w '%{http_code}' https://doi.org/10.5281/zenodo.25247257`（200）と 25247276。
2. 照会の返事が来ていないかを研究者に聞く（来ていたら `next-session-p321-inquiry-reply.md` の枝 B'：本文は変えず、返事を記録して投稿を進める。改訂のときに使う）。
3. 研究者が JSS（Elsevier の投稿システム）で投稿する。上げるファイル・入力・推薦の査読者の注意は `jss-submission-steps.md`。私は画面の操作をしない（投稿は外に出る行為で、研究者が行う）。頼まれたら、Chrome で画面の文を読んで次に入れるものを示すところまで。
   - 推薦の査読者: JSS は依頼 20 件で集まらなければ desk reject（arXiv 2601.19217）。欄があれば推薦が有利。候補（`survey-s2.md` の F）は所属・利害が未確認 → 挙げるなら研究者が確かめる。引いている文献の著者は避ける。
   - システムが組んだ PDF で、図 1（TikZ）・表 7 つ・参考文献・タイトル頁の ORCID を研究者が見てから承認する。TikZ が組めないと言われたら §3。
4. 受付のメールの日付・原稿番号を decisions.md に判断 36 として記録 → tasklist の S9 を閉じる → steering を push（steering だけなので PR は要らない）。
5. memory の `feedback_venue_no_talk_zero_cost` の行に「p321 は JSS に投稿（日付・原稿番号）」を足す。

## §3 原稿を変えることになったら

- 原稿・Highlights・要旨を変えたら: 論文用リポジトリで `bash run.sh`・`TECTONIC=<path> bash paper/build.sh`（Tectonic 0.17.0 は `gh release download tectonic@0.17.0 -R tectonic-typesetting/tectonic -p 'tectonic-0.17.0-x86_64-pc-windows-msvc.zip'` で取り直せる）。
- 公開済みのタグと Zenodo の版は変えられない。投稿の版を変えるなら、新しいタグ・Zenodo の新しい版（再現一式とプレプリントの両方）・Data availability の DOI の差し替えが要る。⚠️ その前に研究者と相談する（投稿する版とアーカイブの版がずれる）。
- 投稿の一式は `jss-submission/make_jss_bundle.py`（SRC をタグの展開先に向ける）で作り直し、単独で組んで本文がタグの PDF と一致することを確かめる。

## §4 守ること（CLAUDE.md と memory から）

- 返答は日本語で書く。★ や ⚠️ を多用しない。
- 公開物（論文用リポジトリ・Zenodo・カバーレター・投稿画面の文）には GSE への言及を入れない。学術的な英語で書く。
- Zenodo の token（`C:\zenodo\`）は自動モードの規則で私は読めない。Zenodo の操作が要るときは、scratchpad にスクリプトを書き、研究者に `!` で実行してもらう（前例: `zenodo-runs/`。状態を変える呼び出しは出力をファイルに保存して 1 回だけ）。
- 外に出る行為（push・タグ・Zenodo の公開・投稿・メール）は、研究者がするか、研究者の確認の後にする。
- git は明示のパスで add する。コミットに Co-Authored-By を付ける。Windows の python の書き戻しは CRLF が混ざるので、書いたら改行を確かめる。
- バックスラッシュを含む置き換えは Edit か、Write で作った .py で。
- 数字は `\R{}` だけで出す。新しい質的な文には make_results.py に検査と変異を足す。
