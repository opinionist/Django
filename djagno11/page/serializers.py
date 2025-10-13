# from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import BoardModel, CommnetModel

# User = get_user_model()

class BoardSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        slug_field = "email",
        read_only = True
    )
    class Meta:
        model = BoardModel
        fiedls = '__all__'

class CommentSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        slug_field = "email",
        read_only = True
    )
    class Meta:
         model = CommnetModel
         fields = '__all__'