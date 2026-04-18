function goFaculty() {
  window.location.href = "faculty.html";
}

function goStudents() {
  window.location.href = "students.html";
}

function goHOD() {
  window.location.href = "hod.html";
}

function goSuggestions() {
  window.location.href = "suggestions.html";
}

function loadPage(page) {
  document.getElementById("contentFrame").src = page;
}