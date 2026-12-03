
import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
created_customer_id = None

# Admin login
login_response = client.post(
    "/auth/login",
    json={
        "email": "admin@driveeasy.com",
        "password": "Admin@123"
    }
)

token = login_response.json()["access_token"]

client.headers.update({
    "Authorization": f"Bearer {token}"
})


# Tests whether all customers can be retrieved
def test_get_all_customers():
    response = client.get("/customers/")
    assert response.status_code == 200


# Tests whether a customer can be retrieved by ID
def test_get_customer_by_id():

    customer_data = {
        "name": "Get Test",
        "email": f"get_{uuid.uuid4().hex[:8]}@gmail.com",
        "phone": f"7{uuid.uuid4().int % 1000000000:09d}",
        "address": "Chennai",
        "license_number": f"DL{uuid.uuid4().hex[:10].upper()}"
    }

    create_response = client.post("/customers/", json=customer_data)
    assert create_response.status_code == 201

    customer_id = create_response.json()["id"]

    response = client.get(f"/customers/{customer_id}")
    assert response.status_code == 200

# Tests whether a new customer can be created
def test_create_customer():
    customer_data = {
        "name": "Test Customer",
        "email": f"test_{uuid.uuid4().hex[:8]}@gmail.com",
        "phone": f"9{uuid.uuid4().int % 1000000000:09d}",
        "address": "Chennai",
        "license_number": f"DL{uuid.uuid4().hex[:10].upper()}"
    }

    response = client.post("/customers/", json=customer_data)
    assert response.status_code == 201

    global created_customer_id
    created_customer_id = response.json()["id"]


# Tests whether a customer can be updated
def test_update_customer():
    response = client.put(
        f"/customers/{created_customer_id}",
        json={"address": "Kanchipuram"}
    )
    assert response.status_code == 200

# Tests whether a customer can be deleted
def test_delete_customer():
    customer_data = {
        "name": "Delete Test",
        "email": f"delete_{uuid.uuid4().hex[:8]}@gmail.com",
        "phone": f"8{uuid.uuid4().int % 1000000000:09d}",
        "address": "Chennai",
        "license_number": f"DL{uuid.uuid4().hex[:10].upper()}"
    }

    create_response = client.post("/customers/", json=customer_data)
    assert create_response.status_code == 201

    customer_id = create_response.json()["id"]

    delete_response = client.delete(f"/customers/{customer_id}")
    assert delete_response.status_code == 200
