
from django.db import models
from django.contrib.auth.models import User
from django.db.models import Q

class Appointment(models.Model):

    SERVICE_CHOICES = [
        ('general', 'General Health Consultation'),
        ('ayurvedic', 'Ayurvedic Consultation'),
        ('wellness', 'Wellness Consultation'),
        ('followup', 'Follow-up Consultation'),
        ('guidance', 'Health Guidance'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
    ]

    patient = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(max_length=100)

    age = models.PositiveIntegerField(null=True)
    phone = models.CharField(max_length=15)

    email = models.EmailField()

    service = models.CharField(
        max_length=20,
        choices=SERVICE_CHOICES
    )

    appointment_date = models.DateField()

    appointment_time = models.TimeField()

    message = models.TextField(
        blank=True,
        help_text="Briefly describe your consultation request"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
        models.UniqueConstraint(
            fields=['appointment_date', 'appointment_time'],
            condition=Q(status__in=['pending', 'confirmed']),
            name='unique_active_appointment_slot'
        )

    ]

    def __str__(self):
        return f"{self.full_name} - {self.appointment_date}"


class DoctorAvailability(models.Model):

    date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    slot_duration = models.PositiveIntegerField(
        default=30,
        help_text="Consultation duration in minutes"
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.date} | {self.start_time} - {self.end_time}"