from django.urls import path
from .views import SubCreateView,SubGetsView,SubGetView,SubDeleteView,SubUpdateView

urlpatterns = [
    path('create/', SubCreateView.as_view()),
    path('get/<int:pk>/', SubGetView.as_view()),
    path('gets/', SubGetsView.as_view()),
    path("delete/", SubDeleteView.as_view()),
    path('update/', SubUpdateView.as_view()),
]
