function sendFeedback() {
  const facultyName = document.getElementById("faculty").value;
  const checkboxes = document.querySelectorAll(".feedback-options input[type='checkbox']");
  const extra = document.getElementById("extraFeedback").value.trim();
  const pin = localStorage.getItem("studentPIN");

  if (!facultyName) {
    alert("Please select a faculty");
    return;
  }

  let selectedIssues = [];

  checkboxes.forEach(cb => {
    if (cb.checked) {
      selectedIssues.push(cb.value);
    }
  });

  // If no issue checked & no extra comment, prevent empty feedback
  if (selectedIssues.length === 0 && extra === "") {
    alert("Please select at least one issue or write a comment");
    return;
  }

  const feedbackData = {
    student_pin: pin,
    faculty_name: facultyName,
    issues: selectedIssues,
    additional_message: extra
  };

  fetch("http://localhost:3000/student/feedback", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(feedbackData)
  })
  .then(() => {
    alert("Feedback submitted successfully");
  })
  .catch(() => {
    alert("Error sending feedback");
  });

}