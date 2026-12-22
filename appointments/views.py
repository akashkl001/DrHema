import logging
from urllib.parse import quote
from django.conf import settings
from django.core.mail import send_mail
from datetime import datetime, timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import AppointmentForm
from .models import Appointment, DoctorAvailability


def summary(a):
    return (f"Appointment #{a.id}: {a.get_service_display()} on {a.appointment_date:%d %b %Y} at "
            f"{a.appointment_time:%H:%M}. Name: {a.full_name}, Phone: {a.phone}")

def notify(a):
    try:
        send_mail("New appointment request", summary(a), None, [settings.CLINIC_EMAIL])
        send_mail("Appointment request received", summary(a) + "\nStatus: pending approval.", None, [a.email])
    except Exception:
        logging.exception("Appointment email failed")

@login_required
def confirmation(request, appointment_id):
    a = get_object_or_404(Appointment, id=appointment_id, patient=request.user)
    link = f"https://wa.me/{settings.CLINIC_WHATSAPP}?text={quote(summary(a))}"
    return render(request, "confirmation.html", {"a": a, "link": link})

@login_required
@require_POST
def reschedule(request, appointment_id):
    if not request.user.is_staff:
        return redirect("dashboard")
    a = get_object_or_404(Appointment, id=appointment_id, status__in=["pending", "confirmed"])
    try:
        d = datetime.strptime(request.POST["date"], "%Y-%m-%d").date()
        t = request.POST["time"][:5]
        if t not in get_available_slots(d):
            raise ValueError
        a.appointment_date, a.appointment_time = d, t
        with transaction.atomic():
            a.save()
        messages.success(request, "Appointment rescheduled. Please inform the patient.")
    except (KeyError, ValueError, IntegrityError):
        messages.error(request, "That slot is not available.")
    return redirect("doctor_dashboard")

def _combine_aware(target_date, target_time):
    tz = timezone.get_current_timezone()
    return timezone.make_aware(datetime.combine(target_date, target_time), tz)


def get_available_slots(selected_date):
    schedules = DoctorAvailability.objects.filter(
        date=selected_date,
        is_available=True,
    )

    booked_times = set(
        Appointment.objects.filter(
            appointment_date=selected_date,
            status__in=["pending", "confirmed"],
        ).values_list("appointment_time", flat=True)
    )

    now_aware = timezone.localtime()
    available_slots = []

    for schedule in schedules:
        if schedule.slot_duration <= 0:
            continue

        start = datetime.combine(schedule.date, schedule.start_time)
        end = datetime.combine(schedule.date, schedule.end_time)
        duration = timedelta(minutes=schedule.slot_duration)

        current = start
        while current + duration <= end:
            slot_time = current.time()
            slot_aware = _combine_aware(selected_date, slot_time)

            if slot_time not in booked_times and slot_aware > now_aware:
                available_slots.append(slot_time.strftime("%H:%M"))

            current += duration

    return sorted(set(available_slots))


@login_required
def available_slots(request):
    date_string = request.GET.get("date")
    if not date_string:
        return JsonResponse({"available_slots": []})

    try:
        selected_date = datetime.strptime(date_string, "%Y-%m-%d").date()
    except ValueError:
        return JsonResponse({"available_slots": []}, status=400)

    if selected_date < timezone.localdate():
        return JsonResponse({"available_slots": []})

    return JsonResponse({"available_slots": get_available_slots(selected_date)})


@login_required
def book_appointment(request):
    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user

            selected_date = appointment.appointment_date
            selected_time = appointment.appointment_time
            appointment_aware = _combine_aware(selected_date, selected_time)

            if appointment_aware <= timezone.localtime():
                messages.error(request, "Please select a future appointment date and time.")
            elif selected_time.strftime("%H:%M") not in get_available_slots(selected_date):
                messages.error(request, "This slot is no longer available. Please choose another.")
            else:
                try:
                    with transaction.atomic():
                        appointment.save()
                    messages.success(request, "Your appointment has been booked successfully!")
                    notify(appointment)
                    return redirect("confirmation", appointment.id)
                except IntegrityError:
                    messages.error(
                        request,
                        "This slot was just booked by another patient. Please choose another time.",
                    )
    else:
        u = request.user
        form = AppointmentForm(initial={"service": request.GET.get("service"), "full_name": u.first_name,
            "email": u.email, "phone": getattr(getattr(u, "profile", None), "phone", "")})
    return render(request, "form.html", {"form": form, "title": "Book an appointment", "button": "Book appointment"})


@login_required
def doctor_dashboard(request):
    if not request.user.is_staff:
        messages.error(request, "Access denied. Doctor/Admin only.")
        return redirect("dashboard")

    selected_date = request.GET.get("date", "").strip()
    appointments = Appointment.objects.select_related("patient").order_by(
        "appointment_date",
        "appointment_time",
    )

    if selected_date:
        try:
            datetime.strptime(selected_date, "%Y-%m-%d")
            appointments = appointments.filter(appointment_date=selected_date)
        except ValueError:
            selected_date = ""
            messages.error(request, "Invalid date selected.")

    counts = Appointment.objects.aggregate(
        pending_count=Count("id", filter=Q(status="pending")),
        confirmed_count=Count("id", filter=Q(status="confirmed")),
        completed_count=Count("id", filter=Q(status="completed")),
        cancelled_count=Count("id", filter=Q(status="cancelled")),
        rejected_count=Count("id", filter=Q(status="rejected")),
    )

    context = {
        "appointments": appointments,
        "selected_date": selected_date,
        **counts,
    }
    return render(request, "doctor_dashboard.html", context)


@login_required
@require_POST
def update_appointment_status(request, appointment_id):
    if not request.user.is_staff:
        messages.error(request, "Access denied.")
        return redirect("dashboard")

    appointment = get_object_or_404(Appointment, id=appointment_id)
    new_status = request.POST.get("status")
    allowed_statuses = {"pending": {"confirmed", "rejected", "cancelled"}, "confirmed": {"completed", "cancelled"}}.get(appointment.status, set())

    if new_status not in allowed_statuses:
        messages.error(request, "Invalid appointment status.")
        return redirect("doctor_dashboard")

    appointment.status = new_status
    appointment.save(update_fields=["status"])
    messages.success(request, "Appointment status updated successfully.")
    return redirect("doctor_dashboard")