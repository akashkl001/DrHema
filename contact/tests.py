from django.test import TestCase
from django.urls import reverse
from .models import ContactInquiry


class ContactViewsTests(TestCase):
    def test_contact_get_renders_form(self):
        response = self.client.get(reverse("contact:inquiry"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Send Message")

    def test_contact_post_valid_creates_inquiry_and_redirects(self):
        url = reverse("contact:inquiry")
        payload = {
            "full_name": "Akash K L",
            "email": "akash@example.com",
            "phone": "+91 9876543210",
            "subject": "Consultation timing",
            "message": "Are evening slots available this week?",
        }
        response = self.client.post(url, data=payload)
        self.assertRedirects(response, url)
        self.assertEqual(ContactInquiry.objects.count(), 1)
        inquiry = ContactInquiry.objects.first()
        self.assertEqual(inquiry.full_name, "Akash K L")
        self.assertFalse(inquiry.is_resolved)

    def test_contact_post_invalid_phone_rejected(self):
        url = reverse("contact:inquiry")
        payload = {
            "full_name": "Test User",
            "email": "test@example.com",
            "phone": "abc-not-a-phone",
            "subject": "Test",
            "message": "Hello",
        }
        response = self.client.post(url, data=payload)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 0)
        self.assertContains(response, "Enter a valid phone number.")