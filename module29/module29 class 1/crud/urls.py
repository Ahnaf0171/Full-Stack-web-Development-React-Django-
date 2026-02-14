from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import AuthorViewSet, BookViewSet

router = DefaultRouter()
router.register('Author', AuthorViewSet)
router.register('Book', BookViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
