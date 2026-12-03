"""カテゴリのエンドポイント。

データの処理は app/services/faq_service.py にある。
"""

from fastapi import APIRouter

from app.models import CategoryCount
from app.services import faq_service

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("")
def list_categories() -> list[CategoryCount]:
    """公開中の FAQ について、カテゴリの名前と件数を、名前の順に返す。"""
    return faq_service.count_by_category()
