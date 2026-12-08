
const loginForm = document.getElementById("loginForm");

loginForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const email = document.getElementById("email").value;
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

        if (response.ok) {
            localStorage.setItem("access_token", data.access_token);
            message.style.color = "green";
            message.textContent = "Login successful!";
            window.location.href = "dashboard.html";
        } else {
            message.style.color = "red";
            message.textContent = data.detail || "Login failed";
        }

    } catch (error) {
        message.style.color = "red";
        message.textContent = "Cannot connect to server";
    }
});
