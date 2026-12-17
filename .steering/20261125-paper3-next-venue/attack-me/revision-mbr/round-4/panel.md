# panel（revision-mbr round 4・stage revision・投稿先 MBR）

round 1〜3 と同じ立場・同じ接地の文献で回す（立場・下位人格・文献・URL は round-1/panel.md の表のとおり）。

原本は round-3/tmp/raw から写し、8 本とも SHA-256（先頭 16 桁）が round 1〜3 の表と一致した（a70b89f58071d422 monaco・4acaa71d899fa416 pohle・9cf1758f75450d26 singer・e123ba43a6ff09b2 aalbers・0aa8040872f142e4 saeb・376cbb34734c73a9 varma・9f51e95689c46411 liumeng・f02a2c14c630369f mensh）。本文のテキストも round-3/tmp/sources から写した（`tmp/` は git が無視する。`git check-ignore` で確かめた）。

- 引き継ぎ: 役ごと（carryover-R1.md〜carryover-R3.md・carryover-E.md・carryover-audit.md）。その役の round 3 の指摘・判定・採否・対応（判断 22）・未解決だけを書き、他の役は名指ししない。直さないと決めたものは「承知の上」と書いた。
- 依頼文: make_briefs.py で round 3 の依頼文から作り、R1〜R3 の「重く見るもの」と監査役の stage の文・「とくに見てほしいこと」をこの round の直しに合わせて書き直した。古い語（round-3・"vanishes"・"equal smoothing"・"Shrinkage of the gain"・"recovered about 1%"・「前の 2 つの round」）が残れば止まる。
- 投稿先の一次: round 2・3 と同じ日（2026-12-17）に Chrome で照合した抜粋を使う（context-A）。
- Codex: round 2・3 と同じく、5 本が返った後に直列で回す。送る前に --preview を研究者に見せて OK を取る。送るのは原稿の tex（本文と補足）と規程の抜粋と既知の未決の一覧だけ（context-B・.steering・内部の文書は送らない）。
