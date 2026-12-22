from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from appointments.models import DoctorAvailability
class Command(BaseCommand):
    def handle(self, *a, **k):
        for i in range(1, 31):
            d = timezone.localdate() + timedelta(i)
            if d.weekday() < 6:
                DoctorAvailability.objects.get_or_create(date=d, start_time='10:00', end_time='13:00')
