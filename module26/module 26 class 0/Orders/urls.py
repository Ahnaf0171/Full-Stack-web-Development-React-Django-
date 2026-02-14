from django.urls import path
from . import views

urlpatterns = [
    path('place_order/', views.place_order, name='place_order'),
    path('payments/', views.payment, name='payment'),
    path('payment/sslc/status/', views.payment_status, name="payment_status")
   
]

