from django.shortcuts import get_object_or_404, render
from .models import Treatment


def treatment_list(request):
    treatments = Treatment.objects.filter(is_active=True)
    return render(request, "treatments.html", {"treatments": treatments})


def treatment_detail(request, slug):
    treatment = get_object_or_404(Treatment, slug=slug, is_active=True)
    return render(request, "treatment_detail.html", {"treatment": treatment})