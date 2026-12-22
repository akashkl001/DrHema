from django.db import models


class ContactInquiry(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.subject}"
class Review(models.Model):
    name = models.CharField(max_length=80)
    text = models.TextField("Your feedback", max_length=600)
    approved = models.BooleanField(default=False)
