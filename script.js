/**
 * HE-BREWS COFFEE CO. - GLOBAL LOGIC
 */

// 1. Initialize Lucide Icons
lucide.createIcons();

// 2. Mobile Menu Toggle
const menuBtn = document.getElementById('mobile-menu-btn');
const mobileMenu = document.getElementById('mobile-menu');
const menuIcon = document.getElementById('menu-icon');

if (menuBtn && mobileMenu) {
    menuBtn.addEventListener('click', () => {
        const isHidden = mobileMenu.classList.toggle('hidden');
        // Change icon based on state
        menuIcon.setAttribute('data-lucide', isHidden ? 'menu' : 'x');
        lucide.createIcons(); // Re-render the icon
    });
}

// 3. Navbar Styling on Scroll
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
        navbar.classList.add('py-2', 'shadow-xl', 'bg-white');
        navbar.classList.remove('py-4', 'bg-cream/95');
    } else {
        navbar.classList.remove('py-2', 'shadow-xl', 'bg-white');
        navbar.classList.add('py-4', 'bg-cream/95');
    }
});

// 4. Scroll Reveal Animation (Intersection Observer)
const revealOptions = {
    threshold: 0.1,
    rootMargin: "0px 0px -50px 0px"
};

const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('reveal-active');
            // Stop observing once animation has run
            revealObserver.unobserve(entry.target);
        }
    });
}, revealOptions);

// Select all elements with the 'reveal' class
document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));

// 5. Menu Filtering (For menu.html)
const filterBtns = document.querySelectorAll('.filter-btn');
const menuItems = document.querySelectorAll('.menu-item');

if (filterBtns.length > 0) {
    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            // UI Update: Active Button
            filterBtns.forEach(b => {
                b.classList.remove('bg-coffee', 'text-white');
                b.classList.add('bg-cream', 'text-coffee-dark');
            });
            btn.classList.add('bg-coffee', 'text-white');
            btn.classList.remove('bg-cream', 'text-coffee-dark');

            const filter = btn.dataset.filter;

            menuItems.forEach(item => {
                item.style.transition = "opacity 0.3s ease, transform 0.3s ease";
                if (filter === 'all' || item.dataset.category === filter) {
                    item.classList.remove('hidden');
                    setTimeout(() => {
                        item.style.opacity = '1';
                        item.style.transform = 'scale(1)';
                    }, 10);
                } else {
                    item.style.opacity = '0';
                    item.style.transform = 'scale(0.95)';
                    setTimeout(() => item.classList.add('hidden'), 300);
                }
            });
        });
    });
}