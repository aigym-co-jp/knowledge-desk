"""ナレッジデスク（社内FAQ API）の入口。"""

from fastapi import FastAPI

from app.routers import categories, faqs, health

app = FastAPI(title="ナレッジデスク", description="社内FAQ API", version="0.1.0")

app.include_router(faqs.router)
app.include_router(categories.router)
app.include_router(health.router)
