from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculatorAPIView(APIView):
    """
    API endpoints for performing calculations.
    """

    current_result = 0.0  # Class variable to store the current result

    def get(self, request):
        """
        Returns the current calculation result.
        """
        return Response({'result': self.current_result}, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        operation = request.data.get('operation')
        num1 = request.data.get('num1')
        num2 = request.data.get('num2')

        if not all([operation, num1, num2]):
            return Response({"error": "Missing parameters"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return Response({"error": "Invalid number format"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            if operation == 'add':
                result = num1 + num2
                operator = "+"
            elif operation == 'subtract':
                result = num1 - num2
                operator = "-"
            elif operation == 'multiply':
                result = num1 * num2
                operator = "*"
            elif operation == 'divide':
                if num2 == 0:
                    return Response({"error": "Division by zero"}, status=status.HTTP_400_BAD_REQUEST)
                result = num1 / num2
                operator = "/"
            elif operation == 'clear':
                self.current_result = 0.0
                return Response({'result': self.current_result}, status=status.HTTP_200_OK)

            else:
                return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)


            if operation != 'clear':
                self.current_result = result  # Update current result
                calculation = Calculation.objects.create(num1=num1, num2=num2, operation=operator, result=result)
                serializer = CalculationSerializer(calculation)
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            else:
                return Response({'result': self.current_result}, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)