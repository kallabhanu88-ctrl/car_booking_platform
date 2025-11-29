from fastapi import APIRouter
from pydantic import BaseModel
from sqlalchemy import text
from db import engine

router = APIRouter()


# ============================
# 1. Update Driver Location
# ============================
class DriverLocation(BaseModel):
    driver_id: int
    latitude: float
    longitude: float
    is_available: bool


@router.put("/driver/update-location")
def update_location(data: DriverLocation):
    query = text("""
        UPDATE drivers
        SET 
          location = ST_SetSRID(ST_MakePoint(:lon, :lat), 4326),
          is_available = :is_available,
          updated_at = NOW()
        WHERE id = :driver_id
    """)

    with engine.begin() as conn:
        result = conn.execute(query, {
            "lon": data.longitude,
            "lat": data.latitude,
            "is_available": data.is_available,
            "driver_id": data.driver_id
        })

        if result.rowcount == 0:
            return {"status": "driver_not_found"}

    return {"status": "updated"}


# ============================
# 2. Nearby Drivers
# ============================
class LocationQuery(BaseModel):
    latitude: float
    longitude: float
    radius_km: float = 5


@router.post("/drivers/nearby")
def nearby_drivers(query: LocationQuery):
    sql = text("""
        SELECT id, name,
           ST_Distance(
             location,
             ST_SetSRID(ST_MakePoint(:lon, :lat), 4326)
           ) AS distance
        FROM drivers
        WHERE is_available = true
        AND ST_DWithin(
            location,
            ST_SetSRID(ST_MakePoint(:lon, :lat), 4326),
            :radius
        )
        ORDER BY distance ASC
        LIMIT 10;
    """)

    with engine.begin() as conn:
        result = conn.execute(sql, {
            "lon": query.longitude,
            "lat": query.latitude,
            "radius": query.radius_km * 1000  # convert km → meters
        }).mappings().all()

    return list(result)


# ============================
# 3. Match Nearest Driver
# ============================
class MatchRequest(BaseModel):
    pickup_lat: float
    pickup_lon: float


@router.post("/match-driver")
def match_driver(req: MatchRequest):
    find_sql = text("""
        SELECT id
        FROM drivers
        WHERE is_available = true
        ORDER BY location <-> ST_SetSRID(ST_MakePoint(:lon, :lat), 4326)
        LIMIT 1;
    """)

    with engine.begin() as conn:
        driver = conn.execute(find_sql, {
            "lat": req.pickup_lat,
            "lon": req.pickup_lon
        }).fetchone()

        if not driver:
            return {"message": "No drivers available"}

        # Assign and lock the driver
        conn.execute(text("""
            UPDATE drivers 
            SET is_available = false 
            WHERE id = :id
        """), {"id": driver.id})

    return {"assigned_driver": driver.id}
