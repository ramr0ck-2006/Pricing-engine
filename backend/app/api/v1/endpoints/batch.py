from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
from io import BytesIO
from app.services.pricing_service import get_price_prediction

router = APIRouter()

@router.post("/batch-predict")
async def batch_predict(file: UploadFile = File(...)):
    """Upload CSV with columns: base_market_price, condition, battery_health_percentage, brand_popularity_score, device_age_months (optional: storage_gb, brand)"""
    if not file.filename.endswith('.csv'):
        raise HTTPException(400, "Only CSV files allowed")
    
    contents = await file.read()
    df = pd.read_csv(BytesIO(contents))
    
    required = ['base_market_price', 'condition', 'battery_health_percentage', 
                'brand_popularity_score', 'device_age_months']
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise HTTPException(400, f"Missing columns: {missing}")
    
    results = []
    for _, row in df.iterrows():
        input_dict = row.to_dict()
        # add defaults if missing
        input_dict.setdefault('storage_gb', 128)
        input_dict.setdefault('brand', 'Apple')
        pred = get_price_prediction(input_dict)
        results.append(pred)
    
    return {"results": results}