# Spec: FAQ の公開・非公開の切り替え

## 目的

内容を確認している途中の FAQ を、利用者に見せずに登録しておけるようにする。いまは登録するとすぐ一覧に出てしまう。

## 作業範囲（やること）

- FAQ に、公開しているかどうかを表す項目 `is_published`（真偽値）を足す。既定は `true`（公開）。
- `PATCH /faqs/{id}/publish` を足す。本文は `{"is_published": true}` または `{"is_published": false}`。
  - 成功: 200 と、切り替え後の FAQ を返す。
  - 対象がない: 404。`detail` は `FAQ が見つかりません`。
- `GET /faqs` は、公開中の FAQ だけを返す。
  - `GET /faqs?include_unpublished=true` のときは、非公開も含めてすべて返す。
- `GET /faqs/{id}` は、非公開の FAQ に対して 404 を返す。
- `POST /faqs` は、`is_published` を省略できる。省略したら公開で登録する。
- サンプルデータの8件は、すべて公開のままにする。

## やらないこと

- 認証と権限（だれが切り替えられるかの制限）。
- 公開日時の予約、公開の履歴の記録。
- データベースへの移行。
- 既存の項目（`question`、`answer`、`category`）の変更。

## 変えてよいファイル

- `app/models.py`、`app/store.py`、`app/routers/faqs.py`
- `tests/test_publish.py`（新規）
- `docs/api.md`

## 完了基準

- [ ] `uv run pytest tests/test_publish.py` が通る。このファイルに、次の5つを確かめるテストがある。
  - 非公開に切り替えた FAQ が `GET /faqs` に出ない
  - `include_unpublished=true` を付けると出る
  - 非公開の FAQ への `GET /faqs/{id}` が 404 になる
  - 公開に戻すと、一覧と1件取得の両方に出る
  - ない ID への `PATCH` が 404 になる
- [ ] `uv run pytest` がすべて通る（既存のテストを書き換えていない）。
- [ ] `uv run ruff check .`、`uv run ruff format --check .`、`uv run mypy app` が通る。
- [ ] `docs/api.md` に `PATCH /faqs/{id}/publish` と `is_published` の説明がある。

## 未決の点

なし。
