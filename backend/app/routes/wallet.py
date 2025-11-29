from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.db import get_session
from app.models.user import User
import stripe

router = APIRouter()
stripe.api_key = "YOUR_STRIPE_KEY"


# -------------------------------------
# 1️⃣ Create Stripe Checkout Session
# -------------------------------------
@router.post("/wallet/checkout")
def create_checkout(amount: float, user_id: int):
    checkout = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{
            "price_data": {
                "currency": "usd",
                "product_data": {"name": "Wallet Top-up"},
                "unit_amount": int(amount * 100),
            },
            "quantity": 1,
        }],
        mode="payment",
        success_url=f"http://localhost:8000/wallet/success?user_id={user_id}&amount={amount}",
        cancel_url="http://localhost:3000/wallet/cancel",
    )
    return {"checkout_url": checkout.url}


# -------------------------------------
# 2️⃣ Get Wallet Balance
# -------------------------------------
@router.get("/wallet/{user_id}")
def get_wallet(user_id: int, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(404, "User not found")
    return {"wallet_balance": user.wallet_balance}


# -------------------------------------
# 3️⃣ Wallet Success Redirect (Add Money)
# -------------------------------------
@router.get("/wallet/success")
def wallet_success(user_id: int, amount: float, session: Session = Depends(get_session)):
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(404, "User not found")

    user.wallet_balance += amount
    session.commit()
    session.refresh(user)

    return {"message": "Wallet updated", "new_balance": user.wallet_balance}
