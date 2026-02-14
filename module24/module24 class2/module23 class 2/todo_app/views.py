from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from todo_app import forms
from django.contrib.auth import login, logout
from todo_app import models

# Create your views here.
def index(request):
    return HttpResponse("hello i am index")

def hello(request):
    return HttpResponse("hello i am todo app")

@login_required
def hello_p(request):
    user = request.user
    return render(request,"todo_app/protected.html",{"user":user})

def sign_up(request):
    if request.method =="POST":
        form = forms.UserRegistrationform(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('hello_p')
    else:
        form = forms.UserRegistrationform()
    return render(request,'todo_app/register.html',{"form": form})

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')

@login_required
def task_list(request):
    tasks= models.Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'todo_app/task_list.html', {"tasks": tasks})

@login_required
def create_task(request):
    if request.method =="POST":
        form = forms.task_form(request.POST)
        if form.is_valid():
            t = form.save(commit=False)
            t.user = request.user
            t.save()
            return redirect('task_list')

    else:
        form = forms.task_form()
    return render(request, 'todo_app/create_task.html', {"form":form})
@login_required
def task_edit(request, pk):
    task = get_object_or_404(models.Task, pk=pk, user = request.user)
    if request.method == "POST":
        form = forms.task_form(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = forms.task_form(instance=task)

    return render(request, 'todo_app/create_task.html', {"form" : form})


def task_delete(request, pk):
    task = get_object_or_404( models.Task,pk=pk,user=request.user)
    if request.method == "POST":
        task.delete()
    return redirect('task_list')
    