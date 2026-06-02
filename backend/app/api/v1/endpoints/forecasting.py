from fastapi import APIRouter, Query
from app.schemas.pricing import DemandForecastResponse
from app.services.forecast_service import get_demand_forecast

router = APIRouter()

@router.get("/forecast", response_model=DemandForecastResponse)
async def forecast_demand(
    device_model: str = Query(..., description="Device model identifier"),
    days_ahead: int = Query(30, ge=1, le=90)
):
    return get_demand_forecast(device_model, days_ahead)