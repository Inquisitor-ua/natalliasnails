from django.utils.translation import gettext_lazy as _
from wagtail.blocks import (
    CharBlock,
    ChoiceBlock,
    RichTextBlock,
    StreamBlock,
    StructBlock,
    ListBlock,
    TextBlock,
    BooleanBlock
)
from wagtail.embeds.blocks import EmbedBlock
from wagtail.images.blocks import ImageBlock, ImageChooserBlock
from wagtail.snippets.blocks import SnippetChooserBlock

from .snippets import Services


class HeroBlock(StructBlock):
    entitle = CharBlock(max_length=128, label="Подпись над именем")
    name_surname = CharBlock(max_length=256, label="Имя мастера")
    description = TextBlock(label="Описание под именем")
    button = CharBlock(max_length=128, label="Надпись на кнопке")
    image = ImageChooserBlock(required=True, label="Фото мастера")

    class Meta:
        icon = 'draft'
        template = 'home/components/hero.html'
        label = '"Hero" блок страницы с именем, фотографией мастера и описанием'


class AboutBlock(StructBlock):
    title = CharBlock(max_length=128, label="Заголовок")
    text = RichTextBlock(label="Текст под заголовком")
    image = ImageChooserBlock(required=True, label="Фото")
    image_text = CharBlock(max_length=512, label="Текст в плашке под фото")

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        if parent_context:
            context['page'] = parent_context.get('page')
        return context

    class Meta:
        icon = 'draft'
        template = 'home/components/about.html'
        label = 'Блок с коротким описанием "Обо мне"'


class PricesBlock(StructBlock):
    title = CharBlock(max_length=128, label="Заголовок")
    currency = CharBlock(max_length=8, label="Валюта")

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        context['all_services'] = Services.objects.prefetch_related('sub_items').all()
        if parent_context:
            context['page'] = parent_context.get('page')
        return context

    class Meta:
        icon = 'tag'
        template = 'home/components/prices.html'
        label = 'Блок со списком услуг и ценами'


class PortfolioBlock(StructBlock):
    title = CharBlock(required=False, max_length = 256, label = "Заголовок блока (опционально)")

    images = ListBlock(
        ImageChooserBlock(required=True),
        label = "Пример работы",
    )

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context=parent_context)
        if parent_context:
            context['page'] = parent_context.get('page')
        return context

    class Meta:
        icon = 'image'
        template = 'home/components/portfolio.html'
        label = 'Блок с галереей примеров работ'


#Blocks with content
class TextImageBlock(StructBlock):
    title = CharBlock(max_length=128, label="Заголовок", required=False)
    text = RichTextBlock(label="Текст под заголовком")
    image = ImageChooserBlock(required=True, label="Фото")

    image_text = CharBlock(max_length=512, label="Текст в плашке под фото", required=False)
    image_text_bool = BooleanBlock(required=False, label="Отображение текста в плашке под фото")

    layout = ChoiceBlock(
        choices=[
            ('img-left', "Картинка слева, текст справа"),
            ('img-right', "Текст слева, картинка справа"),
        ],
        default='img-left',
        label="Расположение элементов"
    )

    class Meta:
        icon = 'image'
        template = 'home/blocks/text_image.html'
        label = 'Блок картинкой и текстом'


class CarouselItemBlock(StructBlock):
    image = ImageChooserBlock(label="Изображение", help_text="Рекомендуется использовать одинаковое соотношение сторон для всех фото в одной карусели")
    caption = CharBlock(required=False, max_length=150, label="Подпись к фото", help_text="Необязательно")

    class Meta:
        icon = "image"
        label = "Слайд"

class CarouselBlock(StructBlock):
    title = CharBlock(required=False, max_length=100, label="Заголовок карусели")
    slides = ListBlock(CarouselItemBlock(), label="Список слайдов", min_num=1)

    class Meta:
        icon = "media"
        label = "Карусель изображений"
        template = "home/blocks/carousel.html"


class BeforeAfterBlock(StructBlock):
    title = CharBlock(required=False, max_length=150, label="Заголовок блока")
    
    image_before = ImageChooserBlock(label="Фото ДО (слева)")
    image_after = ImageChooserBlock(label="Фото ПОСЛЕ (справа)")
    
    class Meta:
        icon = "group"
        label = "Слайдер ДО/ПОСЛЕ"
        template = "home/blocks/before_after.html"