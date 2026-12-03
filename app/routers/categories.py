"""カテゴリのエンドポイント。"""

from collections import Counter

from fastapi import APIRouter

from app.models import CategoryCount
from app.store import store

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("")
def list_categories() -> list[CategoryCount]:
    """公開中の FAQ について、カテゴリの名前と件数を、名前の順に返す。"""
    counts = Counter(faq.category for faq in store.all() if faq.is_published)
    return [CategoryCount(name=name, count=counts[name]) for name in sorted(counts)]
