from django.db import models

# Create your models here.
class Book(models.Model):
    Book_name = models.CharField(max_length=200)
    author =models.CharField(max_length=150)
    price = models.FloatField()

    def __str__(self):
        return self.Book_name