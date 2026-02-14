from django.urls import path
from . import views


urlpatterns = [
    path('profile/', views.s_profile, name="student_profile"),
    path('delete/<int:ID>', views.delete_student, name="delete_student")
]