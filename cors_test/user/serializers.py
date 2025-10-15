from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

class CorsLoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'name']
        
class CorsRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'name','password','role']
        extra_kwargs = {
            "password" : {'write_only' : True}
        }
        
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        return user