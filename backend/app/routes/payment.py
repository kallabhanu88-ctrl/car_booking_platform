# backend/app/routes/payment.py
from fastapi import APIRouter, Request, HTTPException, Depends
from sqlmodel import Session, select
from app.db import get_session
from app.models.payment import Payment
from app.utils.stripe_utils import create_payment_intent
import stripe
import os

router = APIRouter()
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")

@router.post("/create-payment-intent/{ride_id}")
def create_payment(ride_id: int, payload: dict, session: Session = Depends(get_session)):
    amount = int(payload.get("amount"))
    intent = create_payment_intent(amount)
    payment = Payment(
        ride_id=ride_id,
        stripe_payment_intent_id=intent.id,
        amount=amount,
        currency="usd",
        status="pending"
    )
    session.add(payment)
    session.commit()
    session.refresh(payment)
    return {"client_secret": intent.client_secret, "payment_id": payment.id}

@router.post("/webhooks/stripe")
async def stripe_webhook(request: Request, session: Session = Depends(get_session)):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")
    if sig_header is None or WEBHOOK_SECRET is None:
        raise HTTPException(status_code=400, detail="Missing webhook signature or secret")

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, WEBHOOK_SECRET)
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid payload")

    event_type = event["type"]
    obj = event["data"]["object"]
    # find payment
    payment = session.exec(select(Payment).where(Payment.stripe_payment_intent_id == obj.get("id"))).first()
    if not payment:
        return {"status": "ignored"}

    if event_type == "payment_intent.succeeded":
        payment.status = "succeeded"
    elif event_type == "payment_intent.payment_failed":
        payment.status = "failed"

    session.add(payment)
    session.commit()
    return {"status": "success"}
