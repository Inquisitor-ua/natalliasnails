document.addEventListener('DOMContentLoaded', () => {
  // Проверяем: экран > 1024px И устройство поддерживает hover (компьютеры с мышью)
  const isDesktop = window.matchMedia('(min-width: 1025px) and (hover: hover)').matches;
  if (!isDesktop) return; // На телефонах и планшетах скрипт просто завершает работу

  const container = document.querySelector('.hero-image-side');
  if (!container) return;

  const img = container.querySelector('img');
  if (!img) return;

  const LIFT_Z = 18;   
  const PRESS_Z = 10;  
  const MAX_TILT = 8;  
  let rafId = null;

  const updateCard = (e) => {
    const rect = container.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    const rotateX = (0.5 - y / rect.height) * MAX_TILT;
    const rotateY = (x / rect.width - 0.5) * MAX_TILT;

    img.style.transform = `rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateZ(${PRESS_Z}px)`;
  };

  container.addEventListener('mouseenter', (e) => {
    img.style.transition = 'transform 0.15s ease-out, box-shadow 0.25s ease';
    img.classList.add('hover-effect');
    updateCard(e);
  });

  container.addEventListener('mousemove', (e) => {
    cancelAnimationFrame(rafId);
    rafId = requestAnimationFrame(() => updateCard(e));
  });

  container.addEventListener('mouseleave', () => {
    cancelAnimationFrame(rafId);
    img.style.transition = 'transform 0.4s cubic-bezier(0.25, 1, 0.5, 1), box-shadow 0.3s ease';
    img.style.transform = `rotateX(0deg) rotateY(0deg) translateZ(${LIFT_Z}px)`;
    img.classList.remove('hover-effect');
  });
});