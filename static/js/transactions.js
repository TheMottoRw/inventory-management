const token = localStorage.getItem("token");

if (!token) {
    window.location.href = "/";
}

async function loadTransactions() {

    const type = document.getElementById("filterType").value;

    let url = "/api/transactions";

    if (type) {
        url += "?type=" + type;
    }

    const res = await fetch(url, {
        headers: {
            "Authorization": "Bearer " + token
        }
    });

    const data = await res.json();

    let rows = "";

    data.forEach(t => {

        let badge = "";

        if (t.type === "IN") {
            badge = `<span class="badge bg-success">IN</span>`;
        } else if (t.type === "OUT") {
            badge = `<span class="badge bg-danger">OUT</span>`;
        } else {
            badge = `<span class="badge bg-warning text-dark">ADJ</span>`;
        }

        rows += `
        <tr>
            <td>${t.date}</td>
            <td>${t.product}</td>
            <td>${t.user}</td>
            <td>${badge}</td>
            <td>${t.quantity}</td>
            <td>${t.description || ""}</td>
        </tr>
        `;
    });

    document.getElementById("txTable").innerHTML = rows;
}

loadTransactions();

function getTypeFilter() {
    const type = document.getElementById("filterType").value;
    return type ? `?type=${type}` : "";
}
function exportExcel() {
    const type = getTypeFilter();

    window.open(
        `/api/transactions/export/excel${type}`,
        "_blank"
    );
}
function exportPDF() {
    const type = getTypeFilter();

    window.open(
        `/api/transactions/export/pdf${type}`,
        "_blank"
    );
}