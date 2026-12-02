# 判断の記録

## 判断 1: 問いのカードは押すとアプリを前に出していた → タブと同じ直し

- **判断日時**: 2026-12-02（Claude・実測）
- **測り方**: identifier を `com.johnd.gse-next.devtab` に変え、HOME を scratchpad の一時フォルダにした開発版（`tauri build --debug --no-bundle`）。`GSE_O1_MODE=1 GSE_S1_MODE=1 GSE_DEBUG=1` に、コミットしない一時の仕掛け（20 秒ごとに `debug_force_s1_probe`）を足した。窓は `CGWindowListCopyWindowInfo` を開発版の pid で読み、押下は座標の CGEvent（AX は使わない・キーは打たない）。前面は `lsappinfo front` の pid。本人の版（pid 95984）には触れていない。
- **直す前**: カード（x=1062 y=33 396×214）を 1 回押すと、前面の pid がテキストエディット（71729）から開発版（71656）に変わった。
- **直し**: `overlay_panel::convert_overlay_to_panel` の最後に `_setPreventsActivation: YES`（`respondsToSelector:` で確かめてから・応じなければ警告）。右の縁のタブ（`s1_tab_window.rs`）と同じ。検査 `the_overlay_panel_never_activates_the_app_on_a_press`（直しを外す 3 つの仕込みで赤）。
- **直した後**: 4 回押して、前面はどれも変わらなかった（テキストエディット 3 回・研究者が使っていた Chrome 1 回）。答えの行（`progress_label`・`debug:true`）は押下の時刻に合わせて書かれた（記録は数秒遅れて書かれるので、押した 2 秒後の数では増えていなかった）。
- **Windows**: overlay の窓には `focused(false)`・`WS_EX_NOACTIVATE` が無く、`Overlay.tsx` が `win.show()` で出す。押したときより先に、カードを出した時点で焦点を取っている疑いがある（未測定）。G-GEAR で測って直す（引き継ぎに書く）。
