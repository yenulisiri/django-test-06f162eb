from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': '+',
            'result': 15.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calc = serializer.create(serializer.validated_data)
        self.assertEqual(calc.num1, 10.0)
        self.assertEqual(calc.num2, 5.0)
        self.assertEqual(calc.operation, '+')
        self.assertEqual(calc.result, 15.0)

    def test_serializer_invalid_data(self):
        data = {
            'num1': 'invalid',
            'num2': 5.0,
            'operation': '+',
            'result': 15.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('num1', serializer.errors)