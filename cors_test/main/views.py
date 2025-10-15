from rest_framework import generics, permissions
from .serializers import MainSerializer
from .models import MainModel

# Create your views here.
class MainCreateView(generics.CreateAPIView):
    serializer_class = MainSerializer
    permission_classes = [permissions.IsAdminUser]

    def perform_create(self, serializer):
        serializer.save(user = self.request.user)
        
class MainUpdateView(generics.UpdateAPIView):
    serializer_class = MainSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return MainModel.objects.filter(user = self.request.user)
    
class MainDeleteView(generics.DestroyAPIView):
    serializer_class = MainSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return MainModel.objects.filter(user = self.request.user)
    
class MainGetView(generics.RetrieveAPIView):
    serializer_class = MainSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return MainModel.objects.filter(user = self.request.user)
    
class MainGetsView(generics.ListAPIView):
    serializer_class = MainSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return MainModel.objects.filter(user = self.request.user)
    