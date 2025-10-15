from .views import CorsLoginView, CorsRegisterView
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path("login/", CorsLoginView.as_view()),
    path("register/", CorsRegisterView.as_view()),
    path('refresh', TokenRefreshView.as_view())
]
