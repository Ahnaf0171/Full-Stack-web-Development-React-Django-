"""
URL configuration for bikroy project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from crud import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home.as_view(), name="home"),
    path('create_product/', views.CreateProductView.as_view(), name="create_product"),
    path('update_product/<int:id>', views.update_product.as_view(), name="update_product"),
    path('delete_product/<int:id>', views.delete_product.as_view(), name="delete_product"),
    path ('signup/', views.sign_up, name="signup"),
    path ('user_login/', views.user_login, name="usersLogin"),
    path ('user_logout/', views.user_logout, name="usersLogout"),
    path('profile/', views.profile, name="usersProfile")
]

urlpatterns += static(settings.MEDIA_URL, document_root =settings.MEDIA_ROOT)