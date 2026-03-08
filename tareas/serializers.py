from rest_framework import serializers
from .models import Tarea
from django.contrib.auth.models import User


class TareaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Tarea
        fields = '__all__'
        read_only_fields = ['user']


class RegistrarSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['username', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user