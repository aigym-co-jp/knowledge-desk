"""FAQ の削除のテスト。"""

from fastapi.testclient import TestClient


def test_delete_faq_returns_no_content(client: TestClient) -> None:
    response = client.delete("/faqs/1")

    assert response.status_code == 204
    assert response.content == b""


def test_delete_faq_returns_deleted_faq(client: TestClient) -> None:
    response = client.delete("/faqs/2")

    assert response.status_code == 200
    assert response.json()["id"] == 2


def test_deleted_faq_is_gone(client: TestClient) -> None:
    client.delete("/faqs/1")

    assert client.get("/faqs/1").status_code == 404
    all_faqs = client.get("/faqs", params={"include_unpublished": True}).json()
    assert 1 not in [faq["id"] for faq in all_faqs]


def test_delete_faq_not_found(client: TestClient) -> None:
    response = client.delete("/faqs/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "FAQ が見つかりません"


def test_deleted_id_is_not_reused(client: TestClient) -> None:
    payload = {"question": "質問", "answer": "回答", "category": "総務"}
    first = client.post("/faqs", json=payload).json()
    client.delete(f"/faqs/{first['id']}")

    second = client.post("/faqs", json=payload).json()

    assert second["id"] != first["id"]


def test_delete_unpublished_faq(client: TestClient) -> None:
    client.patch("/faqs/1/publish", json={"is_published": False})

    response = client.delete("/faqs/1")

    assert response.status_code == 204
