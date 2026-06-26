from sys import stderr, stdout
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.http import JsonResponse
from django.template.response import TemplateResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect
from django.views.generic import View

from wagtail.models import Page

import os

from telebot import TeleBot

from home.snippets import ContactForm
from home.forms import DynamicLeadForm


TELEGRAM_BOT_API_KEY = os.environ.get("TELEGRAM_BOT_API_KEY", "Api_Key")
TELEGRAM_BOT_CHAT_ID = os.environ.get("TELEGRAM_BOT_CHAT_ID", 'Chat_ID')





@method_decorator(csrf_protect, name='dispatch')
class ProcessContactForm(View):

    def send_telegram_notification(self, name, phone, service):
        bot = TeleBot(TELEGRAM_BOT_API_KEY)
        message_text = (
            "🔔 **Новая заявка на сайте!**\n\n"
            f"👤 **Имя:** {name}\n"
            f"📞 **Телефон:** {phone}\n"
            f"💅 **Услуга:** {service}"
        )
        bot.send_message(TELEGRAM_BOT_CHAT_ID, message_text, parse_mode='Markdown')

    def post(self, request, *args, **kwargs):
        config = ContactForm.objects.first()
        if not config:
            return JsonResponse({'status': 'error', 'message': 'Критическая ошибка конфигурации'}, status=500)

        current_page_id = request.POST.get('current_page_id')
        current_page = Page.objects.filter(id=current_page_id).first() if current_page_id else None

        form = DynamicLeadForm(request.POST, config=config, current_page=current_page)

        if form.is_valid():
            form.save()
            name = form.cleaned_data['name']
            phone = form.cleaned_data['phone']
            service = form.cleaned_data['service']
            try:
                self.send_telegram_notification(name, phone, service if service else "Не выбрана")
            except Exception as e:
                print(f'Ошибка: {e}', flush=True)

            return JsonResponse({
                'status': 'success',
                'message': config.thank_you_text,
            })
        
        errors_dict = {}
        for field, errors in form.errors.items():
            errors_dict[field] = errors if isinstance(errors, list) else [str(errors)]
        
        return JsonResponse({'status': 'error', 'errors': errors_dict}, status=400)