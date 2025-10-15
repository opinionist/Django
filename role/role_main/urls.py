from .views import RoleMainCreateView,RoleMainDeleteView,RoleMainUpdateView,RoleMainGetsView
from django.urls import path

urlpatterns = [
    path("gets/" , RoleMainGetsView.as_view()),
    path("update/<int:pk>/", RoleMainUpdateView.as_view()),
    path('delete/<int:pk>/', RoleMainDeleteView.as_view()),
    path('create/', RoleMainCreateView.as_view()),
]
