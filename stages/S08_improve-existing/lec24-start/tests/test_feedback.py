"""FAQ への評価（フィードバック）のテスト。"""

from fastapi.testclient import TestClient


def test_create_feedback(client: TestClient) -> None:
    response = client.post(
        "/faqs/3/feedback", json={"helpful": True, "comment": "分かりやすかった"}
    )

    assert response.status_code == 201
    assert response.json() == {
        "id": 1,
        "faq_id": 3,
        "helpful": True,
        "comment": "分かりやすかった",
    }


def test_create_feedback_without_comment(client: TestClient) -> None:
    omitted = client.post("/faqs/3/feedback", json={"helpful": False})
    blank = client.post("/faqs/3/feedback", json={"helpful": False, "comment": "  "})

    assert omitted.json()["comment"] is None
    assert blank.json()["comment"] is None


def test_create_feedback_rejects_too_long_comment(client: TestClient) -> None:
    response = client.post(
        "/faqs/3/feedback", json={"helpful": True, "comment": "あ" * 501}
    )

    assert response.status_code == 422


def test_create_feedback_requires_helpful(client: TestClient) -> None:
    response = client.post("/faqs/3/feedback", json={"comment": "評価なし"})

    assert response.status_code == 422


def test_create_feedback_faq_not_found(client: TestClient) -> None:
    client.patch("/faqs/3/publish", json={"is_published": False})

    missing = client.post("/faqs/999/feedback", json={"helpful": True})
    unpublished = client.post("/faqs/3/feedback", json={"helpful": True})

    assert missing.status_code == 404
    assert unpublished.status_code == 404
    assert missing.json()["error"]["message"] == "FAQ が見つかりません"


def test_get_feedback_summary(client: TestClient) -> None:
    client.post("/faqs/3/feedback", json={"helpful": True})
    client.post("/faqs/3/feedback", json={"helpful": True})
    client.post("/faqs/3/feedback", json={"helpful": False})

    response = client.get("/faqs/3/feedback/summary")

    assert response.status_code == 200
    assert response.json() == {
        "faq_id": 3,
        "helpful_count": 2,
        "not_helpful_count": 1,
        "total": 3,
        "helpful_rate": 0.67,
    }


def test_get_feedback_summary_rounds_half_up(client: TestClient) -> None:
    client.post("/faqs/3/feedback", json={"helpful": True})
    for _ in range(7):
        client.post("/faqs/3/feedback", json={"helpful": False})

    response = client.get("/faqs/3/feedback/summary")

    # 1 ÷ 8 = 0.125 → 四捨五入で 0.13
    assert response.json()["helpful_rate"] == 0.13


def test_get_feedback_summary_without_feedback(client: TestClient) -> None:
    response = client.get("/faqs/3/feedback/summary")

    assert response.status_code == 200
    assert response.json()["total"] == 0
    assert response.json()["helpful_rate"] is None


def test_get_feedback_summary_of_unpublished_faq(client: TestClient) -> None:
    client.post("/faqs/3/feedback", json={"helpful": True})
    client.patch("/faqs/3/publish", json={"is_published": False})

    response = client.get("/faqs/3/feedback/summary")

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_get_feedback_summary_faq_not_found(client: TestClient) -> None:
    response = client.get("/faqs/999/feedback/summary")

    assert response.status_code == 404


def test_delete_faq_removes_its_feedback(client: TestClient) -> None:
    client.post("/faqs/3/feedback", json={"helpful": True})
    client.post("/faqs/4/feedback", json={"helpful": True})

    client.delete("/faqs/3")

    assert client.get("/faqs/3/feedback/summary").status_code == 404
    assert client.get("/faqs/4/feedback/summary").json()["total"] == 1
