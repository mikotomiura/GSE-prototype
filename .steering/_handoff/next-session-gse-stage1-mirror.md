# 次のセッション（Mac）: 段 1 の鏡（本人にだけ分かる手跡）を作る（ADR-060 D6）

書いた日: 2026-12-02（Mac）。腕・タブ・問いのカードの焦点の直しは、枝 `feature/s1-v050`（タグ v0.1.50）に載った。12-08 の後の本人の版の入れ替えは v0.1.50 で行う（`.steering/20261202-stage1-v050-overlay-focus/swap-runbook.md`）。鏡は、できしだい v0.1.51 で足す（研究者の選択・2026-12-02）。

## 0. 2026-12-02 の追記（再起動の後のセッション）

- v0.1.50 の macOS の dmg は CI のやり直しで緑。中身も確かめた（記録 534f1501・`.steering/20261202-stage1-v050-overlay-focus/tasklist.md`）。12-08 の後の入れ替えは v0.1.50 のまま。
- G-GEAR が Windows の問いのカードの焦点の直しを `feature/s1-v050` に積んだ（c48ec816〜e2f4b026）。判断 6 は「版は 0.1.51・上げるのは Mac」。
- **版の決定（研究者・2026-12-02）**: Windows の直しだけの版は切らない。鏡ができたら、鏡と Windows の直しを一緒に 0.1.51 のタグで出す。
- 始める前に `git -C /Users/johnd/GSE-prototype-s1-arms pull --ff-only` で G-GEAR の追加を取り込む。
- Drive の slides の 4 つの pptx（detail・findings・tech・handmark_design の v2）は、研究者が Drive for desktop の同期の状態を見ている途中。届いたかは `search_files`（`parentId = '1_deInB34UVqTE1KN0Xq_KwChtLfoCrWR'`）の fileSize を `/Users/johnd/GSE-prototype-prereg-values/docs/slides/project-overview/` の `wc -c` と照合する。

## 入口の文

```
/Users/johnd/GSE-prototype-s1-arms/.steering/_handoff/next-session-gse-stage1-mirror.md を読んで、§0 を見てから §2 の順で進めて。
```

## まず読むもの（一次）

- ADR-060 の D6（鏡）・D8（段の設計）・決めずに残すもの 6: `/Users/johnd/GSE-prototype-adr060/docs/adr/ADR-060-stage1-redo-arms-tab-mirror.md`（枝 `docs/adr-060-stage1-redo`）
- 判断 29（鏡は研究として最も強い形で行う・実装と日程は理由にしない）と `design.md` §2 の 3: `/Users/johnd/GSE-prototype-wt-concept/.steering/20261126-gse-concept-field-companion/`
- 先行: [P644]（偽カーソル）・[P645]（随伴性の検出・Wen & Haggard 2018）・[P646]（min-entropy）
- 手跡の今の描画: `handmark_*.rs`（`handmark_stage.rs`・`handmark_edge_strip.rs`・`handmark_driver.rs`・`handmark_store.rs`）と ADR-052・ADR-059

## 1. 作るものの全体（D6 と ADR-060 の実装の項から）

1. **表示の作り（上限の証明）**: 常時の手跡の描画の入力を、窓ごとに b ビットまでに縛る。更新は窓の境でだけ行う（画面が変わる時刻も情報を運ぶので、描画の全経路を縛る）。窓 w 個からの照合の成功率 ≤ 2^(b·w)/N を証明で示し、単体テストで縛る。
2. **本人の課題**: 1 日 1 回・約 1 分。日の終わりの問いの直後（無作為の機会の外）。
   - 2 枚の面のどちらが今の自分の打鍵で動いているかを選ぶ。もう片方は、本人の別の日の打鍵の時刻列の再生（端末の中だけで読む）。
   - b と窓の長さを試行ごとに無作為に変える。正誤は本人に返さない。
   - 行種は、押した側・正誤・秒数・b・窓の長さ（本文なし）。
3. **2 つの機械の対照**（同じ刺激・机上）:
   - 理想の観測者: 時刻を持ち、相関から当てる。
   - 攻撃者: 時刻を持たず、本文の照合・誰か・系の判断・経過を当てる。量だけの予測器と比べる。
   - 先に公開データと本人の記録で回す。記録は外へ出さない。
4. **Windows 版の手跡**（b ビットの描画）: 今は Windows に手跡が無い（ADR-059 D5）。G-GEAR の別のタスク。

## 2. やること（/start-task から・高難度なので Plan と /reimagine を使う）

1. 研究者に AskUserQuestion で決めてもらう（決めずに残すもの 6）。推奨と、変えると何が変わるかの数を添える。
   - b の値の範囲
   - 窓の長さ
   - 1 日の試行の数
   - 手跡の off の日・前期に鏡の課題をどう扱うか
2. 上の 1〜3 を、Mac で単独に積める縦切りに分ける（4 は G-GEAR）。勧める順は 1（証明と描画の縛り）→ 2（課題の窓と行種）→ 3（机上の道具）。
3. 1 から実装する。証明は `.steering/` に書き、単体テストで縛る。上限が実装の入力で成り立たないと分かったら止めて研究者に言う（ADR-060 の見直しのきっかけ）。

## 3. 守ること（前のタスクから）

- 本人の gse-next（`~/Desktop/S1_実施用_macOS/`・v0.1.49・12-08 まで）を止めない。開発版は identifier を変え、HOME を一時フォルダにする。AX で押さない（同じ名前のプロセスで取り違える）。窓は pid で読み、押下は座標の CGEvent。
- 本人の版で段 1 の同意を押さない。`S1_PROBE_CONSENT_VERSION` を変えない。
- UI は画面で見るまで完了ではない。クリックを受ける非アクティブの窓は、押す前と後の前面の pid を測る。
- `CARGO_TARGET_DIR=$HOME/.cache/gse-target`。空きが 8 GiB 未満なら push の前に `cargo clean`（2026-12-02 は空き 7 GiB 前後・スワップ 9 GiB）。
- NDJSON の生ログ・打鍵の内容を外部の LLM に送らない（再生の時刻列も同じ）。
- push は研究者に確かめてから。PR は作らない。凍結は勧めない。
- 決めごとは AskUserQuestion（日本語・推奨つき）で聞く。

## 4. 並行で残っているもの（このタスクではしない）

- Windows の問いのカードの焦点: `.steering/_handoff/next-session-gse-s1-overlay-focus-windows.md`（G-GEAR）
- 事前登録の書き換え（主の問いを D3 に・鏡の判定の規則）と attack-me。
- 同意文書の改訂案（3 つの腕・タブ・鏡の課題・しおりのメモ・戻る時の感じ）。
- 12-08 の後の入れ替え（v0.1.50・手順書のとおり）。
- gse-dataset の schema の同期（main へ移すとき）。
