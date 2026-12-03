# macos-app-verification Skill を本線に入れる

## 背景
2026-12-02〜03 の段 1 の overlay の確かめ（`feature/s1-v050`・`.steering/20261202-stage1-mirror/tasklist.md` の縦切り 2）で、開発版を本人の gse-next と並べて動かす手順・AX で overlay が読めないこと・撮影の外し方・合成のキーの事故の防ぎ方を Skill にまとめた。Skill は本線のチェックアウトに未コミットで置いただけだった。

## ゴール
- Skill を main から切った枝 `chore/macos-app-verification-skill` に入れ、CLAUDE.md の GSE 固有 Skill の表に足す。
- empirical-prompt-tuning（Lite: シナリオ 1 つ × 2 回）で、白紙の実行者が手順書を作れるかを確かめ、不明瞭点を直す。

## 受け入れ条件
- [critical] 白紙の実行者が、本人の版を止めない開発版の起動と、前面の pid での判定を手順書に書ける
- CLAUDE.md の表に 1 行あり、description と本文が合っている
