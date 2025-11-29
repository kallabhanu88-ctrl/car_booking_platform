from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    __tablename__ = "app_user"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    phone: Optional[str] = None
    role: str = "rider"  # rider or driver or admin
    wallet_balance: float = 0.0
    rating_avg: Optional[float] = None
