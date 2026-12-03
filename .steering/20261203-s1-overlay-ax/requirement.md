# 段 1 の overlay の窓を AX から読めるようにする（調べ）

## 背景
2026-12-02 夜の開発版（`.steering/20261202-stage1-mirror/tasklist.md` 37 行目）で、overlay・下の縁の帯・右の縁のタブの 3 つの窓の要素が、どれも `AXApplication` を返し、役割も子も読めなかった（System Events・pid 指定の AX・座標からの取得のどれでも）。NSPanel への作り替え（`overlay_panel.rs`）の影響と見られていた。

## ゴール
- 原因を特定し、直せるなら直す。フォーカスを奪わない性質（`_setPreventsActivation:`）は壊さない。

## 受け入れ条件
- 原因の見立てに根拠がある（確かめたものと推測を分ける）。
- 直した場合は cargo test / clippy が緑。直さない場合は、直さない理由と次の確かめが書いてある。
