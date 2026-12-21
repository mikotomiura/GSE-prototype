# 次のセッション: BRM から返事が来たときの対応（BR-Org-26-1306 と BR-Org-26-1787）

> 作成: 2026-12-20（G-GEAR）。枝 `docs/per-person-power-paper`（worktree `C:/wt/per-person-power-paper`）。BRM には研究者の論文が 2 本ある。どちらの返事でも、この引き継ぎから始める。

## 入口の文

```
.steering/_handoff/next-session-brm-reply.md を読んで、BRM から来た返事に対応して。
```

## 今の状態（12-20 の時点）

| 原稿 ID | 論文 | 投稿日 | 状態 | 記録 |
|---|---|---|---|---|
| BR-Org-26-1306 | IME の変換を本文なしで記録する論文 | 2026-10-10 | Awaiting AE Assignment（2 か月あまり変わらない） | 枝 `docs/ime-release-1.0.2-published` の `.steering/20260927-ime-observation-paper-eval-design/decisions.md`。最後は判断 236（投稿） |
| BR-Org-26-1787 | 段 1 の論文（two tests の検出力の地図・事前登録したシミュレーション） | 2026-12-19 JST（画面は 18-Dec-2026） | 投稿したばかり | `.steering/20261215-per-person-power-paper/decisions.md` 判断 19 |

- **1306 の状況の問い合わせ**: 2026-12-20 に ScholarOne の Contact Journal から送った（件名 "BR-Org-26-1306: status inquiry"）。12-21 までに journal managing editors から返事が来た。編集者の手元に大量の未処理があり、この原稿は判断を待つ列の 9 番目（299 本中）とのこと。判定ではない。IME の decisions.md 判断 237 に書いた（コミット f54ad59f）。12-21 に本文を縮めた版への差し替えも申し出た（判断 238・枝 `docs/ime-brm-shorten`・引き継ぎ `next-session-ime-paper-brm-shorten.md`）。IME の次の番号は判断 239。1787 も同じ列に並ぶので、AE が付くまで長く待つ見込み。
- 年末年始なので、返事は 2027 年 1 月になるかもしれない。

## 始める前に

- Skill `browser-verification` を読む（最初の Chrome の操作の前に）。Chrome とターミナルを左右に並べてもらう。
- **一次はジャーナルのサイト（ScholarOne・`https://mc.manuscriptcentral.com/brmic`）**。メールは知らせにすぎない。決定の手紙・査読のコメント・添付・改訂の期限は ScholarOne に残り、メールには添付が付かないことや、届かないことがある。ログインは研究者が行い、Claude が Chrome で読む。
  - Author Dashboard で 2 本の置かれた列と状態を見る。決定が出ると、原稿は「Submitted Manuscripts」から「Manuscripts with Decisions」のような列に移る（列や操作の名前は ScholarOne の一般の形。画面の表示を正とする）。
  - 決定のある原稿は、決定の手紙（view decision letter のような操作）を開いて最後まで読む。査読者のコメント、添付のファイル（査読者が上げた PDF や注釈つきの原稿）、改訂の期限も見る。添付は scratchpad に保存して読む（保存するときは名前と大きさを研究者に言う）。
  - 改訂のときは、ダッシュボードの改訂の操作（create a revision のような操作）と期限を見る。まだ押さない。押すと改訂の下書きが作られ、元に戻せない場合がある。押すのは改訂の原稿ができてから、研究者の承認を得て行う。
  - Contact Journal への返事がダッシュボードの中に出るかも見る（12-20 の問い合わせの返事）。
- **メールは補う**: 研究者の受信箱（mmiura.network）を Chrome で開き、`BR-Org-26-1306` と `BR-Org-26-1787` で探す。コネクタの Gmail は別のアカウントなので使わない。12-20 の問い合わせの返事は、事務の人からメールだけで来ることが多い。ScholarOne とメールの中身が違うときは ScholarOne を正とし、違いを研究者に伝える。
- 手紙は最後まで読む（決定・理由・期限・添付・査読の数）。1 文だけを抜き出して要約しない。決定の文は逐語で研究者に見せる（判定の語と理由の文を、対句のまま引く）。

## 手順

1. **どちらの原稿の、どの種類の返事かを決める。**
   - (a) 問い合わせへの返事・状態の変化だけ（AE が付いた・査読に回った など）→ 記録だけ（手順 3）。対応は要らない。
   - (b) 査読に回さない不採択（desk reject）→ 手順 2-b。
   - (c) 査読の結果（major / minor revision・reject）→ 手順 2-c。
   - (d) 採択 → 手順 2-d。
   - 判定が読み取れないときや、2 本の扱いが絡むとき（たとえば編集者が 2 本の重なりを尋ねてきたとき）は、推測せず、原文を見せて研究者に聞く。2 本の関係はカバーレターに書いてある（`C:/ppm-submission/cover-letter.tex`。データ・解析・結果を共有しない）。

