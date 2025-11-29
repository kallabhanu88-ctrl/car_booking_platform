from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Review(SQLModel, table=True):
    __tablename__ = "app_review"
    id: Optional[int] = Field(default=None, primary_key=True)
    ride_id: int = Field(foreign_key="app_ride.id")
    rater_id: int = Field(foreign_key="app_user.id")
    rated_id: int = Field(foreign_key="app_user.id")
    rating: int = Field(ge=1, le=5)
    comment: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
