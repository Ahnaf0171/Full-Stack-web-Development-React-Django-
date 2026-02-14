from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'movies', views.MovieListViewSet, basename='movies')
router.register(r'reviews', views.ReviewViewSet, basename='reviews')

urlpatterns = [
    #path('', views.movie_list),
    #path('<pk>/', views.movie_detail),
    #path('', views.MovieListCreateView.as_view()),
    #path('<pk>/', views.MovieDEtailView.as_view()),
    #path('reviews/', views.ReviewListCreateView.as_view(), name="review_list"),
    #path('reviews/<pk>/', views.ReviewListCreateView.as_view(), name="review_detail"),
    path('', include(router.urls)),
]

