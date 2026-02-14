from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def t_profile(request):
    print(request.GET.get("name"))
    return HttpResponse("hello i am teacher profile")