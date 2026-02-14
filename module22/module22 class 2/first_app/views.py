from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required

# Create your views here.
def user_signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("User Created Successfully")
    else:
        forms = UserCreationForm
    return render(request,'first_app/sign_up.html', {"form": forms})

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username = username, password=password)
            login(request, user)
            return HttpResponse("you are logged in now")
    else:    
        form = AuthenticationForm()
    return render(request, 'first_app/sign_in.html', {"form":form})

@login_required
def user_logout(request):
    logout(request)
    return HttpResponse("you are logged out now")    

@login_required
def pass_change(request):
    if request.method == "POST":
        form = PasswordChangeForm(data = request.POST, user = request.user)
        if form.is_valid():
            form.save()
            return HttpResponse("password changes successfully")

    else:
        form  = PasswordChangeForm(request.user)
    return render(request,'first_app/change_password.html', {"form":form})
    