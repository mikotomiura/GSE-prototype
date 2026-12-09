# 次のセッション（G-GEAR）: 候補版 v0.1.56 を Windows の実機で確かめ直す（収集だけ）

書いた日: 2026-12-10（Mac）。枝 `release/s1-n3-2-rc`。

## 入口の文

```
.steering/_handoff/next-session-ggear-s1-v0156-recheck.md を読んで、§0 から進めて。
```

## 0. 先に読む
- `.steering/20261206-s1-n3-2-candidate-build/verification-windows-v0154.md`（前回の確かめ。準備・後始末・トレイの押し方・窓の列挙の道具はこれと同じにする）
- `.steering/20261210-s1-windows-setup-dup/`（今回の直し）
- `.steering/20261209-s1-open-card-expiry-and-config-gate/requirement.md`（v0.1.55 で入ったカードの期限）

## 1. 何が変わったか
v0.1.56 は v0.1.54 に次を入れた候補版（配らない・プレリリース）。同意の版は `s1-n3-2` のまま。
- v0.1.55（12-09）: 答えないカードを 10 分で下ろす（`skip_reason = expired`）・終了と一時停止で開いていたカードにも行を書く（`ended`）・送り先の門
- v0.1.56（12-10）: Windows でしおりのタブとメモの欄の窓の setup が 2 回呼ばれ、`BUILD_FAILED` で出なかったのを 1 回にした（前回の結論の 1）

## 2. 準備（前回と同じ形）
- `gh release download v0.1.56 -p gse-next.exe`。バイト数と SHA-256 を記録し、実体の文字列 `s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0 を見る。
- 一時フォルダ・印・環境変数・Run の控え・手跡の割付の表（前期 0 日で今日を `late_first` に）は前回と同じ。表はタグ `v0.1.56` のソースの `gse-handmark-table` で作り、今日の番号は計算し直す。

## 3. 確かめること
起動の直後の applog に `s1 tab: unavailable` と `s1 memo window: unavailable` が **出ない** ことを最初に見る。出たらそこで止めて結果を書く。

| # | 内容 | 見るもの |
|---|---|---|
| 4a | しおりのタブ・メモの欄（条件 16） | 右の縁のタブの窓（幅 10・高さ 44 の見込み）がある・研究者の目で見える。タブを押す（またはトレイの「しおりを挟む」）とメモの欄が出て、`shiori_memo` の `closed_by` が `unavailable` でない。誘う腕（`probe_invite` on）のときにタブが伸びるか（研究者の目） |
| 4c | 一時停止の後のタブ | 一時停止→再開の後もタブが出る。applog に `display affinity read back is 0x0` が出ない。窓の affinity が `WDA_EXCLUDEFROMCAPTURE` |
| 新 | カードの期限（v0.1.55） | カードが出たら 1 回は答えずに 10 分置き、カードが下りて `realtime_label`・`activity_label` の `skip_reason` が `expired` になる。開いたまま一時停止か終了をすると `ended` の 2 行 |
| 2 | 4 択のカード | 前回は通った。今回出たら答え方（Ctrl＋Alt＋数字）だけ見る |
| 絵 | 手跡の背景の絵と止めた 1 枚（判断 8） | 前回は絵が見えなかった。打鍵を多めにして、背景の絵が見えるか・しおりで止めた 1 枚の上にアイコンの写しが重なるかを研究者の目で見る |
| 帯 | 一時停止の間の帯 | 前回は一時停止の間も帯が操作に合わせて光った。同じかを見るだけ（直していない。設計どおりかは Mac で照らす） |
| 回帰 | ポインタ・生存監視 | `pointer_bin` の行が出る・applog の `keyboard hook may be dead` が 0 |

## 守ること
- 修正はしない（収集だけ）。結果は行の種類・数・はい/いいえで、`.steering/20261206-s1-n3-2-candidate-build/verification-windows-v0156.md` に書く。打鍵の時刻列・メモに打った文字は見ない・書かない。
- 研究者の本番の gse-next・自動起動の登録・`%LOCALAPPDATA%\com.johnd.gse-next` に触れない（終えた後に Run の値を控えと比べる）。
- 目で見る項目は実機の画面で（手跡・タブ・メモの窓は撮影に写らない）。
- 一時フォルダと道具・画面の写しは終えたら消す。push は研究者に確かめてから。
