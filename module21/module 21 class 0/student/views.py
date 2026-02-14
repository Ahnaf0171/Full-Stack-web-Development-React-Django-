from django.shortcuts import render, HttpResponse, redirect,get_object_or_404
from . import models
from . import forms
# Create your views here.   
def create_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password =  request.POST.get('password')
        address = request.POST.get('address')
        city = request.POST.get('city')
        email = request.POST.get('email')
        zip =  request.POST.get('zip')
        check_box = request.POST.get('check_box')
        photo = request.FILES.get('photo')
        if check_box == 'on':
            check_box=True
        else:
            check_box=False

        student = models.Student(name = name, password = password, address = address, city = city, 
                                 email = email, zip = zip, check_box = check_box, photo = photo )
        student.save()
        
        return redirect('home')
    return render(request, "student/index.html")

def login_form(request):
    if request.method =="POST":
        form = forms.LoginTableForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse("saved successfully")
    else:
        form = forms.LoginTableForm()
        return render(request, "student/login.html",{"form" : form})
def home(request):
    students = models.Student.objects.all()
    return render(request, 'student/all_information.html', {"students" : students})


def update_student(request, id):
        student =models.Student.objects.get(id=id)
        if request.method == 'POST':
            data = request.POST
            name = data.get('name')
            password =  data.get('password')
            address = data.get('address')
            city = data.get('city')
            email = data.get('email')
            zip =  data.get('zip')
            photo = request.FILES.get('photo')
        
            student.name = name
            student.password = password
            student.address = address
            student.city = city
            student.email = email
            student.zip = zip
            student.photo = photo
            new_photo = request.FILES.get('photo')
            if new_photo:
                student.photo = new_photo
            student.save()
            return redirect('home')
        return render(request, "student/index.html", {"student": student, "edit": True})

def delete_student(request, id):
    student = models.Student.objects.get(id=id)
    student.delete()
    return redirect('home')
