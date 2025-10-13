from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from .serializers import BoardSerializer, CommentSerializer
from rest_framework import permissions, generics
from .models import BoardModel, CommnetModel

User = get_user_model()

class BCV(generics.CreateAPIView):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = BoardModel.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

class BRsV(generics.ListAPIView):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return BoardModel.objects.filter(user = user)

class BRV(generics.RetrieveAPIView):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        user = self.request.user
        content = self.request.query_params.get("content") # 파라미터로 받는 것
        return get_object_or_404(BoardModel, user = user, content = content)
    
class BUV(generics.UpdateAPIView):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return BoardModel.objects.filter(user = user)

class BDV(generics.DestroyAPIView):
    serializer_class = BoardSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return BoardModel.objects.filter(user = user)

class CCV(generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = CommnetModel
    
    def perform_create(self, serializer):
        serializer.save(user = self.request.user)

class CRV(generics.RetrieveAPIView):
    serilaizer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        user = self.request.user
        pk = self.kwargs.get("pk") # url로 받는 것
        board = get_object_or_404(BoardModel,pk = pk)
        return get_object_or_404(CommnetModel, user = user, board = board)
    
class CRsV(generics.ListAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return CommnetModel.objects.filter(user=user)
    
class CUV(generics.UpdateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return CommnetModel.objects.filter(user=user)

class CDV(generics.DestroyAPIView):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return CommnetModel.objects.filter(user=user)