# PROGRESS: FAQ の公開・非公開の切り替え

- 対象: `specs/faq-publish/Spec.md`、`specs/faq-publish/Plan.md`
- 作業ブランチ: `feature/faq-publish`
- 最終更新: 2026-12-03 10:40（Claude Code）

## いまの状態

Plan の手順1〜3が終わり、コミット済み。`uv run pytest` は7件すべて通る。一覧と1件取得は、まだ非公開の FAQ も返す。

## 済んだこと

- [x] 手順1: `Faq` と `FaqCreate` に `is_published`（既定 `true`）を足した
- [x] 手順2: `app/store.py` に `set_published` を足した
- [x] 手順3: `PATCH /faqs/{id}/publish` と、テスト2件（切り替えの成功、ない ID は 404）を足した

## 次にやること

1. 手順4: `app/routers/faqs.py` の `list_faqs` を公開中だけ返すようにし、クエリ `include_unpublished`（既定 `false`）を足す。`get_faq` は非公開なら 404 にする。`tests/test_publish.py` に、Spec の完了基準にある残り3つのテスト（一覧に出ない、`include_unpublished=true` で出る、非公開は 404、公開に戻すと出る）を足す。
2. 手順5: `docs/api.md` に `PATCH /faqs/{id}/publish`、`is_published`、`include_unpublished` を書く。そのあと Plan の「最後の確認」を実行する。

## 判断の記録

- `is_published` は `FaqCreate` に置いた。`Faq` は `FaqCreate` を継承しているので、両方に入る。登録のときに省略できるよう、既定値を `true` にした。
- 切り替えの入力は専用のモデル `FaqPublishUpdate` にした。`FaqCreate` を使い回すと、質問や回答まで必須になるため。
- `set_published` は、見つからないとき `None` を返す（`docs/design-rules.md` の「保存の層は例外を投げない」に合わせた）。
- サンプルデータ `app/data/faqs.json` には `is_published` を書き足していない。既定値で公開になるので、Spec の「8件は公開のまま」を満たす。

## 再開の手順

1. このファイルと、対象の `Spec.md`、`Plan.md` を読む。
2. `git status` と `git log --oneline -5` で、作業ツリーとコミットの状態を確かめる。
3. `uv run pytest` を実行し、「いまの状態」と合っているか確かめる。合わなければ、先に報告する。
4. 「次にやること」の1番から進める。
