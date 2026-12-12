# 次のセッション（Mac）: 照合の論文 —— round 4（E だけ・Codex つき）と /cross-review（JEDM 版）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。前の引き継ぎ `next-session-public-keystroke-matching-attack-me-r3-fixes-part2.md`（`_used/` へ移した）の続き。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-round4-E.md を読んで、照合の論文（JEDM 版）の round 4（E だけ）と /cross-review を進めて。
```

## 済んだこと（2026-12-12）
- round 3 の直しはすべて済んだ（65d1e63f・a29376a2）。記録は `attack-me/manuscript-jedm/round-3/verdict.md` の 6 の「直しの記録」。本文 12,981 語・抄録 300 語・0 errors・overfull 12・76 頁。
- 分析 14（72a020a7）: 回帰係数は ρ ≤ 10（ε ≤ 33.5）のどこでも耐えなかった。研究者の判断で「基準つきで残す」（判断 28）。notes の「結果と期待との比べ（分析 14）」。
- 次は E を 1 本だけ回す（判断 29）。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 26〜29、`tasklist.md`。
2. `attack-me/manuscript-jedm/round-3/verdict.md`（特に 4 と 6）と `review-E.md`・`brief-E.md`（round 4 の E の依頼文の元）。
3. attack-me Skill（`.claude/skills/attack-me/SKILL.md`）。Codex を加える（memory: attack-me と /cross-review は毎回 Codex）。Codex には既知の未決（verdict の 4 の「未解消のまま」）を渡す。

## やること（順に）
1. round 4: `attack-me/manuscript-jedm/round-4/` に E の brief と carryover（round 3 の E の指摘 10 件と M4・M5・M6・m-1〜m-3 の状態）を作り、E（paper-reviewer・Opus）と Codex を回す。対象は a29376a2 の `manuscript-jedm/`。判定の推移を verdict に並べ、閉じるか研究者に AskUserQuestion。
   - 回帰の限界の見られ方（研究者と合意・2026-12-12）: E と Codex が回帰の否定の結果（判断 28）をどう読むかを見る。特に (a) 試したのは「相関行列を出して係数を解く」1 つのやり方で、回帰を直接扱う専用の手法（§2 の PSI など）ではないこと、(b)「指標がほぼ共線だから」は固有値からの推測で確かめていないこと、を突かれるか。
   - 突かれたら、共線を外す計算を足す案を研究者に AskUserQuestion で出す（推奨と理由を添える）。候補はリッジ（正則化）か、相関の強い指標をまとめて数を減らすこと。効けば共線が原因と確かめられ、「こうすれば出せる」という手引きにもなる。結果を見た後に決める解析なので探索的な扱いで、分析 13・14 と同じ流れ（手順と基準を計算の前に notes.md にコミット → 台本と自己検査 → /cross-review → 実行 → 集計を読む）にする。突かれなければ足さない。
2. /cross-review（範囲 4ac2b9af..HEAD の原稿と steering・Codex を含む）。
3. 匿名の repo の更新（判断 97 の手順・分析 9〜14。Force update の前に研究者に確かめる）。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`。本文の語数は `texcount -sum -q -1` を本文の 10 節に当てた和。抄録は 300 以下。
- preprint（build-preprint.sh）はこのセッションで組んでいない。直しの後に一度組んで確かめる。
- 文献の番号: この枝の最後は V635。足すときは全枝の最大を登録の直前に見直す。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。round 3 の `tmp/` は閉じるまで消さない。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
