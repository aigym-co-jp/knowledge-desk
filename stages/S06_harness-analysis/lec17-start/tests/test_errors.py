"""エラーの応答の形のテスト。"""

from fastapi.testclient import TestClient


def test_not_found_uses_common_error_format(client: TestClient) -> None:
    response = client.get("/faqs/999")

    assert response.status_code == 404
    assert response.json() == {
        "error": {"code": "not_found", "message": "FAQ が見つかりません"}
    }


def test_validation_error_uses_common_error_format(client: TestClient) -> None:
    response = client.post("/faqs", json={"question": "回答のない質問"})

    assert response.status_code == 422
    error = response.json()["error"]
    assert error["code"] == "validation_error"
    assert error["message"] == "入力に不備があります"
    fields = [detail["field"] for detail in error["details"]]
    assert "body.answer" in fields
    assert "body.category" in fields


def test_unknown_path_uses_common_error_format(client: TestClient) -> None:
    response = client.get("/no-such-path")

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "not_found"


def test_method_not_allowed_uses_common_error_format(client: TestClient) -> None:
    response = client.delete("/health")

    assert response.status_code == 405
    assert response.json()["error"]["code"] == "method_not_allowed"
