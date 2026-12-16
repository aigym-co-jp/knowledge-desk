"""入力の不備に対する応答のテスト。"""

from fastapi.testclient import TestClient


def test_get_faq_rejects_non_numeric_id(client: TestClient) -> None:
    response = client.get("/faqs/abc")

    assert response.status_code == 422


def test_create_faq_rejects_non_string_question(client: TestClient) -> None:
    payload = {"question": 123, "answer": "回答", "category": "総務"}

    response = client.post("/faqs", json=payload)

    assert response.status_code == 422


def test_update_faq_rejects_empty_body(client: TestClient) -> None:
    response = client.put("/faqs/1", json={})

    assert response.status_code == 422


def test_update_faq_publish_rejects_non_boolean(client: TestClient) -> None:
    response = client.patch("/faqs/1/publish", json={"is_published": "たぶん"})

    assert response.status_code == 422


def test_update_faq_publish_requires_body(client: TestClient) -> None:
    response = client.patch("/faqs/1/publish")

    assert response.status_code == 422
