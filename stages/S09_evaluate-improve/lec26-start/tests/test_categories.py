"""カテゴリの一覧のテスト。"""

from fastapi.testclient import TestClient


def test_list_categories_returns_names_and_counts(client: TestClient) -> None:
    response = client.get("/categories")

    assert response.status_code == 200
    assert response.json() == [
        {"name": "IT", "count": 2},
        {"name": "人事", "count": 2},
        {"name": "経理", "count": 2},
        {"name": "総務", "count": 2},
    ]


def test_list_categories_ignores_unpublished(client: TestClient) -> None:
    client.patch("/faqs/3/publish", json={"is_published": False})

    counts = {item["name"]: item["count"] for item in client.get("/categories").json()}

    assert counts["IT"] == 1


def test_list_categories_hides_empty_category(client: TestClient) -> None:
    client.patch("/faqs/3/publish", json={"is_published": False})
    client.patch("/faqs/5/publish", json={"is_published": False})

    names = [item["name"] for item in client.get("/categories").json()]

    assert "IT" not in names
