// Функция для получения значения куки по имени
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

document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('djangoForm');
    const statusOverlay = document.getElementById('formStatus');

    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();

            const formData = new FormData(this);
            const csrftoken = getCookie('csrftoken'); // Получаем токен

            fetch(this.action, {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                    'X-CSRFToken': csrftoken // Передаем токен в заголовке
                }
            })
            .then(response => {
                // Проверяем, что сервер вообще вернул JSON, а не 403/500 ошибку в виде HTML
                if (!response.ok && response.status !== 400) {
                    throw new Error(`Сервер ответил с кодом ${response.status}`);
                }
                return response.json();
            })
            .then(data => {
                if (data.status === 'success') {
                    form.reset();
                    alert(data.message || "Запрос успешно отправлен!");
                } else if (data.status === 'error') {
                    const errorMessages = [];
                    if (data.errors) {
                        for (const [field, errors] of Object.entries(data.errors)) {
                            const errorList = Array.isArray(errors) ? errors.join(', ') : errors;
                            errorMessages.push(`${field}: ${errorList}`);
                        }
                        alert("Ошибки в форме:\n" + errorMessages.join("\n"));
                    } else {
                        alert(data.message || "Произошла ошибка при отправке формы.");
                    }
                }
            })
            .catch(error => {
                console.error('Ошибка:', error);
                alert("Ошибка соединения с сервером или критическая ошибка на стороне бэкенда.");
            });
        });
    }
});