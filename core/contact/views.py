from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.


@api_view(['GET'])
def contact(request):
    if request.method == 'GET':
        data = {
            "email": "contact@example.com",
            "phone": "+1234567890"
        }
        return Response(data, status=status.HTTP_200_OK)
