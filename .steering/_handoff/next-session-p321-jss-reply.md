# 次セッション — p321: JSS からの返事を受けて動く（JSSOFTWARE-D-26-03690）

> 作成: 2026-12-16（G-GEAR）。このメモを一次資料にしない。着手するときに状態を測り直す（返事のメールの本文・Editorial Manager の状態・git・論文用リポジトリ）。
> 前提: 2026-12-16 03:22 JST に JSS へ投稿した（判断 36）。原稿番号 **JSSOFTWARE-D-26-03690**・Research Paper・Open Science Initiative に参加。
> 対になる引き継ぎ: `next-session-p321-inquiry-reply.md`（原著者の照会の返事。投稿の後に来たら枝 B' = 本文は変えず記録して、改訂のときに使う）。

## §0 打ち込む用

```
git fetch origin してから MSYS_NO_PATHCONV=1 git show origin/docs/p321-emse-desk-reject:.steering/_handoff/next-session-p321-jss-reply.md を読んで進めてください。
worktree は C:/GSE-wt/p321-desk-reject（ブランチ docs/p321-emse-desk-reject。merge 済みなら main から新しいブランチ）。タスクは .steering/20261121-p321-paper-revision/（decisions 判断 1〜36・投稿した一式は jss-submission/）。
論文用リポジトリは C:/self-resolution-measure（投稿した版はタグ submission-jss-2026-12-16b = 0da13db）。
JSS の返事は Gmail の mmiura.network 側に em@editorialmanager.com から届く（件名に JSSOFTWARE-D-26-03690）。
```

## §1 まず測る

1. Gmail（mmiura.network）で `JSSOFTWARE-D-26-03690` を検索し、受付のメール（12-15T18:22Z）より後のものを全部読む。本文は逐語で `.steering/20261121-p321-paper-revision/jss-reply-<日付>.md` に置く（私信・査読の本文なので論文用リポジトリ＝公開には入れない）。
2. Editorial Manager（https://www.editorialmanager.com/jssoftware/）の状態を研究者に聞くか、研究者がサインインした後に Chrome で読む（サインインは研究者。私はパスワードを入れない）。
3. 原著者の照会に返事が来ていないかも同じ検索で見る（`from:gmu.edu OR alaboudi OR latoza`）。来ていれば `next-session-p321-inquiry-reply.md` の枝 B'。

## §2 どの枝か

| 枝 | 返事の中身 | すること |
|---|---|---|
| A | 受付の通知・"With Editor"・"Under Review" など状態の変化だけ | 判断を 1 行記録して待つ。JSS は査読の依頼 20 件で査読者が集まらなければ範囲外として desk reject する（arXiv 2601.19217）ので、数週間 "Under Review" に移らなくても異常ではない |
| B | desk reject（査読に回らない） | §3 |
| B-T | desk reject ＋ Elsevier Article Transfer Service で他誌への移送の提案 | §3 の最後。移送先の費用を一次で確かめる。APC がある OA 誌は選ばない（memory `feedback_venue_no_talk_zero_cost`）。決めるのは研究者 |
| C | major / minor revision | §4 |
| D | reject（査読の後） | §3 と同じ。査読の指摘は次の投稿先の前に原稿へ反映するかを決める |
| E | accept | §5 |

## §3 desk reject / reject のとき

- 理由の文を逐語で記録し、範囲（scope）か、出来（quality）か、査読者が集まらなかったかを分ける。範囲の理由なら原稿を変えずに次の投稿先へ、出来の理由なら `attack-me` の round 3 を先に回すかを研究者と決める。
- 次の投稿先は全論文の投稿先を洗ってから（memory `feedback_venue_no_talk_zero_cost`：登壇なし・費用ゼロ・購読型を優先・IME の論文は BRM 査読中・EMSE は 11-21 に不採択）。候補の規程は一次で読む（`paper-write` の Step 1）。
- Zenodo の再現一式とプレプリントは公開済みで変えられない。投稿先に合わせて原稿を変えるなら、新しいタグと Zenodo の新しい版が要る（`next-session-p321-jss-submit.md` §3 と同じ手順）。

