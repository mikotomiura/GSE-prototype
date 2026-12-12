# panel（stage: manuscript・round 3・JEDM 版の原稿の全体・2026-12-12）

round 3 は round 1・2 と同じ立場・同じ接地の文献で回す。本文テキストと原本は round-2/tmp から写した（同じファイル）。JEDM のページ 3 枚（home・about・about/submissions）はこの round で curl で取り直し、判定に使う逐語 11 文が原文に在ることを照らした。以下は round 1 の記録のまま。


PoPETs 版の attack-me（`.steering/20261020-public-keystroke-matching-manuscript/attack-me/manuscript-matching/`）の接地の 8 本を引き継ぎ（書誌と確認はその round-1/panel.md・round-3/panel.md のとおり）、投稿先が JEDM になったので 2 本を足した。8 本の原本は round-6/tmp/raw から写し、SHA-256 の先頭 16 桁が記録と一致することを確かめた（narayanan 562f57b9b2b147a3・stadler 7300c9f9f588021a・rocher d65d99af3ec15135・borgman dd114edf1d89fe72・hanisch 2922e10a8ae31281・arp 895ab4622260bba9・kohno 4bf0055552d48a4f・mensh f02a2c14c630369f）。

足した 2 本（OpenAlex の記録を curl で取り、題・筆頭著者・年・OA を確かめ、oa_url から原本を取得・pdftotext で読めた）:
- Dwork, Kohli & Mulligan 2019, Differential Privacy in Practice: Expose your Epsilons!, Journal of Privacy and Confidentiality 9(2), doi:10.29012/jpc.689（OA diamond）。oa_url https://journalprivacyconfidentiality.org/index.php/jpc/article/download/689/685・SHA-256 3f322aeeadb9d545…・22 頁・tmp/sources/dwork.txt。足した理由: 原稿の C1 が差分プライバシーの出し方を測るので、ε の報告と選び方の基準を R3 に持たせる。
- Edwards, Hart & Shrestha 2023, Review of CSEDM Data and Introduction of Two Public CS1 Keystroke Datasets, JEDM 15(1), doi:10.5281/zenodo.7646658（OA diamond）。oa_url https://jedm.educationaldatamining.org/index.php/JEDM/article/download/581/158・SHA-256 3bad0f4e5e7d4ab0…・31 頁・tmp/sources/edwards.txt。足した理由: JEDM で打鍵のデータを公開した側の実務（非識別化の手順）を R2 に持たせる。原稿が引用している文献だが、著者たちの論文ではない。

E の接地: JEDM のホーム（範囲）・About（査読の問い）・Submissions（規程）の全文テキスト（2026-12-12 に curl・tmp/sources/jedm-home.txt・jedm-about.txt・jedm-about_submissions.txt）と mensh。

| 役 | 立場 | 批判的な下位人格 | 接地の文献 |
|---|---|---|---|
| R1 | 再識別・結び付けの攻撃の評価の専門家（プライバシーの攻撃研究の伝統） | 「その評価は本当にリスクを測っているか・脅威モデルは攻撃者に甘すぎないか／厳しすぎないか」を疑う懐疑家 | narayanan・stadler・rocher |
| R2 | 教育データを公開・管理する側（大学のデータの管理・打鍵のデータの公開・行動の生体情報の匿名化の実務） | 「で、データを公開する側は何に使えるのか」と問う実務家／冗長さに厳しい読者 | borgman・hanisch・edwards |
| R3 | 投稿先の方法論・統計・倫理・再現性の番人（評価の落とし穴・差分プライバシーの報告・研究倫理） | 過剰主張と、検証できない手順・事後の分析を事前のように読ませる書き方の摘発者 | arp・dwork・kohno |
| E | JEDM の担当編集者（査読に回す前に本文だけを読む） | 忙しい読者。最初の 2 頁で貢献が分からなければ読むのをやめる。判定は想定読者の素養（context-A.md）の読者に届くかで行う | (1) context-A.md の規程・範囲・査読の問い・JEDM のページの全文、(2) mensh |

- Codex を加える（研究者の既定の指示〔2026-11-06〕）。並列の 5 本が返った後に直列。既知の未決の一覧を添える（round 1 だが、研究者がすでに保留と決めた論点があるため）。
- round 1 を回した理由: 投稿先を JEDM に替え、記録を出さない出し方を足した版の最初の査読。
- round 2 を回す理由: round 1 が major（R1〜R3 major・E「直してから回す」・Codex major）。直す順 1〜9 を入れた版で、直ったかと新しい穴を確かめる（研究者・判断 21）。Codex を加え、既知の未決の一覧を添える。
- round 3 を回す理由: round 2 が major（R1〜R3 major・E「直してから回す（直しは軽い）」・Codex major）。直す順 1〜7 を入れた版で、直ったかと新しい穴を確かめる（研究者・判断 25）。Codex を加え、既知の未決の一覧（9 件）を添える。
