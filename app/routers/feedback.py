"""FAQ への評価（フィードバック）のエンドポイント。

データの処理は app/services/feedback_service.py にある。
"""

from fastapi import APIRouter, HTTPException

from app.errors import FAQ_NOT_FOUND_MESSAGE
from app.models import Feedback, FeedbackCreate, FeedbackSummary
from app.services import feedback_service

router = APIRouter(prefix="/faqs/{faq_id}/feedback", tags=["feedback"])


@router.post("", status_code=201)
def create_feedback(faq_id: int, data: FeedbackCreate) -> Feedback:
    """FAQ への評価を投稿する。非公開の FAQ には投稿できない。"""
    feedback = feedback_service.add_feedback(faq_id, data)
    if feedback is None:
        raise HTTPException(status_code=404, detail=FAQ_NOT_FOUND_MESSAGE)
    return feedback


@router.get("/summary")
def get_feedback_summary(faq_id: int) -> FeedbackSummary:
    """FAQ への評価の集計を返す。非公開の FAQ でも取得できる。"""
    summary = feedback_service.summarize(faq_id)
    if summary is None:
        raise HTTPException(status_code=404, detail=FAQ_NOT_FOUND_MESSAGE)
    return summary
