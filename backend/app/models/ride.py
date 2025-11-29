from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Ride(SQLModel, table=True):
    __tablename__ = "app_ride"
    id: Optional[int] = Field(default=None, primary_key=True)
    rider_id: int = Field(foreign_key="app_user.id")
    driver_id: Optional[int] = Field(default=None, foreign_key="app_driver.id")
    pickup_point: Optional[str] = None
    drop_point: Optional[str] = None
    status: str = "requested"  # requested, accepted, ongoing, completed, cancelled
    fare_estimate: Optional[float] = None
    fare_actual: Optional[float] = None
    distance_meters: Optional[int] = None
    duration_secs: Optional[int] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
