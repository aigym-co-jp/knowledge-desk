"""FAQ 一覧の絞り込みとページ送りのテスト。"""

import pytest
from fastapi.testclient import TestClient


def ids_of(response_json: list[dict[str, object]]) -> list[object]:
    return [faq["id"] for faq in response_json]


def test_list_faqs_filters_by_category(client: TestClient) -> None:
    response = client.get("/faqs", params={"category": "IT"})

    assert response.status_code == 200
    assert ids_of(response.json()) == [3, 5]
    assert response.headers["X-Total-Count"] == "2"


def test_list_faqs_rejects_unknown_category(client: TestClient) -> None:
    response = client.get("/faqs", params={"category": "広報"})

    assert response.status_code == 422
    assert response.json()["error"]["code"] == "validation_error"


def test_list_faqs_first_page(client: TestClient) -> None:
    response = client.get("/faqs", params={"page": 1, "per_page": 3})

    assert ids_of(response.json()) == [1, 2, 3]
    assert response.headers["X-Total-Count"] == "8"


def test_list_faqs_second_page_has_per_page_items(client: TestClient) -> None:
    response = client.get("/faqs", params={"page": 2, "per_page": 3})

    assert response.status_code == 200
    assert len(response.json()) == 3


def test_list_faqs_page_beyond_last_is_empty(client: TestClient) -> None:
    response = client.get("/faqs", params={"page": 5, "per_page": 3})

    assert response.status_code == 200
    assert response.json() == []
    assert response.headers["X-Total-Count"] == "8"


def test_list_faqs_without_paging_returns_all(client: TestClient) -> None:
    response = client.get("/faqs")

    assert len(response.json()) == 8
    assert response.headers["X-Total-Count"] == "8"


def test_list_faqs_page_only_uses_default_per_page(client: TestClient) -> None:
    response = client.get("/faqs", params={"page": 1})

    assert len(response.json()) == 8


def test_list_faqs_category_and_paging(client: TestClient) -> None:
    response = client.get("/faqs", params={"category": "IT", "per_page": 1})

    assert ids_of(response.json()) == [3]
    assert response.headers["X-Total-Count"] == "2"


@pytest.mark.parametrize(
    "params",
    [{"page": 0}, {"per_page": 0}, {"per_page": 101}, {"page": "abc"}],
)
def test_list_faqs_rejects_invalid_paging(
    client: TestClient, params: dict[str, object]
) -> None:
    response = client.get("/faqs", params=params)

    assert response.status_code == 422


def test_list_faqs_second_page_continues_from_first_page(client: TestClient) -> None:
    """T-106 の再現テスト。1ページ目と2ページ目の境目で、FAQ が抜けない。"""
    first = client.get("/faqs", params={"page": 1, "per_page": 3})
    second = client.get("/faqs", params={"page": 2, "per_page": 3})

    assert ids_of(first.json()) == [1, 2, 3]
    assert ids_of(second.json()) == [4, 5, 6]


@pytest.mark.parametrize("per_page", [1, 2, 3, 5, 8, 20])
def test_list_faqs_pages_cover_all_faqs_once(client: TestClient, per_page: int) -> None:
    """ページを順に取得すると、すべての FAQ が、抜けも重なりもなく1回ずつ出る。"""
    collected: list[object] = []
    for page in range(1, 10):
        response = client.get("/faqs", params={"page": page, "per_page": per_page})
        if not response.json():
            break
        collected.extend(ids_of(response.json()))

    assert collected == [1, 2, 3, 4, 5, 6, 7, 8]
