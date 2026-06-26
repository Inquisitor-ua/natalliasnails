from django.db import models

from django.utils.translation import gettext_lazy as _

from wagtail.models import Page
from wagtail.admin.panels import FieldPanel, MultiFieldPanel, ObjectList, TabbedInterface
from wagtail.images.blocks import ImageChooserBlock
from wagtail.blocks import RichTextBlock
from wagtail.fields import RichTextField, StreamField
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting

from . import blocks
from .snippets import Services


class Contact(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя клиента")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    service = models.ForeignKey(Services, on_delete=models.SET_NULL, blank=True, null=True, verbose_name="Выбранная услуга")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заявки")
    is_processed = models.BooleanField(default=False, verbose_name="Обработано")

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"
        ordering = ['-created_at']

    def __str__(self):
        return f"Заявка от {self.name} ({self.phone})"


@register_setting
class BaseInfoSetting(BaseSiteSetting):
    instagram = models.URLField(blank=True, verbose_name="Ссылка на Инстаграм")
    facebook = models.URLField(blank=True, verbose_name="Ссылка на Фейсбук")
    telegram = models.URLField(blank=True, verbose_name="Ссылка на Телеграм")
    watsapp = models.URLField(blank=True, verbose_name="Ссылка на Ватсап")
    twitter = models.URLField(blank=True, verbose_name="Ссылка на Твиттер")
    threads = models.URLField(blank=True, verbose_name="Ссылка на Тредс")

    site_name = models.CharField(max_length=255, verbose_name="Название сайта", default="N.T. AESTHETICS")
    more_button = models.CharField(max_length=64, verbose_name="Кнопка 'Детальнее'", default="Детальнее")

    panels = [
        MultiFieldPanel(
            [
                FieldPanel('instagram'),
                FieldPanel('facebook'),
                FieldPanel('telegram'),
                FieldPanel('watsapp'),
                FieldPanel('twitter'),
                FieldPanel('threads'),
            ],
            heading = "Ссылки на соцсети"
        ),
        MultiFieldPanel(
            [
                FieldPanel('site_name'),
                FieldPanel('more_button'),
            ],
            heading = "Общая информация"
        )
    ]

    class Meta:
        verbose_name = 'Общие настройки сайта'


#Страницы
class HomePage(Page):
    max_count = 1

    parent_page_types = ['wagtailcore.Page']
    subpage_types = ['home.AboutMePage', 'home.PricesPage', 'home.GalleryPage']

    hero = StreamField([
        ('hero', blocks.HeroBlock()),
    ], use_json_field=True, blank = True)

    about = StreamField([
        ('about', blocks.AboutBlock()),
    ], use_json_field=True, blank = True)

    prices = StreamField([
        ('prices', blocks.PricesBlock()),
    ], use_json_field=True, blank = True)

    portfolio = StreamField([
        ('portfolio', blocks.PortfolioBlock()),
    ], use_json_field=True, blank = True)

    content_panels = Page.content_panels + [
        MultiFieldPanel([
            FieldPanel('hero'),
        ], heading = "Главный блок с информацией о мастере и его фотографией. Блок 'Hero'"),
        MultiFieldPanel([
            FieldPanel('about'),
        ], heading = "Блок с описанием 'Обо мне' и фотографией студии"),
        MultiFieldPanel([
            FieldPanel('prices'),
        ], heading = "Блок с услугами и ценами на них"),
        MultiFieldPanel([
            FieldPanel('portfolio'),
        ], heading = "Блок с галереей примеров работ"),
    ]

    templates = 'home/home_page.html'

    def get_context(self, request):
        context = super().get_context(request)
        return context


class AboutMePage(Page):
    max_count = 1

    parent_page_types = ['home.HomePage']

    body = StreamField([
        ('rtfbody', RichTextBlock(label="Текстовый редактор")),
        ('image', ImageChooserBlock()),
        ('gallery', blocks.PortfolioBlock()),
        ('image_text', blocks.TextImageBlock()),
        ('carousel', blocks.CarouselBlock()),
        ('before_after', blocks.BeforeAfterBlock()),
    ], blank=True, use_json_field=True)

    content_panels = Page.content_panels + [
        FieldPanel('body'),
    ]

    templates = 'home/about_me.html'


class PricesPage(Page):
    max_count = 1

    parent_page_types = ['home.HomePage']

    templates = 'home/prices.html'

    def get_context(self, request):
        context = super().get_context(request)
        context['all_services'] = Services.objects.filter(locale=self.locale).all()
        return context


class GalleryPage(Page):
    max_count = 1

    parent_page_types = ['home.HomePage']

    body = StreamField([
        ('rtfbody', RichTextBlock()),
        ('image', ImageChooserBlock()),
        ('gallery', blocks.PortfolioBlock()),
        ('image_text', blocks.TextImageBlock()),
        ('carousel', blocks.CarouselBlock()),
        ('before_after', blocks.BeforeAfterBlock()),
    ], blank=True, use_json_field=True)

    content_panels = Page.content_panels + [
        FieldPanel('body'),
    ]

    subpage_types = []

    templates = 'home/gallery.html'