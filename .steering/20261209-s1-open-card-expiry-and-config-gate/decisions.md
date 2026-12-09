# decisions —— 段 1 の開いたままのカードの期限・終わりの行と、送り先の門

## 判断 1: 研究者の選択（2026-12-09・AskUserQuestion）

- 期限の長さは 10 分（S1-A4 の遅れの上限とそろえる）。本人の記録の無作為の枠の答え 340 件のうち 10 分超は 28 件（8%）・30 分超 15・60 分超 9（1976 年名の 2 本と debug を除いた件数だけ）。
- 期限は無作為と層化の両方に当てる。
- 一時停止で下ろすカードにも行を書く（`ended` に含める）。
- 同意文書と同意の版は変えず、3 名向けの README に 1 行足す。
- 却下: 30 分・60 分（遅い答えを残せるが、分析では無回答に数え、その間は次の無作為が止まる）。

## 判断 2: 私が決めた設計の細部（理由つき）

- 期限は駆動役（`s1_driver.rs`）で見る。調停器は純粋なまま（開いているカードは駆動役が渡す）。期限で下ろすのは tick の終わり（調停器に渡した後）。再生は記録の `realtime_label` の時刻でカードの区間を閉じ、区間は `wall <= to` まで開いているとみなすので、tick の終わりで下ろせば同じ tick の判定が記録と再生で割れない。
- 期限の起点はカードを出した壁時計（`shown_ts`）。
- 無作為の空け（gap）の起点は発火の時刻のまま変えない（候補の列も空けも今のまま。期限で変わるのは `card_open` の抑制だけ）。
- `latency_ms` は 0（`superseded` と同じく本人の操作が無い）。開いていた長さは割当の行と答えの行の時刻の差で分かる。
- 行は `superseded` と同じく `realtime_label` と `activity_label`（未回答）の 2 行で、同意の門の中で組む。

## 判断 3: 実装で決めたこと・見つけたこと（2026-12-09）

- 期限は研究者の画面の確かめ用のカード（`debug`）にも当てる。開いている間は本物の問いを塞ぐので、外す理由が弱い（行には `debug` の印が付く）。
- 一時停止は主の経路（`s1_on_pause_requested`・`set_paused` の前）で `ended` を書く。tick が止まった縁を見つける予備の経路では止めた後なので書けず、`lib.rs` が診断のログだけ残す（日の問いの行と同じ扱い）。
- 再生（`s1_replay.rs`）の数えに `expired`・`ended` を足した。回答率の分母から `ended` を除き（一時停止・終了で行なしに下ろした版の `dropped_by_pause`・`dropped_at_quit` と同じ意味）、`expired` は分母に残す（本人が 10 分の内に答えなかった）。カードの区間は今までどおり答えの行の時刻で閉じる。引き直し（`redraw_card_end`）は変えていない（`new_card_ms` は呼ぶ側の値）。
- 腕の分析の台本（`experiments/20261204-stage1-arms-analysis/scripts/analysis.py`）の `median_open` は、`superseded` に加えて `ended` も除く（本人の閉じでない・行の無かった版でも数えていなかった）。`expired` は答えないカードが実際に開いていた長さなので数える。
- 組み立て台本で、`die "…（$O1_REF）…"` の全角の括弧を bash 3.2 が変数名の続きと読み「未定義」で落ちていた。selftest の「G1 の送り先で止まる」は終了コードだけを見ていたので、この落ち方で偽って緑になった。`${O1_REF}` に直し、selftest は止まった理由の文まで見る形にした（memory `macos-default-tools-break-gates` の型）。本物の 2 つの設定（本線のチェックアウトの `g1-submit.json` と `Form_O1/o1_submit.json`）で、前者は止まり後者は通ることを値を出さずに確かめた。
- schema: 直す前のこの枝の `schema/current.json` もすでに gse-dataset（origin/main 7cf9ba3）とずれていた（この枝の先行分）。gse-dataset への写しは、この枝を本線に入れるときにまとめて行う。
- 変異の確かめ: 期限の守り（`expire_probe` の判定）を外すと駆動役 3・再生 1 のテストが赤。門の比べを常に一致にすると selftest 9 の 2 件が赤。組み立ての比べを外すと selftest の 3 件が赤。どれも戻した。

## 判断 4: /cross-review（Claude ∥ Codex・2026-12-09）の指摘の扱い

- 両者一致の HIGH は無し。
- 採用（Claude・MEDIUM）: 組み立て台本の selftest の失敗の文 `（rc=$r）` が、macOS 標準の `/bin/bash` 3.2 で `r: unbound variable` になり exit 127（判断 3 と同じ型の取り残し）。`${r}` に直し、`PATH=/bin:/usr/bin /bin/bash` で 2 本の selftest（38 件・138 件）が緑、比べを外した変異で失敗の分岐が最後まで走る（3 件赤）ことを確かめた。手元の bash は homebrew の 5 なので見えていなかった。
- 採用（Codex・P2）: 一時停止の後に届いた `Unanswered` を落とす分岐と、主の経路（`set_paused` の前）にテストが無かった。配線のテスト `unanswered_cards_are_written_before_the_pause_and_dropped_after` を足した（一時停止の経路が 1 本だけ・`s1_on_pause_requested` が `set_paused` より前・落とす分岐が書く分岐より前・3 つの理由の写し）。落とす分岐を消すと赤。
- 却下（Codex・P2）: `record_probe_skip` が新しい値を受けるのでは → 許可の一覧（`DontRemember | Dismissed`）で受けていて、新しい 2 値は入らない。
- 記録だけ（Codex・P2→LOW）: 壁時計が戻ると期限が延びる（`saturating_sub`）。単調時計に替えると壁時計しか持たない再生と割れるので変えない。まれな事象。
- 研究者の選択（AskUserQuestion）: カードが出たままスリープし 10 分以上たって復帰したら、復帰の最初の tick で `expired` にし、分母に残す（直す前の版でも 10 分超は分母に残る無回答だった・離席と同じ扱い・スリープは記録の途切れで後から見分けられる）。却下: スリープを挟んだら `ended`。
- Codex に送ったのは git diff だけ。secrets-filter が selftest の合成の設定を作る書式文字列 2 か所（`mkcfg_` と `SELFTEST-LEAK-%s`・実在の値ではない）に当たり、cross-reviewer が確かめて `--ack-filtered` で該当箇所を伏せた差分を送った（研究者に事後に伝える）。予算は本線の台帳で 110,419 → 151,485。
