import pandas as pd
import numpy as np
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from datetime import datetime, timedelta
import random

def generate_historical_demand(device_model: str, days=180):
    """Simulate realistic daily demand history (or load from DB)"""
    np.random.seed(hash(device_model) % 2**32)
    dates = [datetime.now().date() - timedelta(days=i) for i in range(days, 0, -1)]
    base = 10 + 5 * np.sin(np.linspace(0, 4*np.pi, days))  # weekly seasonality
    trend = np.linspace(1.0, 0.8, days)  # decreasing trend
    noise = np.random.normal(0, 2, days)
    demand = (base * trend + noise).clip(1, None).astype(int)
    return pd.Series(demand, index=pd.DatetimeIndex(dates))

def forecast_demand(device_model: str, days_ahead: int = 30):
    # Get historical demand (replace with DB query later)
    hist = generate_historical_demand(device_model, days=90)
    
    # Fit ETS model
    model = ExponentialSmoothing(hist, trend='add', seasonal='add', seasonal_periods=7)
    fitted = model.fit()
    forecast = fitted.forecast(days_ahead)
    
    # Build response
    today = datetime.now().date()
    forecast_list = []
    for i, pred in enumerate(forecast):
        d = today + timedelta(days=i+1)
        forecast_list.append({
            "date": d.isoformat(),
            "predicted_demand": int(round(pred)),
            "lower_bound": int(round(pred * 0.7)),
            "upper_bound": int(round(pred * 1.3))
        })
    return forecast_list