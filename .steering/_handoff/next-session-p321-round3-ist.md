# 次セッション — p321: attack-me の round 3 → 直し → Elsevier の移送で IST へ

> 作成: 2026-12-18（G-GEAR）。このメモを一次資料にしない。着手するときに状態を測り直す（Gmail・git・論文用リポジトリ）。
> 前提: JSS は 2026-12-17 に査読に回さず不採択（判断 37・逐語は `.steering/20261121-p321-paper-revision/jss-reply-2026-12-18.md`）。研究者の決定は「先に round 3 で直す」「移送で IST」。

## §0 打ち込む用

```
git fetch origin してから MSYS_NO_PATHCONV=1 git show origin/docs/p321-emse-desk-reject:.steering/_handoff/next-session-p321-round3-ist.md を読んで進めてください。
worktree は C:/GSE-wt/p321-desk-reject（ブランチ docs/p321-emse-desk-reject）。タスクは .steering/20261121-p321-paper-revision/（判断 1〜37）。
論文用リポジトリは C:/self-resolution-measure（JSS に出した版はタグ submission-jss-2026-12-16b = 0da13db）。
```

## §1 まず測る

1. IST の規程の原文を Chrome で読む（sciencedirect.com は curl で 403）。確かめること: 購読型の道が無料か・Research Paper の語数や頁の上限・Highlights・データの申告・LaTeX の扱い・移送で来た原稿の扱い。`paper-write` の Step 1。
2. 移送の提案の有効期限（Gmail の no-reply@submissions.elsevier.com の頁・journalfinder の transfers/628dc331-… を Chrome で開く）。期限が近ければ round 3 より先に研究者へ知らせる。
3. Gmail で原著者の照会の返事（`from:gmu.edu OR alaboudi OR latoza`）。来ていれば `next-session-p321-inquiry-reply.md`。

## §2 attack-me の round 3

- `attack-me` Skill に従う（round 1・2 の記録は `attack-me/`）。今回の焦点は事前の選別: JSS の編集長が挙げた 4 基準（"sufficient scientific quality, has new or interesting technical content, is acceptably written in terms of the quality of language and production, and fits the aims and scope"）。編集者の役（E）は本文だけを読み「査読に回すか」を IST の編集者の立場で判定させる。査読者 3 人は IST の範囲の実在の論文で接地する。
- 指摘は一次で裏取りし、対応の採否は研究者が決める（査読の結果は研究の証拠ではない）。
- 2 回続けて事前の選別で落ちたことを踏まえ、「leading journal にはまだ早い」と読まれうる所（貢献の見え方・2 つの公開データの再解析だけであること・単著・長さ 29 頁）を監査役にも見させる。

## §3 直しと出す前

- 直しは論文用リポジトリの新しいブランチ。`paper-write`（足すより移す）→ `make_results.py` の検査と変異 → `bash run.sh` → `TECTONIC=<path> bash paper/build.sh` → `/cross-review` 2 巡。
- 新しいタグ・Zenodo の新しい版（再現一式とプレプリント）・Data availability の DOI を差し替えるかを研究者と決める（Zenodo は研究者が `!` で実行・前例 `zenodo-runs/`）。
- 移送の操作（雑誌を選ぶ・規約・最後の送信）は研究者がする。私は Chrome で入力と添付まで（EM の技術メモは `next-session-p321-jss-reply.md` §6）。利益相反の Word は `jss-submission/make_declaration_docx.py`（記号を使わない）。カバーレターに JSS・EMSE の経緯を書くかは研究者。

## §4 守ること

- 返答は日本語。★ や ⚠️ を多用しない。公開物には GSE への言及を入れない（学術的な英語）。
- 外に出る行為（push・タグ・Zenodo・移送の送信・メール）は研究者がするか、研究者の確認の後に。
- APC のある OA の道は選ばない。採択の後も購読型。
- git は明示のパスで add。steering だけの変更は push だけ。状態を変える呼び出しの出力はファイルに保存して 1 回だけ。
