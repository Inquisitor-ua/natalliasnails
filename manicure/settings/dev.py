from .base import *
import os

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# SECURITY WARNING: keep the secret key used in production secret!
# Use an environment variable in production; fall back to an insecure
# development key when `DEBUG` is True so local/dev servers still run.
SECRET_KEY = os.environ.get("DJANGO_SECRET", "insecure-dev-secret")

# SECURITY WARNING: define the correct hosts in production!
ALLOWED_HOSTS = ["*"]
# ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "localhost").split(",")

# Чтение CSRF_TRUSTED_ORIGINS
# Из .env придет "https://domain.com", тоже превращаем в список
# CSRF_TRUSTED_ORIGINS = ['https://panoramic-excursion-facebook.ngrok-free.dev']

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"


try:
    from .local import *
except ImportError:
    pass
