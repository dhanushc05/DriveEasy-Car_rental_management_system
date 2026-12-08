
// Load Dashboard Summary
async function loadDashboard() {
    const token = localStorage.getItem("access_token");

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/dashboard/summary",
            {
                method: "GET",
                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );

        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem("access_token");
            window.location.href = "index.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Failed to load dashboard");
        }

        const data = await response.json();

        // Dashboard Cards
        document.getElementById("totalCars").textContent =
            data.total_cars;

        document.getElementById("totalCustomers").textContent =
            data.total_customers;

        document.getElementById("totalBookings").textContent =
            data.total_bookings;

        document.getElementById("totalRevenue").textContent =
            "₹" + Number(data.total_revenue).toLocaleString("en-IN");

        // Payment Cards
        document.getElementById("totalPayments").textContent =
            data.total_payments;

        document.getElementById("paidPayments").textContent =
            data.paid_payments;

        document.getElementById("pendingPayments").textContent =
            data.pending_payments;

    } catch (error) {
        console.error("Dashboard error:", error);
        alert("Unable to load dashboard data. Please check the server.");
    }
}


// Load Recent Payments
async function loadRecentPayments() {
    const token = localStorage.getItem("access_token");

    try {
        const response = await fetch(
            "http://127.0.0.1:8000/dashboard/recent-payments",
            {
                method: "GET",
                headers: {
                    "Authorization": `Bearer ${token}`
                }
            }
        );

        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem("access_token");
            window.location.href = "index.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Failed to load recent payments");
        }

        const payments = await response.json();

        const table = document.getElementById("recentPaymentTable");

        table.innerHTML = "";

        if (payments.length === 0) {
            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = 5;
            cell.textContent = "No payment records found.";
            cell.style.textAlign = "center";

            row.appendChild(cell);
            table.appendChild(row);
            return;
        }

        payments.forEach(payment => {
            const row = document.createElement("tr");

            const values = [
                payment.id,
                payment.booking_id,
                "₹" + Number(payment.amount).toLocaleString("en-IN"),
                payment.payment_method,
                payment.payment_status
            ];

            values.forEach(value => {
                const cell = document.createElement("td");

                cell.textContent = value ?? "-";

                row.appendChild(cell);
            });

            table.appendChild(row);
        });

    } catch (error) {
        console.error("Recent Payments Error:", error);
    }
}


// Load Both Dashboard Sections
loadDashboard();
loadRecentPayments();
