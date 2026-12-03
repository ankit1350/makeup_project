from django.contrib.messages import get_messages
from django.test import TestCase
from django.test import override_settings
from django.urls import reverse

from .models import Contact


@override_settings(
    STATICFILES_STORAGE="django.contrib.staticfiles.storage.StaticFilesStorage"
)
class PortfolioPageTests(TestCase):
    def test_public_pages_render_successfully(self):
        pages = ("home", "about", "services", "gallery", "contact")

        for page in pages:
            with self.subTest(page=page):
                response = self.client.get(reverse(page))
                self.assertEqual(response.status_code, 200)

    def test_home_page_sets_welcome_message(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(
            [message.message for message in get_messages(response.wsgi_request)],
            ["Welcome to our portfolio site!"],
        )

    def test_contact_submission_is_saved_and_acknowledged(self):
        response = self.client.post(
            reverse("contact"),
            {
                "name": "Alex Example",
                "email": "alex@example.com",
                "phone": "1234567890",
                "desc": "I would like to book a consultation.",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Contact.objects.count(), 1)
        self.assertEqual(Contact.objects.get().name, "Alex Example")
        self.assertEqual(
            [message.message for message in get_messages(response.wsgi_request)],
            ["Thank you for contacting us! We will get back to you soon."],
        )
