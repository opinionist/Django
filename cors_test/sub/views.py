from .serializer import SubSerializer
from rest_framework import generics, permissions
from .models import SubModel

class SubCreateView(generics.CreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = SubSerializer
    
    def perform_create(self, serializer):
        return serializer.save(user = self.request.user)

class SubGetView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = SubSerializer
    
    def get_queryset(self):
        return SubModel.objects.filter(user = self.request.user)

class SubGetsView(generics.ListAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = SubSerializer
    
    def get_queryset(self):
        return SubModel.objects.filter(user = self.request.user)

class SubDeleteView(generics.DestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = SubSerializer
    
    def get_queryset(self):
        return SubModel.objects.filter(user = self.request.user)
    
class SubUpdateView(generics.UpdateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = SubSerializer
    
    def get_queryset(self):
        return SubModel.objects.filter(user = self.request.user)