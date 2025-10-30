# Restframework Imports
from rest_framework.decorators import (
    api_view,
    parser_classes,
    permission_classes,
    authentication_classes,
)


from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser

from rest_framework import (
    permissions,
    status,
)

from knox.auth import TokenAuthentication

from django.http import JsonResponse

from .models import *
from as_plugin_conf import *
from .serializers import *
from as_plugin_conf import handle_uploaded_file

# Create your views here.


@api_view(['GET'])
def get_properties(request):
    properties = Properties.objects.all()
    serialized_data = PropertiesSerializer(properties, many=True)

    if serialized_data.is_valid:
        return JsonResponse({
            "status": "Success",
            "code": status.HTTP_200_OK,
            "data": [serialized_data.data]
        })
    else:
        return JsonResponse({
            "status": "Failed",
            "code": status.HTTP_400_BAD_REQUEST,
        })
    

@api_view(['GET'])
def get_property_images(request, property_id):
    images = PropertyImages.objects.filter(property__id=property_id)
    serialized_data = PropertyImagesSerializer(images, many=True)

    if serialized_data.is_valid:
        return JsonResponse({
            "status": "Success",
            "code": status.HTTP_200_OK,
            "data": [serialized_data.data]
        })
    else:
        return JsonResponse({
            "status": "Failed",
            "code": status.HTTP_400_BAD_REQUEST,
        })
    


@api_view(['GET'])
def get_property_amenities(request, property_id):
    amenities = Amenities.objects.filter(property__id=property_id)
    serialized_data = AmenitiesSerializer(amenities, many=True)

    if serialized_data.is_valid:
        return JsonResponse({
            "status": "Success",
            "code": status.HTTP_200_OK,
            "data": [serialized_data.data]
        })
    else:
        return JsonResponse({
            "status": "Failed",
            "code": status.HTTP_400_BAD_REQUEST,
        })


@api_view(['GET'])
def get_property_events(request, property_id):
    events = Event.objects.filter(property__id=property_id)
    serialized_data = EventSerializer(events, many=True)

    if serialized_data.is_valid:
        return JsonResponse({
            "status": "Success",
            "code": status.HTTP_200_OK,
            "data": [serialized_data.data]
        })
    else:
        return JsonResponse({
            "status": "Failed",
            "code": status.HTTP_400_BAD_REQUEST,
        })