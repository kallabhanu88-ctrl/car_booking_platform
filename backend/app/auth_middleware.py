from clerk_backend_api import Clerk
import os
from dotenv import load_dotenv
from fastapi import Request, HTTPException

load_dotenv()

# Clerk v4+ initialization (NO secret_key or api_key here)
clerk = Clerk()

async def verify_token(request: Request):
    auth_header = request.headers.get("Authorization")

    if not auth_header:
        raise HTTPException(status_code=401, detail="Missing Authorization header")

    token = auth_header.replace("Bearer ", "")

    try:
        # Verify token using the secret key stored in environment variable
        session = clerk.sessions.verify(token, os.getenv("CLERK_SECRET_KEY"))
        return session
    except Exception as e:
        print("Clerk verification error:", e)
        raise HTTPException(status_code=401, detail="Invalid or expired token")
