from django.contrib import admin
from .models import Post, ExtraInfo, comment, Tag

# Register your models here.
admin.site.register(Post)
admin.site.register(ExtraInfo)
admin.site.register(comment)
admin.site.register(Tag)
