# 次のセッション（Mac）: 段 1 の v0.1.51 の支度 —— push・CI・版の番号とタグ

書いた日: 2026-12-03（Mac）。枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）。origin より 22 本先（push していない）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-v051-push-and-tag.md を読んで、§2 の順で進めて。
```

## 0. ここまで（2026-12-02〜03）

- 鏡（ADR-060 D6）の課題・机上の道具・判断 21〜23（回収で閉じた記録の読み手・調停器の時計の飛び）が枝に載った。レビュー（code-reviewer・security-checker・/cross-review の Claude と Codex）の指摘は直した。
- 本物の overlay の確かめが済んだ（tasklist の縦切り 2・2e0da486）: 欄に打てる・フォーカスを奪わない・面と背景が打鍵で動く。
- Windows の問いのカードの焦点の直し（G-GEAR・`.steering/20261202-s1-overlay-focus-windows/`）は、すでに枝に入って push 済み（研究者の決定: 版は 0.1.51 を Mac で上げる）。
- 本人の gse-next は v0.1.49 のまま（12-08 まで）。12-03 未明に確かめの間に一度終了され、起動し直した（記録は 22:31〜01:02 JST に空き）。

## 1. まず読むもの

- `git-workflow` Skill（版の番号・タグ・push の規則）
- `.steering/20261202-stage1-v050-overlay-focus/swap-runbook.md`（12-08 の後の本人の版の入れ替えの手順。v0.1.50 前提で書かれているので、v0.1.51 に読み替えるところを確かめる）
- `.steering/20261202-stage1-mirror/tasklist.md` の未完の項目

## 2. やること

1. **push の前の確かめ**: `cargo test --workspace`・clippy・tsc・`npm run test:handmark`・schema の drift（`emit_schema` と `current.json`）。空きが 8 GiB 未満なら `cargo clean`（2026-12-03 で 13 GiB）。
2. **push**（研究者に確かめてから・PR は作らない）: `git push origin feature/s1-v050`。CI（Windows を含む）が緑になるまで見る。Windows の CI は hosted（G-GEAR は 11 月中ふさがり・12 月は空きを確かめる）。
3. **版の番号を 0.1.51 に上げてタグ**: v0.1.50 のときのコミット（`git log --oneline --grep "0.1.50"`）と同じ形で。タグを付けるか・配布物（dmg）を作るかは研究者に聞く。
4. **12-08 の後の入れ替えの手順を v0.1.51 に合わせる**（swap-runbook）。同意の版（`S1_PROBE_CONSENT_VERSION`）が変わらないことを確かめる（変わると本人の段 1 の問いが止まる）。

## 3. 残っているもの（今回はしない）

- 12-08 の後: `trial_stimulus` を机上の道具へ配線する・鏡の版の記録で M7・M8 を回し直すかは研究者が決める。
- 3 名の段の前: 同意文書の記録の項目の表に `mirror_trial` と meta の `handmark_*` を足す・gse-dataset の schema の同期（main へ移すとき）。
- overlay（NSPanel）が AX から中身を出さない（支援技術から読めない）。直すかを決める。
- 新しい Skill `macos-app-verification` は本線のチェックアウト（`/Users/johnd/GSE-prototype/.claude/skills/`）に置いただけで未コミット。どの枝で入れるか・CLAUDE.md の Skill の表に足すかは研究者に聞く。empirical-prompt-tuning はまだ回していない。

## 4. 守ること

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49・12-08 まで）を止めない。開発版で確かめるときは `macos-app-verification` Skill の手順で。
- 本人の版で段 1 の同意を押さない。`S1_PROBE_CONSENT_VERSION` を変えない。
- NDJSON の生ログ・打鍵の時刻列を外部の LLM に送らない。
- push は研究者に確かめてから。PR は作らない。
