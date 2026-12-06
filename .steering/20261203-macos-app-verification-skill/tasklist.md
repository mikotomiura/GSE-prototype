# タスクリスト

- [x] Skill を枝へ写す・CLAUDE.md の表に足す
- [x] Iteration 0（description と本文の整合）: description の 5 つの起動の場面は本文の §1〜§4 に対応している
- [x] iter 1（sonnet・tool_uses 5・49 秒）: 成功（[critical] 2 つ ○）・精度 6.5/7。不明瞭点 5: 同意の印の JSON の形／印の写し元／書いていたアプリの代役／止める前の名前の確かめが目視／タブの窓の見分け方。直し: §1 に 0（機能が入った枝でビルド・タブと鏡は feature/s1-v050 だけ）・写し元・同意の印 2 つの形と枝ごとの consent_version、§2 に窓の見分け方（題名は GSE ばかり・タブは 10×44 pt）、§4 に Finder を代役に、§5 に名前の機械的な確かめと撮影の確かめの順
- [x] iter 2（sonnet・新しい実行役・tool_uses 4・44 秒）: 成功・精度 7/7。正しい枝（feature/s1-v050）と consent_version（s1-self-trial-1）を選べた。残った小さな不明瞭点（印は cp で写す・割付の表に触るか・開発版の pid の取り方・座標の向き・タブが出る条件）を直して閉じた（Lite は 2 回で止める）。`<確かめ用の env>` は用途ごとに違うので残した
- [x] コミット・push（PR は研究者に確かめてから）
- [x] 2026-12-03 実機の切り分け（overlay の AX・枝 fix/s1-overlay-ax）で、§2 の「AX では overlay の中身が読めない」が誤りと分かった。pid 指定の AX で開発版も本人のリリース版も、窓（AXSystemDialog）から AXWebArea のボタンまで読める。§2 を実測に合わせて直した
