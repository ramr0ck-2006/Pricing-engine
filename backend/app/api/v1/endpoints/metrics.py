from fastapi import APIRouter
import random

router = APIRouter()

@router.get("/inventory-metrics")
async def get_metrics():
    # Simulated metrics – replace with real DB queries later
    return {
        "predicted_profit_margin": round(random.uniform(18, 35), 1),
        "average_days_to_sell": random.randint(8, 22),
        "high_demand_alerts": random.randint(1, 5)
    }