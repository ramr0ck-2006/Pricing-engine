from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base
from datetime import datetime

class DevicePrediction(Base):
    __tablename__ = "device_predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    device_model = Column(String, index=True)
    predicted_price = Column(Float)
    actual_sold_price = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)