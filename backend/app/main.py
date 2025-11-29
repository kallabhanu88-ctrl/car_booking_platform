from dotenv import load_dotenv
load_dotenv()  # Load .env early

import os
print("DATABASE_URL:", os.getenv("DATABASE_URL"))  # Debug (can remove later)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import init_db
from app.routes import estimate, rides, users, payment

app = FastAPI(title="Car Booking API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB tables
init_db()

@app.on_event("startup")
async def startup():
    from fastapi_limiter import FastAPILimiter
    import redis.asyncio as redis

    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    redis_client = redis.from_url(redis_url, decode_responses=True)
    await FastAPILimiter.init(redis_client)
@app.get("/")
async def root():
    return {"message": "Car Booking API is running!"}

app.include_router(estimate.router, prefix="/api")
app.include_router(rides.router, prefix="/api")
app.include_router(users.router, prefix="/api")
app.include_router(payment.router, prefix="/api")
