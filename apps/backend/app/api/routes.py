from fastapi import APIRouter
from app.api.v1.endpoints import router as v1_router
from app.api.v1.auth import router as auth_router
from app.api.v1.ingestion import router as ingestion_router

api_router = APIRouter()
api_router.include_router(auth_router, prefix="/v1", tags=["auth"])
api_router.include_router(v1_router, prefix="/v1", tags=["v1"])
api_router.include_router(ingestion_router, prefix="/v1", tags=["ingestion"])
