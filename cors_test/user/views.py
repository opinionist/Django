from rest_framework import permissions, generics
from .serializers import CorsLoginSerializer, CorsRegisterSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from django.contrib.auth import authenticate, get_user_model

# Create your views here.
User = get_user_model()

class CorsLoginView(generics.GenericAPIView):
    serializer_class = CorsLoginSerializer
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all()
    
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")
        
        user = authenticate(request, email=email, password = password)
        if not user:
            return Response({"error" : "존재하지 않는 유저 정보입니다."}, status=400)
        refresh = RefreshToken.for_user(user)
        return Response({
            "access" : str(refresh.access_token),
            "refresh" : str(refresh),
            "user" : CorsLoginSerializer(user).data
        }, status=202)

class CorsRegisterView(generics.CreateAPIView):
    serializer_class = CorsRegisterSerializer
    permission_classes = [permissions.AllowAny]
    queryset = User.objects.all()