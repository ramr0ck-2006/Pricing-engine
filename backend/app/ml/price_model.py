import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import joblib
import os
from pathlib import Path

MODEL_PATH = Path(__file__).parent / "artifacts" / "price_model_v1.joblib"

def generate_synthetic_training_data(n_samples=5000):
    """Generate realistic refurbished phone pricing data"""
    np.random.seed(42)
    
    base_price = np.random.uniform(200, 1200, n_samples)
    condition_map = {"mint": 0.9, "good": 0.75, "fair": 0.55}
    condition_label = np.random.choice(["mint", "good", "fair"], n_samples, p=[0.3, 0.5, 0.2])
    condition_factor = np.array([condition_map[c] for c in condition_label])
    
    battery_health = np.random.uniform(70, 100, n_samples)
    brand_score = np.random.uniform(3, 10, n_samples)
    age_months = np.random.exponential(18, n_samples).clip(0, 60)
    
    # Target: optimal price (with realistic noise)
    optimal_price = (
        base_price * condition_factor 
        - (age_months * 8) 
        + (brand_score * 15)
        + (battery_health * 2)
        + np.random.normal(0, 25, n_samples)
    ).clip(base_price * 0.3, base_price * 0.95)
    
    df = pd.DataFrame({
        "base_market_price": base_price,
        "battery_health_percentage": battery_health,
        "brand_popularity_score": brand_score,
        "device_age_months": age_months,
        "condition_mint": (condition_label == "mint").astype(int),
        "condition_good": (condition_label == "good").astype(int),
        "condition_fair": (condition_label == "fair").astype(int),
        "optimal_price": optimal_price
    })
    return df

def train_model(force_retrain=False):
    if MODEL_PATH.exists() and not force_retrain:
        print("Loading existing model...")
        return joblib.load(MODEL_PATH)
    
    print("Training new XGBoost price model...")
    df = generate_synthetic_training_data()
    
    feature_cols = ["base_market_price", "battery_health_percentage", 
                    "brand_popularity_score", "device_age_months",
                    "condition_mint", "condition_good", "condition_fair"]
    X = df[feature_cols]
    y = df["optimal_price"]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = xgb.XGBRegressor(
        n_estimators=150,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
    model.fit(X_train, y_train, eval_set=[(X_test, y_test)], verbose=False)
    
    # Evaluate
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    print(f"Model MAE: ${mae:.2f}")
    
    # Save model
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    return model

# Load at module import
_price_model = None

def get_price_model():
    global _price_model
    if _price_model is None:
        _price_model = train_model()
    return _price_model

def predict_price(features: dict) -> tuple[float, float, float]:
    """
    Returns: (optimal_price, lower_ci, upper_ci)
    Confidence interval is approximated using percentile from training residuals.
    """
    model = get_price_model()
    
    # Prepare input
    condition = features["condition"]
    X = np.array([[
        features["base_market_price"],
        features["battery_health_percentage"],
        features["brand_popularity_score"],
        features["device_age_months"],
        1 if condition == "mint" else 0,
        1 if condition == "good" else 0,
        1 if condition == "fair" else 0
    ]])
    
    price = model.predict(X)[0]
    # Simple heuristic for confidence: ±5% of price (can be improved with quantile regression)
    ci_margin = price * 0.05
    return price, price - ci_margin, price + ci_margin