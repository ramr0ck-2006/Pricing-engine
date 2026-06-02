from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

class DeviceCondition(str, Enum):
    MINT = "mint"
    GOOD = "good"
    FAIR = "fair"

class PricePredictionRequest(BaseModel):
    base_market_price: float = Field(..., gt=0, description="Current market price of new device")
    condition: DeviceCondition
    battery_health_percentage: int = Field(..., ge=0, le=100)
    brand_popularity_score: float = Field(..., ge=0, le=10, description="0-10 popularity score")
    device_age_months: int = Field(..., ge=0, le=60)

class PricePredictionResponse(BaseModel):
    optimal_price: float
    confidence_interval_lower: float
    confidence_interval_upper: float
    depreciation_percentage: float
    model_version: str = "v1.0-xgboost"

class DemandForecastRequest(BaseModel):
    device_model: str
    days_ahead: int = Field(30, ge=1, le=90)

class DemandPoint(BaseModel):
    date: str
    predicted_demand: int
    lower_bound: Optional[int] = None
    upper_bound: Optional[int] = None

class DemandForecastResponse(BaseModel):
    device_model: str
    forecast: list[DemandPoint]