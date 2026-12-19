// Mobile Nav Toggle
document.addEventListener('DOMContentLoaded', function() {
    const navToggle = document.getElementById('navToggle');
    const navMenu = document.getElementById('navMenu');
    
    if (navToggle && navMenu) {
        navToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
            navToggle.classList.toggle('active');
        });
        
        // Close menu on link click
        navMenu.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', () => {
                navMenu.classList.remove('active');
                navToggle.classList.remove('active');
            });
        });
    }
    
    // Auto-dismiss alerts after 5 seconds
    document.querySelectorAll('.alert').forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateX(100%)';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
    
    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });
    
    // Quantity input validation
    document.querySelectorAll('.cart-item-quantity form').forEach(form => {
        const minusBtn = form.querySelector('button[value*="-"]');
        const plusBtn = form.querySelector('button[value*="+"]');
        const span = form.querySelector('span');
        
        if (minusBtn && plusBtn && span) {
            minusBtn.addEventListener('click', function(e) {
                let qty = parseInt(span.textContent);
                if (qty <= 1) {
                    e.preventDefault();
                }
            });
            
            plusBtn.addEventListener('click', function(e) {
                let qty = parseInt(span.textContent);
                let stock = parseInt(this.getAttribute('data-stock') || '999');
                if (qty >= stock) {
                    e.preventDefault();
                }
            });
        }
    });
    
    // Add to cart animation
    document.querySelectorAll('.btn-accent').forEach(btn => {
        btn.addEventListener('click', function(e) {
            if (this.classList.contains('btn-block') || this.closest('.product-overlay')) {
                // Don't animate for these as they navigate away
                return;
            }
            
            const cartBadge = document.getElementById('cartCount');
            if (cartBadge) {
                let count = parseInt(cartBadge.textContent) || 0;
                cartBadge.textContent = count + 1;
                cartBadge.style.transform = 'scale(1.5)';
                setTimeout(() => {
                    cartBadge.style.transform = 'scale(1)';
                }, 200);
            }
        });
    });
});

// Fix for nav toggle animation
document.addEventListener('click', function(e) {
    const navToggle = document.getElementById('navToggle');
    if (navToggle && navToggle.classList.contains('active') && !e.target.closest('.navbar')) {
        document.getElementById('navMenu').classList.remove('active');
        navToggle.classList.remove('active');
    }
});

// Add loading lazy images
document.addEventListener('DOMContentLoaded', function() {
    if ('loading' in HTMLImageElement.prototype) {
        const images = document.querySelectorAll('img[loading="lazy"]');
        images.forEach(img => {
            img.src = img.src;
        });
    }
});

// Ensure CSRF token is available for AJAX if needed
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

