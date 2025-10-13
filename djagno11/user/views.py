from django.contrib.auth import get_user_model, authenticate
from .serializer import LoginSerializer, RegisterSerializer
from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        user = authenticate(request, email=email,password=password)
        if not user:
            return Response({'error':"존재하지 않는 사용자정보입니다."}, status=400)
        refresh = RefreshToken.for_user(user)
        return Response(
         {"access" : str(refresh.access_token)},
         {"refresh" : str(refresh)},
         {'user' : LoginSerializer(user).data}, status=202   
        )
            
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all()