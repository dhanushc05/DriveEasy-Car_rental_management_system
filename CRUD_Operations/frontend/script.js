
const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const message = document.getElementById("message");

    try {

        const response = await fetch("http://127.0.0.1:8000/auth/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email,
                password: password
            })
        });

        const data = await response.json();

        if (!response.ok) {
            message.style.color = "red";
            message.textContent = data.detail || "Login failed";
            return;
        }

        // Save access token
        localStorage.setItem("access_token", data.access_token);

        // Read user role from JWT token
        const tokenParts = data.access_token.split(".");
        const payload = JSON.parse(atob(
            tokenParts[1].replace(/-/g, "+").replace(/_/g, "/")
        ));

        const role = payload.role;

        message.style.color = "green";
        message.textContent = "Login successful!";

        // Redirect according to role
        if (role === "Admin") {
            window.location.href = "dashboard.html";
        }
        else if (role === "Customer") {
            window.location.href = "customers.html";
        }
        else {
            localStorage.removeItem("access_token");
            message.style.color = "red";
            message.textContent = "Invalid user role";
        }

    } catch (error) {

        console.error("Login error:", error);

        message.style.color = "red";
        message.textContent = "Cannot connect to server";

    }

});
