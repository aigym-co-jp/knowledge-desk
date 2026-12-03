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
    assert response.json()["detail"] == "FAQ が見つかりません"
