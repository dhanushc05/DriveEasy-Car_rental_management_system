
const API_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "index.html";
}

async function loadBookings() {
    try {
    const response = await fetch(`${API_URL}/bookings/`, {
    method: "GET",
    headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + token
    }
});

        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem("access_token");
            window.location.href = "index.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to load bookings");
        }

        const bookings = await response.json();

        const table = document.getElementById("bookingTable");
        table.innerHTML = "";

        bookings.forEach(booking => {
            const row = document.createElement("tr");

            const values = [
                booking.id,
                booking.customer_id,
                booking.car_id,
                booking.start_date,
                booking.end_date,
                "₹" + booking.total_amount,
                booking.status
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

loadBookings();