## §4 revision のとき

- 指摘を 1 件ずつ表にする（査読者・指摘の逐語・種類・対応案・本文の場所）。対応の採否は研究者が決める（`attack-me` の規則：査読の結果は研究の証拠ではない）。
- 直しは論文用リポジトリの新しいブランチで。`paper-write`（改訂は足すより移す）→ `make_results.py` の検査と変異（数字は `\R{}` だけで出す）→ `bash run.sh` → `TECTONIC=<path> bash paper/build.sh` → `/cross-review` 2 巡（memory `project_cross_review_two_rounds`）。
- 改訂版の提出で気をつけること（JSS の投稿画面の文言、2026-12-16 に読んだもの）:
  - 改訂の段では、Manuscript・Table・Title page に PDF を使えない。編集できるもの（LaTeX のソース一式）を上げる（初回は PDF と LaTeX の両方を上げた）。
  - 査読への返答は "Response to Reviewers" の種類で上げる。
  - 著者の変更は Authorship Change Request form が要る（単著なので通常は無関係）。
  - 利益相反の申告の Word は記号（☒/☐）を使わない。初回、記号が組んだ PDF で消えて紛らわしくなった（判断 36）。`jss-submission/make_declaration_docx.py` を使う。
- 原著者の照会の返事（来ていれば）は改訂で RQ4 に入れる（`next-session-p321-inquiry-reply.md` §3 の置き場所）。
- 改訂版を出す前に、新しいタグ・Zenodo の新しい版（再現一式とプレプリント）・Data availability の DOI の差し替えをするかを研究者と決める。Zenodo の操作は token を私が読めないので、scratchpad のスクリプトを研究者に `!` で実行してもらう（前例 `zenodo-runs/`）。

## §5 accept のとき

- 出版の契約は購読型（費用なし）を選ぶ。OA の選択肢（APC）を選ばない。決めるのは研究者。
- Open Science Initiative: 採択の後に、Open Science の資料（Zenodo 25247257）のリンクを JSS の Open Science Board に出すよう招待が来る。
- 校正（proof）は研究者が見る。私は差分を一次（タグの PDF）と照らす手伝いまで。

## §6 Editorial Manager を Chrome で触るときの技術メモ（判断 36 で効いたもの）

- 画面は内側の iframe（`window.frames[0]`）にある。`find` や `read_page` は中に届かないので、状態は `javascript_tool` で `window.frames[0].document` を読む。
- ファイルの添付: 外側のページに中継の `<input type=file>` を作り、`file_upload` で受けてから、DataTransfer で iframe の `#fileInput` へ移して change を投げる。
- 分類・キーワードのポップアップは別ウィンドウ（タブのグループの外）に開く。送信の応答を fetch で受けて、`opener.classids` / `opener.keywordIDs` の値を自分で入れ、`updateClassifications()` / `updateKeywords()` を呼ぶ。
- 要旨・キーワードの「確認が要る」印は、欄を開いて Next を押すと消える。消えていないと Build PDF for Approval が反応しない。
- Action Links のメニューは View / Edit / Approve / Remove の順。研究者に頼むときは「上から 3 番目の Approve」と位置で伝える（1 回目は Edit が押されて下書きに戻った）。
- 規約への同意（登録・"I accept"）と最後の送信は研究者がする（自動モードが止める・外に出る行為）。

## §7 守ること（CLAUDE.md と memory から）

- 返答は日本語で書く。★ や ⚠️ を多用しない。
- 公開物（論文用リポジトリ・Zenodo・カバーレター・査読への返答・投稿画面の文）には GSE への言及を入れない。学術的な英語で書く。
- 外に出る行為（push・タグ・Zenodo の公開・改訂版の提出・メール）は、研究者がするか、研究者の確認の後にする。
- git は明示のパスで add する。コミットに Co-Authored-By を付ける。steering だけの変更は push だけ（PR は要らない）。
- 状態を変える呼び出し（作成・公開・push）の出力はファイルに保存して 1 回だけ。
