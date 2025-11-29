from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_estimate_ride():
    response = client.post("/estimate", json={
        "user_id": 1,
        "driver_id": 2,
        "origin": "Hyderabad",
        "destination": "Gachibowli"
    })
    assert response.status_code == 200
    data = response.json()
    assert "distance_km" in data
    assert "duration_min" in data
    assert "estimated_fare" in data
