# backend/app/routes/estimate.py
from fastapi import APIRouter, Depends
from fastapi_limiter.depends import RateLimiter
from sqlmodel import Session
from app.db import get_session
from app.schemas.ride import RideEstimateRequest, RideEstimateResponse
from app.models.ride import Ride

router = APIRouter()

@router.post(
    "/estimate",
    response_model=RideEstimateResponse,
    dependencies=[Depends(RateLimiter(times=5, seconds=60))]
)
def estimate_ride(data: RideEstimateRequest, session: Session = Depends(get_session)):
    # Mock: replace with Google Distance Matrix call
    distance_km = 10.0
    duration_min = 20.0
    base_fare = 50
    per_km = 10
    fare = base_fare + per_km * distance_km

    ride = Ride(
        rider_id=data.user_id,
        driver_id=data.driver_id,
        pickup_point=data.origin,
        drop_point=data.destination,
        fare_estimate=fare
    )
    session.add(ride)
    session.commit()
    session.refresh(ride)

    return RideEstimateResponse(
        distance_km=distance_km,
        duration_min=duration_min,
        estimated_fare=fare
    )
