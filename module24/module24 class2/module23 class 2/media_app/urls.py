from django.urls import path
from media_app import views

app_name = 'media'
urlpatterns = [
    path('', views.media_list, name="media_list"),
    path('media_upload/', views.media_upload, name='media_upload'),
    path('media_edit/<int:id>', views.media_edit, name='media_edit'),
    path('media_delete/<int:id>', views.media_delete, name='media_delete'),
]