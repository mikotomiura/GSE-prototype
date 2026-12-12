# 次のセッション（Mac）: 照合の論文 —— JEDM への投稿の準備

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-anon-repo-update.md`（`_used/` へ移した）の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-jedm-submit.md を読んで、照合の論文の JEDM への投稿の準備を進めて。
```

## 済んだこと（2026-12-12）
- 匿名の repo の更新（判断 32）: 論文用 repo（private）`4ce9995` に分析 9〜14 の台本 8・集計 6・notes の英訳・README を足した。anonymous.4open.science を Force update し、ログインなしの curl で 101 ファイル中 99 がバイト一致、README と notes は伏せた語の行だけ違う。期限 2027-04-17。手元の写しは `~/.cache/keystroke-log-release-matching`。
- 原稿の open-science の節と付録 C（`appendix-withhold.tex`）は、匿名の複製の中身と git の記録に合う（原稿は変えていない）。
- これで tasklist の 0〜4 の作業は済んだ。残るのは下の 1（読みやすさの残り）と投稿の手続き。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` の判断 2（JEDM を選んだ理由）・判断 4（構成・匿名の版で出す）・判断 31・32。
2. 同 `tasklist.md`（未了は「否定や限定の重なりを減らす」だけ。親の箱は子が済んでいるので閉じてよい）。
3. 同 `design.md` の読みやすさの数と判断 24 の 5（否定や限定が 2 つ以上の文は design.md で 68、判断 24 の時点で 63。目標 40 以下。「今回は減らしていない」）。
4. `.steering/20261012-public-keystroke-matching-prereg/decisions.md` の判断 100（プレプリントは改訂版ができてから出す・Dr. Tian には進め方が具体になってからまとめて知らせる）と判断 98（PoPETs のときの登録の手順）。
5. `papers/keystroke-log-release-matching/manuscript-jedm/BUILD.md`（雛形の取り方・`build.sh`・著者入りの版）。

## やること（順に）
1. 最初に研究者に AskUserQuestion で聞く（推奨と理由を添える）:
   - 否定や限定の重なり（63 → 40 以下。先に readability.py で今の数を測り直す）を投稿の前に減らすか。推奨は「減らす（数え方の語 exploratory・preregistered・after・only は残し、文の組み替えで下げる）」。PoPETs の quick reject の講評と round 6 の E が明快さを挙げており、論文 1〜3 の不採録とも同じ型のため。減らすなら、文の意味を変えないこと・数値と参照のキーの一致を台本で照らすこと（design.md の文の分け直しと同じ方法）。
   - プレプリント（Zenodo など推薦の要らない置き場。arXiv の推薦は無い）を投稿と同時に出すか、採否の後にするか。JEDM は投稿前の原稿の公開を勧めているが、二重盲検の匿名性との関係を先に規程の原文で確かめる。
   - Dr. Tian に投稿を知らせるか（判断 100 の 4 で保留中）。
2. JEDM の投稿の規程を原文で取り直す（<https://jedm.educationaldatamining.org/index.php/JEDM/about/submissions>）。確かめる点: 頁や語の上限・匿名化の求め（PDF の情報・自己引用・成果物の URL）・カバーレター・投稿の欄（キーワード・分野・推薦する査読者・利益相反・AI の開示）・データと成果物の方針。venue-survey.md では上限が「未確認」のまま。
3. 投稿版の PDF を `build.sh` で作り、匿名性を調べる: PDF の埋め込みに手元のパス・名前・GSE・Y5R7N・PTEX が無いこと（PoPETs のときの判断 97 の追記と同じ確かめ）。図表を画像で見る。抄録 300 語・本文 12,567 語は判断 31 の値。
4. 投稿の欄の文（題・抄録の LaTeX なしの版・キーワード・AI の開示・カバーレター）を作業の scratchpad に用意し、研究者に見せる。
5. 投稿システム（OJS）の登録は Chrome で行ってよいが、校正刷り（システムが作る PDF）を研究者に見てもらってから Submit する。同意の印は私が押し、取り消せない操作（規約の同意・Submit）は押す直前にチャットで 1 回確かめる。
6. 投稿したら日時と番号を decisions.md に書き、memory の照合の論文の項を更新する。匿名の複製の期限（2027-04-17）が査読の期間（約 3 か月）に足りるかも書く。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。PoPETs 版（`manuscript/`）は変えない。
- 公開物に投稿先や状態を書かない（論文用 repo の README・notes を含む）。
- ディスク: 空きは約 4 GiB（ランナーの下限 8 GiB に届いていない）。ビルドの前に `df -h /System/Volumes/Data` を見る。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら、区切りで引き継ぎを書く。
