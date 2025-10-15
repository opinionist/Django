from rest_framework import serializers
from .models import RoleSub

class RoleSubSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        slug_field = "email",
        read_only = True
    )
    class Meta:
        model = RoleSub
        fields = '__all__'