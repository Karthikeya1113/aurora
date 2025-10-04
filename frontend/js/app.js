// Main application logic for the dashboard
document.addEventListener('DOMContentLoaded', () => {
    console.log('AURORA Dashboard Loaded');

    const logoutBtn = document.getElementById('logout-btn');

    if (logoutBtn) {
        logoutBtn.addEventListener('click', () => {
            console.log('Logout button clicked');
            // In a real app, you would clear the user's token from localStorage here
            // e.g., localStorage.removeItem('authToken');
            
            // Redirect to the login page
            window.location.href = 'login.html';
        });
    }
});

