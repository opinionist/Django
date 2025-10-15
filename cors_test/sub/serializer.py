from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import SubModel

User = get_user_model()

class SubSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        slug_field = 'email',
        read_only = True
    )
    class Meta:
        model = SubModel
        fields = '__all__'