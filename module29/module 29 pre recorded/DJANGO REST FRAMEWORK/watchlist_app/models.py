from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class MovieList(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    active = models.BooleanField(default=False)

    def __str__(self):
        return self.name
    
class Reviews(models.Model):
    movie = models.ForeignKey(MovieList, on_delete=models.CASCADE, related_name="reviews")
    #amra related name diye review k use kore akta moview er shob reiew dekhte parbo 
    #reviewer = models.CharField(max_length=100)
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.reviewer.username
