from django.db import models
from django.contrib.auth.models import User
import os 

# For image upload
def add_image(instance, filename):
    return os.path.join('todo', instance.title, filename)

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    title = models.CharField(max_length=100)
    content = models.TextField()
    completed = models.BooleanField(default=False)
    picture = models.ImageField(upload_to=add_image, null=True)

    def __str__(self):
        return self.title
