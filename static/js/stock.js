const token = localStorage.getItem("token");

if (!token) {
    window.location.href = "/";
}

// Load products into dropdowns
async function loadProducts() {

    const res = await fetch("/api/products", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const products = await res.json();

    let options = `<option value="">Select Product</option>`;

    products.forEach(p => {
        options += `<option value="${p.id}">
            ${p.name} (Qty: ${p.quantity})
        </option>`;
    });

    document.getElementById("stockInProduct").innerHTML = options;
    document.getElementById("stockOutProduct").innerHTML = options;
}

loadProducts();

async function stockIn() {

    const product_id = document.getElementById("stockInProduct").value;
    const quantity = document.getElementById("stockInQty").value;
    const description = document.getElementById("stockInDesc").value;

    if (!product_id || !quantity) {
        alert("Please fill all fields");
        return;
    }

    const res = await fetch("/api/inventory/in", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },
        body: JSON.stringify({
            product_id,
            quantity,
            description
        })
    });

    const data = await res.json();

    alert(data.message);

    location.reload();
}

async function stockOut() {

    const product_id = document.getElementById("stockOutProduct").value;
    const quantity = document.getElementById("stockOutQty").value;
    const description = document.getElementById("stockOutDesc").value;

    if (!product_id || !quantity) {
        alert("Please fill all fields");
        return;
    }

    const res = await fetch("/api/inventory/out", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },
        body: JSON.stringify({
            product_id,
            quantity,
            description
        })
    });

    const data = await res.json();

    alert(data.message);

    location.reload();
}