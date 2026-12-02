# タスクリスト: 段 1 の鏡（ADR-060 D6）

## 準備
- [x] 引き継ぎ・ADR-060 D6・判断 29・design.md §2 の 3 を読む
- [x] 研究者に決めてもらう（判断 1〜5）
- [x] /reimagine（v2 を採用）

## 縦切り 1a: 純粋な核と証明
- [x] `analysis/handmark/mirror/`（symbol・render・replay・bound）
- [x] 単体テスト 24 本＋guard の本文の検査 3 本
- [x] 変異で、テストが破れを赤にすることを確かめた
- [x] `proof.md`
- [x] fmt・clippy
- [x] コミット 9865caf8（push は研究者に確かめてから）

## 縦切り 1b: 駆動と描画への配線
- [ ] 一時停止の間に打鍵が駆動役へ届くかを確かめる（design §6 の 6・上限には響かない。判断 2 との整合だけ）
- [x] `HandmarkDriver` に `StageMode { Continuous, Mirror }`・本番は `LIVE_MODE`（鏡・b=2・2 秒）。State は窓につき 1 回
- [x] しおりの止めは最後に出した窓の 1 枚
- [x] ポインタの門を閉じ、ポインタのスレッドを起こさない。トレイの「カーソル」「クリック」を隠す
- [x] TS: 寄せの始まりを前の目標に、寄せの時間を窓の長さ − 250 ms に（背景と帯。payload に `span_ms`）
- [x] テスト: 駆動役 5 本・帯 2 本。変異 3 つで赤を確かめた。全体 1467 本・clippy・tsc が緑
- [x] 画面: 開発版（`com.johnd.gse-next.devmirror`・HOME は一時フォルダ・割付の表は今日が late_first）。背景と帯の窓が出ていることを pid の窓の一覧で、帯の描画と動きを窓の番号の撮影で確かめた。背景の窓は撮影できなかった（could not create image from window）。打鍵での揺れの変化は画面では見ていない（研究者の画面で打鍵を合成しないため）。本人の版（pid 878）には触れていない
- [ ] 机上の道具（`desk.rs`）が鏡の版の日の記録を描き直せるようにする（版で分けるか行に印を足すか・縦切り 3）

## 縦切り 2: 本人の課題
- [x] 研究者に決めてもらう（判断 6〜9: 再生の元・試行の長さ・飛ばせるか・出す契機）
- [x] 試行のくじ（10 通りから 6 回・左右・再生の元の日）`analysis/handmark/mirror/task.rs`・`mirror_task_source.rs`
- [x] 行種 `mirror_trial` と schema（`emit_schema` で `current.json`）・capabilities・replay・区間指定削除（2 つの区間）
- [x] 課題のカード（`MirrorTaskCard.tsx`・2 枚の面・打ち込み欄は保存しない）・日の問いが閉じた直後・段 1 の駆動役のカードの順
- [x] テスト（純粋な部分 14 本・読み口 2 本・駆動役 2 本・行 1 本・削除 1 本・宣言 1 本）・全体・clippy・tsc
- [x] 開発版（`com.johnd.gse-next.devmirror`・一時の HOME・合成の過去の記録）で、確かめ用の口から課題が出ることをログで確かめた（`mirror task: offered`）。overlay は画面の取り込みから外されている（`set_content_protected`）ので撮れない
- [x] 部品だけをブラウザの台（Tauri の呼び出しを偽物に）で描き、2 枚の面・説明と「n / 6」・動いている間の打ち込み欄の焦点・止まった後の左右・押した後の次の試行・正誤を出さないことを確かめた。カードの幅を面に合わせた
- [ ] 本物の overlay（非アクティブの NSPanel）で打ち込み欄に打てるか・面が打鍵で動くかは未確認（研究者に見てもらう）

## 縦切り 3: 机上の道具（`experiments/20261202-mirror-desk/`）
- [x] 研究者に決めてもらう（判断 10〜13）・条件を計算の前にコミット（d697993e）
- [x] 段の境を公開データから決め直した（`mirror/levels.rs` を生成・run.sh が生成し直して差を確かめる・逸脱 1・2）
- [x] 刺激の bin `gse-mirror-desk`（本番と同じ `MirrorStage`）
- [x] 公開データで M3 天井・M4 雑音の模型・M5 照合（上限と量だけ）・M6 書き手の識別。run.sh で再現を確かめた
- [ ] 本人の記録で M7 系の判断・M8 経過（記録を開く前に条件を足す・次のタスク）
- [ ] 机上のコマ（`desk.rs`）で鏡の版の日を描き直す（次のタスク）
- [ ] 発見 2 つを研究者に決めてもらう: 2 秒・b = 1 が b = 0 の重複になる・b ≥ 2 で天井がほぼ 1

## 仕上げ
- [ ] /cross-review（Codex）・code-reviewer・security-checker
- [ ] v0.1.51 のタグは研究者の確かめの後
