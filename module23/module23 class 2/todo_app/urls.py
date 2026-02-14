from django.urls import path
from todo_app import views
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.index, name="index"),
    path('hello/', views.hello, name="hello"),
    path('hello_p/', views.hello_p, name="hello_p"),
    path('login/', auth_views.LoginView.as_view(template_name = 'todo_app/login.html'), name='login'),
    path('register/', views.sign_up, name="register"),
    #path('logout/', views.LogoutViewAllowGet.as_view(next_page='login'), name='logout'), it didnot works 
    path('logout/', views.user_logout, name = 'logout'),
    path('task_list/', views.task_list, name='task_list'),
    path('create_task/',views.create_task, name='create_task'),
    path('task_edit/<int:pk>', views.task_edit, name="task_edit"),
    path('task_delete/ <int:pk>', views.task_delete, name= "task_delete")

]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)