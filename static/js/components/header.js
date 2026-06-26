document.addEventListener('DOMContentLoaded', () => {
    const header = document.getElementById('mainHeader');
    const menuToggle = document.getElementById('menuToggle');
    const headerNav = document.getElementById('headerNav');

    // 1. Изменение хедера при скролле
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    });

    // 2. Логика мобильного бургер-меню
    if (menuToggle && headerNav) {
        menuToggle.addEventListener('click', () => {
            menuToggle.classList.toggle('open');
            headerNav.classList.toggle('open');
            
            // Блокируем прокрутку основного сайта, когда меню открыто
            if (headerNav.classList.contains('open')) {
                document.body.style.overflow = 'hidden';
            } else {
                document.body.style.overflow = '';
            }
        });
    }
});