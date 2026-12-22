# Hemashree Healthcare
## Run
    python -m venv venv && venv\Scripts\activate   (Linux/Mac: source venv/bin/activate)
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py add_slots      # next 30 days, Mon-Sat, 10:00-13:00
    python manage.py runserver
Fees, slots, articles, reviews and messages are managed at /admin/.
## Deploy (e.g. Render)
Build: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
Start: `gunicorn DrHema.wsgi`
Set: `DEBUG=0`, `SECRET_KEY`, `ALLOWED_HOSTS=yourdomain`, `EMAIL_HOST_PASSWORD` (Gmail app password).
SQLite is erased on hosts without a persistent disk: attach one or move to PostgreSQL first.
