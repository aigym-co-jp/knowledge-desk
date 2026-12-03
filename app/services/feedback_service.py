"""FAQ への評価に関するデータの処理。

ルーターから呼ばれる。HTTP のことは知らない（fastapi を import しない）。
対象の FAQ が見つからないときは、例外を投げずに None を返す。
"""

from decimal import ROUND_HALF_UP, Decimal

from app.feedback_store import feedback_store
from app.models import Feedback, FeedbackCreate, FeedbackSummary
from app.store import store


def add_feedback(faq_id: int, data: FeedbackCreate) -> Feedback | None:
    """評価を保存する。FAQ がない、または非公開なら None を返す。"""
    faq = store.get(faq_id)
    if faq is None or not faq.is_published:
        return None
    return feedback_store.add(faq_id, data)


def summarize(faq_id: int) -> FeedbackSummary | None:
    """評価の集計を返す。非公開の FAQ でも返す。FAQ がなければ None を返す。"""
    if store.get(faq_id) is None:
        return None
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
