
const API_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "index.html";
}

async function loadRentals() {
    try {
        const response = await fetch(`${API_URL}/rentals/`, {
            method: "GET",
            headers: {
                "Authorization": "Bearer " + token
            }
        });

        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem("access_token");
            window.location.href = "index.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to load rentals");
        }

        const rentals = await response.json();

        const table = document.getElementById("rentalTable");
        table.innerHTML = "";

        rentals.forEach(rental => {
            const row = document.createElement("tr");

            const values = [
                rental.id,
                rental.booking_id,
                rental.pickup_date,
                rental.expected_return_date,
                "₹" + rental.additional_charges,
                rental.status
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "";
                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        alert(error.message);
    }
}

loadRentals();
