"""FAQ のデータ型。"""

from pydantic import BaseModel


class FaqCreate(BaseModel):
    """FAQ を登録するときの入力。"""

    question: str
    answer: str
    category: str


class Faq(FaqCreate):
    """保存されている FAQ。"""

    id: int
