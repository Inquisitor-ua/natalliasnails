from django import forms
from django.conf import settings

from home.snippets import Services
from .models import Contact

class DynamicLeadForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'phone', 'service']

    def __init__(self, *args, **kwargs):
        config = kwargs.pop('config', None)
        current_page = kwargs.pop('current_page', None)

        super().__init__(*args, **kwargs)

        if config:
            self.fields['name'].label = config.name_label
            self.fields['name'].required = config.name_required
            self.fields['name'].widget = forms.TextInput(attrs={
                'placeholder': config.name_placeholder, 'class': 'form-input'
            })

            self.fields['phone'].label = config.phone_label
            self.fields['phone'].required = config.phone_required
            self.fields['phone'].widget = forms.TextInput(attrs={
                'placeholder': config.phone_placeholder, 'class': 'form-input', 'type': 'tel'
            })

            self.fields['service'].label = config.service_label
            self.fields['service'].required = config.service_required
            current_locale = current_page.locale if current_page else config.locale
            self.fields['service'].queryset = Services.objects.filter(locale=current_locale).all()
            self.fields['service'].empty_label = '— Выберите услугу —'
            self.fields['service'].widget.attrs.update({'class': 'form-select'})