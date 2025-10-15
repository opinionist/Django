from .serializers import RoleSubSerializer
from rest_framework import generics, permissions
from permissions import IsStaffUser
from .models import RoleSub

class RoleSubCreateView(generics.CreateAPIView):
    serializer_class = RoleSubSerializer
    permission_classes = [IsStaffUser]
    
    def perform_create(self, serializer):
        serializer.save(RoleSub, user = self.request.user)

class RoleSubGetsView(generics.ListAPIView):
    serializer_class = RoleSubSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        sub = self.request.query_params.get("sub")
        if sub :
            return RoleSub.objects.filter(user = self.request.user, sub = sub)
        return RoleSub.objects.filter(user = self.request.user)
    
class RoleSubUpdateView(generics.UpdateAPIView):
    serializer_class = RoleSubSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return RoleSub.objects.filter(user = self.request.user)
    
class RoleSubDeleteView(generics.DestroyAPIView):
    serializer_class = RoleSubSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return RoleSub.objects.filter(user = self.request.user)