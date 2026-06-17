const token = localStorage.getItem("token");
const user = JSON.parse(localStorage.getItem("user") || "{}");

// redirect if not logged in
if (!token) {
    window.location.href = "/";
}

document.getElementById("welcome").innerText =
    "Welcome " + (user.name || "User");

// fetch dashboard data
async function loadDashboard() {

    const res = await fetch("/api/dashboard/stats", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await res.json();

    document.getElementById("totalProducts").innerText = data.total_products;
    document.getElementById("lowStock").innerText = data.low_stock;
    document.getElementById("transactions").innerText = data.transactions;
}

loadDashboard();

// logout
function logout() {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    window.location.href = "/";
}

async function loadDashboard() {

    const res = await fetch("/api/dashboard/stats", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await res.json();

    document.getElementById("totalProducts").innerText = data.total_products;
    document.getElementById("lowStock").innerText = data.low_stock;
    document.getElementById("transactions").innerText = data.transactions;

    // LOW STOCK LIST
    let html = "";

    if (data.low_stock_items.length === 0) {
        html = `<li class="list-group-item text-success">All stock levels are OK</li>`;
    } else {

        data.low_stock_items.forEach(p => {
            html += `
                <li class="list-group-item d-flex justify-content-between">
                    <span>${p.name}</span>
                    <span class="badge bg-danger">
                        ${p.qty} / ${p.min}
                    </span>
                </li>
            `;
        });
    }

    document.getElementById("lowStockList").innerHTML = html;
}