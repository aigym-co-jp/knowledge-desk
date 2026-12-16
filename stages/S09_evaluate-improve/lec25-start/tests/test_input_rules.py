"""FAQ の入力の決まり（文字数、カテゴリ）のテスト。"""

import pytest
from fastapi.testclient import TestClient


def make_payload(**overrides: str) -> dict[str, str]:
    payload = {"question": "質問", "answer": "回答", "category": "総務"}
    payload.update(overrides)
    return payload


@pytest.mark.parametrize("question", ["", "   ", "\n\t"])
def test_create_faq_rejects_blank_question(client: TestClient, question: str) -> None:
    response = client.post("/faqs", json=make_payload(question=question))

    assert response.status_code == 422


def test_create_faq_accepts_question_of_max_length(client: TestClient) -> None:
    response = client.post("/faqs", json=make_payload(question="あ" * 200))

    assert response.status_code == 201


def test_create_faq_rejects_too_long_question(client: TestClient) -> None:
    response = client.post("/faqs", json=make_payload(question="あ" * 201))

    assert response.status_code == 422


def test_create_faq_rejects_too_long_answer(client: TestClient) -> None:
    response = client.post("/faqs", json=make_payload(answer="あ" * 2001))

    assert response.status_code == 422


def test_create_faq_rejects_unknown_category(client: TestClient) -> None:
    response = client.post("/faqs", json=make_payload(category="広報"))

    assert response.status_code == 422
    error = response.json()["error"]
    assert error["code"] == "validation_error"
    assert "body.category" in [detail["field"] for detail in error["details"]]


def test_create_faq_strips_surrounding_whitespace(client: TestClient) -> None:
    response = client.post("/faqs", json=make_payload(question="  質問です  "))

    assert response.status_code == 201
    assert response.json()["question"] == "質問です"


def test_update_faq_applies_same_rules(client: TestClient) -> None:
    blank = client.put("/faqs/1", json=make_payload(question="  "))
    unknown = client.put("/faqs/1", json=make_payload(category="広報"))

    assert blank.status_code == 422
    assert unknown.status_code == 422
