from fastapi import APIRouter
from app.modules.interactions import router as interactions_router

api_router = APIRouter()

api_router.include_router(interactions_router.router,
                          prefix="/v1/interactions",
                          tags=["Interactions"])
