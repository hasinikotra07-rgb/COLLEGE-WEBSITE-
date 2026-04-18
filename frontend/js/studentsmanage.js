const API = "http://127.0.0.1:5000/students";

/* ================= LOAD STUDENTS ================= */
function loadStudents() {
  fetch(API)
    .then(res => res.json())
    .then(data => {
      const tbody = document.getElementById("tableBody");
      tbody.innerHTML = "";

      data.forEach((s, i) => {
        tbody.innerHTML += `
          <tr data-id="${s.id}">
            <td>${i + 1}</td>
            <td class="name">${s.name}</td>
            <td class="pin">${s.pin}</td>
            <td class="branch">${s.branch}</td>
            <td class="year">${s.year}</td>
            <td>
              <button onclick="editRow(this)">Edit</button>
              <button onclick="deleteRow(${s.id})">Delete</button>
            </td>
          </tr>
        `;
      });
    });
}

window.onload = loadStudents;

/* ================= ADD STUDENT ================= */
function addStudent() {
  const tbody = document.getElementById("tableBody");

  tbody.innerHTML += `
    <tr data-id="new">
      <td>*</td>
      <td><input placeholder="Name"></td>
      <td><input placeholder="PIN"></td>
      <td>
        <select>
          <option>CSE</option>
          <option>ECE</option>
          <option>EEE</option>
          <option>CIVIL</option>
          <option>MECH</option>
        </select>
      </td>
      <td>
        <select>
          <option>1st Year</option>
          <option>2nd Year</option>
          <option>3rd Year</option>
        </select>
      </td>
      <td>New</td>
    </tr>
  `;
}

/* ================= EDIT SINGLE ROW ================= */
function editRow(btn) {
  const row = btn.closest("tr");

  const name = row.querySelector(".name").innerText;
  const pin = row.querySelector(".pin").innerText;
  const branch = row.querySelector(".branch").innerText;
  const year = row.querySelector(".year").innerText;

  row.innerHTML = `
    <td>${row.children[0].innerText}</td>
    <td><input value="${name}"></td>
    <td><input value="${pin}"></td>
    <td>
      <select>
        <option ${branch=="CSE"?"selected":""}>CSE</option>
        <option ${branch=="ECE"?"selected":""}>ECE</option>
        <option ${branch=="EEE"?"selected":""}>EEE</option>
        <option ${branch=="CIVIL"?"selected":""}>CIVIL</option>
        <option ${branch=="MECH"?"selected":""}>MECH</option>
      </select>
    </td>
    <td>
      <select>
        <option ${year=="1st Year"?"selected":""}>1st Year</option>
        <option ${year=="2nd Year"?"selected":""}>2nd Year</option>
        <option ${year=="3rd Year"?"selected":""}>3rd Year</option>
      </select>
    </td>
    <td>Editing</td>
  `;
}

/* ================= MODIFY ALL ================= */
function enableModifyAll() {
  document.querySelectorAll("#tableBody tr").forEach(row => {
    if (row.dataset.id !== "new") {
      const btn = row.querySelector("button");
      if (btn) editRow(btn);
    }
  });
}

/* ================= SAVE ALL ================= */
function saveAll() {
  document.querySelectorAll("#tableBody tr").forEach(row => {
    const id = row.dataset.id;
    const inputs = row.querySelectorAll("input, select");

    if (inputs.length === 0) return;

    const data = {
      name: inputs[0].value,
      pin: inputs[1].value,
      branch: inputs[2].value,
      year: inputs[3].value
    };

    if (id === "new") {
      fetch(API, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
      });
    } else {
      fetch(`${API}/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data)
      });
    }
  });

  setTimeout(loadStudents, 500);
}

/* ================= DELETE ================= */
function deleteRow(id) {
  fetch(`${API}/${id}`, { method: "DELETE" })
    .then(loadStudents);
}

function deleteAll() {
  fetch(API, { method: "DELETE" })
    .then(loadStudents);
}