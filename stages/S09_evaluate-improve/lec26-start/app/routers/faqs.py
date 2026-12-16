"""FAQ のエンドポイント。

リクエストを受け取り、サービスを呼び、結果を HTTP の応答に直す。
データの処理は app/services/faq_service.py にある。
"""

from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, Response

from app.errors import FAQ_NOT_FOUND_MESSAGE
from app.models import Category, Faq, FaqCreate, FaqPublishUpdate, FaqUpdate
from app.services import faq_service

router = APIRouter(prefix="/faqs", tags=["faqs"])


@router.get("")
def list_faqs(
    response: Response,
    include_unpublished: bool = False,
    category: Category | None = None,
    page: Annotated[int | None, Query(ge=1)] = None,
    per_page: Annotated[int | None, Query(ge=1, le=faq_service.MAX_PER_PAGE)] = None,
) -> list[Faq]:
    """FAQ の一覧を返す。既定では公開中のものだけを返す。

    category で絞り込み、page と per_page でページを分けて取得できる。
    絞り込んだあとの件数は、応答ヘッダー X-Total-Count に入れる。
    """
    faqs, total = faq_service.list_faqs(
        include_unpublished=include_unpublished,
        category=category,
        page=page,
        per_page=per_page,
    )
    response.headers["X-Total-Count"] = str(total)
    return faqs


@router.get("/{faq_id}")
def get_faq(faq_id: int) -> Faq:
    """ID を指定して FAQ を1件返す。非公開のものは返さない。"""
    faq = faq_service.get_published_faq(faq_id)
    if faq is None:
        raise HTTPException(status_code=404, detail=FAQ_NOT_FOUND_MESSAGE)
    return faq


@router.post("", status_code=201)
def create_faq(data: FaqCreate) -> Faq:
    """FAQ を登録する。"""
    return faq_service.create_faq(data)


@router.put("/{faq_id}")
def update_faq(faq_id: int, data: FaqUpdate) -> Faq:
    """FAQ の質問・回答・分類を書き換える。公開状態は変えない。"""
    faq = faq_service.update_faq(faq_id, data)
    if faq is None:
        raise HTTPException(status_code=404, detail=FAQ_NOT_FOUND_MESSAGE)
    return faq


@router.delete("/{faq_id}", status_code=204)
def delete_faq(faq_id: int) -> None:
    """FAQ を削除する。その FAQ への評価も消す。"""
    if not faq_service.delete_faq(faq_id):
        raise HTTPException(status_code=404, detail=FAQ_NOT_FOUND_MESSAGE)


@router.patch("/{faq_id}/publish")
def update_faq_publish(faq_id: int, data: FaqPublishUpdate) -> Faq:
    """FAQ の公開・非公開を切り替える。"""
    faq = faq_service.set_published(faq_id, data.is_published)
    if faq is None:
        raise HTTPException(status_code=404, detail=FAQ_NOT_FOUND_MESSAGE)
    return faq
