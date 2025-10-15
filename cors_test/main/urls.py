from .views import MainCreateView,MainDeleteView,MainGetsView,MainGetView,MainUpdateView
from django.urls import path

urlpatterns = [
    path('get/<int:pk>/', MainGetView.as_view()),
    path('gets/', MainGetsView.as_view()),
    path('create/', MainCreateView.as_view()),
    path('update/<int:pk>/', MainUpdateView.as_view()),
    path('delete/<int:pk>/', MainDeleteView.as_view()),
]
