# backend/app/routes/rides.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.db import get_session
from app.models.ride import Ride
from app.tasks import send_ride_receipt

router = APIRouter()

@router.get("/rides")
def get_rides(session: Session = Depends(get_session)):
    return session.exec(select(Ride)).all()

@router.post("/rides")
def create_ride(ride: Ride, session: Session = Depends(get_session)):
    session.add(ride)
    session.commit()
    session.refresh(ride)
    # enqueue receipt task (example)
    send_ride_receipt.delay(ride.dict(), "customer@example.com")
    return {"ride": ride}

@router.get("/rides/{ride_id}")
def get_ride(ride_id: int, session: Session = Depends(get_session)):
    ride = session.get(Ride, ride_id)
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")
    return ride
