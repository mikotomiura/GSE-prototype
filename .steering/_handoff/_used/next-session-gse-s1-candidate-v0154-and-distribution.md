# 次のセッション（Mac）: 候補版 v0.1.54 を作り直し、G-GEAR の確かめ直しと配る準備へ

書いた日: 2026-12-06（Mac）。枝 `feature/s1-v050`（作業ツリー `/Users/johnd/GSE-prototype-s1-arms`）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-candidate-v0154-and-distribution.md を読んで、§0 から進めて。
```

## 0. 先に読む
- `.steering/20261206-s1-main-sync/` の decisions.md（判断 1〜8）と tasklist.md
- 前の引き継ぎ `.steering/_handoff/next-session-gse-s1-main-sync-and-candidate2.md` の §2 の 5〜7・§3

## 1. 済んだこと（2026-12-06）
- `feature/s1-v050` に origin/main（4668bb87）をマージした（657b8ba7）。衝突は 33 ファイル。/cross-review（Claude＋Codex）の 1 巡目の指摘を直した（60048567）
- 入ったもの: ポインタ（fbd9df2d・6c9822c6）・生存監視（7a8834bb）・押したままのキー（a1e628c4）・どけた回数（c73d45ff）・手跡の Windows 版（60d78e1f ほか）・止まりの層（既定は切ったまま）・時計の関門（logger）
- 答えのカードは main の ADR-058 の実装に寄せた（判断 3）。同意の版の定数は `s1-self-trial-1` のまま（判断 5。マージが黙って `s1-n3-1` を入れかけた）
- 緑（macOS）: `cargo test --features package`（lib 1,694 件ほか）・clippy -D warnings・gse-replay の golden・tsc・test:handmark 71 件・vite build・CI の frontend-check と同じ検査・`check-s1-release-readiness.sh --selftest`
- 未: Windows のコンパイルとテストは CI でしか見ていない（push の後）。schema の parity は枝だけの行種で合わない（判断 6・マージの前から同じ）

## 2. やること
1. push の状態を確かめる（研究者に確かめてから push する決まり。push 済みなら CI の Windows の結果を見る。赤なら直す）
2. G-GEAR のタブの直し（枝 `fix/s1-tab-affinity-windows`・引き継ぎ `next-session-ggear-s1-tab-affinity-fix.md`）が push されていれば `feature/s1-v050` に入れる。12-06 の時点では未 push
3. 候補版を作り直す: `release/s1-n3-2-rc` を新しい `feature/s1-v050` に載せ直し、`S1_PROBE_CONSENT_VERSION` を `s1-n3-2` に上げる。版は 0.1.54・プレリリース・Latest は本人の版のまま
4. G-GEAR の確かめ直しの引き継ぎを書く: v0.1.53 の項目 2（4 択のカード・答えのキー）・3（ポインタの行）・4c（一時停止の後のタブ）・5（トレイ。どける項目が足された）・6（一時停止）と、生存監視（マウスだけの時間に `starve_window` が出ないこと）。加えて、手跡の日にしおりを挟むと止めた 1 枚の上にアイコンの写しが重なるか（判断 8）
5. 配る準備: 参加者向けの組み立て（`make-common-app-zip.sh` に `audience=participants` の道・`check-s1-release-readiness.sh` の [1] の縛り）と、人ごとのファイル（手跡の割付・P-ID）の作り方。フォームの本番の配備の時期は研究者に聞く
6. 目標（研究者「12/8 までにベストを尽くせ」）: 12-08 までに 3 名の版（事前登録の値に依らない部分）と配る準備

## 守ること
- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`）と同意の印 `~/.gse/s1_probe_consent` に触れない。この Mac で候補版を起動しない。12-08 の本人の版の入れ替えは予定どおり v0.1.52（判断 2）
- NDJSON の生ログ・打鍵の時刻列を外部の LLM に送らない。push は研究者に確かめてから・PR は作らない
- Codex の予算は本線のチェックアウトの台帳で見る（12-06 は 895,465 / 2,400,000）。remerge-diff を Codex に渡すと作業ツリーを読みに行き、約 80 万トークンかかった
