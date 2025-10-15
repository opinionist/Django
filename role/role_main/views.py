from rest_framework import generics, permissions
from .serializers import RoleMainSerializer
from permissions import IsStaffUser
from .models import RoleMain

class RoleMainCreateView(generics.CreateAPIView):
    permission_classes = [IsStaffUser]
    serializer_class = RoleMainSerializer
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)
        
class RoleMainUpdateView(generics.UpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = RoleMainSerializer
    
    def get_queryset(self):
        return RoleMain.objects.filter(user = self.request.user)

class RoleMainDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = RoleMainSerializer
    
    def get_queryset(self):
        return RoleMain.objects.filter(user = self.request.user)
    
class RoleMainGetsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = RoleMainSerializer
    
    def get_queryset(self):
        main = self.request.query_params.get('main')
        if main:
            return RoleMain.objects.filter(user = self.request.user, main = main)
        return RoleMain.objects.filter(user = self.request.user)