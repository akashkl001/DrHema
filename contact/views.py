from django.contrib import messages
from django.shortcuts import redirect, render
from appointments.models import Appointment
from .models import Review
from .forms import ContactInquiryForm


def contact_view(request):
    can_review = request.user.is_authenticated and Appointment.objects.filter(patient=request.user, status="completed").exists()
    if can_review and "review" in request.POST:
        text = request.POST["review"].strip()[:600]
        if text:
            Review.objects.create(name=request.user.first_name or "Patient", text=text)
            messages.success(request, "Thank you. Your feedback will appear after review.")
        return redirect("contact:inquiry")
    if request.method == "POST":
        form = ContactInquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your inquiry has been received. Our clinic team will respond shortly.",
            )
            return redirect("contact:inquiry")
        messages.error(request, "Please correct the highlighted errors below.")
    else:
        form = ContactInquiryForm()

    return render(request, "contact.html", {"form": form, "can_review": can_review, "reviews": Review.objects.filter(approved=True)})