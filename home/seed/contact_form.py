from home.snippets import ContactForm


CONTACT_FORM_DATA = {
    "title": "Запись на сеанс",
    "description": (
        "Оставьте заявку, и я свяжусь с вами для подтверждения удобного времени. "
        "В студии — комфортная атмосфера и внимательный уход за каждой клиенткой."
    ),
    "thank_you_text": "Спасибо! Ваша заявка принята.",
    "button": "Отправить запрос",
    "name_label": "Ваше имя",
    "name_placeholder": "Имя",
    "name_required": True,
    "phone_label": "Номер телефона",
    "phone_placeholder": "Телефон",
    "phone_required": True,
    "service_label": "Выберите услугу",
    "service_required": True,
}


def seed_contact_form() -> bool:
    """Создаёт настройку контактной формы, если она ещё не задана."""
    if ContactForm.objects.exists():
        print("Seed contact form: контактная форма уже существует, пропуск.")
        return False

    ContactForm.objects.create(**CONTACT_FORM_DATA)
    print("Seed contact form: настройка контактной формы создана.")
    return True
