let editingAll = false;
let currentType = ""; // faculty or hod

function loadData(type) {
    currentType = type;

    fetch("http://127.0.0.1:5000/" + type)
    .then(res => res.json())
    .then(data => {

        const tbody = document.getElementById("tableBody");
        tbody.innerHTML = "";

        data.forEach(item => {

            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${item.id}</td>
                <td contenteditable="false">${item.name}</td>
                <td contenteditable="false">${item.department}</td>
                <td>
                    <button onclick="editRow(this,${item.id})">Edit</button>
                    <button onclick="deleteRow(${item.id})">Delete</button>
                </td>
            `;

            tbody.appendChild(row);

        });

    });

}

function addItem() {

    const name = prompt("Enter Name");
    const department = prompt("Enter Department");
    if (!name || !department) {
        alert("Name and Department are required!");
        return;
    }

    fetch("http://127.0.0.1:5000/" + currentType, {

        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            name: name,
            department: department
        })

    })
    .then(res => res.json())
    .then((data) => {console.log(data); loadData(currentType);})
    .catch(err => console.error("Error:", err));

}

function deleteRow(id) {

    fetch("http://127.0.0.1:5000/" + currentType + "/" + id, {
        method: "DELETE"
    })
    .then(() => loadData(currentType));

}

function editRow(btn,id) {

    const row = btn.parentElement.parentElement;

    row.cells[1].contentEditable = true;
    row.cells[2].contentEditable = true;

    btn.innerText = "Save";

    btn.onclick = function () {

        const name = row.cells[1].innerText;
        const department = row.cells[2].innerText;

        fetch("http://127.0.0.1:5000/" + currentType + "/" + id, {

            method: "PUT",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                name: name,
                department: department
            })

        })
        .then(() => loadData(currentType));

    }

}

function deleteAll() {

    if (!confirm("Delete all records?")) return;

    fetch("http://127.0.0.1:5000/" + currentType, {
        method: "DELETE"
    })
    .then(() => loadData(currentType));

}

function modifyAll() {

    editingAll = true;

    const rows = document.querySelectorAll("#tableBody tr");

    rows.forEach(row => {

        let nameCell = row.cells[1];
        let deptCell = row.cells[2];
        nameCell.contentEditable = true;
        deptCell.contentEditable = true;
        nameCell.style.backgroundColor = "#f0f0f0";
        deptCell.style.backgroundColor = "#f0f0f0";

    });

}

function saveAll() {



    const rows = document.querySelectorAll("#tableBody tr");

    rows.forEach(row => {

        const id = row.cells[0].innerText;
        const name = row.cells[1].innerText;
        const department = row.cells[2].innerText;

        fetch("http://127.0.0.1:5000/" + currentType + "/" + id, {

            method: "PUT",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                name: name,
                department: department,
                password: password
            })

        })
        .then(res => res.json())
        .then(data => console.log(data));

        row.cells[1].contentEditable = false;
        row.cells[2].contentEditable = false;

    });
    alert("All changes saved!");
    setTimeout(() => {loadData(currentType)}, 500);

    
}

document.addEventListener("keydown", function(e) {

    const cell = document.activeElement;

    if (cell.tagName !== "TD") return;

    const row = cell.parentElement;
    const table = row.parentElement;

    const rowIndex = row.rowIndex - 1;
    const colIndex = cell.cellIndex;

    if (e.key === "ArrowRight") {

        row.cells[colIndex + 1]?.focus();

    }

    if (e.key === "ArrowLeft") {

        row.cells[colIndex - 1]?.focus();

    }

    if (e.key === "ArrowDown") {

        table.rows[rowIndex + 1]?.cells[colIndex]?.focus();

    }

    if (e.key === "ArrowUp") {

        table.rows[rowIndex - 1]?.cells[colIndex]?.focus();

    }

});