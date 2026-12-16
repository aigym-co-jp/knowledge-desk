"""テストで共通に使う準備。"""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from app.feedback_store import feedback_store
from app.main import app
from app.store import store


@pytest.fixture
def client() -> Iterator[TestClient]:
    """テストごとにデータをサンプルの状態へ戻してから、クライアントを渡す。"""
    store.reset()
    feedback_store.reset()
    yield TestClient(app)
    store.reset()
    feedback_store.reset()
