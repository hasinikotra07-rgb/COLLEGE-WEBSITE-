const form = document.getElementById("form");
const output = document.getElementById("output");

function load(type) {
  output.innerHTML = "";
  form.innerHTML = "";

  if (type !== "suggestions") {
    form.innerHTML = `
      <input id="name" placeholder="Name">
      <input id="extra" placeholder="Department / PIN">
      <button onclick="add('${type}')">Add</button>
    `;
  }

  fetch(`http://localhost:3000/admin/${type}`)
    .then(res => res.json())
    .then(data => {
      if (data.length === 0) {
        output.innerHTML = "<p>No data found</p>";
        return;
      }

      output.innerHTML = data.map(item => `
        <div class="row">
          ${JSON.stringify(item)}
          ${type !== "suggestions" ? 
            `<button onclick="del('${type}', ${item.id})">Delete</button>` 
            : ""}
        </div>
      `).join("");
    })
    .catch(() => {
      output.innerHTML = "<p>Error loading data</p>";
    });
}

function add(type) {
  let data = { name: document.getElementById("name").value };

  if (type === "faculty") data.department = document.getElementById("extra").value;

  if (type === "students") {
    data.pin = document.getElementById("extra").value;
    data.branch = "CSE";
    data.year = 3;
  }

  if (type === "hod") {
    data.email = "hod@mail.com";
    data.department = document.getElementById("extra").value;
  }

  fetch(`http://localhost:3000/admin/${type}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data)
  }).then(() => load(type));
}

function del(type, id) {
  fetch(`http://localhost:3000/admin/${type}/${id}`, {
    method: "DELETE"
  }).then(() => load(type));
}