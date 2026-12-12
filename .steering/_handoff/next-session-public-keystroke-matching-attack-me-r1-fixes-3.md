# 次のセッション（Mac）: 照合の論文 —— attack-me round 1 の直しの残り（8・10・JEDM）

作成 2026-12-12。worktree `/Users/johnd/GSE-wt-matching-manuscript`・枝 `docs/public-keystroke-matching-manuscript`（PR なし）。

## 新しいセッションで最初に打ち込む文

```
/Users/johnd/GSE-wt-matching-manuscript/.steering/_handoff/next-session-public-keystroke-matching-attack-me-r1-fixes-3.md を読んで、照合の論文の attack-me round 1 の直しの残り（8・10）を進めて。
```

## 済んだこと（2026-12-12）
- 直し 1〜4: 1e37be29（判断 18）。
- 直し 5〜7: d1acfa98。DP の先行研究 3 本（V632〜V634）を関連研究に・考察に出す前の検査の 5 段（§9.3 の末尾）と EDM へ戻る §9.4・初出の語に 1 句・表 4 を言葉の名前に（make_tables.py・scriptsize）・図 2 の題に凡例・図 4 の題を主張に。
- 直し 9: 62db7add。参考文献の作業の記録の note を消した・付録 F にコミットの ID と UTC の時刻・匿名の repo の中身の列挙・§8.2 に 31.2・保持者の本文のずれは未検討と 1 文。"in this venue"・"It it" は d1acfa98。
- 私が決めたことは判断 18・19。研究者への報告がまだ（どちらも）。
- 組版は誤り 0・未定義 0・はみ出し 12。

## 先に読むもの
1. `.steering/20261211-public-keystroke-matching-strengthen/decisions.md` 判断 17〜19、`tasklist.md` の 4。
2. 同じ dir の `attack-me/manuscript-jedm/round-1/verdict.md`（表 J・直す順 8）。

## やること（残り）
8. 移す・まとめる: §5.4 の窓の規則・§6.2 のブートストラップ・§6.5・§6.8 の逸脱・§4.1 の確かめ・§7.2 の探索の段・§9.3 の Logs を付録へ。繰り返し（下限の但し書き 6 か所・探索の地位 13 か所・22 倍 8 か所・1,200 人 8 か所）を各 1 か所に（grep で数えてから）。倫理の節を縮める（競技の主催者への通知は書かない事項のまま）。付録の表 24（課題ごとの誤差）が「analysis 11」の小見出しの前に浮いているので位置を直す。移した後に \ref が切れていないか（未定義 0）と、節の番号が変わって本文や verdict の「§」がずれないかを確かめる。
10. 組んで（誤り 0・未定義 0）、texcount（前は本文 13,078 語・抄録 300 語）と readability.py を測り直し、図表を画像にして自分で見る（図 4 の題を直した頁はまだ画像で見ていない）。直しを verdict の 4 の一覧と照らして verdict.md の末尾に 1 行ずつ（1〜9 の分も・コミットの ID つき）。判定の推移を見て round 2 を回すか研究者に問う（major だったので回すのが既定）。その後 /cross-review（範囲は 4ac2b9af..HEAD の原稿と steering）。
11. 研究者に AskUserQuestion で問う（推奨と理由を添えて）: (a) 判断 18・19 の報告（変えるなら戻す）、(b) 匿名の repo の更新は 2026-12-12 に研究者が「投稿前に入れる」を選んだ（判断 19 の 7）。直し 8・10 と round 2 の後に、判断 97 の手順（英訳・作業の repo とのバイトの照合・伏せる語の確認・Force update）で分析 9〜12 の手順・台本・集計を入れる。(c) round 2 を回すか。

## 組み方・守ること
- 組み方: `cd papers/keystroke-log-release-matching/manuscript-jedm && bash build.sh ~/.cache/jedm-template/2024_08_02_jedm-latex ~/.cache/jedm-build`。表は `python3 -I make_tables.py ../../../experiments/20261012-public-keystroke-matching/results sections/generated`。読みやすさは `python3 -I .steering/20261020-public-keystroke-matching-manuscript/paper-write/readability.py papers/keystroke-log-release-matching/manuscript-jedm`（withhold.tex は BODY の外なので別に測る）。はみ出しの元のファイルは main.log の `sections/*.tex` の開く行と Overfull の行を並べて見る。
- 集計の JSON だけを読む。打鍵の記録・本文・キャッシュを開かない・外部 LLM に送らない。
- worktree で作業し、コミット前に `git branch --show-current`。`git add -A` を使わない。push だけで止める。
- PoPETs 版（`manuscript/`）は変えない。
- 文献の番号: 全枝の最大は V634（この枝）。足すなら登録の直前に全枝を見直す（check_citations.py の欠番の違反は枝をまたぐ既存のもの）。
- 応答は日本語。決めてほしいことは推奨と理由を添えて AskUserQuestion。文脈が 50% に近づいたら区切りで引き継ぎを書く。
