from django.db import models
import os

def image_total(instance, file_name):
    return os.path.join('crud/media', instance.name, file_name)

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200)
    milage = models.FloatField()
    price = models.IntegerField()
    picture = models.ImageField(upload_to=image_total, default=None, null=True)
    model_year = models.IntegerField()
    description = models.CharField(max_length=495, default=None, null=True)
def __str__(self):
    return f"{self.name}"

