from django.urls import path
from .views import RoleLoginView,RoleRegisterView

urlpatterns = [
    path('login/', RoleLoginView.as_view()),
    path('register/', RoleRegisterView.as_view())
]
