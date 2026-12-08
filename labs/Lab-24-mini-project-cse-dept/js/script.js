// script.js: contact form validation and current year in the footer

document.getElementById("year").textContent = new Date().getFullYear();

const form = document.getElementById("contactForm");
const statusText = document.getElementById("formStatus");

form.addEventListener("submit", function (event) {
  event.preventDefault();
  if (!form.checkValidity()) {
    // Shows Bootstrap's red borders and invalid-feedback messages
    form.classList.add("was-validated");
    statusText.textContent = "";
    return;
  }
  statusText.textContent = "Thank you! Your message has been sent.";
  form.classList.remove("was-validated");
  form.reset();
});
