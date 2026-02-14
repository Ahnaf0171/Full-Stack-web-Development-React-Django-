from django.urls import path
from accounts import views
urlpatterns = [
    path('sign_up/', views.sign_up, name ='signup' ),
    path('user_dashboard/', views.user_dashboard, name = 'user_dashboard'),

  
]
