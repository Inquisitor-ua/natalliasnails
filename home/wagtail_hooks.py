from wagtail import hooks
from wagtail.admin.viewsets.model import ModelViewSet
from wagtail.snippets.views.snippets import SnippetViewSet
from wagtail.snippets.models import register_snippet

from .models import Contact


class ContactViewSet(SnippetViewSet):
    model = Contact
    icon = 'mail'
    menu_label = 'Заявки'
    menu_order = 200
    menu_name = 'contact'
    list_display = ('name', 'phone', 'service', 'created_at', 'is_processed')
    search_fields = ('name', 'phone', 'service')
    list_filter = ('is_processed', 'created_at')
    add_to_admin_menu = True

register_snippet(ContactViewSet)