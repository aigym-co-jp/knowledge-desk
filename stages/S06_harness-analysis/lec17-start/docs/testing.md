# テストの書き方と実行のしかた

## 実行

```bash
uv run pytest          # すべて
uv run pytest -x       # 最初の失敗で止める
uv run pytest -k create  # 名前に create を含むテストだけ
```

## 書き方

- テストは `tests/` に置き、ファイル名は `test_*.py` にする。
- 引数に `client` を書くと、`tests/conftest.py` の準備が使われる。テストごとにデータがサンプルの状態へ戻る。
- テスト関数は `async def` ではなく `def` で書く。
- エンドポイントごとに、成功する場合と失敗する場合（見つからない、入力の不備）の両方を書く。

```python
from fastapi.testclient import TestClient


def test_get_faq_not_found(client: TestClient) -> None:
    response = client.get("/faqs/999")

    assert response.status_code == 404
```
