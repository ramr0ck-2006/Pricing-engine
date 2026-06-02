from app.ml.demand_model import forecast_demand

def get_demand_forecast(device_model: str, days_ahead: int):
    forecast = forecast_demand(device_model, days_ahead)
    return {
        "device_model": device_model,
        "forecast": forecast
    }