from django.core.management.base import BaseCommand

from home.seed.about import seed_about
from home.seed.contact_form import seed_contact_form
from home.seed.hero import seed_hero
from home.seed.portfolio import seed_portfolio
from home.seed.prices import seed_prices, seed_services


class Command(BaseCommand):
    help = "Заповнює початкові дані для сайту (hero, about, prices, portfolio, контактная форма, послуги)."

    def handle(self, *args, **options):
        seed_hero()
        seed_about()
        seed_services()
        seed_prices()
        seed_portfolio()
        seed_contact_form()
