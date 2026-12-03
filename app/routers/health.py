"""稼働の確認に使うエンドポイント。"""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def get_health() -> dict[str, str]:
    """アプリが動いているかを返す。"""
    return {"status": "ok"}
