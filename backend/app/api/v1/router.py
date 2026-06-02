from fastapi import APIRouter
from app.api.v1.endpoints import pricing, forecasting, metrics
from app.api.v1.endpoints import batch

router = APIRouter(prefix="/api/v1")
router.include_router(pricing.router, tags=["pricing"])
router.include_router(forecasting.router, tags=["forecasting"])
router.include_router(metrics.router, tags=["metrics"])
router.include_router(batch.router, tags=["batch"])