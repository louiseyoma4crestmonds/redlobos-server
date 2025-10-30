import logging
from django.http import JsonResponse


from rest_framework.decorators import api_view
from rest_framework import status


from .serializers import (
    SigninSerializer,
)


from rest_framework import  status
from rest_framework.decorators import api_view
from rest_framework import  status

from as_plugin_conf import *

# Imports from third parties
from knox.models import AuthToken



# Get an instance of a logger
logger = logging.getLogger(__name__)

# Create your views here.

def home(request):
    return("Welcome to User Account")






@api_view(['POST'])
def sign_in(request):
    serializer=SigninSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data
    token = AuthToken.objects.create(user)[1]

    authenticated_user = {
        'email': user.email,
        'is_staff':user.is_staff,
        'is_superuser':user.is_superuser,
        'first_name': user.first_name,
        'last_name': user.last_name,
    }
    # Initialize Response
    response = {
        'status': '',
        'code': '',
        'message': '',
        'data': []
    }
    response['data'] = [{"user": authenticated_user, "token": token}]
    response['status'] = 'Success'
    response['code'] = status.HTTP_200_OK

    return JsonResponse(response)







