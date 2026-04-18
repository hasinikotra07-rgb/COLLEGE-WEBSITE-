function loginStudent() {
  const pin = document.getElementById("pin").value;
  const captchaInput = document.getElementById("captchaInput").value;

  // Validate inputs
  if (!pin || !captchaInput) {
    alert("Please enter both PIN and CAPTCHA");
    return;
  }

  // Validate CAPTCHA (assuming captchaCode is stored in captcha.js)
  if (captchaInput !== captchaCode) {
    alert("Invalid CAPTCHA. Please try again.");
    generateCaptcha();
    return;
  }

  // If validation passes, redirect to dashboard
  window.location.href = "student-dashboard.html"; // or your dashboard URL
}
 

function giveFeedback() {
  alert("Feedback page will open");
}

function giveSuggestion() {
  alert("Suggestion page will open");
}