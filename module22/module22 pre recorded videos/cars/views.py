from django.shortcuts import render
from cars import models
from django.db.models import Prefetch

# Create your views here.
'''
#Unoptimized code 1 + 3N it means 1+N problem 
def home(request):
    all_cars = models.car_name.objects.all()
    car_details = []
    for car in all_cars:
        car_details.append({
            'car_name': car.name,
            'car_company': car.car_company.company_name,
            'ceo_name': models.company_owner.objects.filter(car_company=car.car_company).first(),
            'fuel_types': [fuel.name for fuel in models.Fuel_type.objects.filter(fuel_type=car)]
        })
    context = {'car_detail': car_details}
    return render(request, 'home.html', context)


def home(request):
    total_cars = models.car_name.objects.select_related('car_company__company_owner').prefetch_related
    (Prefetch('fuel_type'))
    car_details = []
    for car in total_cars:
        car_details.append({
            'car_name' : car.name,
            'car_company' : car.car_company.company_name,
            'company_CEO': car.car_company.com
        })  
        '''

def home(request):
    # Prefetch related fuel types for car names
    fuel_type_prefetch = Prefetch(
        'fuel_type_set',
        queryset=models.Fuel_type.objects.all(),
        to_attr='prefetched_fuel_types'
    )

    # Retrieve all car_name instances with related car_company and company_owner
    all_cars = models.car_name.objects.select_related('car_company') \
        .prefetch_related('car_company__company_owner') \
        .prefetch_related(fuel_type_prefetch)

    car_details = []
    for car in all_cars:
        # Access the related company_owner
        owner = getattr(car.car_company, 'company_owner', None)
        ceo_name = owner.name if owner else 'Unknown'

        # Access the prefetched fuel types
        fuel_types = [fuel.name for fuel in getattr(car, 'prefetched_fuel_types', [])]

        car_details.append({
            'car_name': car.name,
            'car_company': car.car_company.company_name,
            'ceo_name': ceo_name,
            'fuel_types': fuel_types
        })

    context = {'car_detail': car_details}
    return render(request, 'home.html', context)
