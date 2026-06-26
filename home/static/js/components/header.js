document.addEventListener('DOMContentLoaded', () => {
    const header = document.getElementById('mainHeader');
    const menuToggle = document.getElementById('menuToggle');
    const headerNav = document.getElementById('headerNav');
    
    // Новые элементы для языкового селектора
    const langToggle = document.getElementById('langToggle');
    const langDropdown = document.getElementById('langDropdown');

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

    // 3. Логика языкового дропдауна
    if (langToggle && langDropdown) {
        // Клик по кнопке переключателя языков
        langToggle.addEventListener('click', (e) => {
            e.stopPropagation(); // Предотвращаем срабатывание клика по документу
            const isExpanded = langToggle.getAttribute('aria-expanded') === 'true';
            
            langDropdown.classList.toggle('show');
            langToggle.setAttribute('aria-expanded', !isExpanded);
        });

        // Закрытие дропдауна при клике в любую пустую область экрана
        document.addEventListener('click', (e) => {
            if (!langToggle.contains(e.target) && !langDropdown.contains(e.target)) {
                langDropdown.classList.remove('show');
                langToggle.setAttribute('aria-expanded', 'false');
            }
        });

        // Закрытие по кнопке Escape для удобства пользователей
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                langDropdown.classList.remove('show');
                langToggle.setAttribute('aria-expanded', 'false');
            }
        });
    }
});