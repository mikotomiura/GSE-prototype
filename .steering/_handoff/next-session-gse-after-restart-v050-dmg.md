# 次のセッション（Mac・再起動の後）: v0.1.50 の dmg をやり直し、Drive とスライドの枝を確かめ、鏡へ

書いた日: 2026-12-02（Mac）。研究者が Mac を再起動して、スワップ（8〜9 GiB）を縮めた後に始める。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-after-restart-v050-dmg.md を読んで、§1 から順に進めて。
```

## 0. ここまで（2026-12-02）

- 枝 `feature/s1-v050`（worktree `/Users/johnd/GSE-prototype-s1-arms`）に、次のものが積まれている。
  - 腕とタブ（両 OS・CI 緑）
  - 問いのカードの焦点の直し（macOS・前面の pid で確かめた）
  - 版 0.1.50
  - 入れ替えの手順書（`.steering/20261202-stage1-v050-overlay-focus/swap-runbook.md`）
- タグ `v0.1.50`（837c7452）を push した。CI run `46808011903` の結果は次のとおり。
  - build-windows・release は緑。リリースには Windows の exe だけが上がっている。
  - build-macos は Disk guard（空き 6.6 GiB・下限 8 GiB）で落ちた。コードの問題ではない。
- スライドの枝 `docs/stage1-prereg-values-and-stop-rule`（worktree `/Users/johnd/GSE-prototype-prereg-values`・コミット 836e0ea5・19fc8deb・352aff5b）は push を始めたが、大きな pptx と PDF の送りの途中で、このセッションでは終わりを確かめていない。
- Drive の slides フォルダ（`1_deInB34UVqTE1KN0Xq_KwChtLfoCrWR`）では、次の 4 つが 12-01 の版のまま同期が止まっていた（空き不足の疑い）。
  - `GSE_project_detail_v2.pptx`・`GSE_project_findings_v2.pptx`・`GSE_project_tech_v2.pptx`・`GSE_handmark_design_v2.pptx`
  - 同期フォルダには新しい版（作業ツリーと同じ大きさ）を置いてある。

## 1. 空きを確かめる

- `df -h ~` が 8 GiB 以上であること。足りなければ研究者に言う（`sysctl vm.swapusage` と `du -sh /System/Volumes/VM` も見る）。
- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49）が自動起動で戻っていることを `pgrep -fl gse-next` で確かめる。戻っていなければ研究者に言う（私は起動しない）。

## 2. v0.1.50 の macOS の dmg をやり直す

1. `gh run rerun 46808011903 --failed`（macOS の build だけ）。走っている間は手元でビルドしない（同じディスク）。
2. 緑になったら dmg を落として、入れ替えの手順書の「入れ替えの前」の 3・4 を確かめる。
   - `gse-next.app` の版が 0.1.50。
   - `bash scripts/check-s1-release-readiness.sh --audience self --os-only macos --dist <dmg を展開したフォルダ>` が 0。
   - 同意の版の印 `s1-self-trial-1` が実体にあること。
3. `.steering/20261202-stage1-v050-overlay-focus/tasklist.md` の「タグの CI」の行を閉じ、コミットして push（研究者に確かめてから）。
4. 本人の版の入れ替えは 12-08 の後で、研究者が立ち会う。このセッションではしない。

## 3. スライドの枝と Drive

1. `git -C /Users/johnd/GSE-prototype-prereg-values status -sb` で、`docs/stage1-prereg-values-and-stop-rule` が origin と一致しているかを確かめる。ずれていれば push する（研究者は 2026-12-02 に push を承認済み）。
2. Drive の 4 つの pptx の fileSize を、MCP（`search_files` で `parentId = '1_deInB34UVqTE1KN0Xq_KwChtLfoCrWR'`）で読み、作業ツリーの大きさ（`wc -c`）と照合する。作業ツリーのファイルは `/Users/johnd/GSE-prototype-prereg-values/docs/slides/project-overview/`。
   - まだ届いていなければ、Drive for desktop の同期の状態を研究者に見てもらう。

## 4. その後: 鏡

`/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-stage1-mirror.md` の §2 から。1〜3 と文脈が違うので、鏡は 1〜3 を終えて `/clear` した後に、新しいセッションで始めるのがよい。

## 5. 守ること

- 本人の gse-next を止めない。本人の版で段 1 の同意を押さない。
- `CARGO_TARGET_DIR=$HOME/.cache/gse-target`。
- push・タグは研究者に確かめてから。PR は作らない。
- 決めごとは AskUserQuestion（日本語・推奨つき）。返答は日本語で。
- G-GEAR の作業（Windows のカードの焦点: `.steering/_handoff/next-session-gse-s1-overlay-focus-windows.md`）は G-GEAR に任せる。
