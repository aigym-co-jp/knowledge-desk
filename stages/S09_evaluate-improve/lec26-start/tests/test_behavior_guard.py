"""構造を変える前に足した、振る舞いを守るためのテスト。

処理をサービス層へ分ける前に、組み合わせの振る舞いを押さえておく。
"""

from fastapi.testclient import TestClient


def test_list_faqs_combines_unpublished_category_and_paging(
    client: TestClient,
) -> None:
    client.patch("/faqs/3/publish", json={"is_published": False})

    response = client.get(
        "/faqs",
        params={
            "include_unpublished": True,
            "category": "IT",
            "page": 2,
            "per_page": 1,
        },
    )

    assert [faq["id"] for faq in response.json()] == [5]
    assert response.headers["X-Total-Count"] == "2"


def test_total_count_excludes_unpublished(client: TestClient) -> None:
    client.patch("/faqs/3/publish", json={"is_published": False})

    response = client.get("/faqs", params={"category": "IT", "per_page": 10})

    assert [faq["id"] for faq in response.json()] == [5]
    assert response.headers["X-Total-Count"] == "1"


def test_list_categories_after_delete(client: TestClient) -> None:
    client.delete("/faqs/3")

    counts = {item["name"]: item["count"] for item in client.get("/categories").json()}

    assert counts == {"IT": 1, "人事": 2, "経理": 2, "総務": 2}


def test_created_faq_appears_in_category_filter(client: TestClient) -> None:
    payload = {"question": "質問", "answer": "回答", "category": "IT"}
    created = client.post("/faqs", json=payload).json()

    response = client.get("/faqs", params={"category": "IT"})

    assert [faq["id"] for faq in response.json()] == [3, 5, created["id"]]
