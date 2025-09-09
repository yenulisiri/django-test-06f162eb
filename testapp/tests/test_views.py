from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')

    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_endpoint_add(self):
        data = {'operation': 'add', 'num1': 10.0, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 15.0)

    def test_post_endpoint_subtract(self):
        data = {'operation': 'subtract', 'num1': 10.0, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 5.0)

    def test_post_endpoint_multiply(self):
        data = {'operation': 'multiply', 'num1': 10.0, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 50.0)

    def test_post_endpoint_divide(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['result'], 2.0)

    def test_post_endpoint_divide_by_zero(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Division by zero')

    def test_post_endpoint_invalid_operation(self):
        data = {'operation': 'invalid', 'num1': 10.0, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid operation')

    def test_post_endpoint_missing_parameters(self):
        data = {'operation': 'add', 'num1': 10.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Missing parameters')

    def test_post_endpoint_invalid_number_format(self):
        data = {'operation': 'add', 'num1': 'invalid', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid number format')

    def test_post_endpoint_clear(self):
        data = {'operation': 'clear', 'num1': 10.0, 'num2': 5.0}
        self.client.post(self.calculator_url, {'operation': 'add', 'num1': 10.0, 'num2': 5.0}, format='json')
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_api_failure_handling(self):
        data = {'operation': 'invalid_op', 'num1': 10.0, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], 'Invalid operation')