# 判断の記録

## 判断 1: 問いのカードは押すとアプリを前に出していた → タブと同じ直し

- **判断日時**: 2026-12-02（Claude・実測）
- **測り方**: identifier を `com.johnd.gse-next.devtab` に変え、HOME を scratchpad の一時フォルダにした開発版（`tauri build --debug --no-bundle`）。`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1` に、コミットしない一時の仕掛け（20 秒ごとに `debug_force_s1_probe`）を足した。窓は `CGWindowListCopyWindowInfo` を開発版の pid で読み、押下は座標の CGEvent（AX は使わない・キーは打たない）。前面は `lsappinfo front` の pid。本人の版（pid 95984）には触れていない。
- **直す前**: カード（x=1062 y=33 396×214）を 1 回押すと、前面の pid がテキストエディット（71729）から開発版（71656）に変わった。
- **直し**: `overlay_panel::convert_overlay_to_panel` の最後に `_setPreventsActivation: YES`（`respondsToSelector:` で確かめてから・応じなければ警告）。右の縁のタブ（`s1_tab_window.rs`）と同じ。検査 `the_overlay_panel_never_activates_the_app_on_a_press`（直しを外す 3 つの仕込みで赤）。
- **直した後**: 4 回押して、前面はどれも変わらなかった（テキストエディット 3 回・研究者が使っていた Chrome 1 回）。答えの行（`progress_label`・`debug:true`）は押下の時刻に合わせて書かれた（記録は数秒遅れて書かれるので、押した 2 秒後の数では増えていなかった）。
- **Windows**: overlay の窓には `focused(false)`・`WS_EX_NOACTIVATE` が無く、`Overlay.tsx` が `win.show()` で出す。押したときより先に、カードを出した時点で焦点を取っている疑いがある（未測定）。G-GEAR で測って直す（引き継ぎに書く）。

## 判断 2: /cross-review（Codex・Claude）と security-checker の指摘を直す

- **判断日時**: 2026-12-02（Claude。指摘は呼び出し元とコードで裏を取ってから採った）
- **Codex**: 1 回（台帳は本線のチェックアウト）。P2 が 3 件。
- **直したもの**:
  1. Codex P2・Claude LOW: 検査が文字列の有無だけで、冒頭の `return;`・`if false`・`if !responds` を見逃す。→ 送る経路の順（ポインタ → 応じるか → 送る）と、成功の経路に `return` が無いことを見るようにし、5 つの仕込み（呼び出しを消す・false を送る・応じるかを確かめない・`if false`・`if !responds`・冒頭で戻る・ポインタの成功で戻る）で赤になることを確かめた。
  2. security LOW・Claude MEDIUM: `convert_overlay_to_panel` は問いのカードのほか、手跡の縁の帯とタブからも呼ばれる。→ 注記を 3 つの窓に効くと書き直した。帯はクリックを通す窓なので振る舞いは変わらず、タブは自分でも同じ値を送る（2 度送るだけ）。警告に窓の名前を入れた。
  3. security LOW: 送れたときに何も残らず「警告が無い＝効いている」と読める。→ 送れたら info を 1 度だけ残す。警告も 1 度だけ（`warn_once`）。
  4. Codex P2・Claude LOW: メインスレッドの約束が注記だけ。→ `debug_assert!(MainThreadMarker::new().is_some())`。3 つの呼び手はどれも setup の中で、開発版の起動で外れなかった。
- **採らなかったもの（根拠）**:
  - Codex P2（応じないときに失敗として扱う）: カードは段 1 の主の道具で、出さないほうが記録を失う。応じないのは古い OS か AppKit の変化で、警告を 1 度残す（タブと同じ扱い）。
  - Claude MEDIUM（招待の図像から設定窓を開く経路で、設定窓が前に出ないおそれ）: 段 1 では招待（Nudge・招待の図像）が出ない（開発版の起動のログ「Nudge and invitations stay OFF」）。main へ移すときに、招待を出す版で前面の pid を確かめる（残す論点）。
  - Claude LOW（タブの `prevent_activation` との重複・`ns_window` の helper の重複）: 害がなく、main へ移すときにまとめる。
- **限界**: セレクタが応じたまま何もしなくなる劣化は、検査にもログにも出ない。macOS を上げたら、入れ替えの手順書の 7 の確かめ（前面のアプリが変わらない）をやり直す。
- **確かめ**: `cargo test --lib overlay_panel`・clippy `-D warnings`・fmt。開発版の起動で info が 1 行・panic なし。
