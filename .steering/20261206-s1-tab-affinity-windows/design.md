# 設計 —— タブの窓の affinity を出すたびにかけ直す

## 見立て

- `make_tab_window` だけが `SetWindowDisplayAffinity(WDA_EXCLUDEFROMCAPTURE)` を呼ぶ。出す口は読み返すだけ。
- 窓を `SW_HIDE` すると affinity が 0 に戻る（12-05 のメモの窓の観察・12-06 の 4c の applog と窓の読み）。
  一時停止で形が `visible: false` になり `hide()` → 再開で `show_at` の読み返しが `0x0` で落ちる → 以後毎回落ちる。
- 同じ穴がもう 1 つある: 見張りがタブの大きさに置けず窓を引っ込めた（`WITHDRAWN`・`SW_HIDE`）後、次の刻みの
  affinity の読み返しが `0x0` で落ち、窓を隠しきる（`hide`）。置けるようになっても戻らない。

## 直し（メモの窓の 12-05 の型に合わせる）

1. `apply_exclusion(h)`: `SetWindowDisplayAffinity` → `check_excluded_from_capture` の結果を返す。`make_tab_window` も使う。
2. `show_at`: 拡張スタイルの読み返し・置きの前に `apply_exclusion(h)?`。`SW_SHOWNOACTIVATE` の後にも
   `check_excluded_from_capture(h)?`（外れていれば Err → 呼び出し側が `hide`）。
3. 見張り: 引っ込めている間（窓は隠れている）は affinity の読み返しを飛ばす（隠れていれば外れているのが普通で、写るものが無い）。
   `place_and_read` を `Result` にし、出し直す前に `apply_exclusion(h)?`、出した後に `check_excluded_from_capture(h)?`。
   Err は今の「出している間に外れた」と同じく隠しきって提示の記録を閉じる（fail-closed）。
4. 出している間（引っ込めていない間）の読み返しは今のまま「読むだけ」。かけ直さない（外れたことを隠さない）。

## 変えないもの

- 焦点を取らない作り・`SetWindowPos` の数（2）・共有の状態を読まない縛り（ADR-026 PC-8）。
- macOS のタブ（`set_content_protected` を出すたびにかけているかは別に確かめる・今回は読むだけ）。

## テスト戦略

- `s1_tab_guard.rs` に本文の順の検査を足す（メモの窓の `order_violations` と同じ型）:
  `show_at` はかけ直し → 出す → 読み返し・`place_and_read` の出し直しも同じ・`apply_exclusion` は書いて読み返しの結果を返す・
  見張りの読み返しを飛ばすのは引っ込めている間だけ。各縛りに外す変異を足し、赤になることを確かめる。
- 既存の縛りの文字列は、`place_and_read` を `Result` にした分だけ書き換える（意味は同じ）。
- 実機は開発版で（引き継ぎの手順 2・4）。
