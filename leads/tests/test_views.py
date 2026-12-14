from django.test import TestCase
from django.shortcuts import reverse


class LandingPageTest(TestCase):

    def test_get(self):
        # Production settings set SECURE_SSL_REDIRECT, so request the page over HTTPS
        # the way a real visitor does instead of following a 301 from http.
        response = self.client.get(reverse("landing-page"), secure=True)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "landing.html")