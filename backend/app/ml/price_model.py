import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
from pathlib import Path
import logging

MODEL_PATH = Path(__file__).parent / "artifacts" / "price_model_v2.joblib"
DATA_PATH = Path(__file__).parent.parent.parent / "data" / "refurbished_prices.csv"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_and_prepare_data():
    """Load your CSV and map columns to what the model expects"""
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"CSV not found at {DATA_PATH}")
    
    df = pd.read_csv(DATA_PATH)
    logger.info(f"Loaded {len(df)} records from {DATA_PATH}")
    
    # Map columns
    df = df.rename(columns={
        'normalized_new_price': 'base_market_price',
        'normalized_used_price': 'optimal_selling_price',
        'battery': 'battery_health',
        'brand_name': 'brand',
        'int_memory': 'storage_gb',
        'ram': 'ram_gb'  # keep as extra feature
    })
    
    # Convert days_used to months
    df['device_age_months'] = df['days_used'] / 30.0
    
    # Derive condition from days_used
    def get_condition(days):
        if days <= 180:
            return 'mint'
        elif days <= 365:
            return 'good'
        else:
            return 'fair'
    
    df['condition'] = df['days_used'].apply(get_condition)
    
    # One‑hot encode condition and brand
    condition_dummies = pd.get_dummies(df['condition'], prefix='cond')
    brand_dummies = pd.get_dummies(df['brand'], prefix='brand')
    
    df = pd.concat([df, condition_dummies, brand_dummies], axis=1)
    
    # Select features for training
    feature_cols = [
        'base_market_price', 'battery_health', 'device_age_months', 'storage_gb', 'ram_gb',
        'cond_fair', 'cond_good', 'cond_mint'
    ]
    # Add all brand dummies
    brand_cols = [c for c in df.columns if c.startswith('brand_')]
    feature_cols.extend(brand_cols)
    
    # Keep only rows with no missing values
    df_clean = df[feature_cols + ['optimal_selling_price']].dropna()
    
    X = df_clean[feature_cols]
    y = df_clean['optimal_selling_price']
    
    logger.info(f"Features: {feature_cols}")
    return X, y, feature_cols

def train_model(force_retrain=False):
    if MODEL_PATH.exists() and not force_retrain:
        logger.info("Loading existing model...")
        info = joblib.load(MODEL_PATH)
        return info
    
    logger.info("Training new XGBoost model on your CSV data...")
    X, y, feature_names = load_and_prepare_data()
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = xgb.XGBRegressor(
        n_estimators=200,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42
    )
    model.fit(X_train, y_train, eval_set=[(X_test, y_test)], verbose=False)
    
    y_pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    logger.info(f"Model performance: MAE = ${mae:.2f}, R² = {r2:.3f}")
    
    model_info = {'model': model, 'feature_names': feature_names, 'mae': mae, 'r2': r2}
    joblib.dump(model_info, MODEL_PATH)
    return model_info

_price_model_info = None

def get_price_model():
    global _price_model_info
    if _price_model_info is None:
        _price_model_info = train_model()
    return _price_model_info

def predict_price(features: dict) -> tuple[float, float, float]:
    """
    features dict from API: contains base_market_price, condition, battery_health_percentage,
    brand_popularity_score, device_age_months (and optionally storage_gb, brand)
    """
    model_info = get_price_model()
    model = model_info['model']
    feature_names = model_info['feature_names']
    
    # Map incoming features to the feature vector expected by model
    input_dict = {
        'base_market_price': features['base_market_price'],
        'battery_health': features['battery_health_percentage'],
        'device_age_months': features['device_age_months'],
        'storage_gb': features.get('storage_gb', 128),
        'ram_gb': features.get('ram_gb', 4),   # default 4GB if not provided
        'cond_fair': 1 if features['condition'] == 'fair' else 0,
        'cond_good': 1 if features['condition'] == 'good' else 0,
        'cond_mint': 1 if features['condition'] == 'mint' else 0,
    }
    
    # Brand one‑hot: use 'Apple' as baseline if brand not provided or unknown
    brand = features.get('brand', 'Apple')
    for col in feature_names:
        if col.startswith('brand_'):
            brand_name = col.replace('brand_', '')
            input_dict[col] = 1 if brand == brand_name else 0
    
    # Ensure all features are present (missing ones get 0)
    X = np.array([[input_dict.get(f, 0) for f in feature_names]])
    price = model.predict(X)[0]
    ci_margin = price * 0.05  # ±5% confidence
    return price, price - ci_margin, price + ci_margin