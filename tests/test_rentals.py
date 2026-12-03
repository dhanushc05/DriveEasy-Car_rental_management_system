
import sys
import uuid
from pathlib import Path
from datetime import date, timedelta, datetime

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


# Tests whether a rental can be started
def test_start_rental():

    import uuid
    from datetime import date, timedelta

    # Create a new available car
    car_data = {
        "brand": "Toyota",
        "model": "Test Car",
        "year": 2026,
        "registration_number": f"TEST-{uuid.uuid4().hex[:8].upper()}",
        "price_per_day": 2000,
        "status": "Available"
    }

    car_response = client.post(
        "/cars/",
        json=car_data
    )

    assert car_response.status_code == 201, car_response.json()

    car_id = car_response.json()["id"]

    # Generate booking dates
    start_date = date.today() + timedelta(days=30)
    end_date = start_date + timedelta(days=5)

    # Create a booking using the new car
    booking_data = {
        "car_id": car_id,
        "customer_id": 10,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat()
    }

    booking_response = client.post(
        "/bookings/",
        json=booking_data
    )

    assert booking_response.status_code == 201, booking_response.json()

    booking_id = booking_response.json()["id"]

    # Start rental
    rental_data = {
        "booking_id": booking_id
    }

    response = client.post(
        "/rentals/start",
        json=rental_data
    )

    assert response.status_code == 200, response.json()


# Tests whether a rental can be retrieved by ID
def test_get_rental_by_id():

    import uuid
    from datetime import date, timedelta

    # Create a new available car
    car_data = {
        "brand": "Honda",
        "model": "Test Amaze",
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

    # Start rental
    rental_response = client.post(
        "/rentals/start",
        json={"booking_id": booking_id}
    )

    assert rental_response.status_code == 200, rental_response.json()

    rental_id = rental_response.json()["id"]

    # Get rental by ID
    response = client.get(f"/rentals/{rental_id}")

    assert response.status_code == 200
    assert response.json()["id"] == rental_id


# Tests whether an active rental can be returned
def test_return_rental():

    import uuid
    from datetime import date, timedelta, datetime

    # Create a new available car
    car_data = {
        "brand": "Hyundai",
        "model": "Test i20",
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

    # Start rental
    rental_response = client.post(
        "/rentals/start",
        json={"booking_id": booking_id}
    )

    assert rental_response.status_code == 200, rental_response.json()

    rental_id = rental_response.json()["id"]

    # Return the rental
    return_data = {
    "actual_return_date": (
        datetime.now() + timedelta(minutes=1)
    ).isoformat()
}


    response = client.put(
        f"/rentals/{rental_id}/return",
        json=return_data
    )

    assert response.status_code == 200, response.json()
