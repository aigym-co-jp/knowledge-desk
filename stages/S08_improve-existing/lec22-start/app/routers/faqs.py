"""FAQ のエンドポイント。"""

from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, Response

from app.feedback_store import feedback_store
from app.models import Category, Faq, FaqCreate, FaqPublishUpdate, FaqUpdate
from app.store import store

router = APIRouter(prefix="/faqs", tags=["faqs"])

DEFAULT_PER_PAGE = 20
MAX_PER_PAGE = 100


@router.get("")
def list_faqs(
    response: Response,
    include_unpublished: bool = False,
    category: Category | None = None,
    page: Annotated[int | None, Query(ge=1)] = None,
    per_page: Annotated[int | None, Query(ge=1, le=MAX_PER_PAGE)] = None,
) -> list[Faq]:
    """FAQ の一覧を返す。既定では公開中のものだけを返す。

    category で絞り込み、page と per_page でページを分けて取得できる。
    絞り込んだあとの件数は、応答ヘッダー X-Total-Count に入れる。
    """
    faqs = store.all()
    if not include_unpublished:
        faqs = [faq for faq in faqs if faq.is_published]
    if category is not None:
        faqs = [faq for faq in faqs if faq.category == category]
    response.headers["X-Total-Count"] = str(len(faqs))

    # page も per_page も指定がなければ、ページ分けをせずに全件を返す
    if page is None and per_page is None:
        return faqs

    page = page or 1
    per_page = per_page or DEFAULT_PER_PAGE
    first = (page - 1) * per_page
    last = first + per_page
    if page > 1:
        # 2ページ目以降は、前のページの最後の次から始める
        first += 1
        last += 1
    return faqs[first:last]


@router.get("/{faq_id}")
def get_faq(faq_id: int) -> Faq:
    """ID を指定して FAQ を1件返す。非公開のものは返さない。"""
    faq = store.get(faq_id)
    if faq is None or not faq.is_published:
        raise HTTPException(status_code=404, detail="FAQ が見つかりません")
    return faq


@router.post("", status_code=201)
def create_faq(data: FaqCreate) -> Faq:
    """FAQ を登録する。"""
    return store.add(data)


@router.put("/{faq_id}")
def update_faq(faq_id: int, data: FaqUpdate) -> Faq:
    """FAQ の質問・回答・分類を書き換える。公開状態は変えない。"""
    faq = store.update(faq_id, data)
    if faq is None:
        raise HTTPException(status_code=404, detail="FAQ が見つかりません")
    return faq


@router.delete("/{faq_id}", status_code=204)
def delete_faq(faq_id: int) -> None:
    """FAQ を削除する。その FAQ への評価も消す。"""
    if not store.delete(faq_id):
        raise HTTPException(status_code=404, detail="FAQ が見つかりません")
    feedback_store.delete_by_faq(faq_id)


@router.patch("/{faq_id}/publish")
def update_faq_publish(faq_id: int, data: FaqPublishUpdate) -> Faq:
    """FAQ の公開・非公開を切り替える。"""
    faq = store.set_published(faq_id, data.is_published)
    if faq is None:
        raise HTTPException(status_code=404, detail="FAQ が見つかりません")
    return faq
