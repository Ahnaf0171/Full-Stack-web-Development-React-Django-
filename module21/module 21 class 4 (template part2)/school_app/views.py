from django.shortcuts import redirect, render
from school_app import models
from . forms import  StudentsForm

from django.views import View
from django.views.generic import CreateView
from django.contrib import messages

# Create your views here.
def home(request):
    all_student = models.Students.objects.all()
    context = {'students': all_student}
    return render(request, 'home.html',context)
'''
def Add_Student(request):
    if request.method == "POST":
        form = forms.StudentsForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = forms.StudentsForm()
    context = {"form":form}
    return render(request, 'create.html', context)
    
'''
# class based view but using function

class Add_student(View):
    form_class = StudentsForm

    def get(self, request):
        form = self.form_class()  
        context = {"form": form}
        messages.success(
            request, 'Student Added successfully'
        )
        return render(request, 'create.html', context)

    def post(self, request):
        form = self.form_class(request.POST)  
        if form.is_valid():
            form.save()
            return redirect('home')  
        context = {"form": form}
        return render(request, 'create.html', context)  

  # class based view       
class Add_Students(CreateView):
    form_class = StudentsForm
    template_name = 'create.html'
    success_url = '/create/'
    context_object_name = 'form'