2-b. **desk reject のとき。**
   - 理由を分ける。範囲（scope）の理由か、査読の手が足りないか（EMSE が 11-21 に P321 論文を返したのと同じ型）か、中身の判断か。
   - **1306 が範囲の理由で返ったとき**は 1787 にも響く。段 1 の論文の判断 3 の追記では、研究者が「BRM のまま。IME の論文が範囲の理由で不採択になったら MBR に切り替える」と答えた。ただしそれは投稿の前の条件で、1787 はもう投稿してある。しかも次点の MBR には論文 3 が出ている（判断 18）。1787 を取り下げるかどうかは研究者が決める。Claude は推奨と理由を添えて聞く（1787 はシミュレーションの方法の論文で、IME の論文より BRM の範囲に近い、という見立ても添える。見立ては根拠と分けて書く）。
   - 次の投稿先は、memory `feedback_venue_no_talk_zero_cost` の条件（登壇なし・費用ゼロ・APC のある OA は選ばない・ダイヤモンド OA は可）で選ぶ。重なりは進行中の全部の論文の投稿先（JSS・MBR・JEDM・BRM）を洗ってから見る。費用と規程は公式ページで一次で確かめる（出版社のページは Chrome で）。候補の比較はサブエージェントに渡す（Skill `subagent-delegation`）。
   - 1306 の次の先は IME の論文の記録（判断 8・13・234 あたり）の候補から始める。1787 の次の先は段 1 の論文の判断 3（未照合の 15 誌を取り直す）から始める。

2-c. **査読の結果のとき。**
   - 新しいタスクを `/start-task` で作る（たとえば `.steering/2027MMDD-brm-1787-revision/`）。期限（ScholarOne のダッシュボードに出る改訂の期限）を requirement.md の頭に書く。決定の手紙と査読のコメントは ScholarOne から写し、タスクの中に置く（公開しない・外部の LLM に送るのは指摘の文だけにする）。
   - 指摘を 1 つずつ番号を付けて表にする（査読者・逐語の要旨・対応・直した場所）。Skill `paper-write` の改訂の手順に従う。直しは足すより移す。対応を採るか採らないかは研究者が決める。
   - 改訂の後、Skill `attack-me` をかけてから再投稿する。
   - 原稿のソース: 1787 は `papers/per-person-power-map/manuscript`（`bash build.sh <tpl> <out> --submission`）。1306 は枝 `docs/ime-release-1.0.2-published` の `papers/ime-observation`。
   - 公開物（GitHub `mikotomiura/keystroke-two-tests-power` と Zenodo 10.5281/zenodo.25239061）を変えるときは新しい版にする（v1.0.1 など）。Zenodo は newversion → 下書きのスクリプトと publish のスクリプトを分け、token を読むスクリプトは scratchpad に書いて研究者に `!` で流してもらう（12-19 の `zenodo_draft.py`・`zenodo_publish.py` の形）。publish の前に中身を研究者に見せる。凍結した条件の本文とコードは書き換えない。
   - 回答の手紙（response to reviewers）は英語で書き、日本語訳を付けて研究者に確かめてもらう。

2-d. **採択のとき。**
   - OA は選ばない（有料）。カラーの印刷が有料なら白黒にする。著作権の書類と校正は研究者が確かめる。費用のかかる項目が出たら止めて研究者に聞く。

3. **記録する。**
   - 1306 の返事: 枝 `docs/ime-release-1.0.2-published` の IME の decisions.md に次の番号（12-21 の時点では判断 239。差し替えの件は枝 `docs/ime-brm-shorten` にある）で書く。その枝の worktree は今はないので、`git worktree add` で切ってから書く。書く前に fetch して番号を数え直す（並行セッションで番号がぶつかったことがある）。
   - 1787 の返事: `.steering/20261215-per-person-power-paper/decisions.md` の次の番号（12-20 の時点では判断 20）に書く。
   - memory `feedback_venue_no_talk_zero_cost` の投稿先の行に結果を足す（不採択・改訂・採択と日付）。
   - .steering だけの変更は push だけでよい（PR は出さない）。

## してはいけないこと

- 返信・再投稿・取り下げ・Submit を研究者の承認なしに進めない。編集部への返信の文は、送る前に研究者に見せる。ログインは研究者が行う。
- 認証情報・住所・電話をチャットや記録に書かない。
- 論文の成果物と編集部への文は学術的な英語で書き、GSE に触れない。
- 打鍵の中身・NDJSON の生ログ・書き手ごとの値を外部の LLM（Codex を含む）に送らない。
- LaTeX や正規表現のバックスラッシュを含む編集を heredoc・sed・`python -c` で行わない。Edit か Write で作った .py で行う。
- 開発の repo で `git add -A` や `git add <dir>` を使わない。応答は日本語で書き、★ や ⚠️ を多用しない。
