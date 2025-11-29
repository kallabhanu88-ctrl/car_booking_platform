from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Promo(SQLModel, table=True):
    __tablename__ = "app_promo"
    id: Optional[int] = Field(default=None, primary_key=True)
    code: str = Field(index=True)
    discount: float
    expires_at: datetime
    is_active: bool = True
