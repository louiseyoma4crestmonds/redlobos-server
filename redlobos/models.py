from django.db import models
from django.utils import timezone
from UserAccount.models import ApplicationUserAccount

# Create your models here.

class Properties(models.Model):
    name=models.CharField(max_length=64, default="Property Name")
    photo=models.CharField(max_length=255, default="http://google.com")
    price=models.CharField(max_length=6, default="$10")
    size=models.CharField(max_length=16, default="100 SQR FT")
    status=models.CharField(max_length=16, default="Available")
    type=models.CharField(max_length=16, default="High Rise")
    calendar=models.CharField(max_length=255, default="http://google.com")
    address=models.CharField(max_length=255, default="KALA SD, QS")

    def __str__(self):
        return self.name
    

class PropertyImages(models.Model):
    property=models.ForeignKey(Properties, on_delete=models.CASCADE)
    primary=models.BooleanField(default=False)
    image=models.CharField(max_length=255, default="")

    def __str__(self):
        return self.property.name
    

class AmenitiesLabel(models.Model):
    name=models.CharField(max_length=16, default="amenity")

    def __str__(self):
        return self.name
    

class Amenities(models.Model):
    property=models.ForeignKey(Properties, on_delete=models.CASCADE)
    label=models.ForeignKey(AmenitiesLabel, on_delete=models.CASCADE)
    image=models.CharField(max_length=255, default="")

    def __str__(self):
        return self.label.name + "|" + self.property.name
    

class Event(models.Model):
    property=models.ForeignKey(Properties, on_delete=models.CASCADE)
    date=models.DateField(null=False, default=timezone.now)
    price=models.IntegerField(default=0)
    is_booked=models.BooleanField(default=False)
    created_at=models.DateField(default=timezone.now)
    booked_by=models.ForeignKey(ApplicationUserAccount, on_delete=models.CASCADE)


    def __str__(self):
        return self.property.name