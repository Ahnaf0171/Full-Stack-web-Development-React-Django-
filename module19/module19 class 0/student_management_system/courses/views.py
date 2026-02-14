from django.shortcuts import render

# Create your views here.
def course(request):
    course_data = {
        "name":"CSE101",
        "credit" : 4.5,
    }
    return render(request,'courses/course.html',course_data)
