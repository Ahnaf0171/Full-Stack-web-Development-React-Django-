from django.contrib import admin
from school_app.models import Students

class StudentsAdmin(admin.ModelAdmin):
    list_display = ('name', 'id', 'category','dept', 'picture','address', 'phone_number', 'add_time', 'updated_time')

# Register your models here.
admin.site.register(Students,StudentsAdmin) 
