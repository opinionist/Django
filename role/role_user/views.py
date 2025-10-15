from rest_framework import generics, permissions
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from django.contrib.auth import authenticate, get_user_model
from .serializers import RoleLoginSerializer,RoleRegisterSerializer

User = get_user_model()

class RoleLoginView(generics.GenericAPIView):
    serializer_class = RoleLoginSerializer
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all()
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")
        
        user = authenticate(request, email = email, password = password)
        
        if user is None:
            return Response({'error' : "잘못된 유저정보입니다."}, status=400)
        
        refresh = RefreshToken.for_user(user)
        
        return Response({
            "accces" : str(refresh.access_token),
            "refresh" : str(refresh),
            "user" : RoleLoginSerializer(user).data
        })

class RoleRegisterView(generics.CreateAPIView):
    serializer_class = RoleRegisterSerializer
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all()
