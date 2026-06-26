from decimal import Decimal

from home.models import HomePage
from home.snippets import ServiceSubItem, Services

PRICES_DATA = {
    "title": "Услуги и цены",
    "currency": "€",
}

SERVICES_DATA = [
    {
        "title": "Классический маникюр",
        "description": "Аккуратная обработка ногтей и кутикулы без покрытия.",
        "price": Decimal("35.00"),
        "sub_items": [
            "Обработка кутикулы",
            "Придание формы",
            "Полировка ногтевой пластины",
        ],
    },
    {
        "title": "Маникюр + гель-лак",
        "description": "Полный уход с долговременным покрытием премиальных брендов.",
        "price": Decimal("55.00"),
        "sub_items": [
            "Классический маникюр",
            "База и топ",
            "Покрытие на выбор",
        ],
    },
    {
        "title": "Снятие покрытия",
        "description": "Бережное снятие гель-лака или акрила без повреждения ногтя.",
        "price": Decimal("15.00"),
        "sub_items": [
            "Безопасное снятие",
            "Полировка",
        ],
    },
    {
        "title": "Дизайн ногтей",
        "description": "Индивидуальный дизайн: от минимализма до сложного nail-art.",
        "price": Decimal("10.00"),
        "sub_items": [
            "Френч, омбре, стразы",
            "Цена за 1 ноготь",
        ],
    },
    {
        "title": "SPA-уход для рук",
        "description": "Глубокое увлажнение и восстановление кожи рук.",
        "price": Decimal("25.00"),
        "sub_items": [
            "Скраб",
            "Маска",
            "Массаж",
        ],
    },
]


def seed_services() -> bool:
    """
    Створює початкові послуги, якщо таблиця ще порожня.
    Повертає True, якщо дані були додані.
    """
    if Services.objects.exists():
        print("Seed prices: послуги вже існують, пропуск.")
        return False

    for service_data in SERVICES_DATA:
        sub_items = service_data["sub_items"]
        service = Services.objects.create(
            title=service_data["title"],
            description=service_data["description"],
            price=service_data["price"],
        )
        for text in sub_items:
            ServiceSubItem.objects.create(point=service, text=text)

    print(f"Seed prices: створено {len(SERVICES_DATA)} послуг.")
    return True


def seed_prices() -> bool:
    """
    Заповнює блок prices на головній сторінці, якщо він ще порожній.
    Повертає True, якщо дані були додані.
    """
    homepage = HomePage.objects.filter(slug="home").first()
    if homepage is None:
        print("Seed prices: HomePage не знайдено, пропуск.")
        return False

    if homepage.prices:
        print("Seed prices: блок prices вже заповнений, пропуск.")
        return False

    homepage.prices = [
        (
            "prices",
            PRICES_DATA,
        )
    ]
    homepage.save_revision().publish()
    print("Seed prices: блок prices успішно заповнено.")
    return True
