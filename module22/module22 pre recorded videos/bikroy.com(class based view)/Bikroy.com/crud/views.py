from django.shortcuts import render, redirect
from . import models
from django.contrib import messages
from django.views.generic import ListView, UpdateView, DeleteView, CreateView
from django.urls import reverse_lazy
# Create your views here.
class home(ListView):
    model = models.Product
    template_name = 'all_products.html'
    context_object_name = 'products'


class CreateProductView(CreateView):
    model = models.Product
    template_name = 'create.html'
    success_url = reverse_lazy('home')
    fields = ['name', 'milage', 'price', 'picture', 'model_year', 'description']
    pk_url_kwarg = 'id'

    def form_valid(self, form):
        messages.success(self.request, 'Bike Added Successfully')
        return super().form_valid(form)

    def form_invalid(self, form):
        print("Form Errors:", form.errors)  # Debugging line
        return super().form_invalid(form)



class update_product(UpdateView):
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

class delete_product(DeleteView):
    model = models.Product
    pk_url_kwarg = 'id'
    success_url = reverse_lazy('home')
    template_name = 'delete_product.html'
    success_message = "Bike deleted Successfully"


