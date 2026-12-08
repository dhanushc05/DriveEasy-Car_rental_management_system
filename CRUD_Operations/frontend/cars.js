
const API_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "index.html";
}

// Show Add Car form
function showForm() {
    document.getElementById("carForm").style.display = "block";
}

// Load all cars
async function loadCars() {
    try {
        const response = await fetch(`${API_URL}/cars/`);

        if (!response.ok) {
            throw new Error("Unable to load cars");
        }

        const cars = await response.json();

        const table = document.getElementById("carTable");
        table.innerHTML = "";

        cars.forEach(car => {
            const row = document.createElement("tr");

            const values = [
                car.id,
                car.brand,
                car.model,
                car.year,
                car.registration_number,
                "₹" + car.price_per_day,
                car.status
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "";
                row.appendChild(cell);
            });

            const actionCell = document.createElement("td");
            actionCell.textContent = "Manage";
            row.appendChild(actionCell);

            table.appendChild(row);
        });

    } catch (error) {
        alert(error.message);
    }
}

// Add new car
async function addCar() {
    const carData = {
        brand: document.getElementById("brand").value,
        model: document.getElementById("model").value,
        year: Number(document.getElementById("year").value),
        registration_number: document.getElementById("registration_number").value,
        price_per_day: Number(document.getElementById("price_per_day").value)
    };

    try {
        const response = await fetch(`${API_URL}/cars/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(carData)
        });

        const data = await response.json();

        if (!response.ok) {
            alert(data.detail || "Unable to add car");
            return;
        }

        alert("Car added successfully!");

        document.getElementById("carForm").reset();
        document.getElementById("carForm").style.display = "none";

        loadCars();

    } catch (error) {
        alert("Cannot connect to server");
    }
}

// Load cars when page opens
loadCars();
