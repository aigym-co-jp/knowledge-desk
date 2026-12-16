"""FAQ の保存場所。

データはメモリ上に持ち、起動時に app/data/faqs.json を読み込む。
アプリを再起動すると、登録した内容は消えてサンプルデータに戻る。
"""

import json
from pathlib import Path

from app.models import Faq, FaqCreate

DATA_PATH = Path(__file__).parent / "data" / "faqs.json"


class FaqStore:
    def __init__(self) -> None:
        self._faqs: dict[int, Faq] = {}
        self.reset()

    def reset(self) -> None:
        """サンプルデータを読み直して、最初の状態に戻す。"""
        raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        self._faqs = {item["id"]: Faq(**item) for item in raw}

    def all(self) -> list[Faq]:
        return list(self._faqs.values())

    def get(self, faq_id: int) -> Faq | None:
        return self._faqs.get(faq_id)

    def add(self, data: FaqCreate) -> Faq:
        new_id = max(self._faqs, default=0) + 1
        faq = Faq(id=new_id, **data.model_dump())
        self._faqs[new_id] = faq
        return faq


store = FaqStore()
