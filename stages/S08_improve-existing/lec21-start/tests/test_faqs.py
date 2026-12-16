"""FAQ のエンドポイントのテスト。"""

from fastapi.testclient import TestClient


def test_list_faqs_returns_sample_data(client: TestClient) -> None:
    response = client.get("/faqs")

    assert response.status_code == 200
    faqs = response.json()
    assert len(faqs) == 8
    assert faqs[0]["question"] == "有給休暇はどこから申請しますか？"


def test_get_faq_returns_one(client: TestClient) -> None:
    response = client.get("/faqs/3")

    assert response.status_code == 200
    assert response.json()["category"] == "IT"


def test_get_faq_not_found(client: TestClient) -> None:
    response = client.get("/faqs/999")

    assert response.status_code == 404
    assert response.json()["error"]["message"] == "FAQ が見つかりません"


def test_create_faq(client: TestClient) -> None:
    payload = {
        "question": "社員証を紛失しました。",
        "answer": "すぐに総務部へ連絡し、再発行の申請をしてください。",
        "category": "総務",
    }

    response = client.post("/faqs", json=payload)

    assert response.status_code == 201
    created = response.json()
    assert created["id"] == 9
    assert created["question"] == payload["question"]
    assert client.get("/faqs/9").status_code == 200


def test_create_faq_requires_all_fields(client: TestClient) -> None:
    response = client.post("/faqs", json={"question": "回答のない質問"})

    assert response.status_code == 422
