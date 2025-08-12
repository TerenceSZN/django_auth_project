from django.urls import path, include
from rest_framework import routers
from .views import PostViewSet, CommentViewSet, CategoryViewSet, ProfileViewSet

router = routers.DefaultRouter()
router.register('posts', PostViewSet)
router.register('comments', CommentViewSet)
router.register('categories', CategoryViewSet)
router.register('profiles', ProfileViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
