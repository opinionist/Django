from django.urls import path
from .views import CCV,CDV,CRsV,CRV,CUV

urlpatterns = [
    path('create/', CCV.as_view()),
    path('delete/<int:pk>/', CDV.as_view()),
    path('get/<int:pk>/', CRV.as_view()),
    path('gets/', CRsV.as_view()),
    path('update/<int:pk>/', CUV.as_view()),
]