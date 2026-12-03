import sys
from pathlib import Path
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from main import app

created_car_id = None   
client = TestClient(app)
# Admin login
login_response = client.post(
    "/auth/login",
    json={
        "email": "admin@driveeasy.com",
        "password": "Admin@123"
    }
)

token = login_response.json()["access_token"]

# Add Admin token to requests
client.headers.update({
    "Authorization": f"Bearer {token}"
})


# Tests whether all cars can be retrieved
def test_get_all_cars():
    response = client.get("/cars/")
    assert response.status_code == 200


# Tests whether a car can be retrieved by ID
def test_get_car_by_id():
    response = client.get("/cars/14")
    assert response.status_code == 200


# Tests whether a new car can be created
def test_create_car():
    car_data = {
        "brand": "Honda",
        "model": "Amaze",
        "year": 2025,
        "registration_number": f"TN21{uuid.uuid4().hex[:8].upper()}",
        "price_per_day": 1800,
        "status": "Available"
    }

    response = client.post("/cars/", json=car_data)
    assert response.status_code == 201


# Tests whether a car can be updated
def test_update_car():
    update_data = {
        "price_per_day": 2500
    }

    response = client.put("/cars/14", json=update_data)
    assert response.status_code == 200

    # Tests whether a car can be deleted
# Tests whether a car can be deleted
def test_delete_car():
    car_data = {
        "brand": "Test",
        "model": "Delete",
        "year": 2025,
        "registration_number": f"TN21{uuid.uuid4().hex[:8].upper()}",
        "price_per_day": 1000,
        "status": "Available"
    }

    create_response = client.post("/cars/", json=car_data)
    assert create_response.status_code == 201

    car_id = create_response.json()["id"]

    delete_response = client.delete(f"/cars/{car_id}")
    assert delete_response.status_code == 200