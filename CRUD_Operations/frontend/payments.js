
const API_URL = "http://127.0.0.1:8000";
const token = localStorage.getItem("access_token");

const paymentTable = document.getElementById("paymentTable");

// Check admin login
if (!token) {
    window.location.href = "index.html";
}

// Load all payments
async function loadPayments() {
    try {
        const response = await fetch(`${API_URL}/payments/`, {
            method: "GET",
            headers: {
                "Authorization": "Bearer " + token
            }
        });

        if (response.status === 401 || response.status === 403) {
            alert("Session expired. Please login again.");
            localStorage.removeItem("access_token");
            window.location.href = "index.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Failed to load payments");
        }

        const payments = await response.json();

        paymentTable.innerHTML = "";

        payments.forEach(payment => {
            const row = document.createElement("tr");

            const values = [
                payment.id,
                payment.booking_id,
                "₹" + payment.amount,
                payment.payment_method,
                payment.payment_status
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "-";
                row.appendChild(cell);
            });

            // Status update dropdown
            const actionCell = document.createElement("td");

            const select = document.createElement("select");

            const statuses = ["Pending", "Paid", "Failed", "Refunded"];

            statuses.forEach(status => {
                const option = document.createElement("option");
                option.value = status;
                option.textContent = status;

                if (status === payment.payment_status) {
                    option.selected = true;
                }

                select.appendChild(option);
            });

            const updateButton = document.createElement("button");
            updateButton.textContent = "Update";

            updateButton.addEventListener("click", () => {
                updatePaymentStatus(payment.id, select.value);
            });

            actionCell.appendChild(select);
            actionCell.appendChild(updateButton);
            row.appendChild(actionCell);

            paymentTable.appendChild(row);
        });

    } catch (error) {
        console.error(error);
        alert("Unable to load payments. Check the backend server.");
    }
}

// Update payment status
async function updatePaymentStatus(paymentId, newStatus) {
    try {
        const response = await fetch(
            `${API_URL}/payments/${paymentId}/status`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer " + token
                },
                body: JSON.stringify({
                    payment_status: newStatus
                })
            }
        );

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Payment update failed");
            return;
        }

        alert("Payment status updated successfully!");

        loadPayments();

    } catch (error) {
        console.error(error);
        alert("Unable to update payment.");
    }
}

// Load payments when page opens
loadPayments();
