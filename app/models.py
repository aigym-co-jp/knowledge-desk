"""FAQ のデータ型。"""

from typing import Annotated, Literal

from pydantic import BaseModel, StringConstraints, field_validator

# 入力の決まり（specs/faq-input-validation/Spec.md）
QUESTION_MAX_LENGTH = 200
ANSWER_MAX_LENGTH = 2000

Question = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, min_length=1, max_length=QUESTION_MAX_LENGTH
    ),
]
Answer = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True, min_length=1, max_length=ANSWER_MAX_LENGTH
    ),
]
Category = Literal["人事", "経理", "IT", "総務"]


class FaqCreate(BaseModel):
    """FAQ を登録するときの入力。"""

    question: Question
    answer: Answer
    category: Category
    is_published: bool = True


class Faq(FaqCreate):
    """保存されている FAQ。"""

    id: int


class FaqUpdate(BaseModel):
    """FAQ の内容を書き換えるときの入力。公開状態は含めない。"""

    question: Question
    answer: Answer
    category: Category


class FaqPublishUpdate(BaseModel):
    """公開・非公開を切り替えるときの入力。"""

    is_published: bool


class CategoryCount(BaseModel):
    """カテゴリの名前と、そのカテゴリの公開中の FAQ の件数。"""

    name: str
    count: int


# 評価のコメントの上限（specs/faq-feedback/Spec.md）
COMMENT_MAX_LENGTH = 500


class FeedbackCreate(BaseModel):
    """FAQ への評価を投稿するときの入力。"""

    helpful: bool
    comment: str | None = None

    @field_validator("comment")
    @classmethod
    def normalize_comment(cls, value: str | None) -> str | None:
        """前後の空白を取り除く。中身がなければ、コメントなしとして扱う。"""
        if value is None:
            return None
        stripped = value.strip()
        if not stripped:
            return None
        if len(stripped) > COMMENT_MAX_LENGTH:
            raise ValueError(f"コメントは {COMMENT_MAX_LENGTH} 文字以下にしてください")
        return stripped


class Feedback(BaseModel):
    """保存されている評価。"""

    id: int
    faq_id: int
    helpful: bool
    comment: str | None


class FeedbackSummary(BaseModel):
    """FAQ 1件についての評価の集計。"""

    faq_id: int
    helpful_count: int
    not_helpful_count: int
    total: int
    helpful_rate: float | None
