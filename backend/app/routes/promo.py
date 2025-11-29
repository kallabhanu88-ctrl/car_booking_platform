from fastapi import APIRouter, Depends, HTTPException
from datetime import datetime
from sqlmodel import Session, select
from app.db import get_session
from app.models.promo import Promo

router = APIRouter()

@router.get("/promo/apply/{code}")
def apply_promo(code: str, amount: float, session: Session = Depends(get_session)):
    promo = session.exec(select(Promo).where(Promo.code == code)).first()

    if not promo:
        raise HTTPException(404, "Invalid promo code")

    if promo.expires_at < datetime.utcnow() or not promo.is_active:
        raise HTTPException(400, "Promo expired or inactive")

    discounted_amount = amount - (amount * promo.discount / 100)

    return {
        "original": amount,
        "discounted": round(discounted_amount, 2),
        "discount_percent": promo.discount
    }
