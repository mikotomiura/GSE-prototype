# 次のセッション: 論文 3 の JoWR 版の attack-me round 2 と投稿の材料

> 作成: 2026-12-24（G-GEAR）。枝 `docs/gse-paper3-per-person-learning`（worktree `C:/wt/gse-paper3`）。
> 前の引き継ぎ `next-session-paper3-jowr-conversion.md` の「すること」1〜3 と 4 の attack-me round 1・直しまでが済んだ。

## 入口の文

```
.steering/_handoff/next-session-paper3-jowr-round2.md を読んで、論文 3 の JoWR 版の attack-me round 2 から進めて。
```

## いまの状態（一次は下のファイル）

- 原稿: `papers/per-person-learning/manuscript/jowr.tex` と `jowr-titlepage.tex`（`.steering/20261125-paper3-next-venue/paper-write/to_jowr.py` の出力。main.tex は変えていない）。本文 7,427 語（`count_jowr.py`）・抄録 200 語・キーワード 5・49 頁・ビルドのエラー 0。commit e4767740。
- attack-me revision-jowr round 1: 判定 major（R1 major・R2 major・R3 minor・E「直してから回す」・Codex major）。記録は `.steering/20261125-paper3-next-venue/attack-me/revision-jowr/round-1/verdict.md`。
- 研究者の回答（判断 40）: 直す一覧を承認・4.5（歩みの比べ）は付録 S15 へ・5.3 は本文に短く・CS1 は本文に境界の例として残し "students"・題は "Per-writer" にするだけ。
- 直した中身は判断 40 の「実施」と `paper-write/length-log.md` の 12-24 の節、外枠は `outline.md` の "JoWR revision 1"。数の集合は前の版と同じ。
- UB の結果の枠はコメントだけ（2 か所）。8,000 語までの余りは約 570 語。E は 1,200〜1,500 語の空きを求めた（届いていない。UB を入れるときに測り直して研究者に問う）。

## すること

1. attack-me round 2（Step 5: major の後なので回す）。同じ立場・同じ接地の文献（`round-1/panel.md`）。round-2 の dir に context-A（対象 commit・測った値・規程は取り直す）・context-B（判断 40 を足す）・carryover-R1〜R3・E・audit（その役の指摘と判定と採否と対応だけ。他の役を名指ししない）を作る。Codex は並列の 5 本の後に直列で、既知の未決の一覧を添える（UB の枠の空き・題の副題・取り置いた書き手での確認をしていないこと）。
   - 接地の本文は `round-1/tmp/sources/` にある（git が無視する）。round-2 に写すか、消えていれば panel.md の URL から取り直す。
2. 直す → 測る（count_jowr.py・length-log.md）。
3. 投稿の材料: 添え状（付録が長い理由・データへの非公開のリンク）・図の zip・編集室への問い合わせ 1 通（`paper-write/jowr-preprint-inquiry.md` を平易な抄録つきで書き直す。送るのは研究者の許可の後）。題の頁の住所 `@@MAILING-ADDRESS` は研究者に聞く。
4. 分野の人間の読み手の一読は研究者が手配する（判断 32 (4)・attack-me で代えない）。
5. 投稿は研究者（同意と Submit は明示の許可）。

## してはいけないこと

- 論文の成果物は学術的な英語・GSE に触れない・公開物に投稿先や状態を書かない。
- 凍結した結果と主張を変えない（書き直しは見せ方だけ）。
- 打鍵の中身・NDJSON・書き手ごとの値を外部の LLM（Codex を含む）に送らない。有料の DB を使わない。
- UB（判断 33）: 公開は集計だけ・UB 由来の書き手ごとのファイルは公開物に置かない・自由記述は引用しない・提供元の返事が来るまで本計算をしない。
- `git add -A`・`git add <dir>` を使わない。`.steering` だけの変更は push だけ。`.codex/budget.json` をコミットしない。
- 応答は日本語。★・⚠️ を多用しない。

## 残っていること（前の引き継ぎから）

- `/cross-review`（判断 27・28 の差分。tex 本文は送ってよい・未公開の値を含む記録は送らない）。
- `round-*/tmp/` の掃除（attack-me を閉じた後）。
- Gmail の UB のスレッドで提供元の返事を確かめ、来ていれば判断 37 に追記する。
