
import sys
import uuid
from pathlib import Path
from datetime import date, timedelta

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Admin login
login_response = client.post(
    "/auth/login",
    json={
        "email": "admin@driveeasy.com",
        "password": "Admin@123"
    }
)

assert login_response.status_code == 200

token = login_response.json()["access_token"]

client.headers.update({
    "Authorization": f"Bearer {token}"
})


# Generates a different date range for every booking
def get_unique_dates():
    days = 365 + (uuid.uuid4().int % 100000)

    start_date = date.today() + timedelta(days=days)
    end_date = start_date + timedelta(days=5)

    return {
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat()
    }


# Creates a new booking for testing
def create_test_booking():
    booking_data = {
        "car_id": 14,
        "customer_id": 10,
        **get_unique_dates()
    }

    response = client.post("/bookings/", json=booking_data)

    assert response.status_code == 201, response.json()

    return response.json()["id"]


# Tests whether all bookings can be retrieved
def test_get_all_bookings():
    response = client.get("/bookings/")

    assert response.status_code == 200


# Tests whether a booking can be retrieved by ID
def test_get_booking_by_id():
    booking_id = create_test_booking()

    response = client.get(f"/bookings/{booking_id}")

    assert response.status_code == 200


# Tests whether a new booking can be created
def test_create_booking():
    booking_id = create_test_booking()

    assert booking_id is not None


# Tests whether an existing booking can be updated
def test_update_booking():
    booking_id = create_test_booking()

    update_data = get_unique_dates()

    response = client.put(
        f"/bookings/{booking_id}",
        json=update_data
    )

    assert response.status_code == 200


# Tests whether a booking can be cancelled
def test_cancel_booking():
    booking_id = create_test_booking()

    response = client.put(
        f"/bookings/{booking_id}/cancel"
    )

    assert response.status_code == 200


# Tests whether a booking can be deleted
def test_delete_booking():
    booking_id = create_test_booking()

    response = client.delete(
        f"/bookings/{booking_id}"
    )

    assert response.status_code == 200
