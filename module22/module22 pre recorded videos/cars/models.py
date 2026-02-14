from django.db import models

# Create your models here.
class car_company(models.Model):
    company_name = models.CharField(max_length=200)
    year = models.IntegerField()
    
    def __str__(self):
        return self.company_name

#one to one relationship
class company_owner(models.Model):
    name = models.CharField(max_length=100)
    car_company = models.OneToOneField(car_company,on_delete=models.CASCADE)

    def __str__(self):
        return self.name

#many to one relationship
class car_name(models.Model):
    name = models.CharField(max_length=50)
    car_company = models.ForeignKey(car_company,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
    
class Fuel_type(models.Model):
    name = models.CharField(max_length=100)
    fuel_type = models.ManyToManyField(car_name)
    
    def __str__(self):
        return self.name