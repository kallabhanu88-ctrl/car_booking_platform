from fastapi import APIRouter, Depends
from fastapi_limiter.depends import RateLimiter
from sqlmodel import Session, select, create_engine
from app.models.user import User
import os

# Load DB URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost:5432/mydb")
engine = create_engine(DATABASE_URL)

# Single router for all user endpoints
router = APIRouter()

# Rate-limited demo endpoint
@router.get("/profile", dependencies=[Depends(RateLimiter(times=10, seconds=60))])
async def profile():
    return {"user": "demo"}

# Get all users from DB (also rate-limited)
@router.get("/users", dependencies=[Depends(RateLimiter(times=5, seconds=60))])
def get_users():
    with Session(engine) as session:
        return session.exec(select(User)).all()
