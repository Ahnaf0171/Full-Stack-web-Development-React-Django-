from django.db import models

import os

#for media files  
def student_directory_name(instance, file_name):
    return os.path.join('students/media', instance.name, file_name)


# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=50)
    password = models.CharField(max_length=30)
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    zip = models.IntegerField()
    check_box = models.BooleanField()
    photo = models.ImageField(upload_to= student_directory_name, default=None, null=True)

    def __str__(self):
        return f"{self.name}"


#for media files  
def student_login_form(instance, file_name):
    return os.path.join('login_users/users', instance.username, file_name)

class LoginTable(models.Model):  
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    picture = models.ImageField(upload_to= student_login_form, default=None, null=True)