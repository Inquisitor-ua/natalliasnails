document.addEventListener('DOMContentLoaded', () => {
    const toggles = document.querySelectorAll('.service-card-toggle');
    
    toggles.forEach(toggle => {
        toggle.addEventListener('click', () => {
            const targetId = toggle.getAttribute('data-target');
            const description = document.getElementById(targetId);
            const textSpan = toggle.querySelector('.toggle-text');
            
            toggle.classList.toggle('active');
            description.classList.toggle('open');
            
            if (description.classList.contains('open')) {
                textSpan.textContent = 'Свернуть';
            } else {
                textSpan.textContent = 'Подробнее';
            }
        });
    });
});