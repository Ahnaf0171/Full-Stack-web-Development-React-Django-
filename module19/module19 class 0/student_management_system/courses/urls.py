
from django.urls import path
from . import views


urlpatterns = [
    path('course_file/', views.course),
]
