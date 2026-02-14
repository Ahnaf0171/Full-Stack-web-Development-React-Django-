from django.db import models
from django.contrib.auth.models import User
import os

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"
    
    
def add_image(instance, filename):
    title = getattr(instance, 'title', 'default')
    return os.path.join('todo_app', 'media', str(title), filename)



class Task(models.Model):
        PRIORITY_CHOICES = [
        ('low','Low'),
        ('medium','Medium'),
        ('high','High')
            ]

        STATUS_CHOICES = [
        ('pending','Pending'),
        ('in_progress', 'In_progress'),
        ('completed','Completed')
        ]
        user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='u')
        category = models. ForeignKey(Category, on_delete = models.CASCADE, related_name= 'c')
        priority = models.CharField(max_length=50,choices=PRIORITY_CHOICES, default="medium")
        status  = models.CharField(max_length =50, choices=STATUS_CHOICES, default='pending')
        title = models.CharField(max_length=100)
        description = models.CharField(max_length=100)
        due_date = models.DateField(null=True, blank=True)
        picture = models.ImageField(upload_to=add_image, blank=True, null=True)
        created_at = models.DateTimeField(auto_now_add=True)
        updated_at = models.DateTimeField(auto_now=True)

        def __str__(self):
            return self.title

