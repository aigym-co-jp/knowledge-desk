"""FAQ のエンドポイント。"""

from fastapi import APIRouter, HTTPException

from app.models import Faq, FaqCreate
from app.store import store

router = APIRouter(prefix="/faqs", tags=["faqs"])


@router.get("")
def list_faqs() -> list[Faq]:
    """FAQ の一覧を返す。"""
    return store.all()


@router.get("/{faq_id}")
def get_faq(faq_id: int) -> Faq:
    """ID を指定して FAQ を1件返す。"""
    faq = store.get(faq_id)
    if faq is None:
        raise HTTPException(status_code=404, detail="FAQ が見つかりません")
    return faq


@router.post("", status_code=201)
def create_faq(data: FaqCreate) -> Faq:
    """FAQ を登録する。"""
    return store.add(data)
