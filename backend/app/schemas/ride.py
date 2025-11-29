# backend/app/schemas/ride.py
from pydantic import BaseModel, field_validator

class RideRequest(BaseModel):
    pickup_lat: float
    pickup_lng: float
    drop_lat: float
    drop_lng: float
    ride_type: str

    @field_validator("ride_type")
    def validate_ride_type(cls, v):
        allowed = ["sedan", "suv", "auto"]
        if v not in allowed:
            raise ValueError("Invalid ride type")
        return v

class RideEstimateRequest(BaseModel):
    user_id: int
    driver_id: int
    origin: str
    destination: str

class RideEstimateResponse(BaseModel):
    distance_km: float
    duration_min: float
    estimated_fare: float
