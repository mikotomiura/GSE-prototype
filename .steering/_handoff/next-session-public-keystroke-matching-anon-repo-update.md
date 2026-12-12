# 次のセッション（Mac）: 照合の論文 —— 匿名の repo の更新（分析 9〜14）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-cross-review-jedm.md`（`_used/` へ移した）の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-anon-repo-update.md を読んで、照合の論文の匿名の repo の更新を進めて。
```

## 済んだこと（2026-12-12）
- /cross-review（範囲 `4ac2b9af..48822d6f`、原稿と steering。Claude と Codex）: 重大 0。指摘はすべて裏取りして全部直した（0fe41d52・push 済み）。記録は `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` の判断 31。抄録は 300 語、本文は 12,567 語。JEDM 版は 0 errors・overfull 12、preprint は 0 errors。
- round 3 と round 4 の `attack-me/.../tmp/` を消した。
- Codex に既知の未決を添えるときの方法: review の wrapper は依頼文が固定なので、consult の wrapper（`scripts/run-codex-consult.sh`、本線のチェックアウトから回す）に、依頼文・既知の未決・secrets-filter を通した差分を 1 つの md にして渡した。

## 先に読むもの
1. `.steering/20261012-public-keystroke-matching-prereg/decisions.md` の判断 97 とその追記 1・2（匿名の複製の手順。入れるもの・入れないもの、英訳の照らし方、伏せる語、Force update）。
2. `.steering/20261211-public-keystroke-matching-strengthen/tasklist.md` の 4 の最後の行。
3. `experiments/20261012-public-keystroke-matching/notes.md` の分析 9〜14 の節（英訳の元）。

## やること（順に）
1. 論文用 repo（private・`keystroke-log-release-matching`）の手元の写しを探す。この Mac の `~` 直下には無かったので、無ければ `gh repo clone` で `~/.cache` の下に取る。前回の最後のコミットは `5ea8f12`（11-17）。
2. 分析 9〜14 の台本・自己検査・集計の JSON・notes の英訳を足す。英訳は判断 97 と同じ手順で行う。サブエージェント（Opus）に書かせ、数値は原文と機械で突き合わせ、書き手 1 人の値を入れず、ハッシュは UTC の時刻に置き換える。作業の repo とバイト一致を照らしてから push する。
3. anonymous.4open.science の「Force update」を Chrome で押す。⚠️ 押す前に研究者に確かめる。その後、ログインなしの curl で取り直し、バイト一致と伏せた語の行だけの差を確かめる。期限は 2027-04-17。
4. 原稿の open-science の節・付録 C が、足した分析を正しく指しているかを確かめる。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。PoPETs 版（`manuscript/`）は変えない。
- ⚠️ ディスク: 2026-12-12 に空きが 1.0 GiB まで減ってコマンドが止まった。研究者の了承を得て、ランナーの作業領域の repo の写しと uv のキャッシュを消し、4.7 GiB まで戻した。ランナーの下限 8 GiB には届いていない。clone やビルドの前に `df -h /System/Volumes/Data` を見る。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら、区切りで引き継ぎを書く。
