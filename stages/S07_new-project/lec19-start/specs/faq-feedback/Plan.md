# Plan: FAQ へのフィードバック

対象の Spec: `specs/faq-feedback/Spec.md`

## 手順

| # | やること | 変えるファイル | 検証コマンド |
|---|---|---|---|
| 1 | 評価のデータ型（`FeedbackCreate`、`Feedback`、`FeedbackSummary`）を足す | `app/models.py` | `uv run mypy app` |
| 2 | 評価の保存場所（追加、FAQ ごとの取り出し、FAQ ごとの削除、初期化）を足す。テストの準備で、評価も元に戻す | `app/feedback_store.py`、`tests/conftest.py` | `uv run pytest` と `uv run mypy app` |
| 3 | `POST /faqs/{id}/feedback` と、投稿のテストを足す | `app/routers/feedback.py`、`app/main.py`、`tests/test_feedback.py` | `uv run pytest tests/test_feedback.py` |
| 4 | `GET /faqs/{id}/feedback/summary` と、集計のテストを足す | `app/routers/feedback.py`、`tests/test_feedback.py` | `uv run pytest tests/test_feedback.py` |
| 5 | FAQ を削除したら評価も消すようにし、そのテストを足す | `app/routers/faqs.py`、`tests/test_feedback.py` | `uv run pytest` |
| 6 | `docs/api.md` を直し、全体を検証する | `docs/api.md` | 「最後の確認」のコマンド |

## 手順ごとの決まり

- 手順を1つ終えるたびに、その行の検証コマンドを実行する。通ってから次へ進む。
- 手順を1つ終えるたびに、`PROGRESS.md` を更新し、コミットする。
- 検証が通らないまま次の手順へ進まない。
- 手順にないことをする必要が出たら、作業を止めて相談する。

## 最後の確認

```bash
bash scripts/verify.sh
```

そのあと、`verifier` に `specs/faq-feedback/Spec.md` の完了基準を確かめさせる。
