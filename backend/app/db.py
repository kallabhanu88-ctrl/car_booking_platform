# backend/app/db.py
from sqlmodel import SQLModel, create_engine, Session
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL missing in environment")

# Use a sync engine here (SQLModel uses sync by default)
engine = create_engine(DATABASE_URL, echo=True)

def init_db() -> None:
    # import models so metadata is populated
    from app.models import user, driver, ride, payment, promo, review  # noqa: F401
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
