from django.urls import path
from .views import BCV,BDV,BRsV,BRV,BUV

urlpatterns = [
    path('create/', BCV.as_view()),
    path('delete/<int:pk>/', BDV.as_view()),
    path('get/', BRV.as_view()),
    path('gets/', BRsV.as_view()),
    path('update/<int:pk>/', BUV.as_view()),
]