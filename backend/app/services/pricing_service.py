from app.ml.price_model import predict_price

def get_price_prediction(input_data: dict):
    """
    input_data includes: base_market_price, condition, battery_health_percentage,
    brand_popularity_score, device_age_months
    """
    price, ci_lower, ci_upper = predict_price(input_data)
    base = input_data["base_market_price"]
    depreciation = ((base - price) / base) * 100
    
    return {
        "optimal_price": round(price, 2),
        "confidence_interval_lower": round(ci_lower, 2),
        "confidence_interval_upper": round(ci_upper, 2),
        "depreciation_percentage": round(depreciation, 1),
        "model_version": "v1.0-xgboost"
    }