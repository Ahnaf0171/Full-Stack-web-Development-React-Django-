from django.http import HttpResponse
from django.shortcuts import render, redirect
from todo import models
from django.views.generic import ListView
from django.views.generic import CreateView
from django.views.generic import DetailView
from django.views.generic import UpdateView
from django.views.generic import DeleteView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView
from django.views.generic import FormView
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin

class CustomLoginView(LoginView):
     template_name = 'todo/login.html'
     redirect_authenticated_user = True

     def get_success_url(self):
          return reverse_lazy('tasks')

class RegisterPage(FormView):
     template_name = 'todo/register.html'
     form_class = UserCreationForm
     redirect_authenticated_user = True
     success_url = reverse_lazy('tasks')

     def form_valid(self, form):
        user = form.save()
        if user is not None:
            login(self.request, user)
        return super(RegisterPage, self).form_valid(form)
     def get(self,*args, **kwargs):
          if self.request.user.is_authenticated:
               return redirect('tasks')
          return super(RegisterPage, self).get(*args, **kwargs)
     


# Create your views here.
# class based view

class TaskList(LoginRequiredMixin,ListView):
    model = models.Task
    context_object_name = 'tasks'
    template_name = 'todo/home.html'

    #searchbar
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        tasks = context.get('tasks') or self.get_queryset()
        tasks = tasks.filter(user=self.request.user)

        search_input = self.request.GET.get('search-area') or ''
        if search_input:
            tasks = tasks.filter(title__icontains=search_input)

        context['tasks'] = tasks
        context['search_input'] = search_input
        return context
    
    def get_queryset(self):
        return self.model.objects.filter(user=self.request.user)


         
class TaskCreate(LoginRequiredMixin,CreateView):
     model = models.Task
     fields = ['title', 'content', 'completed','picture']
     success_url = reverse_lazy('tasks')

     def form_valid(self, form):
         form.instance.user = self.request.user
         return super(TaskCreate, self).form_valid(form)
     
class TaskDetail(LoginRequiredMixin,DetailView):
     model = models.Task
     context_object_name ='task'
     template_name = 'todo/task.html'

class TaskUpdate(LoginRequiredMixin, UpdateView):
     model = models.Task
     fields = ['title', 'content', 'complete', 'picture']
     success_url = reverse_lazy('tasks')

class Delete_View(LoginRequiredMixin, DeleteView):
    model = models.Task
    context_object_name = 'task'
    success_url = reverse_lazy('tasks')

    def get_queryset(self):   
        owner = self.request.user
        return self.model.objects.filter(user=owner)


    