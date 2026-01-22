/* ============================================
   RESTAURANT WEBSITE - UNIFIED SCRIPT
   Interactive Features & Dynamic Functionality
   ============================================ */

// ============================================
// 1. MOBILE MENU TOGGLE
// ============================================

document.addEventListener('DOMContentLoaded', function () {
  const mobileToggle = document.querySelector('.mobile-toggle');
  const navbarMenu = document.querySelector('.navbar-menu');

  if (mobileToggle) {
    mobileToggle.addEventListener('click', function () {
      navbarMenu.classList.toggle('active');
    });
  }

  // Close menu when a link is clicked
  const navLinks = document.querySelectorAll('.navbar-menu a');
  navLinks.forEach(link => {
    link.addEventListener('click', function () {
      navbarMenu.classList.remove('active');
    });
  });
});

// ============================================
// 2. ACTIVE NAVBAR LINK HIGHLIGHTING
// ============================================

function setActiveNavLink() {
  const currentPage = window.location.pathname.split('/').pop() || 'index.html';
  const navLinks = document.querySelectorAll('.navbar-menu a');

  navLinks.forEach(link => {
    const href = link.getAttribute('href');
    if (href === currentPage || (currentPage === '' && href === 'index.html')) {
      link.classList.add('active');
    } else {
      link.classList.remove('active');
    }
  });
}

// Call on page load
document.addEventListener('DOMContentLoaded', setActiveNavLink);

// ============================================
// 3. SMOOTH SCROLL FOR ANCHOR LINKS
// ============================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    const href = this.getAttribute('href');
    if (href !== '#') {
      e.preventDefault();
      const target = document.querySelector(href);
      if (target) {
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    }
  });
});

// 4. FORM SUBMISSION HANDLER
// Removed - Interfered with Django form submissions


// ============================================
// 5. SCROLL ANIMATIONS
// ============================================

function observeElements() {
  const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
  };

  const observer = new IntersectionObserver(function (entries) {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  // Observe all cards and menu items
  const elements = document.querySelectorAll('.card, .menu-item');
  elements.forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(el);
  });
}

document.addEventListener('DOMContentLoaded', observeElements);

// ============================================
// 6. QUANTITY SELECTOR FOR RESERVATIONS
// ============================================

function setupQuantitySelectors() {
  const decrementBtns = document.querySelectorAll('.quantity-decrement');
  const incrementBtns = document.querySelectorAll('.quantity-increment');

  decrementBtns.forEach(btn => {
    btn.addEventListener('click', function () {
      const input = this.nextElementSibling;
      if (input && parseInt(input.value) > 1) {
        input.value = parseInt(input.value) - 1;
      }
    });
  });

  incrementBtns.forEach(btn => {
    btn.addEventListener('click', function () {
      const input = this.previousElementSibling;
      if (input && parseInt(input.value) < 20) {
        input.value = parseInt(input.value) + 1;
      }
    });
  });
}

document.addEventListener('DOMContentLoaded', setupQuantitySelectors);

// ============================================
// 7. ANIMATION KEYFRAMES (via CSS)
// ============================================

const style = document.createElement('style');
style.textContent = `
  @keyframes slideIn {
    from {
      opacity: 0;
      transform: translateX(-20px);
    }
    to {
      opacity: 1;
      transform: translateX(0);
    }
  }

  @keyframes fadeIn {
    from {
      opacity: 0;
    }
    to {
      opacity: 1;
    }
  }
`;
document.head.appendChild(style);

// ============================================
// 8. UTILITY FUNCTIONS
// ============================================

// Format price with currency
function formatPrice(price) {
  return new Intl.NumberFormat('ar-SA', {
    style: 'currency',
    currency: 'SAR'
  }).format(price);
}

// Get current time and display if restaurant is open
function checkRestaurantStatus() {
  const now = new Date();
  const hours = now.getHours();

  // Assuming restaurant is open from 11 AM to 11 PM
  const isOpen = hours >= 11 && hours < 23;

  const statusElement = document.querySelector('.restaurant-status');
  if (statusElement) {
    statusElement.textContent = isOpen ? '🟢 مفتوح الآن' : '🔴 مغلق حالياً';
    statusElement.style.color = isOpen ? '#90ee90' : '#ff6b6b';
  }
}

document.addEventListener('DOMContentLoaded', checkRestaurantStatus);

// ============================================
// 9. LAZY LOADING IMAGES
// ============================================

function setupLazyLoading() {
  if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const img = entry.target;
          img.src = img.dataset.src;
          img.classList.add('loaded');
          observer.unobserve(img);
        }
      });
    });

    document.querySelectorAll('img[data-src]').forEach(img => {
      imageObserver.observe(img);
    });
  }
}

document.addEventListener('DOMContentLoaded', setupLazyLoading);

// ============================================
// 10. CONSOLE LOG FOR DEBUGGING
// ============================================

console.log('Restaurant Website Script Loaded Successfully');
