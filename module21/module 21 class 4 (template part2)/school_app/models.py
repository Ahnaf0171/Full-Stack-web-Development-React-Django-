from django.db import models
import os

def add_image(instance,file_name):
    return os.path.join('school_app/media',instance.name,file_name)


# Create your models here.
class Students(models.Model):
    CATEGORY = (
        ('class6', 'class6'),
         ('class7', 'class7'),
          ('class8', 'class8'),
           ('class9', 'class9'),
            ('class10', 'class10'),
    )
    name = models.CharField(max_length=50)
    id = models.IntegerField(primary_key=True)
    category = models.CharField(max_length=50, choices=CATEGORY)
    dept = models.CharField(null=True)
    picture = models.ImageField(upload_to=add_image)
    address = models.CharField(max_length=100)
    phone_number = models.IntegerField()
    add_time = models.DateTimeField(auto_now_add=True)
    updated_time = models.DateTimeField(auto_now=True)

def __str__(self):
    return self.name