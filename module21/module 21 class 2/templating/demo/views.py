from django.shortcuts import render, HttpResponse
from django.http import JsonResponse


# Create your views here.
def home(request):
    return JsonResponse({"message":"Hello i am home"})

def home1(request):
    return HttpResponse("hello i am home")

def info(request):
    f_name = "info_function"
    return render(request,"index.html",{'function_name':f_name})

def person_info(request):
    person = {
        "name":"Abdullah Ahnaf",
        "address":"144th north goran khilgaon",
        "age":27
    }
    return render(request, "index1.html", person)
def people_info(request):
    name_of_people = ["Ahnaf", "shorif", "jabed", "abir", "Rana", "didar"]
    employee_list = [("Ahnaf",27), ("shorif",29), ("jabed",27), ("abir",28), ("Rana",29), ("didar",29)]
    temp = 34

    return render(request, "loop.html", {"people":name_of_people, "employees":employee_list, "temperature":temp})

def about(request):
    return render(request, 'about.html', {"app_name":"About"})

def contact(request):
    return render(request, 'contact.html', {"app_name":"Contact"})

def index(request):
    return render(request, 'index.html')

def reports(request):
    return render(request, 'reports.html', {"app_name":"Reports"})

