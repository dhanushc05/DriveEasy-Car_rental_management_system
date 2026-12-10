
const API_URL = "http://127.0.0.1:8000";

const token = localStorage.getItem("access_token");

if (!token) {
    window.location.href = "index.html";
}


// Show Add Car Form
function showForm() {
    document.getElementById("carForm").style.display = "block";
}


// Load All Cars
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

    // 1. Car ID
    const idCell = document.createElement("td");
    idCell.textContent = car.id;
    row.appendChild(idCell);

    // 2. Car Image
    const imageCell = document.createElement("td");

    if (car.image_url) {
        const image = document.createElement("img");

        image.src = `${API_URL}${car.image_url}`;
        image.alt = `${car.brand} ${car.model}`;
        image.style.width = "100px";
        image.style.height = "65px";
        image.style.objectFit = "cover";
        image.style.borderRadius = "8px";

        imageCell.appendChild(image);
    } else {
        imageCell.textContent = "No Image";
    }

    row.appendChild(imageCell);

    // 3. Remaining Car Details
    const values = [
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

    // 4. Action
    const actionCell = document.createElement("td");
    actionCell.textContent = "Manage";
    row.appendChild(actionCell);

    table.appendChild(row);
});


    } catch (error) {
        alert(error.message);
    }
}


// Add Car and Upload Image
async function addCar() {

    const carData = {
        brand: document.getElementById("brand").value,
        model: document.getElementById("model").value,
        year: Number(document.getElementById("year").value),
        registration_number: document.getElementById("registration_number").value,
        price_per_day: Number(document.getElementById("price_per_day").value)
    };

    const imageFile = document.getElementById("carImage").files[0];

    try {

        // Step 1: Create Car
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

        // Step 2: Upload Car Image
        if (imageFile) {

            const formData = new FormData();
            formData.append("file", imageFile);

            const imageResponse = await fetch(
                `${API_URL}/cars/${data.id}/image`,
                {
                    method: "POST",
                    headers: {
                        "Authorization": `Bearer ${token}`
                    },
                    body: formData
                }
            );

            const imageData = await imageResponse.json();

            if (!imageResponse.ok) {
                alert(
                    "Car added successfully, but image upload failed: " +
                    (imageData.detail || "Unknown error")
                );

                await loadCars();
                return;
            }
        }

        alert("Car added successfully!");

        // Clear input fields
        document.getElementById("brand").value = "";
        document.getElementById("model").value = "";
        document.getElementById("year").value = "";
        document.getElementById("registration_number").value = "";
        document.getElementById("price_per_day").value = "";
        document.getElementById("carImage").value = "";

        document.getElementById("carForm").style.display = "none";

        // Refresh car list
        loadCars();

    } catch (error) {
        alert("Cannot connect to server");
    }
}


// Load cars when page opens
loadCars();
