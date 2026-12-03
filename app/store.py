"""FAQ の保存場所。

データはメモリ上に持ち、起動時に app/data/faqs.json を読み込む。
アプリを再起動すると、登録した内容は消えてサンプルデータに戻る。
"""

import json
from pathlib import Path

from app.models import Faq, FaqCreate, FaqUpdate

DATA_PATH = Path(__file__).parent / "data" / "faqs.json"


class FaqStore:
    def __init__(self) -> None:
        self._faqs: dict[int, Faq] = {}
        self._next_id = 1
        self.reset()

    def reset(self) -> None:
        """サンプルデータを読み直して、最初の状態に戻す。"""
        raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        self._faqs = {item["id"]: Faq(**item) for item in raw}
        self._next_id = max(self._faqs, default=0) + 1

    def all(self) -> list[Faq]:
        return list(self._faqs.values())

    def get(self, faq_id: int) -> Faq | None:
        return self._faqs.get(faq_id)

    def add(self, data: FaqCreate) -> Faq:
        # 削除された FAQ の ID を使い回さないよう、最大値からではなく通し番号で付ける
        new_id = self._next_id
        self._next_id += 1
        faq = Faq(id=new_id, **data.model_dump())
        self._faqs[new_id] = faq
        return faq

    def update(self, faq_id: int, data: FaqUpdate) -> Faq | None:
        """質問・回答・分類を書き換える。対象がなければ None を返す。"""
        faq = self._faqs.get(faq_id)
        if faq is None:
            return None
        updated = faq.model_copy(update=data.model_dump())
        self._faqs[faq_id] = updated
        return updated

    def delete(self, faq_id: int) -> bool:
        """FAQ を消す。消したら True、対象がなければ False を返す。"""
        if faq_id not in self._faqs:
            return False
        del self._faqs[faq_id]
        return True

    def set_published(self, faq_id: int, is_published: bool) -> Faq | None:
        """公開状態を書き換える。対象がなければ None を返す。"""
        faq = self._faqs.get(faq_id)
        if faq is None:
            return None
        updated = faq.model_copy(update={"is_published": is_published})
        self._faqs[faq_id] = updated
        return updated


store = FaqStore()
