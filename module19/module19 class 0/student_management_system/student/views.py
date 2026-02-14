from django.shortcuts import render
from django.http import HttpResponse
from . import models

# Create your views here.
def s_profile(request):
    student_data={
        "name":"Abdullah Ahnaf",
        "age": 27
    }
    marks = [
        {
            "sub_name":"English101",
            "marks": 67,
            "credit": 3.0
        },
        {
            "sub_name":"CSE110",
            "marks": 78,
            "credit": 4.5
        },
        {
            "sub_name":"CHY102",
            "marks": 90,
            "credit": 3
        },
        {
            "sub_name":"CSE303",
            "marks": 87,
            "credit": 4.5
        },
    ]
    student_info = models.Student_table.objects.all()

    return render(request,"student/student.html",{"data":student_data,"mark":marks,"student":student_info})

def delete_student(request, ID):
    student = models.Student_table.objects.get(pk=ID)
    student.delete()
    return HttpResponse("Delete successfully")
