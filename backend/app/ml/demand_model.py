import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def forecast_demand(device_model: str, days_ahead: int = 30):
    """
    Simple demand forecast based on historical daily sales of similar devices.
    Returns list of dicts with date and predicted demand.
    """
    # For portfolio demo, generate a realistic curve: weekly seasonality + decay
    np.random.seed(hash(device_model) % 2**32)
    
    today = datetime.now().date()
    dates = [today + timedelta(days=i) for i in range(1, days_ahead+1)]
    
    base_demand = np.random.uniform(5, 30)  # avg daily demand
    trend = np.linspace(1.0, 0.85, days_ahead)  # gradual decline
    weekly_pattern = 1 + 0.2 * np.sin(np.arange(days_ahead) * 2 * np.pi / 7)
    noise = np.random.normal(1, 0.05, days_ahead)
    
    demands = (base_demand * trend * weekly_pattern * noise).round().astype(int)
    demands = np.maximum(demands, 1)  # at least 1 unit
    
    forecast = [
        {"date": d.isoformat(), "predicted_demand": int(demands[i]),
         "lower_bound": int(demands[i] * 0.7), "upper_bound": int(demands[i] * 1.3)}
        for i, d in enumerate(dates)
    ]
    return forecast