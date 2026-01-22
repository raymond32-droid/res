document.addEventListener('DOMContentLoaded', () => {
    const mobileToggle = document.querySelector('.mobile-toggle');
    const navbarMenu = document.querySelector('.navbar-menu');

    if (mobileToggle && navbarMenu) {
        mobileToggle.addEventListener('click', () => {
            navbarMenu.classList.toggle('active');
        });
    }

    // Auto-hide messages after 5 seconds
    const msgElements = document.querySelectorAll('.card p'); // Use specific selector for our message block
    if (msgElements.length > 0) {
        setTimeout(() => {
            msgElements.forEach(msg => {
                const container = msg.closest('.container');
                if (container) {
                    container.style.transition = 'opacity 0.5s ease';
                    container.style.opacity = '0';
                    setTimeout(() => container.remove(), 500);
                }
            });
        }, 5000);
    }
});
