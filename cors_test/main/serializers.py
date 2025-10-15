from rest_framework import serializers
from .models import MainModel

class MainSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        slug_field = "email",
        read_only = True
    )
    class Meta:
        model = MainModel
        fields = ['user', 'main']