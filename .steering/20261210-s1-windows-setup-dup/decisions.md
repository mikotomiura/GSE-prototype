# 判断

## 判断 1: /cross-review（Claude＋Codex・Codex は実際に走った・21,609 トークン）への対応
- 両者一致 LOW〜MEDIUM（テストは本文の呼び出し箇所を数えるだけで、cfg と実行の回数は縛らない）: 採用。テストの注釈に限界を書いた。cfg と is_s1 の条件が Windows で同じことは Claude 側が一次資料で確かめた
- Codex LOW〜MEDIUM（setup が冪等でなく、2 回目の失敗で 1 回目の窓まで出ない作り）: 今回は見送り。重複はこの直しとテストで塞いだ。冪等にするには Windows だけでコンパイルされる `s1_tab_window_windows.rs` を触ることになり、手元で検査できない。段 1 の 3 名の後の直しの候補に残す
- Claude 任意（`s1_tab_window` の mod に cfg を付けて memo とそろえる）: 見送り（振る舞いは変わらない）
- 効いたかの最終の確かめは、v0.1.55 の Windows の実機で applog に `unavailable: window could not be built` が出ず、タブとメモの欄が出ること

## 判断 2: G-GEAR の v0.1.56 の確かめの結果と次の 2 つ（研究者 2026-12-10）
- 結果（`.steering/20261206-s1-n3-2-candidate-build/verification-windows-v0156.md`）: 重複の直しは効いた（applog の `unavailable` 0・タブとメモの窓は 1 つずつ）。タブ・メモの欄・誘いの伸び・一時停止の後のタブ（4a・4c）、手跡の絵と止めた 1 枚（判断 8）、カードの 10 分の期限が実機で通った。`ended` は実機では見ていない
- 決定 1: 3 名の版から手跡の背景の草を消す（研究者の選択）。草を消したコミットはどの枝にも無いことを Mac で確かめた（`origin/main`・`origin/feature/s1-v050`・v0.1.56 の `handmarkStageDraw.ts` が草を描く）
- 決定 2: 一時停止の間も帯が光る件は設計と照らして決める（研究者の選択）。照らした結果、承認済みの同意文書（`consent-draft-s1-n3-2.md` §4 の 2 番「後半の期間なら、一時停止中も画面の表示は出たままですが、操作には合わせて動かず」）と食い違う。アプリを文書に合わせる方向で直す見込み
- 2 つとも次のセッションで扱い、候補版 v0.1.57 にまとめる（引き継ぎ `.steering/_handoff/next-session-gse-s1-grass-and-pause-strip.md`）
