from django.urls import path
from . import views


urlpatterns = [
    path('profile/', views.t_profile, name="teacher_profile"),
]