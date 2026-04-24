const loginForm = document.getElementById('login-form');
const errorMessage = document.getElementById('error-message');

loginForm.addEventListener('submit', (event) => {
  event.preventDefault(); // Prevent default form submission

  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;

  // Simulate a login attempt (replace with actual login logic)
  if (username === 'admin' && password === 'password123') {
    // Login successful (redirect to main page or handle login logic)
    window.location.href = 'main.html';
  } else {
    errorMessage.textContent = 'Invalid username or password';
    errorMessage.style.display = 'block';
  }
});
