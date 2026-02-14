from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    is_verified = models.BooleanField(default=False)
    address_line_1 = models.CharField(null = True, blank=True, max_length=100)
    address_line_2 = models.CharField(null = True, blank=True, max_length=100)
    profile_picture = models.ImageField( null=True, blank=True, upload_to= 'userprofile')
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    country = models.CharField(max_length=50, null=True, blank=True)
    mobile_number =  models.CharField(max_length=20, null=True, blank=True)

