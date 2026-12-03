
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Login as Admin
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


# Tests whether all payments can be retrieved
def test_get_all_payments():

    response = client.get("/payments/")

    assert response.status_code == 200


# Tests whether a payment can be created
def test_create_payment():

    import uuid
    from datetime import date, timedelta

    # Create a new available car
    car_data = {
        "brand": "Maruti",
        "model": "Test Swift",
        "year": 2026,
        "registration_number": f"TEST-{uuid.uuid4().hex[:8].upper()}",
        "price_per_day": 1500,
        "status": "Available"
    }

    car_response = client.post("/cars/", json=car_data)
    assert car_response.status_code == 201, car_response.json()

    car_id = car_response.json()["id"]

    # Create a booking
    start_date = date.today() + timedelta(days=30)

    booking_data = {
        "car_id": car_id,
        "customer_id": 10,
        "start_date": start_date.isoformat(),
        "end_date": (start_date + timedelta(days=5)).isoformat()
    }

    booking_response = client.post("/bookings/", json=booking_data)
    assert booking_response.status_code == 201, booking_response.json()

    booking_id = booking_response.json()["id"]

    # Create payment
    payment_data = {
        "booking_id": booking_id,
        "payment_method": "UPI"
    }

    response = client.post("/payments/", json=payment_data)

    assert response.status_code == 200, response.json()
    assert response.json()["booking_id"] == booking_id


# Tests whether a payment can be retrieved by ID
def test_get_payment_by_id():

    import uuid
    from datetime import date, timedelta

    # Create a new available car
    car_data = {
        "brand": "Tata",
        "model": "Test Nexon",
        "year": 2026,
        "registration_number": f"TEST-{uuid.uuid4().hex[:8].upper()}",
        "price_per_day": 1800,
        "status": "Available"
    }

    car_response = client.post("/cars/", json=car_data)
    assert car_response.status_code == 201, car_response.json()

    car_id = car_response.json()["id"]

    # Create a booking
    start_date = date.today() + timedelta(days=30)

    booking_data = {
        "car_id": car_id,
        "customer_id": 10,
        "start_date": start_date.isoformat(),
        "end_date": (start_date + timedelta(days=5)).isoformat()
    }

    booking_response = client.post("/bookings/", json=booking_data)
    assert booking_response.status_code == 201, booking_response.json()

    booking_id = booking_response.json()["id"]

    # Create payment
    payment_response = client.post(
        "/payments/",
        json={
            "booking_id": booking_id,
            "payment_method": "UPI"
        }
    )

    assert payment_response.status_code == 200, payment_response.json()

    payment_id = payment_response.json()["id"]

    # Get payment by ID
    response = client.get(f"/payments/{payment_id}")

    assert response.status_code == 200
    assert response.json()["id"] == payment_id


# Tests whether payment status can be updated
def test_update_payment_status():

    import uuid
    from datetime import date, timedelta

    # Create a new available car
    car_data = {
        "brand": "Kia",
        "model": "Test Seltos",
        "year": 2026,
        "registration_number": f"TEST-{uuid.uuid4().hex[:8].upper()}",
        "price_per_day": 2000,
        "status": "Available"
    }

    car_response = client.post("/cars/", json=car_data)
    assert car_response.status_code == 201, car_response.json()

    car_id = car_response.json()["id"]

    # Create a booking
    start_date = date.today() + timedelta(days=30)

    booking_data = {
        "car_id": car_id,
        "customer_id": 10,
        "start_date": start_date.isoformat(),
        "end_date": (start_date + timedelta(days=5)).isoformat()
    }

    booking_response = client.post("/bookings/", json=booking_data)
    assert booking_response.status_code == 201, booking_response.json()

    booking_id = booking_response.json()["id"]

    # Create payment
    payment_response = client.post(
        "/payments/",
        json={
            "booking_id": booking_id,
            "payment_method": "UPI"
        }
    )

    assert payment_response.status_code == 200, payment_response.json()

    payment_id = payment_response.json()["id"]

    # Update payment status
    response = client.put(
        f"/payments/{payment_id}/status",
        json={
            "payment_status": "Paid"
        }
    )

    assert response.status_code == 200, response.json()
    assert response.json()["payment_status"] == "Paid"
