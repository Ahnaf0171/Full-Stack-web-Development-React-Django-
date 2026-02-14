from django.urls import path
from . import views
urlpatterns = [
    path('', views.home, name="home"),
    path('login/', views.login_form),
    path('create_student/', views.create_student, name="create_student"),
    path('update_student/<int:id>/', views.update_student, name="update"),
    path('delete_student/<int:id>/', views.delete_student, name="delete")

]