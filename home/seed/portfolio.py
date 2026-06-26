from pathlib import Path

from django.conf import settings
from django.core.files.images import ImageFile
from wagtail.images.models import Image

from home.models import HomePage

SEED_IMAGES_DIR = Path(settings.MEDIA_ROOT) / "original_images"
PORTFOLIO_IMAGE_FILES = [
    ("Портфолио — фото 1", "hero_00bSFNV.jpg"),
    ("Портфолио — фото 2", "hero_BMH9KHc.jpg"),
    ("Портфолио — фото 3", "hero_FWtepU7.jpg"),
    ("Портфолио — фото 4", "hero_K6e4Du1.jpg"),
    ("Портфолио — фото 5", "hero_SeV6GHD.jpg"),
    ("Портфолио — фото 6", "hero_SeV6GHD.jpg"),
]
PORTFOLIO_DATA = {
    "title": "Портфолио работ",
}


def _get_or_create_portfolio_image(title: str, filename: str) -> Image | None:
    existing = Image.objects.filter(title=title).first()
    if existing:
        return existing

    image_path = SEED_IMAGES_DIR / filename
    if not image_path.is_file():
        print(
            f"Seed portfolio: файл не найден — {image_path}. "
            f"Покладіть зображення в {image_path.parent}."
        )
        return None

    with image_path.open("rb") as image_file:
        wagtail_image = Image(title=title)
        wagtail_image.file.save(filename, ImageFile(image_file), save=True)
        return wagtail_image


def seed_portfolio() -> bool:
    """Заповнює блок portfolio на головній сторінці, якщо він ще порожній."""
    homepage = HomePage.objects.filter(slug="home").first()
    if homepage is None:
        print("Seed portfolio: HomePage не знайдено, пропуск.")
        return False

    if homepage.portfolio:
        print("Seed portfolio: блок portfolio вже заповнений, пропуск.")
        return False

    gallery_images = []
    for title, filename in PORTFOLIO_IMAGE_FILES:
        image = _get_or_create_portfolio_image(title, filename)
        if image:
            gallery_images.append(image)

    if not gallery_images:
        print("Seed portfolio: не вдалося завантажити жодного зображення, пропуск.")
        return False

    homepage.portfolio = [
        (
            "portfolio",
            {
                "title": PORTFOLIO_DATA["title"],
                "images": gallery_images,
            },
        )
    ]
    homepage.save_revision().publish()
    print(f"Seed portfolio: блок портфоліо успішно заповнено {len(gallery_images)} зображеннями.")
    return True
