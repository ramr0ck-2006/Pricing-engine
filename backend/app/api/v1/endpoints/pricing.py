from fastapi import APIRouter, HTTPException
from app.schemas.pricing import PricePredictionRequest, PricePredictionResponse
from app.services.pricing_service import get_price_prediction

router = APIRouter()

@router.post("/predict-price", response_model=PricePredictionResponse)
async def predict_price(request: PricePredictionRequest):
    try:
        result = get_price_prediction(request.dict())
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")