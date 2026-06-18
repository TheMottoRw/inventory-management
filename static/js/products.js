const token = localStorage.getItem("token");

if (!token) {
    window.location.href = "/";
}

async function loadProducts() {

    const res = await fetch("/api/products", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await res.json();

    let rows = "";
    let color = "";


    data.forEach(p => {
        if (p.quantity <= p.minimum_stock) {
            color = "table-danger";
        }
        rows += `
<tr class="${color}">
    <td>${p.code}</td>
    <td>${p.name}</td>
    <td>${p.quantity}</td>
    <td>${p.minimum_stock}</td>
    <td>${p.unit}</td>
    <td>${p.location}</td>
    <td>
        <button class="btn btn-warning btn-sm" onclick='editProduct(${JSON.stringify(p)})'>Edit</button>
        <button class="btn btn-danger btn-sm" onclick="deleteProduct(${p.id})">Delete</button>
    </td>
</tr>
`;
    });

    document.getElementById("productTable").innerHTML = rows;
}

loadProducts();

async function saveProduct() {

    const id = document.getElementById("productId").value;

    const payload = {
        code: document.getElementById("code").value,
        name: document.getElementById("name").value,
        quantity: document.getElementById("quantity").value,
        minimum_stock: document.getElementById("minimum_stock").value,
        unit: document.getElementById("unit").value,
        location: document.getElementById("location").value
    };

    let url = "/api/products";
    let method = "POST";

    if (id) {
        url = `/api/products/${id}`;
        method = "PUT";
    }

    await fetch(url, {
        method: method,
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },
        body: JSON.stringify(payload)
    });

    location.reload();
}

function editProduct(p) {

    document.getElementById("productId").value = p.id;
    document.getElementById("code").value = p.code;
    document.getElementById("name").value = p.name;
    document.getElementById("quantity").value = p.quantity;
    document.getElementById("minimum_stock").value = p.minimum_stock;
    document.getElementById("unit").value = p.unit;
    document.getElementById("location").value = p.location;

    document.getElementById("modalTitle").innerText = "Edit Product";

    new bootstrap.Modal(document.getElementById('productModal')).show();
}

async function deleteProduct(id) {

    if (!confirm("Are you sure you want to delete this product?")) return;

    await fetch(`/api/products/${id}`, {
        method: "DELETE",
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    loadProducts();
}
async function loadCategoriesForModal() {

    const res = await fetch("/api/categories", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await res.json();

    let options = `<option value="">Select Category</option>`;

    data.forEach(c => {
        options += `<option value="${c.id}">${c.name}</option>`;
    });

    document.getElementById("category_id").innerHTML = options;
}

// call it when page loads
loadCategoriesForModal();