# tasklist

- [x] `overlay_panel.rs` と呼び手（lib.rs・s1_tab_window.rs・handmark_edge_strip.rs）、tauri-nspanel（18ffb9a）の `from_window`、tao 0.34.5 の `TaoWindow` を読む
- [x] AppKit の小さな道具で作り替えを同じ順で再現し、別のプロセスから AX で読む（`axexp/`・design.md の表）
- [x] 判断: 作り替えは AX を壊さない → コードは変えない
- [x] 実機の確かめ（2026-12-03 16:2x JST・メインのセッション）: 開発版（v0.1.50 の devmirror のビルドを gse-dev に改名・一時の HOME）と本人のリリース版 v0.1.49 を、pid 指定の AX で読むだけで調べた（押さない・打たない）。
  - どちらも AXWindows が取れた（開発版 3: タブ「GSE」10×44・「GSE Overlay」・メイン窓。本人の版 2）。パネルの窓は AXWindow/AXSystemDialog。
  - 中身も読める: AXGroup → AXGroup → AXScrollArea → AXWebArea → カードのボタン（本人の版で「進まなかった ⌥1」〜「閉じる（⌥0）」・「詰まってない」など）。
  - 最初に浅く読んだときは WebView の下の子が -25212（値なし）だった。もう一度読むと出た。WebKit が最初の問い合わせの後に木を作ると見ている（推測）。AXManualAccessibility・AXEnhancedUserInterface を立てる試み（開発版だけ）はどちらも失敗したが、立てなくても読めた。
  - 結論: overlay は支援技術から読める。直すものは無い。12-02 の「読めない」は、浅いところで止めた読みと、System Events・JXA の名前での取り違えが重なったものと見る（推測）。
  - 確かめの間、本人の版の pid（3832）と自動起動の登録は変わらなかった。開発版は止め、置き場は消した。
- [x] Skill macos-app-verification §2 を実測に合わせて直した（枝 chore/macos-app-verification-skill・PR #451）
