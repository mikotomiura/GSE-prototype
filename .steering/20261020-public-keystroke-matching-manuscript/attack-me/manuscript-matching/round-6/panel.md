# panel（stage: manuscript・round 6・投稿した版の全体・2026-11-30）

R1〜R3 と E は round 5 と同じ立場・同じ接地の文献（書誌・確認は round-1/panel.md と round-3/panel.md のとおり）。round 5 の後に tmp/ を消していたので、2026-11-30 に同じ URL（arXiv・Nature・PLoS）から取り直し、原本の SHA-256 の先頭 16 桁が 8 本とも記録と一致することを確かめた（narayanan 562f57b9b2b147a3・stadler 7300c9f9f588021a・rocher d65d99af3ec15135・borgman dd114edf1d89fe72・hanisch 2922e10a8ae31281・arp 895ab4622260bba9・kohno 4bf0055552d48a4f・mensh f02a2c14c630369f）。本文は pdftotext で round-6/tmp/sources/ に。`git check-ignore` で tmp/ が git に入らないことを確かめた。

E の接地に、PoPETs の CFP と著者向けの規程の全文テキスト（tmp/sources/popets-cfp27.txt・popets-authors-2027.txt・2026-11-30 に curl）を足した（attack-me の改訂〔chore/skill-venue-scope-check・2026-11-25〕で、E は範囲の文だけでなく投稿先の優先と研究の種類で接地する）。

| 役 | 立場 | 批判的な下位人格 | 接地の文献 |
|---|---|---|---|
| R1 | 再識別・匿名化への攻撃の評価の専門家 | 「その評価は本当にリスクを測っているか・脅威モデルは攻撃者に甘すぎないか／厳しすぎないか」を疑う懐疑家 | narayanan・stadler・rocher |
| R2 | データを公開・管理する側（大学・教育データの管理と、行動の生体情報の匿名化の実務） | 「で、データを公開する側は何に使えるのか」と問う実務家／冗長さに厳しい読者 | borgman・hanisch |
| R3 | 投稿先の方法論・倫理・再現性の番人 | 過剰主張と、現実離れした脅威モデル・検証できない手順の摘発者 | arp・kohno |
| E | PoPETs の担当編集者（査読に回す前に本文だけを読む） | 忙しい読者。最初の 2 頁で貢献が分からなければ読むのをやめる。判定は想定読者の素養（context-A.md）の読者に届くかで行う | (1) context-A.md の規程・範囲の一句・優先・CFP の全文、(2) mensh |

- Codex を加える（研究者の既定の指示〔2026-11-06〕）。並列の 5 本が返った後に直列。既知の未決の一覧を添える。
- この round を回す理由: 研究者の依頼（2026-11-30）。round 5 の後に attack-me と paper-write が改まり（範囲の門 3 つ・投稿先の優先と一言の分類・噛み砕き・図・深さ）、投稿した版はそれを通っていない。判断 95 の「round 6 は回さない」は研究者の新しい依頼で上書き。
