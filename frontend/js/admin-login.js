document.getElementById("adminLoginForm").addEventListener("submit", function (e) {
    e.preventDefault();

    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("http://127.0.0.1:5000/admin-login", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username: username,
            password: password
        })
    })
    .then(response => response.json())
    .then(data => {
        console.log(data); // IMPORTANT

        if (data.status === "success") {
            window.location.href = "admin-dashboard.html";
        } else {
            document.getElementById("msg").innerText = "Invalid credentials";
        }
    })
    .catch(error => {
        console.error(error);
        document.getElementById("msg").innerText = "Server error";
    });
});