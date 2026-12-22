from django.shortcuts import render
from contact.models import Review
from services.models import Service
from treatments.models import Treatment


def home_view(request):
    featured_services = Service.objects.filter(is_active=True)
    featured_treatments = Treatment.objects.filter(is_active=True)[:4]
    return render(
        request,
        "home.html",
        {
            "reviews": Review.objects.filter(approved=True)[:4],
            "featured_services": featured_services,
            "featured_treatments": featured_treatments,
        },
    )


def about_view(request):
    return render(request, "about.html")