# Plan: FAQ の公開・非公開の切り替え

対象の Spec: `specs/faq-publish/Spec.md`

## 手順

| # | やること | 変えるファイル | 検証コマンド |
|---|---|---|---|
| 1 | `Faq` と `FaqCreate` に `is_published`（既定 `true`）を足す | `app/models.py` | `uv run pytest` と `uv run mypy app` |
| 2 | 保存の層に、公開状態を書き換える処理 `set_published` を足す | `app/store.py` | `uv run mypy app` |
| 3 | `PATCH /faqs/{id}/publish` と、そのテスト（切り替えの成功、ない ID は 404）を足す | `app/routers/faqs.py`、`app/models.py`、`tests/test_publish.py` | `uv run pytest tests/test_publish.py` |
| 4 | `GET /faqs` を公開中だけにし、`include_unpublished` を足す。`GET /faqs/{id}` は非公開なら 404。テストを足す | `app/routers/faqs.py`、`tests/test_publish.py` | `uv run pytest` |
| 5 | `docs/api.md` を直し、全体を検証する | `docs/api.md` | 「最後の確認」のコマンド |

## 手順ごとの決まり

- 手順を1つ終えるたびに、その行の検証コマンドを実行する。通ってから次へ進む。
- 検証が通らないまま次の手順へ進まない。
- 手順にないことをする必要が出たら、作業を止めて相談する。

## 最後の確認

```bash
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy app
```
