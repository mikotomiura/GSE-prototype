# 次のセッション（G-GEAR）: 段 1 のしおりのメモの欄を Windows の実機で確かめる

実行するマシン: G-GEAR（Windows）。Mac の研究者のセッションから渡す。対象は 3 名に配る版（同意の版 `s1-n3-2` に上げた版）で、まだできていない。配る版ができてから始める。

## 背景
- 段 1 の同意文書 s1-n3-2（`.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md`）の配る前の条件 16 で、しおりのメモの欄を作った（枝 `feature/s1-v050`・コミット 05a89c88・a453cfa8）。記録は `.steering/20261204-s1-consent-n3-2-conditions/`（判断 6〜11）と `.steering/20261204-s1-form-schema-memo-check/`。
- Windows は CI でコンパイルとテストを通しただけで、実機では一度も見ていない。窓は `src-tauri/src/s1_memo_window.rs`（Windows は焦点を取る窓・`WDA_EXCLUDEFROMCAPTURE` を読み返して外れていなければ出さない）、画面は `src/components/S1Memo.tsx`、行は `src-tauri/src/s1_memo.rs`（行種 `shiori_memo`・`t`・`open_ts`・`closed_by`）。

## 確かめること（配る版・研究者デバッグ・記録は一時フォルダ）
1. タブを押してしおりを挟むと、一行の欄が出て焦点を取る。日本語の入力で打てて、変換の確定の Enter で欄が閉じない。
2. 閉じ方ごとの `closed_by`（行の値だけを見る。メモの文字は行にも applog にも出ないこと）:
   - Enter → `enter`、Esc → `esc`、欄の外を押す → `blur`、30 秒ほど触れない → `timeout`
   - 欄を開いたまま Alt+F4 → 何になるか（`blur` か窓の閉じか）を記録する
   - 欄を開いたまま Tab を押す → 焦点が外れて `blur` になるか、欄にとどまるか
   - 欄を開いたまま、タブをもう一度押して戻す → `return`
3. 閉じた後、焦点が元のアプリへ戻る（メモ帳などで、閉じた直後の打鍵がメモ帳に入る）。
4. 戻すと、メモが一度だけ出て、閉じると消える。
5. WebView2 の自動入力（autofill）がメモの文字を保存しないか: 欄を開いて打ち、閉じて、次に開いたときに候補が出ないか。`%LOCALAPPDATA%` の WebView2 のユーザーデータの下に、打った文字が残っていないか（打つ文字は `memo-probe-` のような探せる文字にし、`findstr /s` で探す）。
6. 撮影に写らないこと: 欄とメモの表示を出したまま、Snipping Tool（全画面）と、可能なら画面の共有で撮り、写らないことを見る。対照に、同じ場所の他の窓は写ることを見る。

## 守ること
- 研究者の本番の記録・同意の印（`%USERPROFILE%\.gse\s1_probe_consent`）に触れない。`USERPROFILE` を一時フォルダにして起動する（アプリは `USERPROFILE` → `HOME` から `.gse` を決める）。
- NDJSON の生ログ・打鍵の時刻列を Codex や外部に送らない。結果は行の種類・数・`closed_by` の値・はい/いいえで書く。
- 修正はしない（収集だけ）。直す点が見つかったら、Mac 側の枝へ記録を返す。
- 結果は `.steering/20261204-s1-form-schema-memo-check/verification-windows.md` に書き、記録の枝として push してよいかを研究者に確かめる。
