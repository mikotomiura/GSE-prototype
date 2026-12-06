# 次のセッション（Mac）: 候補版の枝に配る準備を入れ、1 人ぶんを通しで試す

書いた日: 2026-12-07（Mac）。枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）と `release/s1-n3-2-rc`（作業ツリー `/Users/johnd/GSE-prototype-s1-n3-rc`）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-rc-merge-and-person-trial.md を読んで、§0 から進めて。
```

## 0. 先に読む
- `.steering/20261207-s1-participants-build/` の decisions.md（判断 1〜4）・design.md・tasklist.md
- `.steering/20261206-s1-main-sync/decisions.md` の判断 9・10

## 1. 済んだこと（2026-12-07）
- `feature/s1-v050`: G-GEAR のタブの直しを merge（41971dbc）。ci.yml の発火条件がマージで黙って main の値になっていたのを戻した（f2b0d438・この枝の push で CI が走る）。手元の cargo test は lib 1,696 件緑・clippy 緑
- 候補版 v0.1.54: `release/s1-n3-2-rc` に段 1 の枝を merge・定数 `s1-n3-2`・版 0.1.54（26823138）。タグの CI は緑、プレリリース、Latest は v0.1.52。dmg と exe の中身: 版 0.1.54・`s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0・署名 OK（SHA-256 は dmg `bb1768f2…`・exe `93207792…`）
- G-GEAR の確かめ直しの引き継ぎ: 枝 `release/s1-n3-2-rc` の `.steering/_handoff/next-session-ggear-s1-v0154-recheck.md`（push 済み）
- 配る準備（`feature/s1-v050`・push 済み b5e98fd6）: `make-common-app-zip.sh --mode s1 --audience self|participants`・門の縛り・`scripts/make-s1-person-folder.sh`・3 名向けの README（研究者が承認）。/cross-review 1 巡目の対応済み（判断 3）
- フォームの本番の配備は凍結の後・配る直前（研究者・判断 2）

## 2. やること
1. 枝の CI（b5e98fd6・Windows の check）の結果を見る。赤なら直す
2. `release/s1-n3-2-rc` に `feature/s1-v050` を merge する（台本と README を候補版の枝に入れる。コードの差は前と同じ 4 ファイルだけのはず）。push は研究者に確かめてから
3. 候補版の枝のチェックアウトから通しで試す: `make-common-app-zip.sh --mode s1 --audience participants --tag v0.1.54 --config <送り先>` → `make-s1-person-folder.sh --os macos|windows --pid P9xx …`。門の [2]・[3] が緑になること（本人の線から回すと赤になるのは確かめ済み）。送り先は本線のチェックアウトの `/Users/johnd/GSE-prototype/Form_O1/o1_submit.json`（git の外・worktree には無い。本人の配布物 `~/Desktop/S1_実施用_macOS/g1-submit.json` と送り先が同じことを 12-07 に照らした）を `--config` に絶対パスで渡す。試しの出力（`dist/_s1_participants`・`dist/_s1_persons`）は配らないなら最後に消す
4. G-GEAR の確かめ直しの結果が来たら読む（`release/s1-n3-2-rc` の `verification-windows-v0154.md`）

## 守ること
- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`）と同意の印 `~/.gse/s1_probe_consent` に触れない。この Mac で候補版を起動しない
- NDJSON の生ログ・打鍵の時刻列を外部の LLM に送らない。push は研究者に確かめてから・PR は作らない
- 事前登録の値（前期・後期の長さ・頻度）はまだ決まっていない。人ごとの台本の値は試しの値で回し、本番の表は凍結の後に作る
