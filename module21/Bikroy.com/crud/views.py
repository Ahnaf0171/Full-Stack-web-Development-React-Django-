from django.shortcuts import render, redirect
from . import models
from django.contrib import messages

# Create your views here.
def home(request):
    pro = models.Product.objects.all()
    context = {"products":pro}
    return render(request, 'all_products.html', context)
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

def delete_product(request, id):
    product = models.Product.objects.get(id=id)
    product.delete()
    messages.add_message(request, messages.INFO, 'Bike Deleted Successfully')
    return redirect('home')


