from .views import *
from django.urls import path

urlpatterns = [
    path('properties', get_properties),
    path('property/<str:property_id>/amenities', get_property_amenities),
    path('property/<str:property_id>/images', get_property_images),
    path('property/<str:property_id>/events', get_property_events),
]