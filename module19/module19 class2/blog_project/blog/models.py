from django.db import models 

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    author = models.TextField(max_length=200)
    price = models.IntegerField()
    year = models.IntegerField(null = True)
    created_at = models.DateTimeField()

