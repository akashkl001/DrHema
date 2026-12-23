FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

EXPOSE 8000

# createsuperuser fails harmlessly once the admin already exists
CMD ["sh", "-c", "python manage.py migrate && (python manage.py createsuperuser --noinput || true) && python manage.py add_slots && gunicorn DrHema.wsgi:application --bind 0.0.0.0:${PORT:-8000}"]