from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Properties)
admin.site.register(PropertyImages)
admin.site.register(Amenities)
admin.site.register(AmenitiesLabel)
admin.site.register(Event)