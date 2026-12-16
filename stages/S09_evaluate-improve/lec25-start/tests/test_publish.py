"""公開・非公開の切り替えのテスト。"""

from fastapi.testclient import TestClient


def test_update_faq_publish_switches_state(client: TestClient) -> None:
    response = client.patch("/faqs/1/publish", json={"is_published": False})

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["is_published"] is False


def test_update_faq_publish_not_found(client: TestClient) -> None:
    response = client.patch("/faqs/999/publish", json={"is_published": False})

    assert response.status_code == 404
    assert response.json()["error"]["message"] == "FAQ が見つかりません"


def test_list_faqs_hides_unpublished(client: TestClient) -> None:
    client.patch("/faqs/1/publish", json={"is_published": False})

    response = client.get("/faqs")

    ids = [faq["id"] for faq in response.json()]
    assert 1 not in ids
    assert len(ids) == 7


def test_list_faqs_include_unpublished(client: TestClient) -> None:
    client.patch("/faqs/1/publish", json={"is_published": False})

    response = client.get("/faqs", params={"include_unpublished": True})

    ids = [faq["id"] for faq in response.json()]
    assert 1 in ids
    assert len(ids) == 8


def test_get_faq_unpublished_is_not_found(client: TestClient) -> None:
    client.patch("/faqs/1/publish", json={"is_published": False})

    response = client.get("/faqs/1")

    assert response.status_code == 404


def test_republished_faq_is_visible_again(client: TestClient) -> None:
    client.patch("/faqs/1/publish", json={"is_published": False})
    client.patch("/faqs/1/publish", json={"is_published": True})

    assert client.get("/faqs/1").status_code == 200
    assert 1 in [faq["id"] for faq in client.get("/faqs").json()]


def test_create_faq_is_published_by_default(client: TestClient) -> None:
    payload = {"question": "質問", "answer": "回答", "category": "総務"}

    response = client.post("/faqs", json=payload)

    assert response.json()["is_published"] is True
