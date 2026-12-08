function logout() {
    localStorage.removeItem("access_token");
    window.location.replace("index.html");
}