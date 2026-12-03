"""FAQ の更新のテスト。"""

from fastapi.testclient import TestClient

PAYLOAD = {
    "question": "有給休暇の申請方法を教えてください。",
    "answer": "勤怠システムの「休暇申請」から申請します。",
    "category": "人事",
}


def test_update_faq(client: TestClient) -> None:
    response = client.put("/faqs/1", json=PAYLOAD)

    assert response.status_code == 200
    updated = response.json()
    assert updated["id"] == 1
    assert updated["question"] == PAYLOAD["question"]
    assert client.get("/faqs/1").json()["answer"] == PAYLOAD["answer"]


def test_update_faq_not_found(client: TestClient) -> None:
    response = client.put("/faqs/999", json=PAYLOAD)

    assert response.status_code == 404
    assert response.json()["error"]["message"] == "FAQ が見つかりません"


def test_update_faq_requires_all_fields(client: TestClient) -> None:
    response = client.put("/faqs/1", json={"question": "質問だけ"})

    assert response.status_code == 422


def test_update_faq_keeps_publish_state(client: TestClient) -> None:
    client.patch("/faqs/1/publish", json={"is_published": False})

    response = client.put("/faqs/1", json=PAYLOAD)

    assert response.status_code == 200
    assert response.json()["is_published"] is False
