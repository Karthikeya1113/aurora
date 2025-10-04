document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('login-form');
    const errorMessage = document.getElementById('error-message');

    if (loginForm) {
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault(); // Prevent the default form submission
            console.log('Login form submitted');
            
            // For now, we'll simulate a successful login and redirect
            // In a later step, we will add the real API call here.
            
            // Hide error message if it was visible
            errorMessage.classList.add('hidden');

            // Simulate a successful login after a short delay
            setTimeout(() => {
                window.location.href = 'dashboard.html';
            }, 1000);
        });
    }
});

