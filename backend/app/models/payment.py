from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Payment(SQLModel, table=True):
    __tablename__ = "app_payment"
    id: Optional[int] = Field(default=None, primary_key=True)
    ride_id: int = Field(foreign_key="app_ride.id")
    stripe_payment_intent_id: Optional[str] = None
    amount: int
    currency: str = "usd"
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.utcnow)
