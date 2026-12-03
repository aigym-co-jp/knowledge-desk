"""ナレッジデスク（社内FAQ API）の入口。"""

from fastapi import FastAPI

from app.errors import register_error_handlers
from app.routers import categories, faqs, feedback, health

app = FastAPI(title="ナレッジデスク", description="社内FAQ API", version="0.1.0")

register_error_handlers(app)

app.include_router(faqs.router)
app.include_router(feedback.router)
app.include_router(categories.router)
app.include_router(health.router)
