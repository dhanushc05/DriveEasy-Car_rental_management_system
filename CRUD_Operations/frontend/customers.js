
const API_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "index.html";
}

async function loadCustomers() {
    try {
        const response = await fetch(`${API_URL}/customers/`, {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (response.status === 401 || response.status === 403) {
            localStorage.removeItem("access_token");
            window.location.href = "index.html";
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to load customers");
        }

        const customers = await response.json();

        const table = document.getElementById("customerTable");
        table.innerHTML = "";

        customers.forEach(customer => {
            const row = document.createElement("tr");

            const values = [
                customer.id,
                customer.name,
                customer.email,
                customer.phone,
                customer.license_number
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

loadCustomers();
