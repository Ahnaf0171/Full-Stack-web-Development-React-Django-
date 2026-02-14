from django.db import models

# Create your models here.
class Student_table(models.Model):
    id = models.IntegerField(verbose_name="Student ID", primary_key=True, unique=True)
    student_name = models.CharField(max_length=100, verbose_name="Student Name")
    email = models.EmailField(max_length=50, verbose_name="Student Email")
    passing_year = models.IntegerField(null=True, verbose_name="Passing Year")
    mobile_number = models.IntegerField(default='01771278321')

    def __str__(self):
        return f"{self.student_name}: {self.id}"
