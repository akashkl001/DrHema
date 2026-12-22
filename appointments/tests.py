from datetime import timedelta
from django.test import TestCase
from django.utils import timezone
from django.contrib.auth.models import User
from .models import Appointment, DoctorAvailability
class Flow(TestCase):
    def test_flow(self):
        day = timezone.localdate() + timedelta(1)
        DoctorAvailability.objects.create(date=day, start_time="10:00", end_time="11:00")
        r = self.client.post("/accounts/register/", dict(full_name="A B", email="a@x.com", phone="9876543210", password1="Str0ng!pass9", password2="Str0ng!pass9"))
        self.assertEqual(r.status_code, 302)
        data = dict(full_name="A B", age=30, phone="9876543210", email="a@x.com", service="guidance", appointment_date=day, appointment_time="10:00")
        self.assertEqual(self.client.post("/appointments/book/", data).status_code, 302)
        self.client.post("/appointments/book/", data)
        a = Appointment.objects.get()
        for url in ["/", "/about/", "/services/", "/services/general/", "/treatments/", "/treatments/sleep/", "/contact/", "/accounts/dashboard/", "/accounts/profile/", "/accounts/forgot/", "/appointments/book/", f"/appointments/confirmed/{a.id}/"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)
        User.objects.create_user("doc", password="x", is_staff=True)
        self.client.login(username="doc", password="x")
        self.assertEqual(self.client.get("/appointments/doctor-dashboard/").status_code, 200)
        self.client.post(f"/appointments/reschedule/{a.id}/", dict(date=day, time="10:30"))
        self.client.post(f"/appointments/update-status/{a.id}/", dict(status="confirmed"))
        a.refresh_from_db()
        self.assertEqual((a.status, a.appointment_time.minute), ("confirmed", 30))
