from rest_framework import serializers
from .models import RoleMain

class RoleMainSerializer(serializers.ModelField):
    user = serializers.SlugRelatedField(
        slug_field = 'email',
        read_only = True
    )
    class Meta:
        model = RoleMain
        fields = "__all__"