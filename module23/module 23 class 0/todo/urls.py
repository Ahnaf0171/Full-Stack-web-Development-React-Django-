from django.urls import path
from .views import TaskList, TaskCreate, TaskDetail, TaskUpdate, Delete_View, CustomLoginView, RegisterPage
from django.conf.urls.static import static
from django.conf import settings  
from django.contrib.auth.views import LogoutView

urlpatterns = [
    
    #path('', home, name = "home" )
    path('',TaskList.as_view(), name = 'tasks'),
    path('task-create/',TaskCreate.as_view(), name='task-create'),
    path('task/<int:pk>/', TaskDetail.as_view(), name='task-detail'),
    path('task-update/<int:pk>/', TaskUpdate.as_view(), name='task-update'),
    path('task-delete/<int:pk>/', Delete_View.as_view(), name='task-delete'),

    path('login/', CustomLoginView.as_view(), name= 'login'),
    path('register/', RegisterPage.as_view(), name='register'),
    path('logout/', LogoutView.as_view(next_page = 'login'), name='logout'),

]

urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)