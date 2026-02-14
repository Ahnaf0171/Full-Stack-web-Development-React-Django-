from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse

from django.views.decorators.csrf import csrf_exempt
from .forms import All_book 

import json

# Create your views here.
def home(request):
    return HttpResponse("hello i am home")

def json_func(request):
    return JsonResponse(
    {
        "name":"Abudllah Ahnaf",
        "age":27,
    })
@csrf_exempt 
def request_all(request):
    print(f"method : {request.method}")
    print(f"Header : {request.headers}")
    print(f"body : {request.body}")
    print(f"params : {request.GET}")
    if request.headers.get("Content-Type") == "application/json":
        data = json.loads(request.body)
        print(data)
    else: 
        data = request.POST
        data_file= request.FILES
        print(data,data_file)
    return HttpResponse("hello i am request Page")

def from_view(request):
    if request.method =="POST":
        book = All_book(request.POST)
        if book.is_valid():
            book.save()
            return HttpResponse("Book saved Successfully")
        else:
            context = {
        "All_books":book
            }
        return render(request,"from_view.html",context)
    book = All_book()
    context = {
        "All_books":book
    }
    return render(request,"from_view.html",context)
    

   