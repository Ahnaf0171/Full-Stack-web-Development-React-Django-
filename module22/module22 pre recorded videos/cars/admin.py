from django.contrib import admin
from cars import models

# Register your models here.
admin.site.register(models.car_company)
admin.site.register(models.company_owner)
admin.site.register(models.car_name)
admin.site.register(models.Fuel_type)
