from django.db import models
import os


class Tag(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
# Create your models here.
class Post(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=100)
    content = models.TextField()
    published = models.BooleanField(default = False)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now = True, null=True)
    tags = models.ManyToManyField(Tag,related_name='tag')

    def __str__(self):
        return self.title 

''' Create table Post(
 id BIGINT NOT NULL UNSIGNED PRIMARY KEY,
 title VARCHAR(100),
 content TEXT,
 published BOOLEANFIELD,
 created_at TIMESTAMP,
 updated_at TIMESTAMP

 )'''
# image add
def image(file_name):
    return os.path.join('blog/media', file_name)

class ExtraInfo(models.Model):
    post = models.OneToOneField(Post, on_delete=models.CASCADE)
    rating = models.FloatField()
    #tags = models.JSONField()
    picture = models.ImageField(upload_to=image, default=None, null= True)  #image add

def __str__(self):
    return self.id

class comment(models.Model):
    content = models.TextField(null=True)
    post = models.ForeignKey(Post, on_delete =models.CASCADE, related_name='com')
