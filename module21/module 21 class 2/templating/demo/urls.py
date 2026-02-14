from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home),
    path('info/', views.info),
    path('person_info/', views.person_info),
    path('people_info/', views.people_info),
    path('about/', views.about, name="about"),
    path('contact/', views.contact, name="contact"),
    path('reports/', views.reports, name="reports"),
    path('', views.index, name="home")
]
