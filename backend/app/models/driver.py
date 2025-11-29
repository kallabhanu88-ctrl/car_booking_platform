from sqlmodel import SQLModel, Field
from typing import Optional

class Driver(SQLModel, table=True):
    __tablename__ = "app_driver"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="app_user.id")
    vehicle_info: Optional[str] = None
    verified: bool = False
    status: str = "offline"  # online/offline
    # store location decoratively — prefer PostGIS column on DB side
