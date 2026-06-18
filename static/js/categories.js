const token = localStorage.getItem("token");

let editCategoryId = null;

async function loadCategories() {

    const res = await fetch("/api/categories", {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await res.json();

    let rows = "";
    let options = `<option value="">Select Category</option>`;

    data.forEach(c => {

        // TABLE ROWS
        rows += `
        <tr>
            <td>${c.name}</td>
            <td>

                <button class="btn btn-warning btn-sm"
                    onclick="editCategory(${c.id}, '${c.name}')">
                    Edit
                </button>

                <button class="btn btn-danger btn-sm"
                    onclick="deleteCategory(${c.id})">
                    Delete
                </button>

            </td>
        </tr>
        `;

        // DROPDOWN
        options += `<option value="${c.id}">${c.name}</option>`;
    });

    document.getElementById("categoryTable").innerHTML = rows;

    // update product modal dropdown if exists
    const select = document.getElementById("category_id");
    if (select) {
        select.innerHTML = options;
    }
}

loadCategories();
async function addCategory() {

    const name = document.getElementById("categoryName").value;

    if (!name) return alert("Category name required");

    const url = editCategoryId ? `/api/categories/${editCategoryId}` : "/api/categories";
    const method = editCategoryId ? "PUT" : "POST";

    await fetch(url, {
        method: method,
        headers: {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + token
        },
        body: JSON.stringify({ name })
    });

    document.getElementById("categoryName").value = "";
    editCategoryId = null;

    loadCategories();
}
function editCategory(id, name) {

    editCategoryId = id;

    document.getElementById("categoryName").value = name;

    // change button text dynamically
    document.querySelector("button.btn.btn-primary").innerText = "Update Category";
}
async function deleteCategory(id) {

    if (!confirm("Are you sure you want to delete this category?")) return;

    await fetch(`/api/categories/${id}`, {
        method: "DELETE",
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    loadCategories();
}