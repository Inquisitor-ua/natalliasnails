from django import template
from django.conf import settings
from home.snippets import ContactForm, Footer
from home.forms import DynamicLeadForm
from wagtail.models import Page, Locale, Site

register = template.Library()

@register.inclusion_tag('home/components/contact_form.html', takes_context=True)
def contact_form(context):
    current_page = context.get('page')
    
    if current_page and hasattr(current_page, 'locale'):
        locale = current_page.locale
    else:
        request = context.get('request')
        if request and hasattr(request, 'LANGUAGE_CODE'):
            try:
                locale = Locale.objects.get(language_code=request.LANGUAGE_CODE)
            except Locale.DoesNotExist:
                locale = Locale.objects.get(language_code=settings.LANGUAGE_CODE)
        else:
            locale = Locale.objects.get(language_code=settings.LANGUAGE_CODE)
    
    config = ContactForm.objects.filter(locale=locale).first()
    form = DynamicLeadForm(config=config, current_page=current_page) if config else None

    return {
        'form': form,
        'config': config,
        'request': context.get('request'),
        'page': current_page,
    }

@register.inclusion_tag('home/components/footer.html', takes_context=True)
def footer(context):
    current_page = context.get('page')
    
    # Определяем локаль текущей страницы
    if current_page and hasattr(current_page, 'locale'):
        locale = current_page.locale
    else:
        request = context.get('request')
        if request and hasattr(request, 'LANGUAGE_CODE'):
            try:
                locale = Locale.objects.get(language_code=request.LANGUAGE_CODE)
            except Locale.DoesNotExist:
                locale = Locale.objects.get(language_code=settings.LANGUAGE_CODE)
        else:
            locale = Locale.objects.get(language_code=settings.LANGUAGE_CODE)
    
    footer_settings = Footer.objects.filter(locale=locale).first()
    return {
        'footer_settings': footer_settings,
        'request': context.get('request'),
    }

@register.inclusion_tag('home/components/header.html', takes_context=True)
def header(context):
    request = context.get('request')
    current_page = context.get('page')
    
    # Получаем корневую страницу текущего сайта (обычно это Главная на основном языке)
    current_site = Site.find_for_request(request)
    root_page = current_site.root_page if current_site else None
    
    # 1. Находим Главную страницу для ТЕКУЩЕЙ локали
    # Если мы на переведенной странице, берем её локаль, иначе локаль из request
    if current_page and hasattr(current_page, 'locale'):
        current_locale = current_page.locale
    else:
        lang_code = getattr(request, 'LANGUAGE_CODE', settings.LANGUAGE_CODE)
        current_locale = Locale.objects.filter(language_code=lang_code).first()

    # Находим главную страницу текущей локали
    homepage = None
    if root_page:
        if root_page.locale == current_locale:
            homepage = root_page
        else:
            # Ищем перевод корневой страницы для текущей локали
            homepage = root_page.get_translation_or_none(current_locale)

    # 2. Находим остальные страницы, которые являются прямыми потомками ТЕКУЩЕЙ главной страницы
    # Это решает проблему со слагами: нам плевать, как они называются, мы берем их по структуре дерева!
    about_me = None
    prices = None
    gallery = None
    
    if homepage:
        # Берем всех живых детей текущей главной страницы
        child_pages = homepage.get_children().live()
        
        # На всякий случай сопоставим по базовым слагам (Wagtail Localize обычно сохраняет связь или мы можем проверить их оригиналы)
        for p in child_pages:
            # Проверяем слаг (английский может быть 'about-me-en' или 'about-me', поэтому ищем вхождение)
            if 'about-me' in p.slug or 'about' in p.slug:
                about_me = p
            elif 'prices' in p.slug or 'services' in p.slug:
                prices = p
            elif 'gallery' in p.slug:
                gallery = p

    return {
        'request': request, # ОБЯЗАТЕЛЬНО возвращаем request, чтобы работал селектор языка!
        'page': current_page,
        'homepage': homepage,
        'about_me': about_me,
        'prices': prices,
        'gallery': gallery,
    }

@register.inclusion_tag('home/blocks/button_link.html', takes_context=True)
def button_link(context, slug):
    current_page = context.get('page')
    
    # Определяем локаль: из текущей страницы, запроса или используем значение по умолчанию
    if current_page and hasattr(current_page, 'locale'):
        locale = current_page.locale
    else:
        # Пытаемся получить локаль из запроса или используем значение по умолчанию
        request = context.get('request')
        if request and hasattr(request, 'LANGUAGE_CODE'):
            try:
                locale = Locale.objects.get(language_code=request.LANGUAGE_CODE)
            except Locale.DoesNotExist:
                locale = Locale.objects.get(language_code=settings.LANGUAGE_CODE)
        else:
            locale = Locale.objects.get(language_code=settings.LANGUAGE_CODE)
    
    try:
        target = Page.objects.filter(locale=locale).live().get(slug=slug)
    except Page.DoesNotExist:
        target = None

    return {
        'page': current_page,
        'target': target,
    }