# 次のセッション（Mac）: 段 1 の事前登録の凍結の道具を作る —— 腕だけを引き直す再生の口と、節 K・R の解析の script

書いた日: 2026-12-04（Mac）。研究者が選んだ次のタスク（候補 3 つのうち 1。ほかは「同意文書の承認と配る前の実装」「値の枝を main へ入れる」）。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-s1-freeze-tools.md を読んで、§1 から進めて。
```

## 0. 背景

- 事前登録の書き換えの草案は枝 `docs/s1-prereg-adr060`（worktree `/Users/johnd/GSE-prototype-s1-prereg-adr060`・push 済み・PR なし）。主の問いは節 K（腕のくじと 2 つの比べ）と節 R（鏡）。凍結の前に満たすことは草案の §6 の末尾にある。作業記録は同じ worktree の `.steering/20261204-s1-prereg-adr060/`（判断 1〜9）。
- 12-08 に本人の版を v0.1.52 に入れ替える（手順書 `.steering/20261202-stage1-v050-overlay-focus/swap-runbook.md`）。その後の本人の段の記録で §6 の値（窓の長さ L・止まりの間隔 g・機会の数など）を決める。そのとき測れるように、道具を 12-08 より前に作っておきたい。
- 調停器の腕のくじ（`draw_arm`）と段 1 の再生（`src-tauri/src/s1_replay.rs`）は枝 `feature/s1-v050`（worktree `/Users/johnd/GSE-prototype-s1-arms`）にだけあり、main には無い。

## 1. やること

1. `/start-task` で作業記録を作る（枝 `feature/s1-v050` の上・`.steering/20261205-...` など）。
2. 読む: 草案の S1-K1〜K6・S1-R1〜R7・§5.3・§6（`/Users/johnd/GSE-prototype-s1-prereg-adr060/docs/preregistration-stage1.md`）、`src-tauri/src/analysis/probe_arbiter.rs`（`draw_arm`・`RandomFrame::new`・`frame_seed`）、`src-tauri/src/s1_replay.rs`（`run_phase`・`ReplayOptions`）、`src-tauri/src/bin/replay.rs` の `--probes`、`.steering/20261201-stage1-arms-lottery/design.md`。
3. 道具 1（再生の口・S1-K5）: 候補の時刻の乱数と腕のくじは、今はどちらも `frame_seed` から作る（`RandomFrame::new` の `StdRng::seed_from_u64(frame_seed)` と `draw_arm` の鍵）。腕だけを別の種で引き直せる口を作る（例: `draw_arm` の鍵に入れる種を差し替える設定、`gse-replay --probes --arm-seed <n>`）。本番の振る舞いと記録は変えない（`ARBITER_VERSION` を上げずに済む形を先に探す。上げるなら研究者に聞く）。テストを先に: 種を差し替えても候補の時刻・抑止の列は同じ、腕の列だけが変わる、差し替えない再生は今と byte-equal。引き直しで新しく (a) になった機会のカードの閉じる時刻の規則は事前登録の空欄（§6）なので、道具は規則を引数で受ける形にする。
4. 道具 2（解析の script・S1-K2〜K6・S1-R2・R3）: 記録（`probe_arm`・`probe_invite`・`shiori`・`realtime_label`・`key`・`mirror_trial`・`handmark_day`・`observed_intervals`）から、機会ごとの結果の量（窓の中の止まりの総長・しおりを挟んだか・最初の作業の打鍵までの時間）と、Δ・層別の重み・無作為化検定（道具 1 を呼ぶ）、鏡の正答率と Wilson の区間を出す。空欄の値（L・g・余白・δ など）はすべて引数か設定の 1 か所で受け、既定値を持たせない。置き場所は `experiments/<日付>-stage1-arms-analysis/`（`reproducibility-discipline` Skill に従う）。合成のデータ（腕の効果を入れたものと入れないもの）で自己検査を緑にする（効果なしで p が一様・効果ありで検出する）。
5. 本人の記録では、12-08 より前の記録（v0.1.49・腕なし）に当てて読めることだけを確かめる。値を決めること・事前登録を埋めることはしない（本人の段の後のタスク）。
6. `/cross-review` は完了の前に必ず回す（Codex を加える）。

## 2. 守ること

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49）を止めない。メインの窓を閉じない。12-08 の入れ替えはこのタスクでしない。
- 事前登録の空欄を推測で埋めない。道具の既定値として値を置かない。
- NDJSON の生ログ・打鍵の時刻列を外部の LLM（Codex を含む）に送らない。Codex には diff だけ。
- push は研究者に確かめてから。PR は作らない（`feature/s1-v050` は配布の枝）。
- 区切りで止めて報告する（道具 1 と道具 2 の間で一度止める）。範囲を超えて次の作業へ進めない。
