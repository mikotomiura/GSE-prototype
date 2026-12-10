# 段 1 の 3 名の版: 手跡の背景から草を消し、一時停止の間は背景と帯を止めた 1 枚で固める（候補版 v0.1.57）

## 背景

- 研究者の決定（`.steering/20261210-s1-windows-setup-dup/decisions.md` 判断 2）: (a) 3 名の版から手跡の背景の草を消す。(b) 一時停止の間も帯が光る件は設計と照らして決める。
- (a): 研究者は「草はもう消した」と思っていたが、`origin/main`・`origin/feature/s1-v050`・v0.1.56 とも `src/components/handmarkStageDraw.ts` の「草の群れ」で草を描く。草を消すコミット・決定の記録はどの枝にも無い（2026-12-10 に全部の枝を grep して確かめた）。
- (b): G-GEAR の実機（v0.1.54・v0.1.56）で、記録の一時停止の間も下の帯が「マウスとキーで光る・変わる」（記録の行は 0）。承認済みの同意文書（`.steering/20261203-s1-consent-revision-adr060/consent-draft-s1-n3-2.md` §4 の 2 番「後半の期間なら、一時停止中も画面の表示は出たままですが、操作には合わせて動かず」）と食い違う。
- コードを読むと、一時停止の間は打鍵（`lib.rs` の `!crate::recording::is_paused()` の門）もポインタ（`handmark_pointer_thread.rs` の `eff_open = gate.open && !paused`）も手跡へ届かない。帯が操作に反応する経路はコードからは見つからない。一方で基層の漂い（`drift`）と寄せの描画は一時停止の間も続く。

## ゴール

- 手跡の背景に草を描かない。
- 記録の一時停止の間、背景と帯は一時停止に入った時点の 1 枚のまま描き変えない（濃さは変えない）。再開したら今の状態へ戻る。原因の切り分けを待たずに、窓の側で描き変えないことで同意文書に確実に合わせる（研究者の選択・decisions.md 判断 1）。

## スコープ

### 含むもの
- 草の描画と配置（`handmarkStageDraw.ts`・`World` の `blades`）を消す。コメント・ADR の語を合わせる（新しい ADR-061）。
- Rust の駆動役から窓へ「一時停止の止め」を知らせる出来事（`Effect::Freeze`）とイベント（`handmark-freeze`）。背景（`HandmarkStage.tsx`）と帯（`HandmarkEdgeStrip.tsx`）がそれで描画を止める。
- 単体テスト（駆動役の出来事・TS と Rust のイベント名の一致）。
- /cross-review（Codex を加える）。候補版 v0.1.57 の作成と G-GEAR の確かめ直しの引き継ぎ。

### 含まないもの
- 帯が一時停止の間に「光る」原因の特定（G-GEAR の確かめ直しで、止めた後も光るかを見る）。
- 本人の Mac の gse-next の版の入れ替え（§1 の数え直しの後に研究者に聞く）。
- 同意文書・事前登録の書き換え（どちらにも草の言及は無い・同意文書の文にアプリを合わせる側）。
- しおり（Hold）の振る舞いの変更。

## 受け入れ条件

- [ ] `handmarkStageDraw.ts` が草を描かず、`World` が `blades` を持たない
- [ ] 一時停止に入ると駆動役が窓を開いている間だけ `Freeze(true)`、再開で `Freeze(false)` を出す。一時停止中に窓を開いたら `Freeze(true)` を出す（駆動役の単体テスト）
- [ ] 背景と帯は止めの間、状態・跡・波紋・近さで描き変えない。大きさが変わった・見えるようになったときは止めた 1 枚を描き直す。再開で最後の状態へ寄せる
- [ ] TS の `FREEZE_EVENT` と Rust の定数が一致する（検査）
- [ ] `cargo test`・`tsc`・`npm test`（あれば）・clippy が緑
- [ ] /cross-review（Codex を加える）の指摘に対応した

## 関連ドキュメント

- ADR-050・ADR-051・ADR-059・ADR-060（ADR-061 で草と一時停止の止めを決める）
- `.steering/20261206-s1-n3-2-candidate-build/verification-windows-v0154.md`・`verification-windows-v0156.md`

## 運用メモ
- /reimagine 適用: No
- 理由: 直し方は研究者が選んだ（止めた 1 枚で固める）。しおりの止めと同じ経路を写すだけで、複数案の比較は済んでいる
