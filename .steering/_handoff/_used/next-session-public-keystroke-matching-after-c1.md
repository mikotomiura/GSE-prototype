# 次のセッション（Mac）: 照合の論文 —— C1 を書き直した後の本文の整え（JEDM）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（559fe67b まで push 済み・PR なし）。

## 新しいセッションで最初に打ち込む文

```
.steering/_handoff/next-session-public-keystroke-matching-after-c1.md を読んで、照合の論文の本文の整え（脅威の節・記号・手引き・結論・preprint・読みやすさ）を進めて。
```

## 済んだこと（2026-12-12）
- 分析 11・12 の結果を design.md に要約した（9e8f0ac6）。A_10 は ε ≥ 0.5 で合格・A_1 は全 ε で合格・回帰の係数は崩れる・形 P は N = 10 だけ防げて 100・1,000 は判定不能・実データでは M4+ の漏れは支配しない。
- C1 の書き直し（559fe67b）: `manuscript-jedm/sections/withhold.tex` を「何を隠すか（命題 1〜3）→ 標準の仕組み → 脅威に合わせた出し方 → 読み」に組み替え、付録 `appendix-withhold.tex` に証明・分析 11・12 の手順・移した表。抄録（300 語）と序論の C1。表と図は `make_tables.py` が JSON から作る。命題 2 の曲線は `proposition2_curve.py`（v1 の ρ = 0.5 の 2.61 は誤りで 2.51・判断 14）。組版は誤り 0・未定義 0・はみ出し 12。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 9〜14、`tasklist.md`、`design.md` の「分析 9〜12 を合わせた読み」。
2. `outline-jedm.md` §4（脅威の節を短く・記号を言葉の名前に）。
3. 今の `sections/withhold.tex`・`introduction.tex`・`discussion.tex` の「What a releasing party can take away」・`conclusion.tex`。

## やること（tasklist の 2 の残り → 3 → 4）
1. 手引き（C3）を書き直す: 考察の takeaways と序論の C3 の箇条に、C1 の新しい結論（研究の問いが集計で答えられるなら書き手ごとの値を出さず集計を中央の DP で・順位相関への選び替えと人数の条件・書き手ごとの値が要るなら管理された提供）を入れる。序論の C3 の「which releases we found no safe setting for」も見直す。結論（`conclusion.tex`・今は処理の結果だけ）に C1 を足す。
2. 脅威の節を短く＋模式図 1 枚、記号を言葉の名前に（outline-jedm.md §4）、付録へ移す。
3. `preprint.tex` に withhold と appendix-withhold を足す（`build-preprint.sh` で組む）。
4. readability.py の後の数（withhold.tex は 9 節の外なので別に測る）を design.md に。
5. 一言の作り直し（分析 9〜12 の結果と客観的な棚卸しから）→ attack-me（Codex を含む）→ /cross-review。

## 組み方
`bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`（雛形はそこに展開済み）。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。図と表を変えたら pdftoppm で画像にして自分で見る。

## 守ること
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める（PR は研究者に確かめる）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
