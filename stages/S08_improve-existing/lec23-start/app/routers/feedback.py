"""FAQ への評価（フィードバック）のエンドポイント。"""

from decimal import ROUND_HALF_UP, Decimal

from fastapi import APIRouter, HTTPException

from app.feedback_store import feedback_store
from app.models import Feedback, FeedbackCreate, FeedbackSummary
from app.store import store

router = APIRouter(prefix="/faqs/{faq_id}/feedback", tags=["feedback"])


@router.post("", status_code=201)
def create_feedback(faq_id: int, data: FeedbackCreate) -> Feedback:
    """FAQ への評価を投稿する。非公開の FAQ には投稿できない。"""
    faq = store.get(faq_id)
    if faq is None or not faq.is_published:
        raise HTTPException(status_code=404, detail="FAQ が見つかりません")
    return feedback_store.add(faq_id, data)


@router.get("/summary")
def get_feedback_summary(faq_id: int) -> FeedbackSummary:
    """FAQ への評価の集計を返す。非公開の FAQ でも取得できる。"""
    if store.get(faq_id) is None:
        raise HTTPException(status_code=404, detail="FAQ が見つかりません")
    items = feedback_store.list_by_faq(faq_id)
    total = len(items)
    helpful_count = len([item for item in items if item.helpful])
    helpful_rate = None
    if total > 0:
        # round() は 0.125 を 0.12 にする（偶数への丸め）。四捨五入にするため Decimal を使う
        rate = Decimal(helpful_count) / Decimal(total)
        helpful_rate = float(rate.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
    return FeedbackSummary(
        faq_id=faq_id,
        helpful_count=helpful_count,
        not_helpful_count=total - helpful_count,
        total=total,
        helpful_rate=helpful_rate,
    )
