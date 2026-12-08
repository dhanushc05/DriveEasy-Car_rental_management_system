
// Backend API URL
const API_URL = "http://127.0.0.1:8000";

// Get login token
const token = localStorage.getItem("access_token");

// Check authentication
if (!token) {
    window.location.href = "index.html";
}


// Load Booking Report
async function loadBookingReport() {
    try {
        const response = await fetch(
            `${API_URL}/dashboard/booking-report`,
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
            throw new Error("Failed to load booking report");
        }

        const data = await response.json();

        document.getElementById("totalBookings").textContent =
            data.total_bookings;

        document.getElementById("confirmedBookings").textContent =
            data.confirmed_bookings;

        document.getElementById("cancelledBookings").textContent =
            data.cancelled_bookings;

        document.getElementById("completedBookings").textContent =
            data.completed_bookings;

    } catch (error) {
        console.error("Booking Report Error:", error);
    }
}


// Load Revenue Report
async function loadRevenueReport() {
    try {
        const response = await fetch(
            `${API_URL}/dashboard/revenue-report`,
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
            throw new Error("Failed to load revenue report");
        }

        const data = await response.json();

        document.getElementById("totalRevenue").textContent =
            "₹" + Number(data.total_revenue).toLocaleString("en-IN");

        document.getElementById("totalPaidPayments").textContent =
            data.total_paid_payments;

        document.getElementById("totalPendingPayments").textContent =
            data.total_pending_payments;

    } catch (error) {
        console.error("Revenue Report Error:", error);
    }
}


// Load Car Availability Report
async function loadCarAvailabilityReport() {
    try {
        const response = await fetch(
            `${API_URL}/dashboard/car-availability-report`,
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
            throw new Error("Failed to load car availability report");
        }

        const data = await response.json();

        document.getElementById("availableCars").textContent =
            data.available_cars;

        document.getElementById("rentedCars").textContent =
            data.rented_cars;

        document.getElementById("maintenanceCars").textContent =
            data.maintenance_cars;

    } catch (error) {
        console.error("Car Availability Report Error:", error);
    }
}

// Load All Reports
loadBookingReport();
loadRevenueReport();
loadCarAvailabilityReport();

document.getElementById("logoutButton").addEventListener("click", function () {
    localStorage.removeItem("access_token");
    window.location.replace("index.html");
});