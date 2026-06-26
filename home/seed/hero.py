from pathlib import Path

from django.conf import settings
from django.core.files.images import ImageFile
from wagtail.images.models import Image

from home.models import HomePage

HERO_IMAGE_TITLE = "Hero — фото мастера"
HERO_IMAGE_FILENAME = "Natalia Tarasenka.jpg"
SEED_IMAGES_DIR = Path(settings.MEDIA_ROOT) / "seed_images"
HERO_IMAGE_PATH = SEED_IMAGES_DIR / HERO_IMAGE_FILENAME

HERO_DATA = {
    "entitle": "nail master",
    "name_surname": "Наталья Тарасенка",
    "description": (
        "Премиальный маникюр в атмосфере спокойствия. "
        "Индивидуальный подход, сертифицированные материалы и безупречное внимание к деталям."
    ),
    "button": "Записаться на прием",
}


def _get_or_create_hero_image() -> Image | None:
    existing = Image.objects.filter(title=HERO_IMAGE_TITLE).first()
    if existing:
        return existing

    if not HERO_IMAGE_PATH.is_file():
        print(
            f"Seed hero: файл не знайдено — {HERO_IMAGE_PATH}. "
            f"Покладіть зображення в media/seed_images/{HERO_IMAGE_FILENAME}."
        )
        return None

    with HERO_IMAGE_PATH.open("rb") as image_file:
        wagtail_image = Image(title=HERO_IMAGE_TITLE)
        wagtail_image.file.save(HERO_IMAGE_FILENAME, ImageFile(image_file), save=True)
        return wagtail_image


def seed_hero() -> bool:
    """
    Заповнює блок hero на головній сторінці, якщо він ще порожній.
    Повертає True, якщо дані були додані.
    """
    homepage = HomePage.objects.filter(slug="home").first()
    if homepage is None:
        print("Seed hero: HomePage не знайдено, пропуск.")
        return False

    if homepage.hero:
        print("Seed hero: блок hero вже заповнений, пропуск.")
        return False

    hero_image = _get_or_create_hero_image()
    if hero_image is None:
        return False

    homepage.hero = [
        (
            "hero",
            {
                **HERO_DATA,
                "image": hero_image,
            },
        )
    ]
    homepage.save_revision().publish()
    print("Seed hero: блок hero успішно заповнено.")
    return True
