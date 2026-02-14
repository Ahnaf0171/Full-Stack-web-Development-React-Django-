from django.urls import path
from . import views
urlpatterns = [
  
    path('',views.user_signup, name = "signup"),
    path('login/',views.user_login, name = "user_login"),
    path('logout/',views.user_logout, name = "user_logout"),
    path('pass_change/', views.pass_change, name = "pass_change")
]
