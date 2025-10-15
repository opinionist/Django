from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

class RoleLoginSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','email', 'name', 'role']
        
class RoleRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'name', 'password']