// GLOBAL VARIABLE (VERY IMPORTANT)
var captchaCode = "";

function generateCaptcha() {
  var canvas = document.getElementById("captcha");

  if (!canvas) {
    console.error("Canvas not found");
    return;
  }

  var ctx = canvas.getContext("2d");

  ctx.clearRect(0, 0, canvas.width, canvas.height);

  captchaCode = Math.random()
    .toString(36)
    .substring(2, 7)
    .toUpperCase();

  ctx.font = "24px Arial";
  ctx.fillStyle = "#0d6efd";
  ctx.fillText(captchaCode, 20, 30);
}

// ✅ FORCE CAPTCHA ON FIRST LOAD
window.onload = function () {
  generateCaptcha();
};