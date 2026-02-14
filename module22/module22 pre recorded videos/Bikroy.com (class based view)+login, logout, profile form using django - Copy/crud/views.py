from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from . import models
from django.contrib import messages
from crud import forms
from django.views.generic import ListView, UpdateView, DeleteView, CreateView
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.
'''function based view
def home(request):
    pro = models.Product.objects.all()
    context = {"products":pro}
    return render(request, 'all_products.html', context)
'''
class home(ListView):
    model = models.Product
    template_name = 'all_products.html'
    context_object_name = 'products'

'''function based view
@login_required(login_url='user_login/')
def create_product(request):
    if request.method == "POST":
        name = request.POST.get('name')
        milage = request.POST.get('milage')
        price = request.POST.get('price')
        picture = request.FILES.get('photo')
        model_year = request.POST.get('model_year')
        description = request.POST.get('description')
        product = models.Product(name = name, milage = milage, price = price, picture = picture, 
                                 model_year = model_year, description = description)
        product.save()
        messages.add_message(request, messages.INFO, 'Bike Added Successfully')
        return redirect('home')

    return render(request, 'create.html')
'''

class CreateProductView(LoginRequiredMixin, CreateView):
    model = models.Product
    template_name = 'create.html'
    success_url = reverse_lazy('home')
    fields = ['name', 'milage', 'price', 'picture', 'model_year', 'description']
    pk_url_kwarg = 'id'

    def form_valid(self, form):
        print("Form is valid. Saving product...")
        product = form.save(commit=False)
        product.user = self.request.user
        product.save()
        print("Product saved:", product)
        messages.success(self.request, 'Bike Added Successfully')
        return super().form_valid(form)

    def form_invalid(self, form):
        print("Form Errors:", form.errors)  # Debugging line
        return super().form_invalid(form)


'''function based view
@login_required(login_url='user_login/')
def update_product(request, id):
    product = models.Product.objects.get(id=id)
    if request.method == "POST":
        name = request.POST.get('name')
        milage = request.POST.get('milage')
        price = request.POST.get('price')
        picture = request.FILES.get('photo')
        model_year = request.POST.get('model_year')
        description = request.POST.get('description')
        product.name = name
        product.milage = milage
        product.price = price
        product.picture = picture
        product.model_year = model_year
        product.description = description
        product.save()
        messages.add_message(request, messages.INFO, 'Bike Updated Successfully')
        return redirect('home')
        
    context = {"product":product, "edit":True}
    return render(request, "create.html",context)
'''

class update_product(LoginRequiredMixin, UpdateView):
    model = models.Product
    fields = ['name', 'milage', 'price', 'picture', 'model_year', 'description']
    template_name = 'create.html'
    success_url = reverse_lazy('home')
    pk_url_kwarg = 'id'
    
    success_message = "Bike Updated Successfully"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['edit'] = True
        return context

'''function based view
@login_required(login_url='user_login/')
def delete_product(request, id):
    product = models.Product.objects.get(id=id)
    product.delete()
    messages.add_message(request, messages.INFO, 'Bike Deleted Successfully')
    return redirect('home')

'''

class delete_product(LoginRequiredMixin, DeleteView):
    model = models.Product
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('home')
    template_name = 'delete_product.html'
    success_message = "Bike deleted Successfully"

    
def sign_up(request):
    if request.method == 'POST':
        form = forms.SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request, messages.SUCCESS, 'User Created Successfully')
            return redirect('home')
    else:
        form  = forms.SignupForm()
    context = {'form':form}

    return render(request,'auth_form.html',context)

def user_login(request):
    if request.method =="POST":
        form = AuthenticationForm(data = request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username= username, password=password)

            if user is not None:
                login(request, user)
                messages.add_message(request, messages.SUCCESS, 'Login Successfully')
                return redirect('home')
            else:
                messages.add_message(request, messages.ERROR, "Invalid Username or password ")
    else:
        form = AuthenticationForm()
        context = {'form' : form}

    return render(request,'auth_form.html', context )

def user_logout(request):
    logout(request)
    messages.success(request, 'Logout Successfully')
    return redirect('home')

@login_required
def profile(request):
    pro = models.Product.objects.filter(user = request.user)
    context = {"products":pro}
    return render(request, 'profile.html', context)

