"""FAQ への評価の保存場所。

データはメモリ上に持つ。アプリを再起動すると、評価は消える。
"""

from app.models import Feedback, FeedbackCreate


class FeedbackStore:
    def __init__(self) -> None:
        self._items: list[Feedback] = []
        self._next_id = 1

    def reset(self) -> None:
        """評価をすべて消して、最初の状態に戻す。"""
        self._items = []
        self._next_id = 1

    def add(self, faq_id: int, data: FeedbackCreate) -> Feedback:
        feedback = Feedback(id=self._next_id, faq_id=faq_id, **data.model_dump())
        self._next_id += 1
        self._items.append(feedback)
        return feedback

    def list_by_faq(self, faq_id: int) -> list[Feedback]:
        return [item for item in self._items if item.faq_id == faq_id]

    def delete_by_faq(self, faq_id: int) -> None:
        self._items = [item for item in self._items if item.faq_id != faq_id]


feedback_store = FeedbackStore()
