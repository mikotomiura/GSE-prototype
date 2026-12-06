# 次のセッション（G-GEAR）: 候補版 v0.1.54 を Windows の実機で確かめ直す（収集だけ）

書いた日: 2026-12-07（Mac）。枝 `release/s1-n3-2-rc`。

## 入口の文

```
.steering/_handoff/next-session-ggear-s1-v0154-recheck.md を読んで、§0 から進めて。
```

## 0. 先に読む
- `.steering/20261206-s1-n3-2-candidate-build/verification-windows.md`（v0.1.53 の確かめ。準備・後始末の手順はこれと同じにする）
- 同じ steering の decisions.md の判断 4・5

## 1. 何が変わったか
v0.1.54 は v0.1.53 に次を入れた候補版（配らない・プレリリース）。同意の版は `s1-n3-2` のまま。
- main の直し: Windows のポインタ（#442・`fbd9df2d`・`6c9822c6`）、生存監視の源を鍵盤だけに（`7a8834bb`）、答えた後も押したままの数字は離すまで登録を外さない（`a1e628c4`）、どけた回数（`c73d45ff`）、手跡の Windows 版
- タブの直し（G-GEAR の `fix/s1-tab-affinity-windows`・出すたびに共有外しをかけ直す）
- しおりで止めた 1 枚の上に、Windows のアイコンの写しを重ねる（`.steering/20261206-s1-main-sync/` 判断 8）

## 2. 準備（v0.1.53 と同じ形）
- `gh release download v0.1.54 -p gse-next.exe`。バイト数と SHA-256 を記録し、実体の文字列 `s1-n3-2` 1・`s1-self-trial-1` 0・`s1-n3-1` 0 を見る。
- 一時フォルダに exe・`o1.mode`（0 バイト）・`s1.mode`（`audience=participants`）・`o1.autostart`（exe のパス・自動起動の登録の書き換えを避ける）・`o1_consent_ack`。`USERPROFILE`・`HOME`・`GSE_DATASET`・`LOCALAPPDATA`・`APPDATA` を一時フォルダの下に。`g1-submit.json` は置かない。HKCU の Run の `GSE-O1` を起動の前に `reg export` で控える。
- 手跡の割付の表を置く（後期の表示を見るため。v0.1.53 では無かった）: タグ `v0.1.54` のソースで `cargo run --bin gse-handmark-table -- --seed 1 --s1-start-day <今日> --early-min 0 --early-max 0 --late-days 8 --out <一時フォルダ>`。今日の番号は `eh3::local_day`（現地時刻・4:00 区切り・1970-01-01 からの日数。JST の 12-07 の 4:00〜翌 4:00 なら 20794 の見込み。計算し直す）。前期 0 日なので今日が後期の初日（`late_first`＝表示が出る日）になる。起動後に記録で今日の割付が `late_first` であることを確かめる。

## 3. 確かめること（v0.1.53 の表の番号）
| # | 内容 | 見るもの |
|---|---|---|
| 2 | 4 択のカードと答え方（条件 13・14） | カードが出たら、Ctrl＋Alt＋数字とボタンで答える。`progress_label` と q が null の `realtime_label` の行。キーで答えた直後にメモ帳に F・E・V の案内が出るか（実際のキーで）。答えた後も数字を押したままにすると、離すまで次の入力が文字にならないか。出ない場合は `probe_suppressed` の理由を数える |
| 3 | ポインタ（条件 15） | 実際のマウスで `pointer_bin` の行が出る（v0.1.53 は 0 行） |
| 4c | 一時停止の後のタブ | 一時停止→再開の後もタブが出る。applog に `display affinity read back is 0x0` が出ない。窓の affinity が `WDA_EXCLUDEFROMCAPTURE` |
| 5 | トレイ（条件 10・22） | 割付があるので「やめる」「描く」「ほかの窓をどける」が出る見込み。項目の名前を書き写す |
| 6 | 一時停止（条件 12） | 後期の表示が一時停止中も出続け、操作に合わせて動かず、その間の量と時刻が記録されない |
| 新 | 生存監視 | マウスだけを使う時間（3 分ほど）を作り、`starve_window` の行と applog の `keyboard hook may be dead` が出ない |
| 新 | どけた回数（条件 4） | 「ほかの窓をどける」を押すと、日ごとの行の `reveal_count` が増える |
| 新 | 止めた 1 枚とアイコン（判断 8） | 手跡の日にしおりを挟んで表示を止めたとき、止めた 1 枚の上にアイコンの写しが重なる（研究者の目。撮影に写らない窓なら研究者に見てもらう） |

## 守ること
- 修正はしない（収集だけ）。結果は行の種類・数・はい/いいえで、同じ steering の `verification-windows-v0154.md` に書く。打鍵の時刻列・メモに打った文字は見ない・書かない。
- 研究者の本番の gse-next・自動起動の登録・`%LOCALAPPDATA%\com.johnd.gse-next` に触れない（終えた後に Run の値を控えと比べる）。
- 一時フォルダと道具・画面の写しは終えたら消す。push は研究者に確かめてから。
