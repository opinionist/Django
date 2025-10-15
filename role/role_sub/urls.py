from .views import RoleSubCreateView,RoleSubDeleteView,RoleSubGetsView,RoleSubUpdateView
from django.urls import path

urlpatterns = [
    path('gets/', RoleSubGetsView.as_view()),
    path('update/<int:pk>/', RoleSubUpdateView.as_view()),
    path('delete/<int:pk>/', RoleSubDeleteView.as_view()),
    path('create/', RoleSubCreateView.as_view()),
]