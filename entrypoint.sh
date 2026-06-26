#!/bin/sh

# Ожидаем, пока Postgres станет доступен (необязательно, но полезно для стабильности)
echo "Waiting for postgres..."
while ! nc -z $DB_HOST $DB_PORT; do
  sleep 0.1
done
echo "PostgreSQL started"

# Применяем миграции
python manage.py migrate --noinput --settings=manicure.settings.dev

# Автоматическое создание суперпользователя через shell
echo "Creating superuser..."
python manage.py shell --settings=manicure.settings.dev <<EOF
from django.contrib.auth import get_user_model
User = get_user_model()
import os

username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'adminpassword')

if not User.objects.filter(username=username).exists():
  User.objects.create_superuser(username=username, email=email, password=password)
  print('Superuser created:', username)
else:
  print('Superuser already exists:', username)

EOF

# Заполняем начальные данные
echo "Seeding database..."
python manage.py seed --settings=manicure.settings.dev

# Запускаем основной сервер разработки
exec "$@"