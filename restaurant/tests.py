from django.test import TestCase

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient

from .models import MenuItem


class APITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_menu_list_is_public(self):
        MenuItem.objects.create(title='Pasta', price='12.50', inventory=10)
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(len(response.json()) >= 1)

    def test_bookings_requires_auth(self):
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, 401)

    def test_register_and_token(self):
        username = 'testuser'
        password = 'testpass123'

        register_response = self.client.post(
            '/api/register/',
            {'username': username, 'password': password},
            format='json',
        )
        self.assertEqual(register_response.status_code, 201)
        self.assertTrue(User.objects.filter(username=username).exists())

        token_response = self.client.post(
            '/api/token/',
            {'username': username, 'password': password},
            format='json',
        )
        self.assertEqual(token_response.status_code, 200)
        self.assertIn('token', token_response.json())
