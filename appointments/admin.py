from django.contrib import admin
from .models import Appointment, DoctorAvailability


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'full_name',
        'phone',
        'service',
        'appointment_date',
        'appointment_time',
        'status',
    )

    list_filter = (
        'service',
        'status',
        'appointment_date',
    )

    search_fields = (
        'full_name',
        'phone',
        'email',
    )

    ordering = ('appointment_date', 'appointment_time')


@admin.register(DoctorAvailability)
class DoctorAvailabilityAdmin(admin.ModelAdmin):

    list_display = (
        'date',
        'start_time',
        'end_time',
        'slot_duration',
        'is_available',
    )

    list_filter = (
        'date',
        'is_available',
    )

    ordering = ('date', 'start_time')