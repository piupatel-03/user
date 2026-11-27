from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    RegisterAPIView,
    LoginAPIView,
    LogoutAPIView,
    UserViewSet,
)

router = DefaultRouter()

router.register('users', UserViewSet, basename="users")

urlpatterns = [
    path('register/', RegisterAPIView.as_view()),

    path('login/', LoginAPIView.as_view()),

    path('logout/', LogoutAPIView.as_view()),

    path('', include(router.urls)),
]