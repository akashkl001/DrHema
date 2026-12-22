from django.urls import path
from . import views

urlpatterns = [
    path("confirmed/<int:appointment_id>/", views.confirmation, name="confirmation"),
    path("reschedule/<int:appointment_id>/", views.reschedule, name="reschedule"),
    path("", views.book_appointment),

    # Patient appointment booking
    path(
        "book/",
        views.book_appointment,
        name="book_appointment"
    ),

    # AJAX available slots
    path(
        "available-slots/",
        views.available_slots,
        name="available_slots"
    ),

    # Doctor dashboard
    path(
        "doctor-dashboard/",
        views.doctor_dashboard,
        name="doctor_dashboard"
    ),

    # Doctor updates appointment status
    path(
        "update-status/<int:appointment_id>/",
        views.update_appointment_status,
        name="update_appointment_status"
    ),

]