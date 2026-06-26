from pathlib import Path

from django.conf import settings
from django.core.files.images import ImageFile
from wagtail.images.models import Image

from home.models import HomePage

ABOUT_IMAGE_TITLE = "About — фото студії"
ABOUT_IMAGE_FILENAME = "hero.jpg"
SEED_IMAGES_DIR = Path(settings.MEDIA_ROOT) / "seed_images"
ABOUT_IMAGE_PATH = SEED_IMAGES_DIR / ABOUT_IMAGE_FILENAME

ABOUT_DATA = {
    "title": "Обо мне",
    "text": (
        "<p>Я — Наталья Тарасенка, nail-мастер с более чем 4-летним опытом. "
        "Работаю в премиальном сегменте: без спешки, с вниманием к анатомии ногтя "
        "и эстетике каждой детали.</p>"
        "<p>В студии — сертифицированные материалы, стерильные инструменты "
        "и спокойная атмосфера. Каждый визит — это индивидуальный уход, "
        "а не конвейер.</p>"
    ),
    "image_text": "Премиальный маникюр в атмосфере спокойствия и заботы о каждой детали.",
}


def _get_or_create_about_image() -> Image | None:
    existing = Image.objects.filter(title=ABOUT_IMAGE_TITLE).first()
    if existing:
        return existing

    if not ABOUT_IMAGE_PATH.is_file():
        print(
            f"Seed about: файл не знайдено — {ABOUT_IMAGE_PATH}. "
            f"Покладіть зображення в media/seed_images/{ABOUT_IMAGE_FILENAME}."
        )
        return None

    with ABOUT_IMAGE_PATH.open("rb") as image_file:
        wagtail_image = Image(title=ABOUT_IMAGE_TITLE)
        wagtail_image.file.save(ABOUT_IMAGE_FILENAME, ImageFile(image_file), save=True)
        return wagtail_image


def seed_about() -> bool:
    """
    Заповнює блок about на головній сторінці, якщо він ще порожній.
    Повертає True, якщо дані були додані.
    """
    homepage = HomePage.objects.filter(slug="home").first()
    if homepage is None:
        print("Seed about: HomePage не знайдено, пропуск.")
        return False

    if homepage.about:
        print("Seed about: блок about вже заповнений, пропуск.")
        return False

    about_image = _get_or_create_about_image()
    if about_image is None:
        return False

    homepage.about = [
        (
            "about",
            {
                **ABOUT_DATA,
                "image": about_image,
            },
        )
    ]
    homepage.save_revision().publish()
    print("Seed about: блок about успішно заповнено.")
    return True
