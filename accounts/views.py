from datetime import datetime
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.utils.http import url_has_allowed_host_and_scheme
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from appointments.models import Appointment
from .forms import RegisterForm, ProfileForm


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully.")
            return redirect("dashboard")
    else:
        form = RegisterForm()
    return render(request, "register.html", {"form": form})


def user_login(request):
    form = AuthenticationForm(request, data=request.POST or None)
    form.fields['username'].label = 'Email or username'
    if form.is_valid():
        login(request, form.get_user())
        nxt = request.GET.get('next', '')
        if not url_has_allowed_host_and_scheme(nxt, {request.get_host()}):
            nxt = 'doctor_dashboard' if form.get_user().is_staff else 'dashboard'
        return redirect(nxt)
    return render(request, 'login.html', {'form': form})

@login_required
def profile(request):
    u = request.user
    form = ProfileForm(request.POST or None, user=u, initial={'full_name': u.first_name, 'email': u.email,
                       'phone': getattr(getattr(u, 'profile', None), 'phone', '')})
    if form.is_valid():
        form.save(); messages.success(request, 'Profile updated.')
        return redirect('dashboard')
    return render(request, 'form.html', {'form': form, 'title': 'Update profile', 'button': 'Save changes'})

@require_POST
def user_logout(request):
    logout(request)
    return redirect("home")


@login_required
def dashboard(request):
    qs = Appointment.objects.filter(patient=request.user)
    active = Q(status__in=['pending', 'confirmed'], appointment_date__gte=timezone.localdate())
    return render(request, 'dashboard.html', {'groups': [
        ('Upcoming appointments', qs.filter(active).order_by('appointment_date', 'appointment_time')),
        ('Previous appointments', qs.exclude(active).order_by('-appointment_date'))]})

@login_required
@require_POST
def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        patient=request.user,
    )

    if appointment.status not in ("pending", "confirmed"):
        messages.error(request, "Only pending or confirmed appointments can be cancelled.")
        return redirect("dashboard")

    naive_dt = datetime.combine(appointment.appointment_date, appointment.appointment_time)
    appointment_dt = timezone.make_aware(naive_dt, timezone.get_current_timezone())
    if appointment_dt <= timezone.now():
        messages.error(request, "Past appointments cannot be cancelled.")
        return redirect("dashboard")

    appointment.status = "cancelled"
    appointment.save(update_fields=["status"])
    messages.success(request, "Your appointment has been cancelled successfully.")
    return redirect("dashboard")