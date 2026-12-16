"""FAQ に関するデータの処理。

ルーターから呼ばれる。HTTP のことは知らない（fastapi を import しない）。
見つからないときは、例外を投げずに None か False を返す。
"""

from collections import Counter

from app.feedback_store import feedback_store
from app.models import Category, CategoryCount, Faq, FaqCreate, FaqUpdate
from app.store import store

DEFAULT_PER_PAGE = 20
MAX_PER_PAGE = 100


def list_faqs(
    *,
    include_unpublished: bool,
    category: Category | None,
    page: int | None,
    per_page: int | None,
) -> tuple[list[Faq], int]:
    """絞り込んだ FAQ の一覧と、絞り込んだあとの件数を返す。

    page も per_page も None のときは、ページ分けをせずに全件を返す。
    """
    faqs = store.all()
    if not include_unpublished:
        faqs = [faq for faq in faqs if faq.is_published]
    if category is not None:
        faqs = [faq for faq in faqs if faq.category == category]
    total = len(faqs)

    if page is None and per_page is None:
        return faqs, total

    page = page or 1
    per_page = per_page or DEFAULT_PER_PAGE
    # 位置は 0 から数える。page ページ目は、(page - 1) * per_page 番目から per_page 件
    first = (page - 1) * per_page
    return faqs[first : first + per_page], total


def get_published_faq(faq_id: int) -> Faq | None:
    """公開中の FAQ を1件返す。ない、または非公開なら None を返す。"""
    faq = store.get(faq_id)
    if faq is None or not faq.is_published:
        return None
    return faq


def create_faq(data: FaqCreate) -> Faq:
    return store.add(data)


def update_faq(faq_id: int, data: FaqUpdate) -> Faq | None:
    return store.update(faq_id, data)


def delete_faq(faq_id: int) -> bool:
    """FAQ を消し、その FAQ への評価も消す。対象がなければ False を返す。"""
    if not store.delete(faq_id):
        return False
    feedback_store.delete_by_faq(faq_id)
    return True


def set_published(faq_id: int, is_published: bool) -> Faq | None:
    return store.set_published(faq_id, is_published)


def count_by_category() -> list[CategoryCount]:
    """公開中の FAQ について、カテゴリの名前と件数を、名前の順に返す。"""
    counts = Counter(faq.category for faq in store.all() if faq.is_published)
    return [CategoryCount(name=name, count=counts[name]) for name in sorted(counts)]
