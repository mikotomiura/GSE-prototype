# 次のセッション（Mac）: 照合の論文 —— JEDM から返事が来たとき

作成 2026-12-13。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-jedm-submit.md`（`_used/` へ移した）の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-jedm-response.md を読んで。JEDM から照合の論文（1594）の返事が来た。（ここに通知の本文を貼る）
```

## 今の状態（2026-12-13）
- 2026-12-13 02:05 JST（2026-12-12 17:05 UTC）に JEDM へ投稿した。OJS の番号は 1594、区分は Articles、匿名の版なので二重盲検。
- 投稿したもの: 本文（Article Text・`keystroke-log-release-matching-jedm-20261213-main.pdf`・35 頁・SHA-256 の先頭 ffbd85f0）、補足資料（Other・`...-supplement.pdf`・42 頁・182dcf7f）、題・抄録 299 語・キーワード 6・カバーレター（Comments for the Editor）。写しは `~/.cache/jedm-submission/`。組み直すなら manuscript-jedm の `build.sh`（コミット 05e62773 以降は 2 本を組む）。
- AI の講評（Manuscript evaluation）は頼んでいない。
- JEDM の目標は 3 か月なので、最初の判定は 2027-03 中旬ごろの見込み。デスクで落ちるならもっと早い。
- 匿名の複製（anonymous.4open.science・`keystroke-log-release-matching-3E48`）の期限は 2027-04-17。改訂（R+R）になると越えるので、延ばすか作り直す（手順は prereg の decisions の判断 97・strengthen の判断 32）。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` の判断 33〜37（投稿の前の決定・規程・登録・付録の分離・投稿）。判断 2（JEDM を選んだ理由・落ちたら TDP）と判断 4（構成・匿名の版）も。
2. 同 `tasklist.md`（5 まで済み）。
3. `.steering/20261012-public-keystroke-matching-prereg/decisions.md` の判断 100（PoPETs の quick reject の扱い）。デスクで落ちたときの比べに使う。
4. memory の [[project-matching-paper-popets-submitted]]・[[project-paper1-jedm-desk-reject]]（別の論文 2 本が JEDM のデスクで「新しい寄与が無い」として落ちた。同じ編集の目）・[[feedback-paper-concise-main-supplement]]・[[feedback-free-only-budget]]。

## 返事の種類ごとにやること
最初に通知の本文を decisions.md に新しい判断として写し（日時・判定・講評の要点）、memory の照合の論文の項を更新する。そのうえで:

- **デスクでの不採録**: 講評と自前の記録（attack-me round 1〜4 の verdict・判断 31 の /cross-review）を照らし、講評が誤読かどうかを一次で確かめる。次の投稿先は判断 2 のとおり TDP が第一候補（単盲検・無料）。PoPETs なら 2028 Issue 1（締切は 2027-05-31 ごろの推定）。決めるのは研究者なので、推奨と理由を添えて AskUserQuestion で聞く。この時点でプレプリントを出すかも聞く（判断 33 の「採否の後」に当たる）。
- **改訂の求め（minor・major・R+R）**: 指摘を 1 件ずつ表にし、本文・集計の JSON・台本で裏取りしてから、直す・反論する・限るを研究者に聞く。新しい計算が要るなら、手順と基準を計算の前に notes.md にコミットする（分析 13・14 と同じ流れ）。G-GEAR が要る計算は G-GEAR に任せる。直した後は attack-me（Codex つき）と /cross-review を回し、回答書（各点への対応）と差分つきの原稿を用意する。匿名の複製の期限を先に確かめる。
- **採録**: 著者入りの版を `build.sh <template> <out> <author-file>` で組む（著者の欄は repo の外のファイル・BUILD.md）。データと台本の公開の repo の README から投稿先や状態の語を外したままにする（[[feedback-public-no-venue-status]]）。プレプリントの扱い（JEDM は出版後に DOI を足すよう求める）と Dr. Tian に知らせるかを研究者に聞く（判断 33 では知らせないと決めたが、採録は状況が違う）。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。PoPETs 版（`manuscript/`）は変えない。
- 公開物に投稿先や状態を書かない（論文用 repo の README・notes を含む）。
- 投稿システムでの取り消せない操作（規約の同意・Submit・回答の送信）は、押す直前にチャットで 1 回確かめる。
- ディスク: ビルドの前に `df -h /System/Volumes/Data` を見る（2026-12-13 時点で空き約 4.8 GiB）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら、区切りで引き継ぎを書く。
