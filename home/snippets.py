from django.db import models
from modelcluster.fields import ParentalKey
from modelcluster.models import ClusterableModel
from wagtail.admin.panels import FieldPanel, InlinePanel, MultiFieldPanel
from wagtail.models import Orderable, TranslatableMixin
from wagtail.snippets.models import register_snippet


class ServiceSubItem(Orderable):
    point = ParentalKey(
        'Services', 
        on_delete=models.CASCADE, 
        related_name='sub_items'
    )
    
    text = models.CharField(max_length=255, verbose_name="Пункт описания")

    panels = [
        FieldPanel('text'),
    ]


@register_snippet
class Services(TranslatableMixin, ClusterableModel):
    title = models.CharField(max_length=512, verbose_name="Название услуги")
    description = models.TextField(verbose_name="Описание услуги")
    price = models.DecimalField(decimal_places=2, max_digits=10, verbose_name="Цена услуги", blank=True, null=True)

    image = models.ForeignKey(
        'wagtailimages.Image',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        verbose_name="Изображение услуги"
    )

    

    panels = [
        FieldPanel('title'),
        FieldPanel('description'),
        FieldPanel('price'),
        FieldPanel('image'),
        InlinePanel('sub_items', label="Подпункты", heading="Список подпунктов"),
    ]

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Услуга"
        verbose_name_plural = "Услуги"
        constraints = [models.UniqueConstraint(fields=('translation_key', 'locale'), name='unique_translation_key_locale_home_services')]


@register_snippet
class ContactForm(TranslatableMixin, ClusterableModel):
    title = models.CharField(max_length=255, default="Запись на сеанс", verbose_name="Заголовок блока")
    description = models.TextField(default="Жду вас в своей уютной студии, где красота ваших рук станет совершенной.", verbose_name="Текст под заголовком")
    thank_you_text = models.CharField(max_length=255, default="Спасибо! Заявка успешно отправлена.", verbose_name="Текст при успешной отправке заявки")
    button = models.CharField(max_length=255, default="Отправить запрос", verbose_name="Надпись на кнопке")

    # Настройки для поля ИМЯ
    name_label = models.CharField(max_length=100, default="Ваше имя", verbose_name="Лейбл (опционально)", null=True, blank=True)
    name_placeholder = models.CharField(max_length=100, default="Имя", verbose_name="Плейсхолдер - то, что пишется в пустом поле изначально")
    name_required = models.BooleanField(default=True, verbose_name="Обязательное поле")

    # Настройки для поля ТЕЛЕФОН
    phone_label = models.CharField(max_length=100, default="Номер телефона", verbose_name="Лейбл (опционально)")
    phone_placeholder = models.CharField(max_length=100, default="Номер телефона", verbose_name="Плейсхолдер - то, что пишется в пустом поле изначально")
    phone_required = models.BooleanField(default=True, verbose_name="Обязательное поле")

    service_label = models.CharField(max_length=100, default="Выберите услугу", verbose_name="Лейбл поля услуг")
    service_required = models.BooleanField(default=True, verbose_name="Обязательно для выбора")

    panels = [
        FieldPanel('title'),
        FieldPanel('description'),
        FieldPanel('thank_you_text'),
        FieldPanel('button'),
        MultiFieldPanel([
            FieldPanel('name_label'),
            FieldPanel('name_placeholder'),
            FieldPanel('name_required'),
        ], heading="Поле: Имя"),
        MultiFieldPanel([
            FieldPanel('phone_label'),
            FieldPanel('phone_placeholder'),
            FieldPanel('phone_required'),
        ], heading="Поле: Телефон"),
        MultiFieldPanel([
            FieldPanel('service_label'),
            FieldPanel('service_required'),
        ], heading="Поле: Выбор услуги"),
    ]

    def __str__(self):
        return "Настройка формы заявки"

    class Meta:
        constraints = [models.UniqueConstraint(fields=('translation_key', 'locale'), name='unique_translation_key_locale_home_contactform')]
        verbose_name = "Настройка формы"
        verbose_name_plural = "Настройки формы"


@register_snippet
class Footer(TranslatableMixin, models.Model):
    copyright_text = models.CharField(
        max_length=512,
        default="© 2026 Наталья Тарасенка. Все права на фото принадлежат их авторам.",
        verbose_name="Текст копирайта"
    )

    panels = [
        FieldPanel('copyright_text'),
    ]

    def __str__(self):
        return "Настройки футера"

    class Meta:
        verbose_name = "Футер"
        verbose_name_plural = "Футер"
        constraints = [models.UniqueConstraint(fields=('translation_key', 'locale'), name='unique_translation_key_locale_home_footer')]