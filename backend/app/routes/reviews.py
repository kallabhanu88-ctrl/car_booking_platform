from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.db import get_session
from app.models.review import Review
from app.models.ride import Ride

router = APIRouter()

# Add review
@router.post("/reviews")
def create_review(review: Review, session: Session = Depends(get_session)):

    ride = session.get(Ride, review.ride_id)
    if not ride:
        raise HTTPException(404, "Ride not found")

    session.add(review)
    session.commit()
    session.refresh(review)
    return review


# Get reviews for a driver
@router.get("/driver/{driver_id}/reviews")
def get_driver_reviews(driver_id: int, session: Session = Depends(get_session)):
    reviews = session.exec(
        select(Review).where(Review.driver_id == driver_id)
    ).all()
    return {"total_reviews": len(reviews), "reviews": reviews}


# Get driver rating summary
@router.get("/driver/{driver_id}/rating")
def driver_rating(driver_id: int, session: Session = Depends(get_session)):
    reviews = session.exec(
        select(Review).where(Review.driver_id == driver_id)
    ).all()

    if not reviews:
        return {"rating": 0, "reviews": 0}

    avg_rating = sum(r.rating for r in reviews) / len(reviews)

    return {"rating": round(avg_rating, 2), "reviews": len(reviews)}
