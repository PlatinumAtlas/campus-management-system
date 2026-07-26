from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class LoginPageTests(TestCase):
    def test_real_django_superuser_can_login(self):
        User = get_user_model()
        user = User.objects.create_superuser(username='alice', password='SuperSecret123!')

        response = self.client.post(
            reverse('login'),
            {'username': 'alice', 'password': 'SuperSecret123!', 'selected_role': 'admin'},
        )

        self.assertRedirects(response, '/admin/')
        self.assertTrue(response.wsgi_request.user.is_authenticated)
        self.assertEqual(response.wsgi_request.user, user)
