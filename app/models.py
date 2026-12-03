"""FAQ のデータ型。"""

from pydantic import BaseModel


class FaqCreate(BaseModel):
    """FAQ を登録するときの入力。"""

    question: str
    answer: str
    category: str
    is_published: bool = True


class Faq(FaqCreate):
    """保存されている FAQ。"""

    id: int


class FaqUpdate(BaseModel):
    """FAQ の内容を書き換えるときの入力。公開状態は含めない。"""

    question: str
    answer: str
    category: str


class FaqPublishUpdate(BaseModel):
    """公開・非公開を切り替えるときの入力。"""

    is_published: bool


class CategoryCount(BaseModel):
    """カテゴリの名前と、そのカテゴリの公開中の FAQ の件数。"""

    name: str
    count: int
